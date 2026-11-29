package com.ziya.reader;

import android.content.res.AssetManager;
import android.util.Log;

import java.io.IOException;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.regex.Pattern;

/** Prepares readings and definitions on the dictionary worker. */
final class EntryText {
    private static final Pattern CHINESE_SENSES = Pattern.compile("[\\r\\n]+");
    private static final Pattern ENGLISH_SENSES = Pattern.compile("[\\r\\n;；]+");
    private static final Pattern LEADING_LABELS = Pattern.compile(
            "^(?:[A-Za-z]{1,8}\\.\\s*|\\[[^\\]]+\\]\\s*|【[^】]+】\\s*|\\d+[.)、]\\s*)+");
    private static final Pattern NOTE_SEPARATORS = Pattern.compile("[，,、。！？]");
    private static final int MAX_NOTE_LENGTH = 12;

    record Preview(String reading, String note, List<OfflinePinyin.Annotation> notePinyin) {
        static final Preview EMPTY = new Preview("", "", List.of());
    }
    record Sense(String text, List<OfflinePinyin.Annotation> annotations) {}
    record Details(String word, String reading, Dictionaries.Result result, List<Sense> senses) {}

    private final Dictionaries dictionaries;
    private final SimplifiedChinese simplified;
    private OfflinePinyin pinyin;

    EntryText(Dictionaries dictionaries, SimplifiedChinese simplified) {
        this.dictionaries = dictionaries;
        this.simplified = simplified;
    }

    void prepare(AssetManager assets) {
        try {
            pinyin = new OfflinePinyin(assets);
        } catch (IOException error) {
            Log.e("Ziya", "Could not load pinyin", error);
        }
        try {
            dictionaries.warmUp();
        } catch (IOException | RuntimeException error) {
            Log.w("Ziya", "Could not prepare dictionaries", error);
        }
    }

    Preview preview(String selected) throws IOException {
        Dictionaries.Result result = dictionaries.lookup(selected);
        if (result.language().equals("zh")) {
            return new Preview(reading(simplified.display(selected), result), "", List.of());
        }
        if (result.meaning() != null) {
            String content = simplified.display(result.meaning().definition());
            for (String sense : ENGLISH_SENSES.split(content)) {
                for (String candidate : NOTE_SEPARATORS.split(withoutLabels(sense))) {
                    String note = candidate.trim();
                    if (note.codePoints().noneMatch(PhotoText::isHan)) continue;
                    if (note.codePointCount(0, note.length()) > MAX_NOTE_LENGTH) {
                        note = note.substring(0, note.offsetByCodePoints(0, MAX_NOTE_LENGTH)) + "…";
                    }
                    return new Preview("", note, pinyin == null ? List.of() : pinyin.annotations(note, 0));
                }
            }
        }
        return new Preview("", result.enabled() ? "本地词库没有中文简注" : "英汉词典已关闭", List.of());
    }

    Details details(String selected) throws IOException {
        Dictionaries.Result result = dictionaries.lookup(selected);
        String word = simplified.display(selected);
        List<Sense> senses = new ArrayList<>();
        if (result.meaning() != null) {
            String definition = simplified.display(result.meaning().definition());
            Pattern separator = result.language().equals("en") ? ENGLISH_SENSES : CHINESE_SENSES;
            for (String segment : separator.split(definition)) {
                String sense = segment.trim();
                if (!sense.isEmpty()) {
                    var labels = LEADING_LABELS.matcher(sense);
                    int start = labels.find() ? labels.end() : 0;
                    List<OfflinePinyin.Annotation> annotations =
                            pinyin == null ? Collections.emptyList() : pinyin.annotations(sense, start);
                    senses.add(new Sense(sense, annotations));
                }
            }
        }
        return new Details(word, reading(word, result), result, senses);
    }

    private String reading(String word, Dictionaries.Result result) {
        String dictionaryReading = result.meaning() == null ? "" : result.meaning().reading().trim();
        if (!dictionaryReading.isEmpty()) return simplified.display(dictionaryReading);
        return result.language().equals("zh") ? toPinyin(word) : "";
    }

    String readingInWord(String character, String word) {
        if (pinyin == null) return "";
        int offset = word.indexOf(character);
        for (OfflinePinyin.Annotation annotation : pinyin.annotations(word, 0)) {
            if (annotation.start() == offset) return annotation.reading();
        }
        return toPinyin(character);
    }

    private String toPinyin(String text) {
        return pinyin == null ? "" : pinyin.reading(text);
    }

    private static String withoutLabels(String text) {
        return LEADING_LABELS.matcher(text.trim()).replaceFirst("").trim();
    }
}
