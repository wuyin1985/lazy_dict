package com.ziya.reader;

import android.content.Context;
import android.graphics.Rect;
import android.view.Gravity;
import android.view.View;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.TextView;

import androidx.core.graphics.ColorUtils;

import java.util.ArrayList;
import java.util.List;
import java.util.function.Consumer;

final class CharacterCardView extends LinearLayout {
    private static final int PARTS_PER_ROW = 3;
    private final Ui ui;
    private final String character;
    private final CharacterStudy.Card study;
    private final List<TextView> partLabels = new ArrayList<>();
    private StrokeOrderView glyph;
    private LinearLayout familyPanel;
    private int expandedPart = -1;

    CharacterCardView(Context context, Ui ui, String character, String reading, CharacterStudy.Card study,
                      CharacterIllustrations.Picture picture, Consumer<String> speak) {
        super(context);
        this.ui = ui;
        this.character = character;
        this.study = study;
        setOrientation(VERTICAL);
        addGlyph(reading, picture);
        addSection(ui.action("听读音", Ui.IconType.SPEAKER, true, () -> speak.accept(character)), 10);
        if (!study.familiarWord().isEmpty()) addFamiliarWord(speak);
        if (!study.parts().isEmpty()) addParts();
    }

    private void addGlyph(String reading, CharacterIllustrations.Picture picture) {
        View display;
        if (study.glyph() == null) {
            TextView word = ui.text(character, 74,
                    study.parts().isEmpty() ? Ui.INK : StrokeOrderView.partColor(0), true);
            word.setGravity(Gravity.CENTER);
            display = word;
        } else {
            glyph = new StrokeOrderView(getContext(), character, study.glyph());
            display = glyph;
        }
        LinearLayout panel = ui.column();
        panel.setPadding(ui.dp(8), reading.isEmpty() ? 0 : ui.dp(8), ui.dp(8), 0);
        panel.setBackground(ui.surface(0xfff0f3e8, 20, 0));
        LinearLayout letter = ui.column();
        addPinyin(letter, reading);
        letter.addView(display, new LayoutParams(-1, ui.dp(glyph == null ? 124 : 174)));
        if (picture == null) {
            panel.addView(letter, new LayoutParams(-1, -2));
        } else {
            LinearLayout row = ui.row();
            row.addView(letter, new LayoutParams(0, -2, 1));
            LinearLayout artwork = ui.column();
            ImageView illustration = new ImageView(getContext());
            illustration.setScaleType(ImageView.ScaleType.FIT_CENTER);
            CharacterIllustrations.bind(illustration, picture);
            illustration.setImportantForAccessibility(View.IMPORTANT_FOR_ACCESSIBILITY_NO);
            artwork.addView(illustration, new LayoutParams(-1, ui.dp(88)));
            TextView caption = ui.text(picture.description(), 16, Ui.GREEN, true);
            caption.setGravity(Gravity.CENTER);
            artwork.addView(caption, new LayoutParams(-1, -2));
            row.addView(artwork, glyph == null ? new LayoutParams(0, -2, 1) : new LayoutParams(ui.dp(94), -2));
            panel.addView(row, new LayoutParams(-1, -2));
        }
        addView(panel, new LayoutParams(-1, -2));
    }

    private void addFamiliarWord(Consumer<String> speak) {
        LinearLayout example = ui.row();
        example.setPadding(ui.dp(12), ui.dp(6), ui.dp(5), ui.dp(6));
        example.setBackground(ui.surface(Ui.CARD, 16, Ui.LINE));
        LinearLayout words = ui.column();
        words.addView(ui.text("在词里认", 13, Ui.MUTED, false));
        String word = study.familiarWord();
        words.addView(ui.text(word, 26, Ui.INK, true));
        example.addView(words, new LayoutParams(0, -2, 1));
        View listen = ui.iconButton(Ui.IconType.SPEAKER, "听词语「" + word + "」",
                () -> speak.accept(word));
        example.addView(listen, new LayoutParams(ui.dp(48), ui.dp(48)));
        addSection(example, 10);
    }

