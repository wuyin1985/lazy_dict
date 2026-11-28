package com.ziya.reader;

import android.content.ContentValues;
import android.content.Context;
import android.content.SharedPreferences;
import android.database.Cursor;
import android.database.sqlite.SQLiteDatabase;
import android.database.sqlite.SQLiteOpenHelper;

import org.json.JSONArray;
import org.json.JSONException;
import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;
import java.text.Normalizer;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.UUID;

final class Dictionaries implements AutoCloseable {
    private static final String ASSET = "dictionaries-v3.sqlite3";
    private static final Object ASSET_INSTALL_LOCK = new Object();
    private static final int MAX_PACK_BYTES = 4 * 1024 * 1024;

    record Plugin(String id, String name, String language, boolean builtIn) {}
    record Meaning(String headword, String reading, String definition, String example, Plugin plugin) {}
    record Result(String language, Meaning meaning, boolean enabled) {}

    private static final Plugin CHINESE = new Plugin("zh", "中文字典", "zh", true);
    private static final Plugin ENGLISH = new Plugin("en", "英汉词典", "en", true);

    private final Context context;
    private final SharedPreferences preferences;
    private final LocalPacks packs;
    private final SimplifiedChinese simplified;
    private SQLiteDatabase builtIn;

    Dictionaries(Context context, SimplifiedChinese simplified) {
        this.context = context.getApplicationContext();
        preferences = this.context.getSharedPreferences("dictionaries", Context.MODE_PRIVATE);
        packs = new LocalPacks(this.context);
        this.simplified = simplified;
    }

    boolean enabled(Plugin plugin) {
        return preferences.getBoolean(plugin.id(), true);
    }

    void setEnabled(Plugin plugin, boolean enabled) {
        preferences.edit().putBoolean(plugin.id(), enabled).apply();
    }

    List<Plugin> plugins() {
        List<Plugin> plugins = new ArrayList<>();
        try (Cursor rows = packs.getReadableDatabase().query("packs", null, null,
                null, null, null, "rowid DESC")) {
            while (rows.moveToNext()) {
                plugins.add(new Plugin(rows.getString(0), rows.getString(1), rows.getString(2), false));
            }
        }
        plugins.add(CHINESE);
        plugins.add(ENGLISH);
        return plugins;
    }

    Result lookup(String text) throws IOException {
        String key = key(text);
        String language = key.codePoints().anyMatch(PhotoText::isHan) ? "zh" : "en";
        boolean active = false;
        for (Plugin plugin : plugins()) {
            if (!language.equals(plugin.language()) || !enabled(plugin)) continue;
            active = true;
            SQLiteDatabase db = plugin.builtIn() ? builtInDatabase() : packs.getReadableDatabase();
            String search = !plugin.builtIn() && language.equals("zh") ? simplified.display(key) : key;
            try (Cursor rows = db.rawQuery(
                    "SELECT headword, reading, definition, example FROM entries WHERE plugin = ? AND term = ?",
                    new String[]{plugin.id(), search})) {
                if (rows.moveToFirst()) {
                    Meaning meaning = new Meaning(rows.getString(0), rows.getString(1),
                            rows.getString(2), rows.getString(3), plugin);
                    return new Result(language, meaning, true);
                }
            }
        }
        return new Result(language, null, active);
    }

    void warmUp() throws IOException {
        if (enabled(CHINESE) || enabled(ENGLISH)) builtInDatabase();
    }

    private SQLiteDatabase builtInDatabase() throws IOException {
        if (builtIn != null) return builtIn;
        File destination = new File(context.getFilesDir(), ASSET);
        synchronized (ASSET_INSTALL_LOCK) {
            if (!destination.exists()) installBuiltIn(destination);
        }
        builtIn = SQLiteDatabase.openDatabase(destination.getPath(), null, SQLiteDatabase.OPEN_READONLY);
        return builtIn;
    }

    private void installBuiltIn(File destination) throws IOException {
        File pending = new File(context.getFilesDir(), ASSET + ".part");
        try {
            try (InputStream input = context.getAssets().open(ASSET);
                 FileOutputStream output = new FileOutputStream(pending)) {
                byte[] buffer = new byte[65536];
                int count;
                while ((count = input.read(buffer)) != -1) output.write(buffer, 0, count);
                output.getFD().sync();
            }
            if (!pending.renameTo(destination)) throw new IOException("Cannot install dictionaries");
        } finally {
            pending.delete();
        }
    }

