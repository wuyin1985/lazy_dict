package com.ziya.reader;

import android.content.Context;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;

final class BundledAssets {
    private BundledAssets() {}

    static synchronized File localFile(Context context, String asset) throws IOException {
        File destination = new File(context.getFilesDir(), asset);
        if (destination.exists()) return destination;
        File pending = new File(context.getFilesDir(), asset + ".part");
        try {
            try (InputStream input = context.getAssets().open(asset);
                 FileOutputStream output = new FileOutputStream(pending)) {
                byte[] buffer = new byte[65536];
                int count;
                while ((count = input.read(buffer)) != -1) output.write(buffer, 0, count);
                output.getFD().sync();
            }
            if (!pending.renameTo(destination)) throw new IOException("Cannot install " + asset);
            return destination;
        } finally {
            pending.delete();
        }
    }
}
