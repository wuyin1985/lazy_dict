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

final class StrokeOrderView extends View {
    static final int OVERVIEW = -1;
    private static final float SIZE = 300;
    private static final float BADGE_RADIUS = 11;
    private static final float ARROW_HEAD_ANGLE = 0.59f;

    private record Stroke(Path ink, Path stepArrow, Path overviewArrow, CharacterStudy.Mark stepMark,
                          CharacterStudy.Mark overviewMark, int color, String number) {}

    private final Paint ink = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint line = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint number = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final String character;
    private final List<Stroke> strokes = new ArrayList<>();
    private int step;

    StrokeOrderView(Context context, String character, CharacterStudy.Glyph glyph) {
        super(context);
        this.character = character;
        float scale = glyph.scale();
        Matrix transform = new Matrix();
        transform.setScale(scale, -scale);
        transform.postTranslate(SIZE / 2 - glyph.centerX() * scale, SIZE / 2 + glyph.centerY() * scale);
        for (CharacterStudy.Stroke data : glyph.strokes()) {
            Path outline = ColoredCharacterView.parsePath(data.path());
            outline.transform(transform);
            PathMeasure trajectory = measure(data.median());
            Path overview = data.arrowEnd() == 0 ? null : arrow(trajectory, data.arrowEnd(), false);
            int color = glyph.colored() ? ColoredCharacterView.partColor(data.part()) : Ui.GREEN;
            strokes.add(new Stroke(outline, arrow(trajectory, 95, true), overview, data.step(), data.overview(),
                    color, Integer.toString(strokes.size() + 1)));
        }
        line.setStyle(Paint.Style.STROKE);
        line.setStrokeCap(Paint.Cap.ROUND);
        line.setStrokeJoin(Paint.Join.ROUND);
        number.setColor(Color.WHITE);
        number.setTextSize(15);
        number.setTextAlign(Paint.Align.CENTER);
        number.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        showStep(glyph.hasOverview() ? OVERVIEW : 0);
    }

    void showStep(int next) {
        step = next;
        setContentDescription(character + "，" + (step == OVERVIEW ? "笔顺" : "第 " + (step + 1) + " 笔")
                + "，共 " + strokes.size() + " 笔");
        invalidate();
    }

    @Override
    protected void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        float side = Math.min(getWidth(), getHeight());
        canvas.save();
        canvas.translate((getWidth() - side) / 2, (getHeight() - side) / 2);
        canvas.scale(side / SIZE, side / SIZE);
        boolean overview = step == OVERVIEW;
        for (int i = 0; i < strokes.size(); i++) {
            Stroke stroke = strokes.get(i);
            if (step == i) continue;
            ink.setColor(overview ? stroke.color() : Ui.LINE);
            canvas.drawPath(stroke.ink(), ink);
        }
        if (!overview) {
            Stroke active = strokes.get(step);
            ink.setColor(active.color());
            canvas.drawPath(active.ink(), ink);
        }
        for (int i = 0; i < strokes.size(); i++) {
            if (!overview && step != i) continue;
            Stroke stroke = strokes.get(i);
            Path arrow = overview ? stroke.overviewArrow() : stroke.stepArrow();
            if (arrow != null) {
                line.setColor(stroke.color());
                line.setStrokeWidth(overview ? 3.8f : 4.8f);
                canvas.drawPath(arrow, line);
                line.setColor(Color.WHITE);
                line.setStrokeWidth(overview ? 2.1f : 2.3f);
                canvas.drawPath(arrow, line);
            }
            CharacterStudy.Mark mark = overview ? stroke.overviewMark() : stroke.stepMark();
            if (mark == null) continue;
            line.setColor(stroke.color());
            line.setStrokeWidth(1.25f);
            canvas.drawLine(mark.x(), mark.y(), mark.endX(), mark.endY(), line);
            ink.setColor(Color.BLACK);
            canvas.drawCircle(mark.x(), mark.y(), BADGE_RADIUS, ink);
            float baseline = mark.y() - (number.ascent() + number.descent()) / 2;
            canvas.drawText(stroke.number(), mark.x(), baseline, number);
        }
        canvas.restore();
    }

    private static PathMeasure measure(float[] points) {
        Path path = new Path();
        path.moveTo(points[0], points[1]);
        for (int i = 2; i < points.length; i += 2) path.lineTo(points[i], points[i + 1]);
        return new PathMeasure(path, false);
    }

    private static Path arrow(PathMeasure trajectory, int endPercent, boolean full) {
        float length = trajectory.getLength();
        float end = length * endPercent / 100;
        float start = full ? length * 0.08f : Math.max(end - length * 0.53f, end - 32);
        Path path = new Path();
        if (!trajectory.getSegment(start, end, path, true)) return path;
        float[] tip = new float[2];
        float[] previous = new float[2];
        trajectory.getPosTan(end, tip, null);
        trajectory.getPosTan(Math.max(start, end - 5), previous, null);
        double angle = Math.atan2(tip[1] - previous[1], tip[0] - previous[0]);
        float size = Math.min(full ? 5.8f : 5, (end - start) * 0.46f);
        path.moveTo(tip[0] - size * (float) Math.cos(angle - ARROW_HEAD_ANGLE),
                tip[1] - size * (float) Math.sin(angle - ARROW_HEAD_ANGLE));
        path.lineTo(tip[0], tip[1]);
        path.lineTo(tip[0] - size * (float) Math.cos(angle + ARROW_HEAD_ANGLE),
                tip[1] - size * (float) Math.sin(angle + ARROW_HEAD_ANGLE));
        return path;
    }
}
