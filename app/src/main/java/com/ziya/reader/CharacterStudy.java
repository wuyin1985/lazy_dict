package com.ziya.reader;

import android.content.Context;
import android.util.Log;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.zip.ZipEntry;
import java.util.zip.ZipFile;

/** Looks up the bundled character card data on the dictionary worker. */
final class CharacterStudy implements AutoCloseable {
    private static final String STROKES = "hanzi-strokes-v2.zip";
    private final Context context;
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
    record Mark(float x, float y, float endX, float endY) {}
    record Stroke(String path, int part, float[] median, Mark step, Mark overview, int arrowEnd) {}
    record Glyph(float centerX, float centerY, float scale, List<Stroke> strokes, boolean colored) {
        boolean hasOverview() {
            return strokes.get(0).overview() != null;
        }
    }
    record Card(String familiarWord, List<Part> parts, Glyph glyph) {
        boolean hasColoredStrokes() {
            return glyph != null && glyph.colored();
        }
    }
    private record Components(String labels, String strokeGroups) {}

    CharacterStudy(Context context) {
        this.context = context.getApplicationContext();
    }

    void prepare(EntryText entryText) {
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
        Family whole = family(character, character);
        Components components = decompositions.get(character);
        List<Part> parts = new ArrayList<>();
        String groups = null;
        if (whole != null) {
            parts.add(new Part(character, whole));
        } else if (components != null) {
            groups = components.strokeGroups();
            components.labels().codePoints().forEach(point -> {
                String symbol = point == 0x2ebc ? "月" : new String(Character.toChars(point));
                parts.add(new Part(symbol, family(symbol, character)));
            });
        }
        try {
            return new Card(word, parts, readGlyph(character, groups));
        } catch (IOException | RuntimeException error) {
            Log.w("Ziya", "Could not load character strokes", error);
            return new Card(word, parts, null);
        }
    }

    private Family family(String symbol, String character) {
        Family family = families.get(symbol);
        return family != null && family.matches(character) ? family : null;
    }

    private Glyph readGlyph(String character, String groups) throws IOException {
        if (strokes == null) strokes = new ZipFile(BundledAssets.localFile(context, STROKES));
        ZipEntry entry = strokes.getEntry(Integer.toHexString(character.codePointAt(0)) + ".path");
        if (entry == null) return null;
        String[] parts = groups == null ? null : groups.split(",");
        List<Stroke> result = new ArrayList<>();
        try (BufferedReader input = reader(strokes.getInputStream(entry))) {
            String header = input.readLine();
            if (header == null) throw new IOException("Missing glyph dimensions");
            float[] dimensions = numbers(header);
            String line;
            while ((line = input.readLine()) != null) {
                String[] fields = line.split("\\t", -1);
                int part = parts == null ? -1 : Integer.parseInt(parts[result.size()]);
                Mark step = mark(fields[2]);
                Mark overview = fields.length == 5 ? mark(fields[3]) : null;
                int arrowEnd = fields.length == 5 ? Integer.parseInt(fields[4]) : 0;
                result.add(new Stroke(fields[0], part, numbers(fields[1]), step, overview, arrowEnd));
            }
            if (result.isEmpty() || (parts != null && parts.length != result.size())) {
                throw new IOException("Unexpected number of strokes");
            }
            return new Glyph(dimensions[0], dimensions[1], dimensions[2], result, parts != null);
        }
    }

    private static Mark mark(String value) {
        if (value.isEmpty()) return null;
        float[] points = numbers(value);
        return new Mark(points[0], points[1], points[2], points[3]);
    }

    private static float[] numbers(String line) {
        String[] fields = line.split(" ");
        float[] result = new float[fields.length];
        for (int i = 0; i < fields.length; i++) result[i] = Float.parseFloat(fields[i]);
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
