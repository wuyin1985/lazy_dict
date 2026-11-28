package com.ziya.reader;

import android.content.Context;
import android.text.TextUtils;
import android.view.Gravity;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.TextView;

final class SelectionFooter extends FrameLayout {
    private final LinearLayout selection;
    private final TextView status;
    private final TextView word;
    private final TextView reading;
    private final TextView note;

    SelectionFooter(Context context, Ui ui) {
        super(context);
        setBackground(ui.surface(Ui.CARD, 17, Ui.LINE));
        setPadding(ui.dp(14), ui.dp(7), ui.dp(14), ui.dp(7));
        selection = ui.column();
        word = line(ui, 21, Ui.INK, true);
        reading = line(ui, 15, Ui.GREEN, false);
        note = line(ui, 15, Ui.MUTED, false);
        addView(selection, new LayoutParams(-1, -2));
        status = ui.text("", 15, Ui.MUTED, false);
        status.setSingleLine(true);
        status.setEllipsize(TextUtils.TruncateAt.END);
        status.setAccessibilityLiveRegion(ACCESSIBILITY_LIVE_REGION_POLITE);
        addView(status, new LayoutParams(-1, -2, Gravity.CENTER_VERTICAL));
    }

    void showStatus(String message) {
        selection.setVisibility(INVISIBLE);
        status.setVisibility(VISIBLE);
        status.setText(message);
    }

    void show(String selectedWord, String pronunciation, String annotation) {
        status.setVisibility(INVISIBLE);
        selection.setVisibility(VISIBLE);
        word.setText(selectedWord);
        reading.setText(pronunciation);
        note.setText(annotation);
    }

    private TextView line(Ui ui, int size, int color, boolean bold) {
        TextView line = ui.text("", size, color, bold);
        line.setSingleLine(true);
        line.setEllipsize(TextUtils.TruncateAt.END);
        int height = line.getLineHeight() + ui.dp(3);
        line.setGravity(Gravity.CENTER_VERTICAL);
        selection.addView(line, new LinearLayout.LayoutParams(-1, height));
        return line;
    }
}
