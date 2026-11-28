package com.ziya.reader;

import android.content.res.AssetManager;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.util.Log;
import android.view.View;
import android.widget.ImageView;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;

/** Decodes offline character illustrations on the dictionary worker. */
final class CharacterIllustrations {
    private static final String DIRECTORY = "hanzi-icons/";
    private final AssetManager assets;
    private final Map<String, String> descriptions = new HashMap<>();
    private final Map<String, Picture> decoded = new HashMap<>();

    record Picture(Bitmap bitmap, String description) {}

    CharacterIllustrations(AssetManager assets) {
        this.assets = assets;
    }

    void prepare() {
        try (BufferedReader input = new BufferedReader(new InputStreamReader(
                assets.open(DIRECTORY + "index.tsv"), StandardCharsets.UTF_8))) {
            String line;
            while ((line = input.readLine()) != null) {
                String[] fields = line.split("\\t", 2);
                if (fields.length == 2) descriptions.put(fields[0], fields[1]);
            }
        } catch (IOException error) {
            Log.w("Ziya", "Could not read character illustration index", error);
        }
    }

    Picture get(String character) {
        String description = descriptions.get(character);
        if (description == null) return null;
        // The bundled set is small. Keep one decoded copy per character for both views.
        if (decoded.containsKey(character)) return decoded.get(character);
        Picture picture = null;
        String filename = Integer.toHexString(character.codePointAt(0)) + ".webp";
        try (InputStream input = assets.open(DIRECTORY + filename)) {
            Bitmap bitmap = BitmapFactory.decodeStream(input);
            if (bitmap == null) throw new IOException("Invalid WebP: " + filename);
            picture = new Picture(bitmap, description);
        } catch (IOException error) {
            Log.w("Ziya", "Could not load character illustration", error);
        }
        decoded.put(character, picture);
        return picture;
    }

    static void bind(ImageView view, Picture picture) {
        view.setImageBitmap(picture == null ? null : picture.bitmap());
        view.setContentDescription(picture == null ? null : "图示：" + picture.description());
        view.setVisibility(picture == null ? View.GONE : View.VISIBLE);
    }
}