    private void addParts() {
        String heading = study.hasColoredStrokes() ? "偏旁和部件" : "偏旁";
        addSection(ui.text(heading, 14, Ui.GREEN, true), 14);
        for (int start = 0; start < study.parts().size(); start += PARTS_PER_ROW) {
            LinearLayout row = ui.row();
            int end = Math.min(study.parts().size(), start + PARTS_PER_ROW);
            for (int index = start; index < end; index++) {
                int part = index;
                TextView label = ui.text("", 16, StrokeOrderView.partColor(part), true);
                label.setGravity(Gravity.CENTER);
                label.setPadding(ui.dp(5), ui.dp(3), ui.dp(5), ui.dp(3));
                label.setMinHeight(ui.dp(48));
                partLabels.add(label);
                updatePartLabel(part);
                if (study.parts().get(part).family() != null) {
                    label.setFocusable(true);
                    label.setOnClickListener(view -> toggleFamily(part));
                }
                LayoutParams slot = new LayoutParams(0, -2, 1);
                if (index > start) slot.leftMargin = ui.dp(6);
                row.addView(label, slot);
            }
            addSection(row, 6);
        }
        familyPanel = ui.column();
        familyPanel.setPadding(ui.dp(11), ui.dp(8), ui.dp(11), ui.dp(10));
        familyPanel.setBackground(ui.surface(0xfff0f3e8, 16, 0));
        familyPanel.setVisibility(GONE);
        addSection(familyPanel, 7);
    }

    private void updatePartLabel(int index) {
        CharacterStudy.Part part = study.parts().get(index);
        TextView label = partLabels.get(index);
        int tint = ColorUtils.blendARGB(Ui.CARD, StrokeOrderView.partColor(index),
                index == expandedPart ? 0.21f : 0.10f);
        if (part.family() == null) {
            label.setText(part.symbol());
            label.setBackground(ui.surface(tint, 13, 0));
            return;
        }
        boolean expanded = expandedPart == index;
        label.setText(part.symbol() + "  " + part.family().name() + (expanded ? " ▴" : " ▾"));
        label.setContentDescription((expanded ? "收起" : "展开") + part.family().name() + "的同偏旁字");
        label.setBackground(ui.ripple(tint, 13, 0));
    }

    private void toggleFamily(int part) {
        int previous = expandedPart;
        expandedPart = previous == part ? -1 : part;
        if (previous >= 0) updatePartLabel(previous);
        if (expandedPart >= 0) updatePartLabel(expandedPart);
        if (glyph != null) glyph.emphasize(expandedPart);
        familyPanel.removeAllViews();
        if (expandedPart < 0) {
            familyPanel.setVisibility(GONE);
            return;
        }
        CharacterStudy.Family family = study.parts().get(part).family();
        familyPanel.addView(ui.text(family.clue(), 15, Ui.INK, false));
        List<CharacterStudy.Example> related = new ArrayList<>();
        for (CharacterStudy.Example example : family.examples()) {
            if (!example.character().equals(character)) related.add(example);
        }
        for (int start = 0; start < related.size(); start += PARTS_PER_ROW) {
            LinearLayout row = ui.row();
            row.setWeightSum(PARTS_PER_ROW);
            row.setGravity(Gravity.CENTER);
            for (int index = start; index < Math.min(start + PARTS_PER_ROW, related.size()); index++) {
                CharacterStudy.Example example = related.get(index);
                LinearLayout tile = ui.column();
                tile.setGravity(Gravity.CENTER_HORIZONTAL);
                tile.setPadding(ui.dp(3), ui.dp(4), ui.dp(3), ui.dp(5));
                addPinyin(tile, example.reading());
                TextView word = ui.text(example.character(), 27, Ui.INK, true);
                word.setGravity(Gravity.CENTER);
                TextView phrase = ui.text(example.word(), 13, Ui.MUTED, false);
                phrase.setGravity(Gravity.CENTER);
                tile.addView(word);
                tile.addView(phrase);
                row.addView(tile, new LayoutParams(0, -2, 1));
            }
            familyPanel.addView(row);
        }
        familyPanel.setVisibility(VISIBLE);
        familyPanel.post(() -> {
            if (expandedPart == part && familyPanel.isShown()) {
                familyPanel.requestRectangleOnScreen(
                        new Rect(0, 0, familyPanel.getWidth(), familyPanel.getHeight()), false);
            }
        });
    }

    private void addPinyin(LinearLayout group, String reading) {
        if (reading.isEmpty()) return;
        TextView pinyin = ui.text(reading, 20, Ui.GREEN, true);
        pinyin.setGravity(Gravity.CENTER);
        group.addView(pinyin, new LayoutParams(-1, -2));
    }

    private void addSection(View child, int top) {
        LayoutParams layout = new LayoutParams(-1, -2);
        layout.topMargin = ui.dp(top);
        addView(child, layout);
    }
}
