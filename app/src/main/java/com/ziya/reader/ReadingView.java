package com.ziya.reader;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Matrix;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.RectF;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewConfiguration;

import java.util.List;

final class ReadingView extends View {
    interface Listener {
        void fingerMoved(float y);
        void fingerReleased();
        void preview(String text);
        void selected(String text);
    }

    private enum Gesture { SELECT, PAN_PENDING, PAN, TRANSFORM }

    private record Tap(PhotoText.Token token, float x, float y, long time) {}

    private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
    private final RectF bitmapBounds = new RectF();
    private final RectF rotatedBounds = new RectF();
    private final RectF selection = new RectF();
    private final Path clip = new Path();
    private final Matrix inverse = new Matrix();
    private final Matrix imageMatrix = new Matrix();
    private final float[] point = new float[2];
    private final Listener listener;
    private final float density;
    private final int touchSlop;
    private final int doubleTapSlop;
    private PhotoText photo;
    private float zoom = 1;
    private float rotation;
    private float imageScale;
    private float panX;
    private float panY;
    private PhotoText.Token current;
    private Tap pressedTap;
    private Tap previousTap;
    private Gesture gesture = Gesture.SELECT;
    private float dragX;
    private float dragY;
    private float previousDistance;
    private double previousAngle;
    private float previousCenterX;
    private float previousCenterY;

    ReadingView(Context context, Listener listener) {
        super(context);
        this.listener = listener;
        density = getResources().getDisplayMetrics().density;
        ViewConfiguration configuration = ViewConfiguration.get(context);
        touchSlop = configuration.getScaledTouchSlop();
        doubleTapSlop = configuration.getScaledDoubleTapSlop();
        setContentDescription("照片文字区域");
        setFocusable(true);
    }

    void show(PhotoText photo) {
        this.photo = photo;
        bitmapBounds.set(0, 0, photo.bitmap().getWidth(), photo.bitmap().getHeight());
        zoom = 1;
        rotation = 0;
        panX = 0;
        panY = 0;
        cancelTaps();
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
        imageScale = fitScale(bitmapBounds.width(), bitmapBounds.height()) * zoom;
        imageMatrix.setTranslate(-bitmapBounds.centerX(), -bitmapBounds.centerY());
        imageMatrix.postScale(imageScale, imageScale);
        imageMatrix.postRotate(rotation);
        imageMatrix.mapRect(rotatedBounds, bitmapBounds);
        // A smaller photo can move within the inset. A larger photo can scroll to its edges.
        float maxPanX = Math.abs(rotatedBounds.width() - availableWidth()) / 2;
        float maxPanY = Math.abs(rotatedBounds.height() - availableHeight()) / 2;
        panX = Math.max(-maxPanX, Math.min(maxPanX, panX));
        panY = Math.max(-maxPanY, Math.min(maxPanY, panY));
        imageMatrix.postTranslate(getWidth() / 2f + panX, getHeight() / 2f + panY);
        imageMatrix.invert(inverse);
        invalidate();
    }

    private float availableWidth() {
        return Math.max(1, getWidth() - 24 * density);
    }

    private float availableHeight() {
        return Math.max(1, getHeight() - 24 * density);
    }

    private float fitScale(float width, float height) {
        return Math.min(availableWidth() / width, availableHeight() / height);
    }

    private float minimumZoom(float angle) {
        double radians = Math.toRadians(angle);
        float cosine = (float) Math.abs(Math.cos(radians));
        float sine = (float) Math.abs(Math.sin(radians));
        float width = bitmapBounds.width() * cosine + bitmapBounds.height() * sine;
        float height = bitmapBounds.width() * sine + bitmapBounds.height() * cosine;
        return Math.min(1, fitScale(width, height) / fitScale(bitmapBounds.width(), bitmapBounds.height()));
    }

