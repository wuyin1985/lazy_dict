package com.ziya.reader;

import android.content.res.AssetManager;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;

final class SimplifiedChinese {
    private final Map<Integer, String> characters = new HashMap<>();

    SimplifiedChinese(AssetManager assets) {
        try (BufferedReader input = new BufferedReader(new InputStreamReader(
                assets.open("TSCharacters.txt"), StandardCharsets.UTF_8))) {
            String line;
            while ((line = input.readLine()) != null) {
                int tab = line.indexOf('\t');
                if (tab > 0 && !line.startsWith("#")) {
                    int space = line.indexOf(' ', tab + 1);
                    String simplified = line.substring(tab + 1, space == -1 ? line.length() : space);
                    characters.put(line.codePointAt(0), simplified);
                }
            }
        } catch (IOException error) {
            throw new IllegalStateException("Missing simplified Chinese mapping", error);
        }
    }

    String display(String text) {
        StringBuilder output = new StringBuilder(text.length());
        text.codePoints().forEach(codePoint -> {
            String simplified = characters.get(codePoint);
            if (simplified == null) output.appendCodePoint(codePoint);
            else output.append(simplified);
        });
        return output.toString();
    }
}
