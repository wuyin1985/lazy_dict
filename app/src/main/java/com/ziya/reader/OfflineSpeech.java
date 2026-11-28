package com.ziya.reader;

import android.content.Context;
import android.content.Intent;
import android.content.pm.ResolveInfo;
import android.os.Handler;
import android.os.Looper;
import android.provider.Settings;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;
import android.speech.tts.Voice;
import android.util.Log;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.List;
import java.util.Set;
import java.util.function.Consumer;

final class OfflineSpeech implements AutoCloseable {
    private static final String PLAYBACK_ERROR = "暂时无法播放，请检查系统的离线语音设置。";

    record EngineOption(String packageName, String label) {}

    private final Handler mainThread = new Handler(Looper.getMainLooper());
    private final TextToSpeech engine;
    private final ArrayDeque<String> pending = new ArrayDeque<>();
    private boolean initializing = true;
    private boolean ready;
    private boolean closed;
    private int sequence;
    private String activeId;
    private String activeLanguage;
    private Consumer<String> onError;
    private Runnable whenReady;

    OfflineSpeech(Context context, String enginePackage) {
        Context app = context.getApplicationContext();
        engine = new TextToSpeech(app, status -> mainThread.post(() -> initialized(status)),
                enginePackage);
    }

    static OfflineSpeech systemReader(Context context, String mandarinEngine) {
        String preferred = Settings.Secure.getString(context.getContentResolver(), "tts_default_synth");
        if (preferred == null || preferred.isEmpty()) {
            List<EngineOption> engines = installedEngines(context);
            preferred = engines.stream().map(EngineOption::packageName)
                    .filter(name -> !name.equals(mandarinEngine))
                    .findFirst().orElse(engines.isEmpty() ? null : engines.get(0).packageName());
        }
        return new OfflineSpeech(context, preferred);
    }

    static List<EngineOption> installedEngines(Context context) {
        var packageManager = context.getPackageManager();
        Intent service = new Intent(TextToSpeech.Engine.INTENT_ACTION_TTS_SERVICE);
        List<EngineOption> engines = new ArrayList<>();
        for (ResolveInfo candidate : packageManager.queryIntentServices(service, 0)) {
            if (candidate.serviceInfo == null) continue;
            String name = candidate.serviceInfo.packageName;
            if (engines.stream().anyMatch(engine -> engine.packageName().equals(name))) continue;
            String label = candidate.serviceInfo.applicationInfo.loadLabel(packageManager).toString();
            engines.add(new EngineOption(name, label));
        }
        return engines;
    }

    private void initialized(int status) {
        if (closed) return;
        ready = status == TextToSpeech.SUCCESS;
        initializing = false;
        if (ready) registerCallbacks();
        Runnable request = whenReady;
        whenReady = null;
        if (request != null) request.run();
    }

    private void registerCallbacks() {
        engine.setSpeechRate(0.88f);
        engine.setOnUtteranceProgressListener(new UtteranceProgressListener() {
            @Override public void onStart(String id) {}
            @Override public void onDone(String id) {
                mainThread.post(() -> {
                    if (!id.equals(activeId)) return;
                    activeId = null;
                    if (pending.isEmpty()) {
                        Log.d("ZiyaSpeech", "Offline playback finished (" + activeLanguage + ")");
                        onError = null;
                    } else {
                        String error = speak(pending.removeFirst());
                        if (!error.isEmpty()) failed(error);
                    }
                });
            }
            @Override public void onError(String id) {
                mainThread.post(() -> {
                    if (id.equals(activeId)) failed(PLAYBACK_ERROR);
                });
            }
        });
    }

    String play(String text, String language, Consumer<String> onError) {
        stop();
        if (text.isEmpty()) return "";
        if (initializing) {
            whenReady = () -> {
                String error = play(text, language, onError);
                if (!error.isEmpty()) onError.accept(error);
            };
            return "";
        }
        Voice voice = ready ? chooseVoice(engine.getVoices(), language) : null;
        if (voice == null) {
            return language.equals("zh") ? "请在系统设置中安装普通话离线语音。" : "请在系统设置中安装英语离线语音。";
        }
        if (engine.setVoice(voice) != TextToSpeech.SUCCESS) return PLAYBACK_ERROR;
        this.onError = onError;
        activeLanguage = language;
        enqueue(text);
        String error = speak(pending.removeFirst());
        if (!error.isEmpty()) stop();
        return error;
    }

    private String speak(String text) {
        activeId = "ziya-" + ++sequence;
        if (engine.speak(text, TextToSpeech.QUEUE_FLUSH, null, activeId) == TextToSpeech.ERROR) {
            return PLAYBACK_ERROR;
        }
        return "";
    }

    private void enqueue(String text) {
        int limit = TextToSpeech.getMaxSpeechInputLength();
        for (int start = 0; start < text.length(); ) {
            int end = Math.min(start + limit, text.length());
            if (end < text.length()) {
                int pause = text.lastIndexOf('。', end - 1);
                if (pause >= start + limit / 2) end = pause + 1;
                if (Character.isHighSurrogate(text.charAt(end - 1))) end--;
            }
            pending.addLast(text.substring(start, end));
            start = end;
        }
    }

    private void failed(String message) {
        Consumer<String> callback = onError;
        stop();
        if (callback != null) callback.accept(message);
    }

    private static Voice chooseVoice(Set<Voice> voices, String language) {
        if (voices == null) return null;
        Voice best = null;
        int bestScore = Integer.MIN_VALUE;
        for (Voice voice : voices) {
            String tongue = voice.getLocale().getLanguage();
            boolean matches = language.equals("zh")
                    ? tongue.equals("zh") || tongue.equals("cmn") || tongue.equals("zho")
                    : tongue.equals("en") || tongue.equals("eng");
            Set<String> features = voice.getFeatures();
            if (!matches || voice.isNetworkConnectionRequired()
                    || (features != null && features.contains(TextToSpeech.Engine.KEY_FEATURE_NOT_INSTALLED))) {
                continue;
            }
            String country = voice.getLocale().getCountry();
            int score = voice.getQuality() + (country.equals(language.equals("zh") ? "CN" : "US") ? 1000 : 0);
            if (score > bestScore) {
                best = voice;
                bestScore = score;
            }
        }
        return best;
    }

    void stop() {
        activeId = null;
        pending.clear();
        whenReady = null;
        onError = null;
        if (ready) engine.stop();
    }

    @Override
    public void close() {
        closed = true;
        stop();
        engine.shutdown();
    }
}
