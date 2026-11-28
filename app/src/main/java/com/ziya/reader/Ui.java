package com.ziya.reader;

import android.content.Context;
import android.content.res.ColorStateList;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.RectF;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.graphics.drawable.RippleDrawable;
import android.view.Gravity;
import android.view.View;
import android.widget.LinearLayout;
import android.widget.TextView;

final class Ui {
    static final int PAPER = 0xfff7f6ef;
    static final int CARD = 0xfffffef9;
    static final int INK = 0xff202b24;
    static final int MUTED = 0xff555e50;
    static final int GREEN = 0xff204f3d;
    static final int LIME = 0xffdaf08e;
    static final int LINE = 0xffdaddcf;

    enum IconType {
        SPROUT, CAMERA, GALLERY, SETTINGS, ARROW, BACK, SPEAKER, SEARCH, HANDWRITING, CLOSE, OFFLINE, BOOK, ADD
    }

    private final Context context;

    Ui(Context context) { this.context = context; }

    int dp(float value) {
        return Math.round(value * context.getResources().getDisplayMetrics().density);
    }

    TextView text(String label, float size, int color, boolean bold) {
        TextView view = new TextView(context);
        view.setText(label);
        view.setTextSize(size);
        view.setTextColor(color);
        if (bold) view.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        return view;
    }

    LinearLayout column() {
        LinearLayout layout = new LinearLayout(context);
        layout.setOrientation(LinearLayout.VERTICAL);
        return layout;
    }

    LinearLayout row() {
        LinearLayout layout = new LinearLayout(context);
        layout.setGravity(Gravity.CENTER_VERTICAL);
        return layout;
    }

    GradientDrawable surface(int fill, int radius, int border) {
        GradientDrawable background = new GradientDrawable();
        background.setColor(fill);
        background.setCornerRadius(dp(radius));
        if (border != 0) background.setStroke(dp(1), border);
        return background;
    }

    RippleDrawable ripple(int fill, int radius, int border) {
        return new RippleDrawable(ColorStateList.valueOf(0x20173423), surface(fill, radius, border), null);
    }

    View icon(IconType type, int color) {
        return new Icon(context, type, color);
    }

    View iconButton(IconType type, String description, Runnable action) {
        View view = icon(type, GREEN);
        view.setBackground(ripple(CARD, 17, LINE));
        view.setContentDescription(description);
        view.setFocusable(true);
        view.setOnClickListener(ignored -> action.run());
        return view;
    }

    View action(String label, IconType icon, boolean primary, Runnable action) {
        int foreground = primary ? CARD : GREEN;
        LinearLayout button = row();
        button.setGravity(Gravity.CENTER);
        button.setMinimumHeight(dp(55));
        button.setPadding(dp(14), dp(8), dp(14), dp(8));
        button.setBackground(ripple(primary ? GREEN : CARD, 17, primary ? 0 : LINE));
        button.addView(icon(icon, primary ? LIME : GREEN), new LinearLayout.LayoutParams(dp(24), dp(24)));
        TextView title = text(label, 16, foreground, true);
        LinearLayout.LayoutParams labelParams = new LinearLayout.LayoutParams(-2, -2);
        labelParams.leftMargin = dp(8);
        button.addView(title, labelParams);
        button.setContentDescription(label);
        title.setImportantForAccessibility(View.IMPORTANT_FOR_ACCESSIBILITY_NO);
        button.setFocusable(true);
        button.setOnClickListener(ignored -> action.run());
        return button;
    }

    private static final class Icon extends View {
        private final IconType type;
        private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
        private final Path path = new Path();

        Icon(Context context, IconType type, int color) {
            super(context);
            this.type = type;
            paint.setColor(color);
            paint.setStrokeWidth(1.8f);
            paint.setStrokeCap(Paint.Cap.ROUND);
            paint.setStrokeJoin(Paint.Join.ROUND);
            setImportantForAccessibility(IMPORTANT_FOR_ACCESSIBILITY_NO);
        }

        @Override
        public void setContentDescription(CharSequence value) {
            super.setContentDescription(value);
            setImportantForAccessibility(IMPORTANT_FOR_ACCESSIBILITY_YES);
        }

