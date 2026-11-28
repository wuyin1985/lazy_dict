package com.ziya.reader;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.Path;
import android.view.View;

import java.util.ArrayList;
import java.util.List;
import java.util.StringTokenizer;

final class ColoredCharacterView extends View {
    private static final int[] PART_COLORS = {
            0xff236353, 0xff934b28, 0xff39558f, 0xff774b86, 0xff895f10, 0xff386478
    };
    private static final float DESIGN_SIZE = 1024;
    private static final float DESIGN_TOP = 900;

    private record Line(Path path, int part) {}

    private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final List<Line> strokes = new ArrayList<>();
    private int emphasized = -1;

    ColoredCharacterView(Context context, String character, CharacterStudy.Card card) {
        super(context);
        List<String> labels = new ArrayList<>();
        for (CharacterStudy.Part part : card.parts()) labels.add(part.symbol());
        setContentDescription(character + "，部件 " + String.join("、", labels));
        for (CharacterStudy.Stroke stroke : card.strokes()) {
            strokes.add(new Line(parsePath(stroke.path()), stroke.part()));
        }
    }

    static int partColor(int part) {
        return part < 0 ? Ui.MUTED : PART_COLORS[part];
    }

    void emphasize(int part) {
        emphasized = part;
        invalidate();
    }

    @Override
    protected void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        float side = Math.min(getWidth(), getHeight()) * 0.92f;
        float scale = side / DESIGN_SIZE;
        canvas.save();
        canvas.translate((getWidth() - side) / 2, (getHeight() - side) / 2);
        canvas.scale(scale, -scale);
        canvas.translate(0, -DESIGN_TOP);
        for (Line stroke : strokes) {
            paint.setColor(partColor(stroke.part()));
            if (emphasized >= 0 && stroke.part() != emphasized) paint.setAlpha(105);
            canvas.drawPath(stroke.path(), paint);
        }
        canvas.restore();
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
