package com.ziya.reader;

import android.graphics.Bitmap;
import android.graphics.Rect;
import android.graphics.RectF;

import com.google.mlkit.vision.text.Text;

import java.util.ArrayList;
import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

record PhotoText(Bitmap bitmap, List<List<PhotoText.Token>> lines) {
    private static final Pattern TOKEN = Pattern.compile(
            "\\p{sc=Han}|[\\p{sc=Latin}0-9]+(?:['’\\-][\\p{sc=Latin}0-9]+)*");
    private static final Pattern HAN_RUN = Pattern.compile("\\p{sc=Han}{3,}");

    record Token(String text, RectF bounds) {}

    static PhotoText from(Bitmap bitmap, Text result) {
        List<List<Token>> rows = new ArrayList<>();
        for (Text.TextBlock block : result.getTextBlocks()) {
            for (Text.Line line : block.getLines()) {
                List<Token> row = new ArrayList<>();
                for (Text.Element element : line.getElements()) {
                    addTokens(row, element);
                }
                if (!row.isEmpty()) {
                    rows.add(row);
                }
            }
        }
        return new PhotoText(bitmap, rows);
    }

    private static void addTokens(List<Token> row, Text.Element element) {
        Rect box = element.getBoundingBox();
        String text = element.getText();
        if (box == null || box.isEmpty() || text.isEmpty()) {
            return;
        }
        List<Rect> characterBoxes = new ArrayList<>();
        StringBuilder symbolsText = new StringBuilder();
        for (Text.Symbol symbol : element.getSymbols()) {
            String symbolText = symbol.getText();
            symbolsText.append(symbolText);
            for (int i = 0; i < symbolText.length(); i++) {
                characterBoxes.add(symbol.getBoundingBox());
            }
        }
        boolean hasCharacterBoxes = text.contentEquals(symbolsText);
        if (hasCharacterBoxes) alignHanRuns(text, characterBoxes);
        Matcher matcher = TOKEN.matcher(text);
        while (matcher.find()) {
            String word = matcher.group();
            if (word.codePoints().noneMatch(Character::isLetter)) {
                continue;
            }
            RectF bounds = new RectF();
            if (hasCharacterBoxes) {
                for (int i = matcher.start(); i < matcher.end(); i++) {
                    Rect symbolBox = characterBoxes.get(i);
                    if (symbolBox != null) bounds.union(new RectF(symbolBox));
                }
            }
            if (bounds.isEmpty()) {
                float scale = ((float) box.width()) / text.length();
                bounds.set(box.left + matcher.start() * scale, box.top,
                        box.left + matcher.end() * scale, box.bottom);
            }
            row.add(new Token(word, bounds));
        }
    }

    private static void alignHanRuns(String text, List<Rect> boxes) {
        Matcher run = HAN_RUN.matcher(text);
        while (run.find()) {
            Rect first = boxes.get(run.start());
            Rect last = boxes.get(run.end() - 1);
            if (first == null || last == null) continue;
            int count = text.codePointCount(run.start(), run.end());
            float advance = (last.right - first.left) / (float) count;
            // Use the span of the printed characters, excluding any narrow punctuation.
            // Retain the OCR geometry when this run is vertical or tightly slanted.
            if (advance < 0.55f * first.height()
                    || Math.abs(first.centerY() - last.centerY()) > first.height()) continue;
            for (int offset = run.start(), glyph = 0; offset < run.end(); glyph++) {
                int length = Character.charCount(text.codePointAt(offset));
                Rect original = boxes.get(offset);
                if (original != null) {
                    Rect bounds = new Rect(Math.round(first.left + glyph * advance), original.top,
                            Math.round(first.left + (glyph + 1) * advance), original.bottom);
                    for (int unit = 0; unit < length; unit++) boxes.set(offset + unit, bounds);
                }
                offset += length;
            }
        }
    }

    static boolean isHan(int codePoint) {
        return Character.UnicodeScript.of(codePoint) == Character.UnicodeScript.HAN;
    }

    static boolean isTerm(String text, String language) {
        if (text.isEmpty()) return false;
        if (language.equals("zh")) {
            return text.codePointCount(0, text.length()) == 1 && isHan(text.codePointAt(0));
        }
        return TOKEN.matcher(text).matches() && text.codePoints().anyMatch(
                character -> Character.UnicodeScript.of(character) == Character.UnicodeScript.LATIN);
    }
}
