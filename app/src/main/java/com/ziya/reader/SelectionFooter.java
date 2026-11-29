package com.ziya.reader;

import android.content.Context;
import android.graphics.Paint;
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
    private View glyph;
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
        word = ui.word("", 48, Ui.INK, true);
        word.setGravity(Gravity.CENTER_HORIZONTAL);
        word.setEllipsize(TextUtils.TruncateAt.END);
        word.setPadding(ui.dp(56), 0, ui.dp(56), 0);
        wordRow.addView(word, new FrameLayout.LayoutParams(-1, -2, Gravity.CENTER));
        illustration = new ImageView(context);
        illustration.setScaleType(ImageView.ScaleType.FIT_CENTER);
        illustration.setVisibility(GONE);
        wordRow.addView(illustration, new FrameLayout.LayoutParams(
                ui.dp(48), ui.dp(48), Gravity.START | Gravity.CENTER_VERTICAL));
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
        wordRow.addView(ui.iconButton(Ui.IconType.SEARCH, "查看释义", open),
                new FrameLayout.LayoutParams(ui.dp(48), ui.dp(48), Gravity.END | Gravity.CENTER_VERTICAL));
    }

    void followFinger(float y) {
        fingerY = y;
        placeAwayFromFinger();
    }

    void resetPosition() {
        fingerY = Float.NaN;
        placeAwayFromFinger();
    }

    void show(String selectedWord, EntryText.Preview preview, CharacterStudy.Card study,
              CharacterIllustrations.Picture picture) {
        boolean chinese = PhotoText.isHan(selectedWord.codePointAt(0));
        word.setMaxLines(chinese ? 2 : 1);
        word.setText(selectedWord);
        boolean hasStrokes = study != null && study.glyph() != null;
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
                ? StrokeOrderView.partColor(0) : Ui.INK);
        word.setVisibility(hasStrokes ? GONE : VISIBLE);
        CharacterIllustrations.bind(illustration, picture);
        reading.setText(preview.reading());
        reading.setVisibility(preview.reading().isEmpty() ? GONE : VISIBLE);
        note.setText(annotatedNote(preview));
        note.setVisibility(preview.note().isEmpty() ? GONE : VISIBLE);
        setVisibility(VISIBLE);
        placeAwayFromFinger();
    }

    private CharSequence annotatedNote(EntryText.Preview preview) {
        String text = preview.note();
        if (preview.notePinyin().isEmpty()) return text;

        Paint hanziPaint = note.getPaint();
        Paint pinyinPaint = new Paint(hanziPaint);
        pinyinPaint.setColor(Ui.GREEN);
        pinyinPaint.setLinearText(true);
        pinyinPaint.setTextSize(hanziPaint.getTextSize() * 0.65f);
        float scale = 1;
        for (OfflinePinyin.Annotation annotation : preview.notePinyin()) {
            float hanziWidth = hanziPaint.measureText(text, annotation.start(), annotation.end());
            float pinyinWidth = pinyinPaint.measureText(annotation.reading());
            if (pinyinWidth > hanziWidth) scale = Math.min(scale, hanziWidth / pinyinWidth);
        }
        pinyinPaint.setTextSize(pinyinPaint.getTextSize() * scale);
        return PinyinSpan.annotate(text, preview.notePinyin(), pinyinPaint, ui.dp(2), 0);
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
