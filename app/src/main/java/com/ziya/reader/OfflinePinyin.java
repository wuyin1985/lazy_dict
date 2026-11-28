package com.ziya.reader;

import android.content.res.AssetManager;
import android.util.SparseArray;
import android.util.SparseIntArray;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;

final class OfflinePinyin {
    private static final String OPEN_PUNCTUATION = "（【［《『「“‘([";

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
                int phraseEnd = Math.min(text.length(), index + longestPhrases.get(point));
                String reading = null;
                while (phraseEnd > next) {
                    reading = phrases.get(text.substring(index, phraseEnd));
                    if (reading != null) break;
                    phraseEnd--;
                }
                if (reading != null) {
                    next = phraseEnd;
                } else {
                    reading = characters.get(point);
                }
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

    private static void appendWord(StringBuilder output, String word) {
        if (output.length() > 0 && OPEN_PUNCTUATION.indexOf(output.charAt(output.length() - 1)) < 0) {
            output.append(' ');
        }
        output.append(word);
    }
}
