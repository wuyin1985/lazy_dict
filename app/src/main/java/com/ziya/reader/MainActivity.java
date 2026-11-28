package com.ziya.reader;

import android.app.AlertDialog;
import android.app.Dialog;
import android.content.ActivityNotFoundException;
import android.content.ClipData;
import android.content.Intent;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.ImageDecoder;
import android.graphics.Typeface;
import android.graphics.drawable.ColorDrawable;
import android.media.AudioManager;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.provider.MediaStore;
import android.text.TextUtils;
import android.util.Log;
import android.util.LruCache;
import android.view.Gravity;
import android.view.View;
import android.view.Window;
import android.view.WindowInsets;
import android.widget.FrameLayout;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.ScrollView;
import android.widget.Switch;
import android.widget.TextView;
import android.widget.Toast;

import androidx.activity.ComponentActivity;
import androidx.activity.OnBackPressedCallback;
import androidx.core.content.FileProvider;

import com.google.mlkit.vision.common.InputImage;
import com.google.mlkit.vision.text.TextRecognition;
import com.google.mlkit.vision.text.TextRecognizer;
import com.google.mlkit.vision.text.chinese.ChineseTextRecognizerOptions;

import org.json.JSONException;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.util.List;
import java.util.UUID;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;

import static com.ziya.reader.Ui.CARD;
import static com.ziya.reader.Ui.GREEN;
import static com.ziya.reader.Ui.INK;
import static com.ziya.reader.Ui.LIME;
import static com.ziya.reader.Ui.LINE;
import static com.ziya.reader.Ui.MUTED;
import static com.ziya.reader.Ui.PAPER;
import static com.ziya.reader.Ui.IconType.*;

public final class MainActivity extends ComponentActivity {
    private static final int CAMERA_REQUEST = 1;
    private static final int PHOTO_REQUEST = 2;
    private static final int PACK_REQUEST = 3;
    private static final String SAMPLE = "reading-sample.jpg";
    private static final String TAG = "Ziya";
    private static final String MANDARIN_ENGINE = "mandarin_engine";

    private final ExecutorService worker = Executors.newSingleThreadExecutor();
    private FrameLayout root;
    private Ui ui;
    private SimplifiedChinese simplified;
    private Dictionaries dictionaries;
    private EntryText entryText;
    private CharacterStudy characterStudy;
    private CharacterIllustrations illustrations;
    private OfflineSpeech speech;
    private OfflineSpeech mandarinSpeech;
    private String mandarinEngine;
    private TextRecognizer recognizer;
    private File pendingCapture;
    private File cachedPhoto;
    private int request;
    private Page currentPage;
    private boolean samplePhoto;
    private Dialog meaningDialog;
    private Dialog strokeOrderDialog;
    private final OnBackPressedCallback backToHome = new OnBackPressedCallback(false) {
        @Override public void handleOnBackPressed() { showHome(); }
    };

    private enum Page { HOME, PHOTO, PLUGINS }
    private record SelectionPreview(EntryText.Preview text, CharacterStudy.Card study) {}

