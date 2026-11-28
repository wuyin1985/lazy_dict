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

import java.util.Set;

final class OfflineSpeech implements AutoCloseable {
    private final Handler mainThread = new Handler(Looper.getMainLooper());
    private final TextToSpeech engine;
    private boolean initializing = true;
    private boolean ready;
    private boolean closed;
    private int sequence;
    private Runnable onError;

    OfflineSpeech(Context context) {
        Context app = context.getApplicationContext();
        engine = new TextToSpeech(app, status -> mainThread.post(() -> initialized(status)),
                preferredEngine(app));
    }

    private static String preferredEngine(Context context) {
        String preferred = Settings.Secure.getString(context.getContentResolver(), "tts_default_synth");
        if (preferred != null && !preferred.isEmpty()) return preferred;
        Intent service = new Intent(TextToSpeech.Engine.INTENT_ACTION_TTS_SERVICE);
        for (ResolveInfo candidate : context.getPackageManager().queryIntentServices(service, 0)) {
            if (candidate.serviceInfo != null) return candidate.serviceInfo.packageName;
        }
        return null;
    }

    private void initialized(int status) {
        if (closed) return;
        ready = status == TextToSpeech.SUCCESS;
        initializing = false;
        if (!ready) return;
        engine.setSpeechRate(0.88f);
        engine.setOnUtteranceProgressListener(new UtteranceProgressListener() {
            @Override public void onStart(String id) {}
            @Override public void onDone(String id) {
                Log.d("ZiyaSpeech", "Offline playback finished");
            }
            @Override public void onError(String id) {
                mainThread.post(() -> {
                    if (!closed && id.equals("ziya-" + sequence) && onError != null) onError.run();
                });
            }
        });
    }

    String play(String text, String language, Runnable onError) {
        if (initializing) return "正在准备语音，请再点一次。";
        Voice voice = ready ? chooseVoice(engine.getVoices(), language) : null;
        if (voice == null) {
            return language.equals("zh") ? "请在系统设置中安装普通话离线语音。" : "请在系统设置中安装英语离线语音。";
        }
        this.onError = onError;
        if (engine.setVoice(voice) != TextToSpeech.SUCCESS
                || engine.speak(text, TextToSpeech.QUEUE_FLUSH, null, "ziya-" + ++sequence) == TextToSpeech.ERROR) {
            return "暂时无法播放，请检查系统的离线语音设置。";
        }
        return "";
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
        sequence++;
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
