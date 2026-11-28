package com.ziya.reader;

import android.content.res.AssetManager;
import android.util.SparseArray;
import android.util.SparseIntArray;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

final class OfflinePinyin {
    private static final String OPEN_PUNCTUATION = "（【［《『「“‘([";

    record Annotation(int start, int end, String reading) {}
    private record Phrase(int end, String reading) {}

    private final SparseArray<String> characters = new SparseArray<>();
    private final SparseIntArray longestPhrases = new SparseIntArray();
    private final Map<String, String> phrases = new HashMap<>();

    OfflinePinyin(AssetManager assets) throws IOException {
        try (BufferedReader input = new BufferedReader(new InputStreamReader(
                assets.open("pinyin.tsv"), StandardCharsets.UTF_8))) {
            String line;
            while ((line = input.readLine()) != null) {
                int tab = line.indexOf('\t');
                String word = line.substring(0, tab);
                String reading = line.substring(tab + 1);
                int first = word.codePointAt(0);
                if (word.length() == Character.charCount(first)) {
                    characters.append(first, reading);
                } else {
                    phrases.put(word, reading);
                    longestPhrases.put(first, Math.max(longestPhrases.get(first), word.length()));
                }
            }
        }
    }

    String reading(String text) {
        StringBuilder output = new StringBuilder(text.length() * 2);
        boolean found = false;
        int index = 0;
        while (index < text.length()) {
            int point = text.codePointAt(index);
            int next = index + Character.charCount(point);
            if (PhotoText.isHan(point)) {
                Phrase phrase = matchPhrase(text, index, point);
                String reading = phrase == null ? characters.get(point) : phrase.reading();
                if (phrase != null) next = phrase.end();
                if (reading != null) found = true;
                appendWord(output, reading == null ? text.substring(index, next) : reading);
            } else if (Character.isLetterOrDigit(point)) {
                while (next < text.length()) {
                    int following = text.codePointAt(next);
                    if (!Character.isLetterOrDigit(following) || PhotoText.isHan(following)) break;
                    next += Character.charCount(following);
                }
                appendWord(output, text.substring(index, next));
            } else if (!Character.isWhitespace(point) && !Character.isSpaceChar(point)) {
                if (OPEN_PUNCTUATION.indexOf(point) >= 0) {
                    appendWord(output, text.substring(index, next));
                } else {
                    output.appendCodePoint(point);
                }
            }
            index = next;
        }
        return found ? output.toString() : "";
    }

    List<Annotation> annotations(String text, int start) {
        List<Annotation> readings = new ArrayList<>();
        int index = start;
        while (index < text.length()) {
            int point = text.codePointAt(index);
            int next = index + Character.charCount(point);
            if (PhotoText.isHan(point)) {
                Phrase phrase = matchPhrase(text, index, point);
                if (phrase == null) {
                    String reading = characters.get(point);
                    if (reading != null) readings.add(new Annotation(index, next, reading));
                } else {
                    int letter = index;
                    for (String syllable : phrase.reading().split(" ")) {
                        int end = letter + Character.charCount(text.codePointAt(letter));
                        readings.add(new Annotation(letter, end, syllable));
                        letter = end;
                    }
                    next = phrase.end();
                }
            }
            index = next;
        }
        return readings;
    }

    private Phrase matchPhrase(String text, int start, int point) {
        int end = Math.min(text.length(), start + longestPhrases.get(point));
        int single = start + Character.charCount(point);
        for (; end > single; end--) {
            String reading = phrases.get(text.substring(start, end));
            if (reading != null) return new Phrase(end, reading);
        }
        return null;
    }

    private static void appendWord(StringBuilder output, String word) {
        if (output.length() > 0 && OPEN_PUNCTUATION.indexOf(output.charAt(output.length() - 1)) < 0) {
            output.append(' ');
        }
        output.append(word);
    }
}
