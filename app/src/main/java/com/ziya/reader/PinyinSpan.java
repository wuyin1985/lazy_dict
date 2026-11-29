package com.ziya.reader;

import android.graphics.Canvas;
import android.graphics.Paint;
import android.text.SpannableString;
import android.text.Spanned;
import android.text.style.ReplacementSpan;

import java.util.List;

final class PinyinSpan extends ReplacementSpan {
    static CharSequence annotate(String text, List<OfflinePinyin.Annotation> annotations, Paint readingPaint,
                                 int verticalGap, int horizontalGap) {
        SpannableString annotated = new SpannableString(text);
        for (OfflinePinyin.Annotation annotation : annotations) {
            annotated.setSpan(new PinyinSpan(annotation.reading(), readingPaint, verticalGap, horizontalGap),
                    annotation.start(), annotation.end(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
        }
        return annotated;
    }

    private final String syllable;
    private final Paint readingPaint;
    private final int verticalGap;
    private final int horizontalGap;
    private final int readingAscent;
    private final int readingDescent;
    private final float readingWidth;

    private PinyinSpan(String syllable, Paint readingPaint, int verticalGap, int horizontalGap) {
        this.syllable = syllable;
        this.readingPaint = readingPaint;
        this.verticalGap = verticalGap;
        this.horizontalGap = horizontalGap;
        Paint.FontMetricsInt metrics = readingPaint.getFontMetricsInt();
        readingAscent = metrics.top;
        readingDescent = metrics.bottom;
        readingWidth = readingPaint.measureText(syllable);
    }

    private int columnWidth(float glyphWidth) {
        return (int) Math.ceil(Math.max(glyphWidth, readingWidth + horizontalGap));
    }

    @Override
    public int getSize(Paint paint, CharSequence text, int start, int end, Paint.FontMetricsInt metrics) {
        if (metrics != null) {
            paint.getFontMetricsInt(metrics);
            int raisedBaseline = metrics.ascent - verticalGap - readingDescent;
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
        float readingBaseline = baseline + paint.ascent() - verticalGap - readingDescent;
        canvas.drawText(syllable, x + (width - readingWidth) / 2, readingBaseline, readingPaint);
    }
}