        @Override
        protected void onDraw(Canvas canvas) {
            float scale = Math.min(getWidth(), getHeight()) / 24f;
            float maxScale = getResources().getDisplayMetrics().density * 0.9f;
            scale = Math.min(scale, maxScale);
            canvas.save();
            canvas.translate((getWidth() - 24 * scale) / 2, (getHeight() - 24 * scale) / 2);
            canvas.scale(scale, scale);
            paint.setStyle(Paint.Style.STROKE);
            switch (type) {
                case SPROUT -> {
                    paint.setStyle(Paint.Style.FILL);
                    path.reset();
                    path.moveTo(11, 17);
                    path.cubicTo(5, 17, 3, 13, 3, 8);
                    path.cubicTo(8, 8, 11, 10, 12, 14);
                    path.cubicTo(14, 9, 18, 7, 22, 7);
                    path.cubicTo(22, 13, 19, 17, 13, 17);
                    path.lineTo(13, 21);
                    path.lineTo(11, 21);
                    path.close();
                    canvas.drawPath(path, paint);
                }
                case CAMERA -> {
                    lines(canvas, 3, 7, 7, 7, 9, 4, 15, 4, 17, 7, 21, 7, 21, 19, 3, 19, 3, 7);
                    canvas.drawCircle(12, 13, 3.2f, paint);
                }
                case GALLERY -> {
                    canvas.drawRoundRect(new RectF(3, 3, 21, 21), 3, 3, paint);
                    lines(canvas, 4, 17, 9, 12, 12, 15, 16, 11, 20, 15);
                    canvas.drawCircle(8, 8, 1.1f, paint);
                }
                case SETTINGS -> {
                    lines(canvas, 4, 6, 20, 6);
                    lines(canvas, 4, 12, 20, 12);
                    lines(canvas, 4, 18, 20, 18);
                    canvas.drawLine(9, 3.8f, 9, 8.2f, paint);
                    canvas.drawLine(15, 9.8f, 15, 14.2f, paint);
                    canvas.drawLine(8, 15.8f, 8, 20.2f, paint);
                }
                case ARROW -> {
                    lines(canvas, 5, 12, 19, 12);
                    lines(canvas, 13, 6, 19, 12, 13, 18);
                }
                case BACK -> {
                    lines(canvas, 19, 12, 5, 12);
                    lines(canvas, 11, 6, 5, 12, 11, 18);
                }
                case SPEAKER -> {
                    lines(canvas, 3, 9, 7, 9, 12, 5, 12, 19, 7, 15, 3, 15, 3, 9);
                    canvas.drawArc(new RectF(10, 7, 19, 17), -55, 110, false, paint);
                    canvas.drawArc(new RectF(7, 4, 22, 20), -47, 94, false, paint);
                }
                case SEARCH -> {
                    canvas.drawCircle(10, 10, 5.5f, paint);
                    canvas.drawLine(14, 14, 20, 20, paint);
                }
                case HANDWRITING -> {
                    lines(canvas, 4, 16, 5.5f, 11.5f, 16.5f, 2, 20.5f, 6, 9, 15, 4, 16);
                    lines(canvas, 13.5f, 4.6f, 17.4f, 8.5f);
                    path.reset();
                    path.moveTo(3.5f, 21);
                    path.cubicTo(8, 17.5f, 12, 22.5f, 20.5f, 18.5f);
                    canvas.drawPath(path, paint);
                }
                case CLOSE -> {
                    lines(canvas, 6, 6, 18, 18);
                    lines(canvas, 6, 18, 18, 6);
                }
                case OFFLINE -> {
                    canvas.drawRoundRect(new RectF(6, 10, 18, 20), 2.5f, 2.5f, paint);
                    canvas.drawArc(new RectF(9, 4, 15, 13), 180, 180, false, paint);
                    canvas.drawLine(9, 8.5f, 9, 10, paint);
                    canvas.drawLine(15, 8.5f, 15, 10, paint);
                    canvas.drawPoint(12, 15, paint);
                }
                case BOOK -> {
                    lines(canvas, 12, 6, 6, 4, 3, 4, 3, 18, 6, 18, 12, 20, 18, 18, 21, 18,
                            21, 4, 18, 4, 12, 6, 12, 20);
                }
                case ADD -> {
                    lines(canvas, 5, 12, 19, 12);
                    lines(canvas, 12, 5, 12, 19);
                }
            }
            canvas.restore();
        }

        private void lines(Canvas canvas, float... coordinates) {
            path.reset();
            path.moveTo(coordinates[0], coordinates[1]);
            for (int i = 2; i < coordinates.length; i += 2) {
                path.lineTo(coordinates[i], coordinates[i + 1]);
            }
            canvas.drawPath(path, paint);
        }
    }
}