    @Override
    protected void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        canvas.save();
        canvas.clipPath(clip);
        canvas.drawColor(0xffebece3);
        if (photo != null) {
            canvas.concat(imageMatrix);
            paint.setStyle(Paint.Style.FILL);
            canvas.drawBitmap(photo.bitmap(), null, bitmapBounds, paint);
            if (current != null) {
                float densityInPhoto = density / imageScale;
                selection.set(current.bounds());
                float horizontal = PhotoText.isHan(current.text().codePointAt(0)) ? 0.6f : 3f;
                selection.inset(-horizontal * densityInPhoto, -3 * densityInPhoto);
                paint.setColor(0x60ffd468);
                canvas.drawRoundRect(selection, 5 * densityInPhoto, 5 * densityInPhoto, paint);
                paint.setColor(0xffa7690a);
                paint.setStrokeWidth(2.3f * densityInPhoto);
                paint.setStyle(Paint.Style.STROKE);
                canvas.drawRoundRect(selection, 5 * densityInPhoto, 5 * densityInPhoto, paint);
            }
        }
        canvas.restore();
    }

    private void trackFinger(float x, float y) {
        listener.fingerMoved(y);
        mapPoint(x, y);
        if (!bitmapBounds.contains(point[0], point[1])) {
            clearSelection();
            return;
        }
        float tolerance = 15 * density / imageScale;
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

    private void mapPoint(float x, float y) {
        point[0] = x;
        point[1] = y;
        inverse.mapPoints(point);
    }

    private void select(PhotoText.Token token) {
        if (current == token) return;
        current = token;
        setClickable(token != null);
        listener.preview(token == null ? "" : token.text());
        invalidate();
    }

    @Override
    public boolean onTouchEvent(MotionEvent event) {
        if (photo == null) return false;
        switch (event.getActionMasked()) {
            case MotionEvent.ACTION_DOWN -> {
                getParent().requestDisallowInterceptTouchEvent(true);
                dragX = event.getX();
                dragY = event.getY();
                trackFinger(dragX, dragY);
                gesture = current == null ? Gesture.PAN_PENDING : Gesture.SELECT;
                pressedTap = current == null ? null
                        : new Tap(current, dragX, dragY, event.getEventTime());
                if (pressedTap == null) previousTap = null;
            }
            case MotionEvent.ACTION_POINTER_DOWN -> {
                previousDistance = 0;
                if (event.getPointerCount() == 2) {
                    gesture = Gesture.TRANSFORM;
                    cancelTaps();
                    clearSelection();
                    transform(event);
                }
            }
            case MotionEvent.ACTION_MOVE -> {
                switch (gesture) {
                    case SELECT -> {
                        trackFinger(event.getX(), event.getY());
                        if (!continuesTap(event)) cancelTaps();
                    }
                    case PAN_PENDING, PAN -> panPhoto(event.getX(), event.getY());
                    case TRANSFORM -> {
                        if (event.getPointerCount() == 2) transform(event);
                    }
                }
            }
            case MotionEvent.ACTION_POINTER_UP -> previousDistance = 0;
            case MotionEvent.ACTION_UP -> {
                if (gesture == Gesture.SELECT) {
                    trackFinger(event.getX(), event.getY());
                    finishTap(event);
                } else if (gesture != Gesture.TRANSFORM) {
                    panPhoto(event.getX(), event.getY());
                }
                listener.fingerReleased();
            }
            case MotionEvent.ACTION_CANCEL -> {
                cancelTaps();
                clearSelection();
                listener.fingerReleased();
            }
            default -> { }
        }
        return true;
    }

    private void panPhoto(float x, float y) {
        float dx = x - dragX;
        float dy = y - dragY;
        if (gesture == Gesture.PAN_PENDING && Math.hypot(dx, dy) <= touchSlop) return;
        gesture = Gesture.PAN;
        panX += dx;
        panY += dy;
        dragX = x;
        dragY = y;
        layoutImage();
    }

    private boolean continuesTap(MotionEvent event) {
        if (pressedTap == null || pressedTap.token() != current) return false;
        for (int i = 0; i < event.getHistorySize(); i++) {
            if (Math.hypot(event.getHistoricalX(i) - pressedTap.x(),
                    event.getHistoricalY(i) - pressedTap.y()) > touchSlop) return false;
        }
        return Math.hypot(event.getX() - pressedTap.x(), event.getY() - pressedTap.y()) <= touchSlop;
    }

    private void finishTap(MotionEvent event) {
        if (!continuesTap(event) || event.getEventTime() - pressedTap.time() >= ViewConfiguration.getLongPressTimeout()) {
            cancelTaps();
            return;
        }
        Tap tap = pressedTap;
        pressedTap = null;
        if (previousTap != null && previousTap.token() == tap.token()
                && tap.time() - previousTap.time() <= ViewConfiguration.getDoubleTapTimeout()
                && Math.hypot(tap.x() - previousTap.x(), tap.y() - previousTap.y()) <= doubleTapSlop) {
            performClick();
        } else {
            previousTap = new Tap(tap.token(), tap.x(), tap.y(), event.getEventTime());
        }
    }

    private void cancelTaps() {
        pressedTap = null;
        previousTap = null;
    }

    private void transform(MotionEvent event) {
        float x = (event.getX(0) + event.getX(1)) / 2;
        float y = (event.getY(0) + event.getY(1)) / 2;
        float dx = event.getX(1) - event.getX(0);
        float dy = event.getY(1) - event.getY(0);
        float distance = (float) Math.hypot(dx, dy);
        double angle = Math.atan2(dy, dx);
        if (previousDistance > 0 && distance > 0) {
            double turn = angle - previousAngle;
            float newRotation = (rotation + (float) Math.toDegrees(turn)) % 360;
            float newZoom = Math.min(5, zoom * distance / previousDistance);
            if (newZoom < 1 && newZoom < zoom) {
                // Let a tilted photo fit without forcing a zoom-in as it turns back.
                newZoom = Math.min(zoom, Math.max(newZoom, minimumZoom(newRotation)));
            }
            float ratio = newZoom / zoom;
            float cosine = (float) Math.cos(turn);
            float sine = (float) Math.sin(turn);
            float centerX = getWidth() / 2f;
            float centerY = getHeight() / 2f;
            // Rotate and scale the image center around the midpoint of the fingers.
            float offsetX = centerX + panX - previousCenterX;
            float offsetY = centerY + panY - previousCenterY;
            panX = x - centerX + (offsetX * cosine - offsetY * sine) * ratio;
            panY = y - centerY + (offsetX * sine + offsetY * cosine) * ratio;
            zoom = newZoom;
            rotation = newRotation;
            layoutImage();
        }
        previousDistance = distance;
        previousAngle = angle;
        previousCenterX = x;
        previousCenterY = y;
    }

    @Override
    public boolean performClick() {
        super.performClick();
        if (current == null) return false;
        cancelTaps();
        listener.selected(current.text());
        return true;
    }
}
