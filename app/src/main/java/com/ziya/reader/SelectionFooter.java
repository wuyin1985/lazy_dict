package com.ziya.reader;

import android.content.Context;
import android.text.TextUtils;
import android.view.Gravity;
import android.view.View;
import android.widget.FrameLayout;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.TextView;

final class SelectionFooter extends LinearLayout {
    private final Ui ui;
    private final FrameLayout wordRow;
    private final TextView word;
    private final ImageView illustration;
    private final TextView reading;
    private final TextView note;
    private final int fingerClearance;
    private final int returnClearance;
    private final View handwriting;
    private View lookup;
    private View glyph;
    private Runnable openStrokeOrder;
    private float fingerY = Float.NaN;

    SelectionFooter(Context context, Ui ui) {
        super(context);
        this.ui = ui;
        setOrientation(VERTICAL);
        setBackground(ui.surface(Ui.CARD, 21, Ui.LINE));
        setElevation(ui.dp(5));
        setPadding(ui.dp(17), ui.dp(10), ui.dp(17), ui.dp(10));
        fingerClearance = ui.dp(42);
        returnClearance = ui.dp(16);
        wordRow = new FrameLayout(context);
        word = line(ui, 48, Ui.INK, true, 2);
        word.setPadding(ui.dp(56), 0, ui.dp(56), 0);
        wordRow.addView(word, new FrameLayout.LayoutParams(-1, -2, Gravity.CENTER));
        illustration = new ImageView(context);
        illustration.setScaleType(ImageView.ScaleType.FIT_CENTER);
        illustration.setVisibility(GONE);
        wordRow.addView(illustration, new FrameLayout.LayoutParams(
                ui.dp(48), ui.dp(48), Gravity.START | Gravity.CENTER_VERTICAL));
        handwriting = endButton(Ui.IconType.HANDWRITING, "查看笔顺和书写方向", () -> {
            if (openStrokeOrder != null) openStrokeOrder.run();
        });
        handwriting.setVisibility(GONE);
        reading = line(ui, 32, Ui.GREEN, false, 2);
        note = line(ui, 32, Ui.MUTED, false, 2);
        addView(reading, new LayoutParams(-1, -2));
        addView(wordRow, new LayoutParams(-1, -2));
        addView(note, new LayoutParams(-1, -2));
        setVisibility(INVISIBLE);
        addOnLayoutChangeListener((view, left, top, right, bottom, oldLeft, oldTop, oldRight, oldBottom) ->
                placeAwayFromFinger());
    }

    void addLookupButton(Runnable open) {
        lookup = endButton(Ui.IconType.SEARCH, "查看释义", open);
    }

    private View endButton(Ui.IconType icon, String description, Runnable open) {
        View button = ui.iconButton(icon, description, open);
        wordRow.addView(button,
                new FrameLayout.LayoutParams(ui.dp(48), ui.dp(48), Gravity.END | Gravity.CENTER_VERTICAL));
        return button;
    }

    void followFinger(float y) {
        fingerY = y;
        placeAwayFromFinger();
    }

    void resetPosition() {
        fingerY = Float.NaN;
        placeAwayFromFinger();
    }

    void show(String selectedWord, String pronunciation, String annotation, CharacterStudy.Card study,
              CharacterIllustrations.Picture picture, Runnable openStrokeOrder) {
        boolean chinese = PhotoText.isHan(selectedWord.codePointAt(0));
        int readingIndex = chinese ? 0 : 1;
        if (indexOfChild(reading) != readingIndex) {
            removeView(reading);
            addView(reading, readingIndex, new LayoutParams(-1, -2));
        }
        word.setText(selectedWord);
        boolean hasStrokes = study != null && study.glyph() != null;
        this.openStrokeOrder = openStrokeOrder;
        handwriting.setVisibility(hasStrokes ? VISIBLE : GONE);
        lookup.setVisibility(hasStrokes ? GONE : VISIBLE);
        if (glyph != null) {
            wordRow.removeView(glyph);
            glyph = null;
        }
        if (hasStrokes) {
            glyph = new StrokeOrderView(getContext(), selectedWord, study.glyph());
            int height = ui.dp(174);
            if (getParent() instanceof View viewport && viewport.getHeight() > 0) {
                height = Math.min(height, Math.max(ui.dp(92), viewport.getHeight() / 2));
            }
            FrameLayout.LayoutParams space = new FrameLayout.LayoutParams(-1, height, Gravity.CENTER);
            space.setMarginStart(ui.dp(50));
            space.setMarginEnd(ui.dp(50));
            wordRow.addView(glyph, 0, space);
        }
        word.setTextColor(study != null && !study.parts().isEmpty()
                ? ColoredCharacterView.partColor(0) : Ui.INK);
        word.setVisibility(hasStrokes ? GONE : VISIBLE);
        CharacterIllustrations.bind(illustration, picture);
        reading.setText(pronunciation);
        reading.setVisibility(pronunciation.isEmpty() ? GONE : VISIBLE);
        note.setText(annotation);
        note.setVisibility(annotation.isEmpty() ? GONE : VISIBLE);
        setVisibility(VISIBLE);
        placeAwayFromFinger();
    }

    private void placeAwayFromFinger() {
        if (!(getParent() instanceof FrameLayout viewport) || viewport.getHeight() == 0) return;
        FrameLayout.LayoutParams layout = (FrameLayout.LayoutParams) getLayoutParams();
        boolean atBottom = layout.gravity == Gravity.BOTTOM;
        int clearance = fingerClearance + (atBottom ? returnClearance : 0);
        float topThreshold = Math.min(viewport.getHeight() / 2f,
                layout.topMargin + getHeight() + clearance);
        int gravity = fingerY <= topThreshold ? Gravity.BOTTOM : Gravity.TOP;
        if (layout.gravity != gravity) {
            layout.gravity = gravity;
            setLayoutParams(layout);
        }
    }

    private TextView line(Ui ui, int size, int color, boolean bold, int maxLines) {
        TextView line = ui.text("", size, color, bold);
        line.setGravity(Gravity.CENTER_HORIZONTAL);
        line.setMaxLines(maxLines);
        line.setEllipsize(TextUtils.TruncateAt.END);
        return line;
    }
}
