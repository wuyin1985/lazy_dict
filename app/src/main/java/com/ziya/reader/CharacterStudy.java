package com.ziya.reader;

import android.content.Context;
import android.util.Log;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.zip.ZipEntry;
import java.util.zip.ZipFile;

/** Looks up the bundled character card data on the dictionary worker. */
final class CharacterStudy implements AutoCloseable {
    private static final String STROKES = "hanzi-strokes-v1.zip";
    private final Context context;
    private final CharacterIllustrations illustrations;
    private final Map<String, Family> families = new HashMap<>();
    private final Map<String, String> familiarWords = new HashMap<>();
    private final Map<String, Components> decompositions = new HashMap<>();
    private ZipFile strokes;

    record Example(String character, String word, String reading) {}
    record Family(String name, String clue, List<Example> examples, String appliesTo) {
        boolean matches(String character) {
            return appliesTo.isEmpty() || appliesTo.contains(character);
        }
    }
    record Part(String symbol, Family family) {}
    record Stroke(String path, int part) {}
    record Card(String familiarWord, List<Part> parts, List<Stroke> strokes,
                CharacterIllustrations.Picture illustration) {}
    private record Components(String labels, String strokeGroups) {}

    CharacterStudy(Context context) {
        this.context = context.getApplicationContext();
        illustrations = new CharacterIllustrations(context.getAssets());
    }

    void prepare(EntryText entryText) {
        illustrations.prepare();
        try {
            loadWords();
            loadFamilies(entryText);
            loadComponents();
        } catch (IOException | RuntimeException error) {
            Log.e("Ziya", "Could not load character study data", error);
        }
    }

    private void loadWords() throws IOException {
        try (BufferedReader input = reader(context.getAssets().open("learning-words.txt"))) {
            String line;
            while ((line = input.readLine()) != null) {
                for (String word : line.split(" +")) {
                    if (word.isEmpty()) continue;
                    word.codePoints().forEach(point ->
                            familiarWords.putIfAbsent(new String(Character.toChars(point)), word));
                }
            }
        }
    }

    private void loadFamilies(EntryText entryText) throws IOException {
        try (BufferedReader input = reader(context.getAssets().open("learning-radicals.tsv"))) {
            String line;
            while ((line = input.readLine()) != null) {
                if (line.isEmpty() || line.startsWith("#")) continue;
                String[] fields = line.split("\\t", 5);
                List<Example> examples = new ArrayList<>();
                for (String item : fields[3].split(" ")) {
                    String[] example = item.split(":", 2);
                    examples.add(new Example(example[0], example[1],
                            entryText.readingInWord(example[0], example[1])));
                    familiarWords.putIfAbsent(example[0], example[1]);
                }
                families.put(fields[0], new Family(fields[1], fields[2], examples,
                        fields.length == 5 ? fields[4] : ""));
            }
        }
    }

    private void loadComponents() throws IOException {
        try (BufferedReader input = reader(context.getAssets().open("hanzi-components.tsv"))) {
            String line;
            while ((line = input.readLine()) != null) {
                String[] fields = line.split("\\t", 3);
                decompositions.put(fields[0], new Components(fields[1], fields[2]));
            }
        }
    }

    Card card(String character) {
        String word = familiarWords.getOrDefault(character, "");
        CharacterIllustrations.Picture illustration = illustrations.get(character);
        Family whole = family(character, character);
        if (whole != null) {
            return new Card(word, Collections.singletonList(new Part(character, whole)),
                    Collections.emptyList(), illustration);
        }
        Components components = decompositions.get(character);
        if (components != null) {
            try {
                List<Part> parts = new ArrayList<>();
                components.labels().codePoints().forEach(point -> {
                    String symbol = point == 0x2ebc ? "月" : new String(Character.toChars(point));
                    parts.add(new Part(symbol, family(symbol, character)));
                });
                return new Card(word, parts, readStrokes(character, components.strokeGroups()), illustration);
            } catch (IOException | RuntimeException error) {
                Log.w("Ziya", "Could not load character strokes", error);
            }
        }
        return new Card(word, Collections.emptyList(), Collections.emptyList(), illustration);
    }

    private Family family(String symbol, String character) {
        Family family = families.get(symbol);
        return family != null && family.matches(character) ? family : null;
    }

    private List<Stroke> readStrokes(String character, String groups) throws IOException {
        if (strokes == null) strokes = new ZipFile(BundledAssets.localFile(context, STROKES));
        ZipEntry entry = strokes.getEntry(Integer.toHexString(character.codePointAt(0)) + ".path");
        if (entry == null) throw new IOException("Missing character strokes");
        List<Stroke> result = new ArrayList<>();
        try (BufferedReader input = reader(strokes.getInputStream(entry))) {
            for (String group : groups.split(",")) {
                String path = input.readLine();
                if (path == null) throw new IOException("Missing stroke data");
                result.add(new Stroke(path, Integer.parseInt(group)));
            }
            if (input.readLine() != null) throw new IOException("Too many stroke paths");
        }
        return result;
    }

    private static BufferedReader reader(InputStream input) {
        return new BufferedReader(new InputStreamReader(input, StandardCharsets.UTF_8));
    }

    @Override
    public void close() {
        if (strokes == null) return;
        try {
            strokes.close();
        } catch (IOException error) {
            Log.w("Ziya", "Could not close character stroke data", error);
        }
    }
}
