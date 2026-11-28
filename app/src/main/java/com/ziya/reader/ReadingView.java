package com.ziya.reader;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Matrix;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.RectF;
import android.view.MotionEvent;
import android.view.View;

import java.util.List;

final class ReadingView extends View {
    interface Listener {
        void fingerMoved(float y);
        void fingerReleased();
        void preview(String text);
        void selected(String text);
    }

    private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
    private final RectF image = new RectF();
    private final RectF selection = new RectF();
    private final Path clip = new Path();
    private final Matrix inverse = new Matrix();
    private final Matrix imageMatrix = new Matrix();
    private final float[] point = new float[2];
    private final Listener listener;
    private final float density;
    private PhotoText photo;
    private float zoom = 1;
    private float panX;
    private float panY;
    private PhotoText.Token current;
    private boolean transforming;
    private float previousDistance;
    private float previousCenterX;
    private float previousCenterY;

    ReadingView(Context context, Listener listener) {
        super(context);
        this.listener = listener;
        density = getResources().getDisplayMetrics().density;
        setContentDescription("照片文字区域");
        setFocusable(true);
    }

    void show(PhotoText photo) {
        this.photo = photo;
        zoom = 1;
        panX = 0;
        panY = 0;
        clearSelection();
        layoutImage();
    }

    void clearSelection() {
        select(null);
    }

    @Override
    protected void onSizeChanged(int width, int height, int oldWidth, int oldHeight) {
        clip.reset();
        clip.addRoundRect(new RectF(0, 0, width, height), 21 * density, 21 * density,
                Path.Direction.CW);
        layoutImage();
    }

    private void layoutImage() {
        if (photo == null || getWidth() == 0 || getHeight() == 0) return;
        float availableWidth = Math.max(1, getWidth() - 24 * density);
        float availableHeight = Math.max(1, getHeight() - 24 * density);
        float scale = Math.min(availableWidth / photo.bitmap().getWidth(),
                availableHeight / photo.bitmap().getHeight()) * zoom;
        float width = photo.bitmap().getWidth() * scale;
        float height = photo.bitmap().getHeight() * scale;
        float maxPanX = Math.max(0, (width - availableWidth) / 2);
        float maxPanY = Math.max(0, (height - availableHeight) / 2);
        panX = Math.max(-maxPanX, Math.min(maxPanX, panX));
        panY = Math.max(-maxPanY, Math.min(maxPanY, panY));
        float left = (getWidth() - width) / 2 + panX;
        float top = (getHeight() - height) / 2 + panY;
        image.set(left, top, left + width, top + height);
        imageMatrix.setScale(scale, scale);
        imageMatrix.postTranslate(left, top);
        imageMatrix.invert(inverse);
        invalidate();
    }

    @Override
    protected void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        canvas.save();
        canvas.clipPath(clip);
        canvas.drawColor(0xffebece3);
        if (photo != null) {
            paint.setStyle(Paint.Style.FILL);
            canvas.drawBitmap(photo.bitmap(), null, image, paint);
            if (current != null) {
                selection.set(current.bounds());
                imageMatrix.mapRect(selection);
                float horizontal = PhotoText.isHan(current.text().codePointAt(0)) ? 0.6f : 3f;
                selection.inset(-horizontal * density, -3 * density);
                paint.setColor(0x60ffd468);
                canvas.drawRoundRect(selection, 5 * density, 5 * density, paint);
                paint.setColor(0xffa7690a);
                paint.setStrokeWidth(2.3f * density);
                paint.setStyle(Paint.Style.STROKE);
                canvas.drawRoundRect(selection, 5 * density, 5 * density, paint);
            }
        }
        canvas.restore();
    }

    private void trackFinger(float x, float y) {
        listener.fingerMoved(y);
        if (!image.contains(x, y)) {
            clearSelection();
            return;
        }
        mapPoint(x, y);
        float tolerance = 15 * density * inverseScale();
        float closest = tolerance * tolerance;
        PhotoText.Token nearest = null;
        for (List<PhotoText.Token> line : photo.lines()) {
            for (PhotoText.Token token : line) {
                RectF box = token.bounds();
                float dx = Math.max(0, Math.max(box.left - point[0], point[0] - box.right));
                float dy = Math.max(0, Math.max(box.top - point[1], point[1] - box.bottom));
                float centerOffset = box.centerX() - point[0];
                float distance = dx * dx + 2 * dy * dy + 0.001f * centerOffset * centerOffset;
                if (distance < closest) {
                    closest = distance;
                    nearest = token;
                }
            }
        }
        select(nearest);
    }

    private float inverseScale() {
        return photo.bitmap().getWidth() / image.width();
    }

    private void mapPoint(float x, float y) {
        point[0] = x;
        point[1] = y;
        inverse.mapPoints(point);
    }

    private void select(PhotoText.Token token) {
        if (current == token) return;
        current = token;
        listener.preview(token == null ? "" : token.text());
        invalidate();
    }

    @Override
    public boolean onTouchEvent(MotionEvent event) {
        if (photo == null) return false;
        switch (event.getActionMasked()) {
            case MotionEvent.ACTION_DOWN -> {
                getParent().requestDisallowInterceptTouchEvent(true);
                transforming = false;
                trackFinger(event.getX(), event.getY());
            }
            case MotionEvent.ACTION_POINTER_DOWN -> {
                if (event.getPointerCount() == 2) {
                    transforming = true;
                    previousDistance = 0;
                    clearSelection();
                    transform(event);
                }
            }
            case MotionEvent.ACTION_MOVE -> {
                if (transforming && event.getPointerCount() == 2) {
                    transform(event);
                } else if (!transforming) {
                    trackFinger(event.getX(), event.getY());
                }
            }
            case MotionEvent.ACTION_POINTER_UP -> previousDistance = 0;
            case MotionEvent.ACTION_UP -> {
                if (!transforming) {
                    trackFinger(event.getX(), event.getY());
                    if (current != null) {
                        performClick();
                        listener.selected(current.text());
                    }
                }
                listener.fingerReleased();
            }
            case MotionEvent.ACTION_CANCEL -> {
                clearSelection();
                listener.fingerReleased();
            }
            default -> { }
        }
        return true;
    }

    private void transform(MotionEvent event) {
        float x = (event.getX(0) + event.getX(1)) / 2;
        float y = (event.getY(0) + event.getY(1)) / 2;
        float distance = (float) Math.hypot(event.getX(0) - event.getX(1),
                event.getY(0) - event.getY(1));
        if (previousDistance > 0 && distance > 0) {
            float newZoom = Math.max(1, Math.min(5, zoom * distance / previousDistance));
            float ratio = newZoom / zoom;
            float centerX = getWidth() / 2f;
            float centerY = getHeight() / 2f;
            panX = x - centerX + (centerX + panX - previousCenterX) * ratio;
            panY = y - centerY + (centerY + panY - previousCenterY) * ratio;
            zoom = newZoom;
            layoutImage();
        }
        previousDistance = distance;
        previousCenterX = x;
        previousCenterY = y;
    }

    @Override
    public boolean performClick() {
        return super.performClick();
    }
}