    Plugin importPack(InputStream input) throws IOException, JSONException {
        if (input == null) throw new IOException("Cannot open pack");
        ByteArrayOutputStream bytes = new ByteArrayOutputStream();
        byte[] buffer = new byte[8192];
        int size;
        while ((size = input.read(buffer)) != -1) {
            if (bytes.size() + size > MAX_PACK_BYTES) {
                throw new JSONException("词库文件须在 4 MB 以内。");
            }
            bytes.write(buffer, 0, size);
        }
        String json = new String(bytes.toByteArray(), StandardCharsets.UTF_8);
        if (json.startsWith("\uFEFF")) json = json.substring(1);
        JSONObject document;
        try {
            document = new JSONObject(json);
        } catch (JSONException error) {
            throw new JSONException("请选择 UTF-8 编码的 JSON 词库文件。");
        }
        String name = document.optString("name").trim();
        String language = document.optString("language");
        JSONArray entries = document.optJSONArray("entries");
        if (document.optInt("version") != 1 || name.isEmpty() || name.length() > 40
                || (!language.equals("en") && !language.equals("zh"))
                || entries == null || entries.length() == 0) {
            throw new JSONException("词库需包含名称、语言和至少一条释义。词库格式版本为 1。");
        }
        Plugin plugin = new Plugin(UUID.randomUUID().toString(), name, language, false);
        SQLiteDatabase db = packs.getWritableDatabase();
        db.beginTransaction();
        try {
            ContentValues row = new ContentValues();
            row.put("id", plugin.id());
            row.put("name", name);
            row.put("language", language);
            db.insertOrThrow("packs", null, row);
            for (int i = 0; i < entries.length(); i++) {
                JSONObject entry = entries.optJSONObject(i);
                if (entry == null) throw new JSONException("第 " + (i + 1) + " 条词条格式有误。");
                String word = entry.optString("word").trim();
                String definition = entry.optString("definition").trim();
                String reading = entry.optString("reading").trim();
                String example = entry.optString("example").trim();
                if (word.length() > 120 || !PhotoText.isTerm(key(word), language) || definition.isEmpty()
                        || definition.length() > 6000 || reading.length() > 250 || example.length() > 3000) {
                    throw new JSONException("第 " + (i + 1) + " 条词条格式有误。中文收单字，英文收单词。");
                }
                row.clear();
                row.put("plugin", plugin.id());
                row.put("term", language.equals("zh") ? simplified.display(key(word)) : key(word));
                row.put("headword", word);
                row.put("definition", definition);
                row.put("reading", reading);
                row.put("example", example);
                if (db.insertWithOnConflict("entries", null, row, SQLiteDatabase.CONFLICT_IGNORE) == -1) {
                    throw new JSONException("第 " + (i + 1) + " 条词条与前面的词条重复。");
                }
            }
            db.setTransactionSuccessful();
        } finally {
            db.endTransaction();
        }
        return plugin;
    }

    void remove(Plugin plugin) {
        if (plugin.builtIn()) return;
        packs.getWritableDatabase().delete("packs", "id = ?", new String[]{plugin.id()});
        preferences.edit().remove(plugin.id()).apply();
    }

    private static String key(String text) {
        return Normalizer.normalize(text, Normalizer.Form.NFKC).replace('’', '\'')
                .trim().replaceAll("\\s+", " ").toLowerCase(Locale.ROOT);
    }

    @Override
    public void close() {
        if (builtIn != null) builtIn.close();
        packs.close();
    }

    private static final class LocalPacks extends SQLiteOpenHelper {
        LocalPacks(Context context) {
            super(context, "local-packs.sqlite3", null, 1);
        }

        @Override
        public void onConfigure(SQLiteDatabase db) {
            db.setForeignKeyConstraintsEnabled(true);
        }

        @Override
        public void onCreate(SQLiteDatabase db) {
            db.execSQL("CREATE TABLE packs (id TEXT PRIMARY KEY, name TEXT NOT NULL, language TEXT NOT NULL)");
            db.execSQL("CREATE TABLE entries (plugin TEXT NOT NULL REFERENCES packs(id) ON DELETE CASCADE,"
                    + " term TEXT NOT NULL, headword TEXT NOT NULL, reading TEXT NOT NULL,"
                    + " definition TEXT NOT NULL, example TEXT NOT NULL, PRIMARY KEY (plugin, term))");
        }

        @Override
        public void onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion) {
            throw new IllegalStateException("No pack migration for " + oldVersion + " → " + newVersion);
        }
    }
}
