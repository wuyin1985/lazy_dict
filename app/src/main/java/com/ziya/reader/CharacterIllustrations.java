package com.ziya.reader;

import android.content.res.AssetManager;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.util.Log;
import android.util.LruCache;
import android.view.View;
import android.widget.ImageView;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.Collections;
import java.util.HashMap;
import java.util.Map;

/** Decodes offline character illustrations on the dictionary worker. */
final class CharacterIllustrations {
    private static final String DIRECTORY = "hanzi-icons/";
    private static final int CACHE_BYTES = 4 * 1024 * 1024;
    private final AssetManager assets;
    private volatile Map<String, String> descriptions = Collections.emptyMap();
    private final LruCache<String, Picture> decoded = new LruCache<>(CACHE_BYTES) {
        @Override
        protected int sizeOf(String character, Picture picture) {
            return picture.bitmap().getAllocationByteCount();
        }
    };

    record Picture(Bitmap bitmap, String description) {}

    CharacterIllustrations(AssetManager assets) {
        this.assets = assets;
    }

    void prepare() {
        Map<String, String> index = new HashMap<>();
        try (BufferedReader input = new BufferedReader(new InputStreamReader(
                assets.open(DIRECTORY + "index.tsv"), StandardCharsets.UTF_8))) {
            String line;
            while ((line = input.readLine()) != null) {
                String[] fields = line.split("\\t", 2);
                if (fields.length == 2) index.put(fields[0], fields[1]);
            }
            descriptions = index;
        } catch (IOException error) {
            Log.w("Ziya", "Could not read character illustration index", error);
        }
    }

    boolean contains(String character) {
        return descriptions.containsKey(character);
    }

    Picture cached(String character) {
        return decoded.get(character);
    }

    Picture load(String character) {
        String description = descriptions.get(character);
        if (description == null) return null;
        Picture cached = decoded.get(character);
        if (cached != null) return cached;
        String filename = Integer.toHexString(character.codePointAt(0)) + ".webp";
        try (InputStream input = assets.open(DIRECTORY + filename)) {
            Bitmap bitmap = BitmapFactory.decodeStream(input);
            if (bitmap == null) throw new IOException("Invalid WebP: " + filename);
            Picture picture = new Picture(bitmap, description);
            decoded.put(character, picture);
            return picture;
        } catch (IOException error) {
            Log.w("Ziya", "Could not load character illustration", error);
            return null;
        }
    }

    static void bind(ImageView view, Picture picture) {
        view.setImageBitmap(picture == null ? null : picture.bitmap());
        view.setContentDescription(picture == null ? null : "图示：" + picture.description());
        view.setVisibility(picture == null ? View.GONE : View.VISIBLE);
    }
}
