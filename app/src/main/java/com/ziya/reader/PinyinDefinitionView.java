package com.ziya.reader;

import android.annotation.SuppressLint;
import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.text.SpannableString;
import android.text.Spanned;
import android.text.style.ReplacementSpan;
import android.view.MotionEvent;
import android.view.ViewConfiguration;
import android.widget.TextView;

import java.util.List;

// The reading screen uses the platform activity theme and native text views.
@SuppressLint("AppCompatCustomView")
final class PinyinDefinitionView extends TextView {
    private final String definition;
    private final SpannableString annotated;
    private final int touchSlop;
    private final Runnable reveal = () -> {
        getParent().requestDisallowInterceptTouchEvent(true);
        showPinyin(true);
    };
    private float downX;
    private float downY;
    private boolean showing;

    PinyinDefinitionView(Context context, Ui ui, String text, List<OfflinePinyin.Annotation> annotations) {
        super(context);
        definition = text;
        setTextColor(Ui.INK);
        setTextSize(18);
        setLineSpacing(ui.dp(4), 1);
        setText(definition);
        touchSlop = ViewConfiguration.get(context).getScaledTouchSlop();

        Paint readingPaint = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.SUBPIXEL_TEXT_FLAG);
        readingPaint.setTextSize(getTextSize() * 0.61f);
        readingPaint.setColor(Ui.GREEN);
        annotated = new SpannableString(definition);
        for (OfflinePinyin.Annotation reading : annotations) {
            annotated.setSpan(new PinyinSpan(reading.reading(), readingPaint, ui.dp(2)),
                    reading.start(), reading.end(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
        }
        setOnLongClickListener(view -> {
            showPinyin(!showing);
            return true;
        });
    }

    private void showPinyin(boolean visible) {
        if (showing == visible) return;
        showing = visible;
        setText(visible ? annotated : definition);
    }

    private void endHold() {
        removeCallbacks(reveal);
        if (showing) getParent().requestDisallowInterceptTouchEvent(false);
        showPinyin(false);
    }

    @Override
    public boolean onTouchEvent(MotionEvent event) {
        switch (event.getActionMasked()) {
            case MotionEvent.ACTION_DOWN -> {
                downX = event.getRawX();
                downY = event.getRawY();
                postDelayed(reveal, ViewConfiguration.getLongPressTimeout());
            }
            case MotionEvent.ACTION_MOVE -> {
                if (!showing && Math.hypot(event.getRawX() - downX, event.getRawY() - downY) > touchSlop) {
                    removeCallbacks(reveal);
                }
            }
            case MotionEvent.ACTION_POINTER_DOWN, MotionEvent.ACTION_CANCEL -> endHold();
            case MotionEvent.ACTION_UP -> {
                endHold();
                performClick();
            }
            default -> { }
        }
        return true;
    }

    @Override
    public boolean performClick() {
        return super.performClick();
    }

    @Override
    protected void onDetachedFromWindow() {
        removeCallbacks(reveal);
        super.onDetachedFromWindow();
    }

    private static final class PinyinSpan extends ReplacementSpan {
        private final String syllable;
        private final Paint readingPaint;
        private final int gap;
        private final int readingAscent;
        private final int readingDescent;
        private final float readingWidth;

        PinyinSpan(String syllable, Paint readingPaint, int gap) {
            this.syllable = syllable;
            this.readingPaint = readingPaint;
            this.gap = gap;
            Paint.FontMetricsInt metrics = readingPaint.getFontMetricsInt();
            readingAscent = metrics.top;
            readingDescent = metrics.bottom;
            readingWidth = readingPaint.measureText(syllable);
        }

        private int columnWidth(float glyphWidth) {
            return (int) Math.ceil(Math.max(glyphWidth, readingWidth + gap));
        }

        @Override
        public int getSize(Paint paint, CharSequence text, int start, int end, Paint.FontMetricsInt metrics) {
            if (metrics != null) {
                paint.getFontMetricsInt(metrics);
                int raisedBaseline = metrics.ascent - gap - readingDescent;
                metrics.top = Math.min(metrics.top, raisedBaseline + readingAscent);
                metrics.ascent = metrics.top;
            }
            return columnWidth(paint.measureText(text, start, end));
        }

        @Override
        public void draw(Canvas canvas, CharSequence text, int start, int end, float x,
                         int top, int baseline, int bottom, Paint paint) {
            float glyphWidth = paint.measureText(text, start, end);
            float width = columnWidth(glyphWidth);
            canvas.drawText(text, start, end, x + (width - glyphWidth) / 2, baseline, paint);
            float readingBaseline = baseline + paint.ascent() - gap - readingDescent;
            canvas.drawText(syllable, x + (width - readingWidth) / 2, readingBaseline, readingPaint);
        }
    }
}