    @Override
    public void onCreate(Bundle saved) {
        super.onCreate(saved);
        setVolumeControlStream(AudioManager.STREAM_MUSIC);
        ui = new Ui(this);
        simplified = new SimplifiedChinese(getAssets());
        dictionaries = new Dictionaries(this, simplified);
        entryText = new EntryText(dictionaries, simplified);
        characterStudy = new CharacterStudy(this);
        illustrations = new CharacterIllustrations(getAssets());
        worker.execute(() -> {
            entryText.prepare(getAssets());
            characterStudy.prepare(entryText);
            illustrations.prepare();
        });
        mandarinEngine = getPreferences(MODE_PRIVATE).getString(MANDARIN_ENGINE, "");
        recognizer = TextRecognition.getClient(new ChineseTextRecognizerOptions.Builder().build());
        getOnBackPressedDispatcher().addCallback(this, backToHome);
        if (Build.VERSION.SDK_INT >= 30) {
            getWindow().setDecorFitsSystemWindows(false);
        } else {
            getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                    | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
                    | View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR | View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR);
        }
        root = new FrameLayout(this);
        root.setBackgroundColor(PAPER);
        root.setOnApplyWindowInsetsListener((view, insets) -> {
            if (Build.VERSION.SDK_INT >= 30) {
                var safe = insets.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout());
                view.setPadding(safe.left, safe.top, safe.right, safe.bottom);
            } else {
                view.setPadding(insets.getSystemWindowInsetLeft(), insets.getSystemWindowInsetTop(),
                        insets.getSystemWindowInsetRight(), insets.getSystemWindowInsetBottom());
            }
            return insets;
        });
        setContentView(root);

        if (saved != null && saved.getBoolean("camera")) pendingCapture = captureFile();
        if (saved != null && saved.getBoolean("sample")) {
            loadPhoto(null, true, null, false);
        } else if (saved != null && saved.getString("photo") != null) {
            cachedPhoto = new File(getCacheDir(), saved.getString("photo"));
            loadPhoto(Uri.fromFile(cachedPhoto), false, cachedPhoto, false);
        } else if (saved != null && saved.getBoolean("plugins")) {
            showPlugins();
        } else {
            showHome();
        }
    }

    @Override
    protected void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        out.putBoolean("camera", pendingCapture != null);
        out.putBoolean("sample", currentPage == Page.PHOTO && samplePhoto);
        out.putBoolean("plugins", currentPage == Page.PLUGINS);
        if (currentPage == Page.PHOTO && cachedPhoto != null) out.putString("photo", cachedPhoto.getName());
    }

    private void showHome() {
        request++;
        if (cachedPhoto != null) {
            cachedPhoto.delete();
            cachedPhoto = null;
        }
        boolean wide = getResources().getConfiguration().screenWidthDp >= 720;
        LinearLayout page = scrollPage(Page.HOME, wide ? 900 : 510);
        LinearLayout header = ui.row();
        FrameLayout mark = new FrameLayout(this);
        mark.setBackground(ui.surface(GREEN, 14, 0));
        mark.addView(ui.icon(SPROUT, LIME), new FrameLayout.LayoutParams(-1, -1));
        header.addView(mark, new LinearLayout.LayoutParams(ui.dp(43), ui.dp(43)));
        TextView brand = ui.text("字芽", 25, INK, true);
        LinearLayout.LayoutParams brandLayout = new LinearLayout.LayoutParams(0, -2, 1);
        brandLayout.leftMargin = ui.dp(11);
        header.addView(brand, brandLayout);
        header.addView(ui.iconButton(SETTINGS, "词典插件", this::showPlugins),
                new LinearLayout.LayoutParams(ui.dp(48), ui.dp(48)));
        add(page, header, 2);

        LinearLayout introduction = wide ? ui.column() : page;
        LinearLayout illustration = wide ? ui.column() : page;
        if (wide) {
            LinearLayout columns = ui.row();
            columns.setGravity(Gravity.TOP);
            columns.addView(introduction, new LinearLayout.LayoutParams(0, -2, 1));
            LinearLayout.LayoutParams artwork = new LinearLayout.LayoutParams(0, -2, 1.12f);
            artwork.leftMargin = ui.dp(34);
            columns.addView(illustration, artwork);
            add(page, columns, 14);
        }
        TextView title = ui.text("拍照查字词", 37, INK, true);
        title.setLetterSpacing(-0.035f);
        add(introduction, title, wide ? 5 : 25);
        add(introduction, ui.text("中文按字查，英文按单词查。", 16, MUTED, false), 8);

        FrameLayout hero = new FrameLayout(this);
        hero.setBackground(ui.ripple(0xffe8eed7, 23, LINE));
        hero.setClipToOutline(true);
        ImageView preview = new ImageView(this);
        preview.setImageResource(R.drawable.reading_preview);
        preview.setScaleType(ImageView.ScaleType.CENTER_CROP);
        preview.setImportantForAccessibility(View.IMPORTANT_FOR_ACCESSIBILITY_NO);
        hero.addView(preview, new FrameLayout.LayoutParams(-1, -1));
        LinearLayout.LayoutParams heroLayout = new LinearLayout.LayoutParams(-1, ui.dp(wide ? 208 : 191));
        heroLayout.topMargin = ui.dp(wide ? 10 : 22);
        illustration.addView(hero, heroLayout);

        add(introduction, ui.action("拍照", CAMERA, true, this::takePhoto), 17);
        add(introduction, ui.action("选照片", GALLERY, false, this::pickPhoto), 9);
        LinearLayout sample = ui.row();
        sample.setGravity(Gravity.CENTER);
        sample.setMinimumHeight(ui.dp(48));
        sample.addView(ui.text("试用样例照片", 15, GREEN, true));
        sample.addView(ui.icon(ARROW, GREEN), new LinearLayout.LayoutParams(ui.dp(32), ui.dp(22)));
        sample.setBackground(ui.ripple(PAPER, 12, 0));
        sample.setOnClickListener(view -> loadPhoto(null, true, null, false));
        add(illustration, sample, 4);

        LinearLayout privacy = ui.row();
        privacy.setGravity(Gravity.CENTER);
        privacy.addView(ui.icon(OFFLINE, GREEN), new LinearLayout.LayoutParams(ui.dp(23), ui.dp(23)));
        privacy.addView(ui.text("照片识别与查词都在本机完成", 13, MUTED, false));
        add(introduction, privacy, wide ? 11 : 3);
    }

    private void showPlugins() {
        LinearLayout page = scrollPage(Page.PLUGINS, 510);
        add(page, header("词典插件", this::showHome), 0);
        add(page, ui.text("可以启用内置词库，也可以从手机导入词库。", 16, MUTED, false), 15);
        LinearLayout list = ui.column();
        add(page, list, 9);
        add(page, ui.action("导入本地词库", ADD, false, this::pickPack), 16);
        add(page, ui.action("普通话语音", SPEAKER, false, this::chooseMandarinEngine), 9);
        add(page, ui.text("词库来源", 15, INK, true), 26);
        add(page, ui.text("中文维基词典贡献者 · CC BY-SA 4.0\n经 Kaikki 提取并转为简体\nhttps://zh.wiktionary.org/",
                13, MUTED, false), 9);
        add(page, ui.text("ECDICT · MIT\nhttps://github.com/skywind3000/ECDICT", 13, MUTED, false), 8);
        worker.execute(() -> {
            try {
                List<Dictionaries.Plugin> plugins = dictionaries.plugins();
                runOnUiThread(() -> {
                    if (!isDestroyed() && list.isAttachedToWindow()) showPluginRows(list, plugins);
                });
            } catch (RuntimeException error) {
                Log.e(TAG, "Cannot load dictionaries", error);
                runOnUiThread(() -> notifyUser("词库列表加载失败。请返回后重新打开。"));
            }
        });
    }

    private void chooseMandarinEngine() {
        List<OfflineSpeech.EngineOption> engines = OfflineSpeech.installedEngines(this);
        String[] labels = new String[engines.size() + 1];
        labels[0] = "跟随系统";
        int selected = 0;
        for (int i = 0; i < engines.size(); i++) {
            OfflineSpeech.EngineOption engine = engines.get(i);
            labels[i + 1] = simplified.display(engine.label());
            if (engine.packageName().equals(mandarinEngine)) selected = i + 1;
        }
        new AlertDialog.Builder(this).setTitle("普通话语音")
                .setSingleChoiceItems(labels, selected, (dialog, which) -> {
                    String engine = which == 0 ? "" : engines.get(which - 1).packageName();
                    if (!mandarinEngine.equals(engine)) {
                        if (mandarinSpeech != null) mandarinSpeech.close();
                        if (speech != null) speech.close();
                        mandarinSpeech = null;
                        speech = null;
                        mandarinEngine = engine;
                        getPreferences(MODE_PRIVATE).edit().putString(MANDARIN_ENGINE, engine).apply();
                    }
                    dialog.dismiss();
                })
                .setNegativeButton("取消", null)
                .show();
    }

    private void showPluginRows(LinearLayout list, List<Dictionaries.Plugin> plugins) {
        for (Dictionaries.Plugin plugin : plugins) {
            LinearLayout card = ui.column();
            card.setPadding(ui.dp(15), ui.dp(12), ui.dp(15), ui.dp(12));
            card.setBackground(ui.surface(CARD, 17, LINE));
            LinearLayout row = ui.row();
            LinearLayout labels = ui.column();
            labels.addView(ui.text(simplified.display(plugin.name()), 17, INK, true));
            String language = plugin.language().equals("zh") ? "中文" : "英文";
            labels.addView(ui.text(language + (plugin.builtIn() ? " · 内置词库" : " · 本地导入"),
                    13, MUTED, false));
            row.addView(labels, new LinearLayout.LayoutParams(0, -2, 1));
            Switch toggle = new Switch(this);
            toggle.setMinHeight(ui.dp(48));
            toggle.setContentDescription("启用" + simplified.display(plugin.name()));
            toggle.setChecked(dictionaries.enabled(plugin));
            toggle.setOnCheckedChangeListener((button, checked) -> dictionaries.setEnabled(plugin, checked));
            row.addView(toggle);
            card.addView(row);
            if (!plugin.builtIn()) {
                TextView remove = ui.text("移除词库", 14, GREEN, true);
                remove.setGravity(Gravity.CENTER_VERTICAL);
                remove.setMinHeight(ui.dp(44));
                remove.setOnClickListener(view -> confirmRemoval(plugin));
                card.addView(remove);
            }
            add(list, card, 10);
        }
    }

    private void confirmRemoval(Dictionaries.Plugin plugin) {
        new AlertDialog.Builder(this).setTitle("移除「" + simplified.display(plugin.name()) + "」？")
                .setMessage("移除后可从原文件重新导入。")
                .setNegativeButton("取消", null)
                .setPositiveButton("移除", (dialog, which) -> worker.execute(() -> {
                    dictionaries.remove(plugin);
                    runOnUiThread(() -> {
                        if (!isDestroyed() && currentPage == Page.PLUGINS) showPlugins();
                    });
                })).show();
    }

    private File captureFile() {
        return new File(new File(getCacheDir(), "camera"), "capture.jpg");
    }

    private void takePhoto() {
        File file = captureFile();
        try {
            File directory = file.getParentFile();
            if (!directory.exists() && !directory.mkdirs()) throw new IOException("Cannot create camera directory");
            if (file.exists() && !file.delete()) throw new IOException("Cannot discard previous capture");
            Uri uri = FileProvider.getUriForFile(this, getPackageName() + ".camera", file);
            Intent camera = new Intent(MediaStore.ACTION_IMAGE_CAPTURE);
            camera.putExtra(MediaStore.EXTRA_OUTPUT, uri);
            camera.setClipData(ClipData.newRawUri("camera", uri));
            camera.addFlags(Intent.FLAG_GRANT_WRITE_URI_PERMISSION | Intent.FLAG_GRANT_READ_URI_PERMISSION);
            pendingCapture = file;
            startActivityForResult(camera, CAMERA_REQUEST);
        } catch (ActivityNotFoundException | IOException | SecurityException error) {
            pendingCapture = null;
            Log.w(TAG, "Cannot start the camera", error);
            notifyUser("暂时无法打开相机。可以从相册选照片。");
        }
    }

    private void pickPhoto() {
        if (Build.VERSION.SDK_INT >= 33) {
            try {
                startActivityForResult(new Intent(MediaStore.ACTION_PICK_IMAGES).setType("image/*"), PHOTO_REQUEST);
                return;
            } catch (ActivityNotFoundException ignored) {
                // A device can ship without Photo Picker; use the system document picker.
            }
        }
        pickFile("image/*", PHOTO_REQUEST);
    }

    private void pickPack() {
        pickFile("*/*", PACK_REQUEST);
    }

    private void pickFile(String type, int code) {
        Intent file = new Intent(Intent.ACTION_OPEN_DOCUMENT).setType(type);
        file.addCategory(Intent.CATEGORY_OPENABLE);
        file.putExtra(Intent.EXTRA_LOCAL_ONLY, true);
        try {
            startActivityForResult(file, code);
        } catch (ActivityNotFoundException error) {
            notifyUser("这台设备没有可用的文件选择器。");
        }
    }

    @Override
    protected void onActivityResult(int code, int result, Intent data) {
        super.onActivityResult(code, result, data);
        if (code == CAMERA_REQUEST) {
            File file = pendingCapture;
            pendingCapture = null;
            if (file != null && result == RESULT_OK && file.length() > 0) {
                loadPhoto(Uri.fromFile(file), false, file, true);
            } else if (file != null) {
                file.delete();
                if (result == RESULT_OK) notifyUser("相机没有返回照片。请重拍或选照片。");
            }
            return;
        }
        if (result != RESULT_OK || data == null || data.getData() == null) return;
        if (code == PHOTO_REQUEST) loadPhoto(data.getData(), false, null, false);
        if (code == PACK_REQUEST) importPack(data.getData());
    }

    private void importPack(Uri uri) {
        notifyUser("正在导入词库……");
        worker.execute(() -> {
            String message;
            try (InputStream input = getContentResolver().openInputStream(uri)) {
                Dictionaries.Plugin plugin = dictionaries.importPack(input);
                message = "已导入「" + simplified.display(plugin.name()) + "」。";
            } catch (JSONException error) {
                message = error.getMessage();
            } catch (IOException | RuntimeException error) {
                Log.w(TAG, "Cannot import dictionary", error);
                message = "无法读取词库文件。请重新选择。";
            }
            String result = message;
            runOnUiThread(() -> {
                if (isDestroyed()) return;
                notifyUser(result);
                if (currentPage == Page.PLUGINS) showPlugins();
            });
        });
    }

    private void loadPhoto(Uri uri, boolean sample, File sourceFile, boolean deleteSource) {
        long id = ++request;
        samplePhoto = sample;
        LinearLayout page = page(Page.PHOTO);
        add(page, header("点字查词", this::showHome), 0);
        add(page, ui.text("轻点或滑动选字词，点手写图标看笔顺", 15, MUTED, false), 10);
        FrameLayout viewport = new FrameLayout(this);
        viewport.setBackground(ui.surface(0xffebece3, 21, 0));
        LinearLayout.LayoutParams area = new LinearLayout.LayoutParams(-1, 0, 1);
        area.topMargin = ui.dp(13);
        page.addView(viewport, area);
        ProgressBar loading = new ProgressBar(this);
        viewport.addView(loading, new FrameLayout.LayoutParams(ui.dp(34), ui.dp(34), Gravity.CENTER));
        TextView status = ui.text("正在识别照片上的字……", 15, MUTED, false);
        status.setSingleLine(true);
        status.setEllipsize(TextUtils.TruncateAt.END);
        status.setAccessibilityLiveRegion(View.ACCESSIBILITY_LIVE_REGION_POLITE);
        add(page, status, 7);

        worker.execute(() -> {
            Bitmap bitmap;
            File localPhoto = deleteSource ? null : sourceFile;
            try {
                if (sample) {
                    try (InputStream input = getAssets().open(SAMPLE)) {
                        bitmap = BitmapFactory.decodeStream(input);
                    }
                    if (bitmap == null) throw new IOException("Sample image could not be decoded");
                } else {
                    bitmap = ImageDecoder.decodeBitmap(ImageDecoder.createSource(getContentResolver(), uri),
                            (decoder, info, source) -> {
                                decoder.setAllocator(ImageDecoder.ALLOCATOR_SOFTWARE);
                                int width = info.getSize().getWidth();
                                int height = info.getSize().getHeight();
                                float scale = Math.min(1f, 2560f / Math.max(width, height));
                                decoder.setTargetSize(Math.max(1, Math.round(width * scale)),
                                        Math.max(1, Math.round(height * scale)));
                            });
                    if (localPhoto == null) localPhoto = cache(bitmap);
                }
            } catch (IOException | RuntimeException error) {
                Log.w(TAG, "Could not read a photo", error);
                runOnUiThread(() -> photoError(id, viewport, status, "照片打不开。请返回后重拍或选一张照片。"));
                return;
            } finally {
                if (deleteSource) sourceFile.delete();
            }
            File savedPhoto = localPhoto;
            runOnUiThread(() -> {
                if (!isCurrent(id)) {
                    if (savedPhoto != null && savedPhoto != sourceFile) savedPhoto.delete();
                    return;
                }
                cachedPhoto = savedPhoto;
                recognizer.process(InputImage.fromBitmap(bitmap, 0))
                        .addOnSuccessListener(raw -> {
                            if (isCurrent(id)) showText(viewport, status, PhotoText.from(bitmap, raw));
                        })
                        .addOnFailureListener(error -> {
                            Log.w(TAG, "OCR failed", error);
                            photoError(id, viewport, status, "识别失败。请返回后重拍或选一张清晰的照片。");
                        });
            });
        });
    }

    private File cache(Bitmap bitmap) {
        File file = new File(getCacheDir(), "photo-" + UUID.randomUUID() + ".jpg");
        try (FileOutputStream output = new FileOutputStream(file)) {
            if (bitmap.compress(Bitmap.CompressFormat.JPEG, 94, output)) return file;
        } catch (IOException error) {
            Log.w(TAG, "Could not keep the photo across screen changes", error);
        }
        file.delete();
        return null;
    }

    private void photoError(long id, FrameLayout viewport, TextView status, String message) {
        if (!isCurrent(id)) return;
        viewport.removeAllViews();
        TextView label = ui.text(message, 17, MUTED, true);
        label.setPadding(ui.dp(18), 0, ui.dp(18), 0);
        label.setGravity(Gravity.CENTER);
        viewport.addView(label, new FrameLayout.LayoutParams(-2, -2, Gravity.CENTER));
        status.setText("照片未读入");
    }

    private void showText(FrameLayout viewport, TextView status, PhotoText photo) {
        viewport.removeAllViews();
        String hint = photo.lines().isEmpty()
                ? "没找到文字。可以重拍一张更清晰的照片。" : "从空白处拖动照片，也可以用双指缩放";
        status.setText(hint);
        status.setAccessibilityLiveRegion(View.ACCESSIBILITY_LIVE_REGION_NONE);
        SelectionFooter footer = new SelectionFooter(this, ui);
        ReadingView image = new ReadingView(this, new ReadingView.Listener() {
            private final LruCache<String, SelectionPreview> cached = new LruCache<>(128);
            private Future<?> pending;
            private String highlighted = "";

            @Override public void fingerMoved(float y) {
                footer.followFinger(y);
            }

            @Override public void fingerReleased() {
                footer.resetPosition();
            }

            @Override public void preview(String text) {
                request++;
                highlighted = text;
                if (pending != null) pending.cancel(false);
                if (text.isEmpty()) {
                    footer.setVisibility(View.INVISIBLE);
                    status.setVisibility(View.VISIBLE);
                    return;
                }
                status.setVisibility(View.INVISIBLE);
                String display = simplified.display(text);
                SelectionPreview preview = cached.get(text);
                if (preview != null) {
                    CharacterIllustrations.Picture picture = illustrations.cached(display);
                    showPreview(text, display, preview, picture);
                    if (picture != null || !illustrations.contains(display)) return;
                } else {
                    footer.show(display, "", "", null, null, null);
                }
                pending = worker.submit(() -> {
                    try {
                        SelectionPreview ready = preview != null ? preview : loadPreview(text, display);
                        CharacterIllustrations.Picture picture = illustrations.load(display);
                        runOnUiThread(() -> {
                            if (isDestroyed() || !footer.isAttachedToWindow()) return;
                            cached.put(text, ready);
                            if (highlighted.equals(text)) showPreview(text, display, ready, picture);
                        });
                    } catch (IOException | RuntimeException error) {
                        Log.w(TAG, "Could not load selection preview", error);
                    }
                });
            }

            private SelectionPreview loadPreview(String text, String display) throws IOException {
                EntryText.Preview result = entryText.preview(text);
                CharacterStudy.Card study = PhotoText.isHan(display.codePointAt(0))
                        ? characterStudy.card(display) : null;
                return new SelectionPreview(result, study);
            }

            private void showPreview(String text, String display, SelectionPreview preview,
                                     CharacterIllustrations.Picture picture) {
                String reading = preview.text().reading();
                CharacterStudy.Card study = preview.study();
                Runnable open = study == null || study.glyph() == null ? null : () ->
                        showStrokeOrder(display, reading, study.glyph(), footer, () -> lookUp(text, footer));
                footer.show(display, reading, preview.text().note(), study, picture, open);
            }

            @Override public void selected(String text) {
                lookUp(text, footer);
            }
        });
        footer.addLookupButton(image::performClick);
        viewport.addView(image, new FrameLayout.LayoutParams(-1, -1));
        FrameLayout.LayoutParams overlay = new FrameLayout.LayoutParams(-1, -2, Gravity.TOP);
        overlay.setMargins(ui.dp(9), ui.dp(9), ui.dp(9), ui.dp(9));
        viewport.addView(footer, overlay);
        image.show(photo);
    }

    private void showStrokeOrder(String character, String reading, CharacterStudy.Glyph glyph,
                                 SelectionFooter footer, Runnable lookup) {
        if (strokeOrderDialog != null) return;
        Dialog dialog = new Dialog(this);
        dialog.requestWindowFeature(Window.FEATURE_NO_TITLE);
        strokeOrderDialog = dialog;
        LinearLayout card = ui.column();
        card.setPadding(ui.dp(22), ui.dp(15), ui.dp(22), ui.dp(20));
        card.setBackground(ui.surface(CARD, 26, 0));

        LinearLayout top = ui.row();
        top.addView(ui.text("笔顺与方向", 20, INK, true), new LinearLayout.LayoutParams(0, -2, 1));
        top.addView(ui.iconButton(CLOSE, "关闭笔顺", dialog::dismiss),
                new LinearLayout.LayoutParams(ui.dp(48), ui.dp(48)));
        add(card, top, 0);

        ScrollView scroll = new ScrollView(this);
        LinearLayout content = ui.column();
        add(content, ui.text("按编号顺序写，沿箭头方向运笔。", 15, MUTED, false), 0);
        int height = Math.min(ui.dp(300), Math.max(ui.dp(150), root.getHeight() - ui.dp(240)));
        add(content, new StrokeOrderPanel(this, ui, character, reading, glyph, height), 10);
        add(content, ui.action("查看释义", SEARCH, false, () -> {
            dialog.dismiss();
            lookup.run();
        }), 12);
        scroll.addView(content);
        card.addView(scroll, new LinearLayout.LayoutParams(-1, -2));
        dialog.setContentView(card);
        dialog.setOnDismissListener(ignored -> {
            if (strokeOrderDialog == dialog) strokeOrderDialog = null;
            footer.setAlpha(1f);
        });
        dialog.show();
        footer.setAlpha(0f);
        Window window = dialog.getWindow();
        if (window != null) {
            window.setBackgroundDrawable(new ColorDrawable(0x00000000));
            window.setDimAmount(0.28f);
            window.setGravity(Gravity.CENTER);
            window.setLayout(Math.min(ui.dp(490), root.getWidth() - ui.dp(24)), -2);
        }
    }

    private void lookUp(String text, SelectionFooter footer) {
        int id = ++request;
        worker.execute(() -> {
            try {
                EntryText.Details details = entryText.details(text);
                CharacterStudy.Card study = details.result().language().equals("zh")
                        ? characterStudy.card(details.word()) : null;
                CharacterIllustrations.Picture picture = study == null ? null : illustrations.load(details.word());
                runOnUiThread(() -> {
                    if (isCurrent(id)) showMeaning(details, study, picture, footer);
                });
            } catch (IOException | RuntimeException error) {
                Log.e(TAG, "Cannot look up " + text, error);
                runOnUiThread(() -> {
                    if (isCurrent(id)) notifyUser("词库暂时打不开。请重试。");
                });
            }
        });
    }

    private void showMeaning(EntryText.Details details, CharacterStudy.Card study,
                             CharacterIllustrations.Picture picture, SelectionFooter footer) {
        Dictionaries.Result result = details.result();
        boolean english = result.language().equals("en");
        if (meaningDialog != null) {
            stopSpeech();
            meaningDialog.dismiss();
        }
        Dialog dialog = new Dialog(this);
        dialog.requestWindowFeature(Window.FEATURE_NO_TITLE);
        meaningDialog = dialog;
        LinearLayout card = ui.column();
        card.setPadding(ui.dp(22), ui.dp(15), ui.dp(22), ui.dp(20));
        card.setBackground(ui.surface(CARD, 26, 0));

        LinearLayout top = ui.row();
        TextView kind = ui.text(english ? "英文单词" : "认字卡", 14, GREEN, true);
        top.addView(kind, new LinearLayout.LayoutParams(0, -2, 1));
        top.addView(ui.iconButton(CLOSE, "关闭释义", dialog::dismiss),
                new LinearLayout.LayoutParams(ui.dp(48), ui.dp(48)));
        add(card, top, 0);

        float heightFraction = english ? 0.66f : 0.82f;
        int cap = Math.max(ui.dp(165), Math.round(root.getHeight() * heightFraction) - ui.dp(56));
        ScrollView scroll = new ScrollView(this) {
            @Override
            protected void onMeasure(int widthSpec, int heightSpec) {
                int height = MeasureSpec.getMode(heightSpec) == MeasureSpec.UNSPECIFIED
                        ? cap : Math.min(cap, MeasureSpec.getSize(heightSpec));
                super.onMeasure(widthSpec, MeasureSpec.makeMeasureSpec(height, MeasureSpec.AT_MOST));
            }
        };
        LinearLayout contents = ui.column();
        scroll.addView(contents);
        String word = details.word();
        if (study != null) {
            add(contents, new CharacterCardView(this, ui, word, details.reading(), study, picture,
                    spoken -> playSpeech(spoken, "zh")), 3);
        } else {
            TextView title = ui.text(word, 34, INK, true);
            title.setTypeface(Typeface.create("serif", Typeface.BOLD));
            add(contents, title, 3);
            if (!details.reading().isEmpty()) {
                add(contents, ui.text("/" + details.reading() + "/", 18, GREEN, false), 4);
            }
            add(contents, ui.action("听英文", SPEAKER, true,
                    () -> playSpeech(word, result.language())), 14);
        }
        if (speech == null) speech = OfflineSpeech.systemReader(this, mandarinEngine);

        Dictionaries.Meaning meaning = result.meaning();
        add(contents, ui.text("释义", 14, GREEN, true), 20);
        if (meaning == null) {
            String message = result.enabled() ? "本地词库没有收录这一项。"
                    : "这个语言的词库已关闭。可以在首页的「词典插件」中开启。";
            add(contents, definitionText(message), 6);
        } else {
            if (details.senses().stream().anyMatch(sense -> !sense.annotations().isEmpty())) {
                add(contents, ui.text("按住释义看拼音", 13, MUTED, false), 4);
            }
            for (EntryText.Sense sense : details.senses()) {
                TextView definition = sense.annotations().isEmpty() ? definitionText(sense.text())
                        : new PinyinDefinitionView(this, ui, sense.text(), sense.annotations());
                add(contents, definition, 10);
            }
        }
        if (meaning != null && !meaning.example().isEmpty()) {
            add(contents, ui.text("例句", 14, GREEN, true), 15);
            add(contents, ui.text(simplified.display(meaning.example()), 16, INK, false), 5);
        }
        if (meaning != null) {
            boolean wiktionary = meaning.plugin().builtIn() && result.language().equals("zh")
                    && !meaning.headword().isEmpty();
            String source = meaning.plugin().builtIn()
                    ? wiktionary ? "中文维基词典 · CC BY-SA 4.0"
                    : result.language().equals("zh") ? "字芽基础释义" : "ECDICT 英汉词典"
                    : simplified.display(meaning.plugin().name());
            TextView attribution = ui.text(source, 13, MUTED, false);
            if (wiktionary) {
                attribution.setMinHeight(ui.dp(40));
                attribution.setGravity(Gravity.CENTER_VERTICAL);
                attribution.setOnClickListener(view -> openAttribution(meaning.headword()));
            }
            add(contents, attribution, 10);
        }
        int width = Math.min(ui.dp(490), root.getWidth() - ui.dp(24));
        card.addView(scroll, new LinearLayout.LayoutParams(-1, -2));

        dialog.setContentView(card);
        dialog.setOnDismissListener(ignored -> {
            if (meaningDialog == dialog) {
                stopSpeech();
                meaningDialog = null;
                footer.setAlpha(1f);
            }
        });
        dialog.show();
        footer.setAlpha(0f);
        Window window = dialog.getWindow();
        if (window != null) {
            window.setBackgroundDrawable(new ColorDrawable(0x00000000));
            window.setDimAmount(0.28f);
            window.setGravity(Gravity.BOTTOM | Gravity.CENTER_HORIZONTAL);
            window.setLayout(width, -2);
        }
    }

    private TextView definitionText(String text) {
        TextView definition = ui.text(text, 18, INK, false);
        definition.setLineSpacing(ui.dp(4), 1);
        return definition;
    }

    private void playSpeech(String text, String language) {
        OfflineSpeech player;
        if (language.equals("zh") && !mandarinEngine.isEmpty()) {
            if (speech != null) speech.stop();
            if (mandarinSpeech == null) mandarinSpeech = new OfflineSpeech(this, mandarinEngine);
            player = mandarinSpeech;
        } else {
            if (mandarinSpeech != null) mandarinSpeech.stop();
            if (speech == null) speech = OfflineSpeech.systemReader(this, mandarinEngine);
            player = speech;
        }
        String error = player.play(text, language, this::notifyUser);
        if (!error.isEmpty()) notifyUser(error);
    }

    private void stopSpeech() {
        if (speech != null) speech.stop();
        if (mandarinSpeech != null) mandarinSpeech.stop();
    }

    private boolean isCurrent(long id) {
        return !isDestroyed() && currentPage == Page.PHOTO && request == id;
    }

    private LinearLayout page(Page type) {
        currentPage = type;
        backToHome.setEnabled(true);
        root.removeAllViews();
        LinearLayout column = ui.column();
        column.setPadding(ui.dp(22), ui.dp(12), ui.dp(22), ui.dp(12));
        root.addView(column, new FrameLayout.LayoutParams(-1, -1));
        return column;
    }

    private LinearLayout scrollPage(Page type, int maxWidth) {
        currentPage = type;
        backToHome.setEnabled(type != Page.HOME);
        root.removeAllViews();
        ScrollView scroll = new ScrollView(this);
        scroll.setFillViewport(true);
        LinearLayout content = new LinearLayout(this) {
            @Override protected void onMeasure(int width, int height) {
                int constrained = Math.min(MeasureSpec.getSize(width), ui.dp(maxWidth));
                super.onMeasure(MeasureSpec.makeMeasureSpec(constrained, MeasureSpec.EXACTLY), height);
            }
        };
        content.setOrientation(LinearLayout.VERTICAL);
        content.setPadding(ui.dp(23), ui.dp(12), ui.dp(23), ui.dp(16));
        scroll.addView(content, new FrameLayout.LayoutParams(-1, -2, Gravity.TOP | Gravity.CENTER_HORIZONTAL));
        root.addView(scroll, new FrameLayout.LayoutParams(-1, -1));
        return content;
    }

    private View header(String label, Runnable backAction) {
        LinearLayout row = ui.row();
        row.addView(ui.iconButton(BACK, "返回首页", backAction),
                new LinearLayout.LayoutParams(ui.dp(48), ui.dp(48)));
        TextView title = ui.text(label, 24, INK, true);
        LinearLayout.LayoutParams layout = new LinearLayout.LayoutParams(0, -2, 1);
        layout.leftMargin = ui.dp(13);
        row.addView(title, layout);
        return row;
    }

    private void add(LinearLayout layout, View view, int top) {
        LinearLayout.LayoutParams params = new LinearLayout.LayoutParams(-1, -2);
        params.topMargin = ui.dp(top);
        layout.addView(view, params);
    }

    private void notifyUser(String message) {
        if (!isDestroyed()) Toast.makeText(this, message, Toast.LENGTH_LONG).show();
    }

    private void openAttribution(String headword) {
        Uri source = new Uri.Builder().scheme("https").authority("zh.wiktionary.org")
                .appendPath("wiki").appendPath(headword).build();
        try {
            startActivity(new Intent(Intent.ACTION_VIEW, source));
        } catch (ActivityNotFoundException error) {
            notifyUser("来源为中文维基词典，采用 CC BY-SA 4.0。");
        }
    }

    @Override
    protected void onStop() {
        stopSpeech();
        super.onStop();
    }

    @Override
    protected void onDestroy() {
        if (strokeOrderDialog != null) strokeOrderDialog.dismiss();
        if (meaningDialog != null) meaningDialog.dismiss();
        if (speech != null) speech.close();
        if (mandarinSpeech != null) mandarinSpeech.close();
        recognizer.close();
        worker.execute(() -> {
            dictionaries.close();
            characterStudy.close();
        });
        worker.shutdown();
        super.onDestroy();
    }
}
