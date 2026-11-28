package com.ziya.reader;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Matrix;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.PathMeasure;
import android.graphics.Typeface;
import android.view.View;

import java.util.ArrayList;
import java.util.List;
import java.util.StringTokenizer;

final class StrokeOrderView extends View {
    private static final int[] PART_COLORS = {
            0xff236353, 0xff934b28, 0xff39558f, 0xff774b86, 0xff895f10, 0xff386478
    };
    private static final float SIZE = 300;
    private static final float BADGE_RADIUS = 11;
    private static final float ARROW_HEAD_ANGLE = 0.59f;

    private record Stroke(Path ink, Path arrow, CharacterStudy.Mark mark, int part, int color, String number) {}

    private final Paint ink = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint line = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint number = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final boolean dense;
    private final List<Stroke> strokes = new ArrayList<>();
    private int emphasized = -1;

    StrokeOrderView(Context context, String character, CharacterStudy.Glyph glyph) {
        super(context);
        dense = glyph.dense();
        float scale = glyph.scale();
        Matrix transform = new Matrix();
        transform.setScale(scale, -scale);
        transform.postTranslate(SIZE / 2 - glyph.centerX() * scale, SIZE / 2 + glyph.centerY() * scale);
        for (CharacterStudy.Stroke data : glyph.strokes()) {
            Path outline = parsePath(data.path());
            outline.transform(transform);
            Path arrow = arrow(measure(data.median()), data.arrowEnd(), dense ? 23 : 32);
            int color = glyph.colored() ? partColor(data.part()) : Ui.GREEN;
            strokes.add(new Stroke(outline, arrow, data.mark(), data.part(), color,
                    Integer.toString(strokes.size() + 1)));
        }
        line.setStyle(Paint.Style.STROKE);
        line.setStrokeCap(Paint.Cap.ROUND);
        line.setStrokeJoin(Paint.Join.ROUND);
        number.setColor(Color.WHITE);
        number.setTextSize(15);
        number.setTextAlign(Paint.Align.CENTER);
        number.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        setContentDescription(character + "，笔顺，共 " + strokes.size() + " 笔");
    }

    static int partColor(int part) {
        return part < 0 ? Ui.MUTED : PART_COLORS[part];
    }

    void emphasize(int part) {
        emphasized = part;
        invalidate();
    }

    private int opacity(Stroke stroke) {
        return emphasized >= 0 && stroke.part() != emphasized ? 105 : 255;
    }

    @Override
    protected void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        float side = Math.min(getWidth(), getHeight());
        canvas.save();
        canvas.translate((getWidth() - side) / 2, (getHeight() - side) / 2);
        canvas.scale(side / SIZE, side / SIZE);
        for (Stroke stroke : strokes) {
            ink.setColor(stroke.color());
            ink.setAlpha(opacity(stroke));
            canvas.drawPath(stroke.ink(), ink);
        }
        for (Stroke stroke : strokes) {
            CharacterStudy.Mark mark = stroke.mark();
            if (dense) {
                line.setColor(Ui.CARD);
                line.setStrokeWidth(3.2f);
                canvas.drawLine(mark.x(), mark.y(), mark.endX(), mark.endY(), line);
            }
            line.setColor(stroke.color());
            line.setAlpha(opacity(stroke));
            line.setStrokeWidth(1.25f);
            canvas.drawLine(mark.x(), mark.y(), mark.endX(), mark.endY(), line);
        }
        for (Stroke stroke : strokes) {
            line.setColor(stroke.color());
            line.setAlpha(opacity(stroke));
            line.setStrokeWidth(3.8f);
            canvas.drawPath(stroke.arrow(), line);
            line.setColor(Color.WHITE);
            line.setStrokeWidth(2.1f);
            canvas.drawPath(stroke.arrow(), line);
        }
        ink.setColor(Color.BLACK);
        float baselineOffset = (number.ascent() + number.descent()) / 2;
        for (Stroke stroke : strokes) {
            CharacterStudy.Mark mark = stroke.mark();
            canvas.drawCircle(mark.x(), mark.y(), BADGE_RADIUS, ink);
            canvas.drawText(stroke.number(), mark.x(), mark.y() - baselineOffset, number);
        }
        canvas.restore();
    }

    private static PathMeasure measure(float[] points) {
        Path path = new Path();
        path.moveTo(points[0], points[1]);
        for (int i = 2; i < points.length; i += 2) path.lineTo(points[i], points[i + 1]);
        return new PathMeasure(path, false);
    }

    private static Path arrow(PathMeasure trajectory, int endPercent, int limit) {
        float length = trajectory.getLength();
        float end = length * endPercent / 100;
        float start = Math.max(end - length * 0.53f, end - limit);
        Path path = new Path();
        if (!trajectory.getSegment(start, end, path, true)) return path;
        float[] tip = new float[2];
        float[] previous = new float[2];
        trajectory.getPosTan(end, tip, null);
        trajectory.getPosTan(Math.max(start, end - 5), previous, null);
        double angle = Math.atan2(tip[1] - previous[1], tip[0] - previous[0]);
        float size = Math.min(5, (end - start) * 0.46f);
        path.moveTo(tip[0] - size * (float) Math.cos(angle - ARROW_HEAD_ANGLE),
                tip[1] - size * (float) Math.sin(angle - ARROW_HEAD_ANGLE));
        path.lineTo(tip[0], tip[1]);
        path.lineTo(tip[0] - size * (float) Math.cos(angle + ARROW_HEAD_ANGLE),
                tip[1] - size * (float) Math.sin(angle + ARROW_HEAD_ANGLE));
        return path;
    }

    private static Path parsePath(String value) {
        StringTokenizer tokens = new StringTokenizer(value);
        Path path = new Path();
        while (tokens.hasMoreTokens()) {
            switch (tokens.nextToken()) {
                case "M" -> path.moveTo(number(tokens), number(tokens));
                case "L" -> path.lineTo(number(tokens), number(tokens));
                case "Q" -> path.quadTo(number(tokens), number(tokens), number(tokens), number(tokens));
                case "C" -> path.cubicTo(number(tokens), number(tokens), number(tokens), number(tokens),
                        number(tokens), number(tokens));
                case "Z" -> path.close();
                default -> throw new IllegalArgumentException("Unsupported stroke path");
            }
        }
        return path;
    }

    private static float number(StringTokenizer tokens) {
        return Float.parseFloat(tokens.nextToken());
    }
}
