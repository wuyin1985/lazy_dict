package com.ziya.reader;

import android.content.Context;
import android.view.Gravity;
import android.view.View;
import android.widget.LinearLayout;
import android.widget.TextView;

final class StrokeOrderPanel extends LinearLayout {
    private final StrokeOrderView glyph;
    private final TextView progress;
    private final TextView previous;
    private final TextView next;
    private final TextView overview;
    private final int count;
    private int step;

    StrokeOrderPanel(Context context, Ui ui, String character, String reading, CharacterStudy.Glyph data,
                     int glyphHeight) {
        super(context);
        setOrientation(VERTICAL);
        setGravity(Gravity.CENTER_HORIZONTAL);
        count = data.strokes().size();
        if (!reading.isEmpty()) {
            TextView pinyin = ui.text(reading, 23, Ui.GREEN, true);
            pinyin.setGravity(Gravity.CENTER);
            addView(pinyin, new LayoutParams(-1, -2));
        }
        glyph = new StrokeOrderView(context, character, data);
        addView(glyph, new LayoutParams(-1, glyphHeight));
        progress = ui.text("", 15, Ui.GREEN, true);
        progress.setGravity(Gravity.CENTER);
        progress.setAccessibilityLiveRegion(ACCESSIBILITY_LIVE_REGION_POLITE);
        addView(progress, new LayoutParams(-1, -2));

        LinearLayout controls = ui.row();
        previous = button(ui, "上一笔", () -> showStep(step - 1));
        overview = button(ui, "总览", () -> showStep(StrokeOrderView.OVERVIEW));
        overview.setVisibility(data.hasOverview() ? VISIBLE : GONE);
        next = button(ui, "下一笔", () -> showStep(step + 1));
        for (TextView button : new TextView[]{previous, overview, next}) {
            LayoutParams slot = new LayoutParams(0, -2, 1);
            slot.setMargins(ui.dp(3), 0, ui.dp(3), 0);
            controls.addView(button, slot);
        }
        LayoutParams row = new LayoutParams(-1, -2);
        row.topMargin = ui.dp(10);
        addView(controls, row);
        showStep(data.hasOverview() ? StrokeOrderView.OVERVIEW : 0);
    }

    private TextView button(Ui ui, String title, Runnable click) {
        TextView button = ui.text(title, 14, Ui.GREEN, true);
        button.setGravity(Gravity.CENTER);
        button.setMinHeight(ui.dp(48));
        button.setBackground(ui.ripple(Ui.CARD, 13, Ui.LINE));
        button.setFocusable(true);
        button.setOnClickListener(view -> click.run());
        return button;
    }

    private void showStep(int value) {
        step = value;
        boolean all = step == StrokeOrderView.OVERVIEW;
        glyph.showStep(step);
        progress.setText(all ? "共 " + count + " 笔" : "第 " + (step + 1) + " 笔 / 共 " + count + " 笔");
        setAvailable(previous, step > 0);
        setAvailable(overview, !all);
        setAvailable(next, step < count - 1);
        next.setText(all ? "逐笔看" : "下一笔");
    }

    private static void setAvailable(View button, boolean enabled) {
        button.setEnabled(enabled);
        button.setAlpha(enabled ? 1f : 0.42f);
    }
}
