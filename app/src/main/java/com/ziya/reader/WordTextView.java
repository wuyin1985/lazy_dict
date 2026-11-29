package com.ziya.reader;

import android.annotation.SuppressLint;
import android.content.Context;
import android.text.Layout;
import android.text.TextPaint;
import android.util.TypedValue;
import android.widget.TextView;

// The reading screen uses the platform activity theme and native text views.
@SuppressLint("AppCompatCustomView")
final class WordTextView extends TextView {
    private final float preferredSizeSp;
    private final TextPaint measuringPaint = new TextPaint();

    WordTextView(Context context, float preferredSizeSp) {
        super(context);
        this.preferredSizeSp = preferredSizeSp;
    }

    @Override
    protected void onMeasure(int widthSpec, int heightSpec) {
        float size = TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_SP, preferredSizeSp,
                getResources().getDisplayMetrics());
        int width = MeasureSpec.getSize(widthSpec) - getCompoundPaddingLeft() - getCompoundPaddingRight();
        if (getMaxLines() == 1 && MeasureSpec.getMode(widthSpec) != MeasureSpec.UNSPECIFIED && width > 0) {
            size = fitToWidth(getText(), width, size);
        }
        setTextSize(TypedValue.COMPLEX_UNIT_PX, size);
        super.onMeasure(widthSpec, heightSpec);
    }

    private float fitToWidth(CharSequence text, int width, float preferredSize) {
        measuringPaint.set(getPaint());
        measuringPaint.setTextSize(preferredSize);
        if (Layout.getDesiredWidth(text, measuringPaint) <= width) {
            return preferredSize;
        }

        float low = 0;
        float high = preferredSize;
        while (high - low > 0.25f) {
            float size = (low + high) / 2;
            measuringPaint.setTextSize(size);
            if (Layout.getDesiredWidth(text, measuringPaint) <= width) {
                low = size;
            } else {
                high = size;
            }
        }
        return low;
    }
}
