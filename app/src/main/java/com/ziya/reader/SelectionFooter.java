package com.ziya.reader;

import android.content.Context;
import android.text.TextUtils;
import android.view.Gravity;
import android.view.MotionEvent;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.TextView;

final class SelectionFooter extends LinearLayout {
    private final TextView word;
    private final TextView reading;
    private final TextView note;
    private final int fingerClearance;
    private final int returnClearance;
    private float fingerY = Float.NaN;

    SelectionFooter(Context context, Ui ui) {
        super(context);
        setOrientation(VERTICAL);
        setBackground(ui.surface(Ui.CARD, 21, Ui.LINE));
        setElevation(ui.dp(5));
        setPadding(ui.dp(17), ui.dp(10), ui.dp(17), ui.dp(10));
        fingerClearance = ui.dp(42);
        returnClearance = ui.dp(16);
        word = line(ui, 48, Ui.INK, true, 2);
        reading = line(ui, 32, Ui.GREEN, false, 2);
        note = line(ui, 32, Ui.MUTED, false, 2);
        setVisibility(INVISIBLE);
        addOnLayoutChangeListener((view, left, top, right, bottom, oldLeft, oldTop, oldRight, oldBottom) ->
                placeAwayFromFinger());
    }

    void followFinger(float y) {
        fingerY = y;
        placeAwayFromFinger();
    }

    void resetPosition() {
        fingerY = Float.NaN;
        placeAwayFromFinger();
    }

    void show(String selectedWord, String pronunciation, String annotation) {
        word.setText(selectedWord);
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

    @Override
    public boolean dispatchTouchEvent(MotionEvent event) {
        return false;
    }

    private TextView line(Ui ui, int size, int color, boolean bold, int maxLines) {
        TextView line = ui.text("", size, color, bold);
        line.setGravity(Gravity.CENTER_HORIZONTAL);
        line.setMaxLines(maxLines);
        line.setEllipsize(TextUtils.TruncateAt.END);
        addView(line, new LayoutParams(-1, -2));
        return line;
    }
}
