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

    private record Utterance(String text, String language) {}

    private final Handler mainThread = new Handler(Looper.getMainLooper());
    private final TextToSpeech engine;
    private final ArrayDeque<Utterance> pending = new ArrayDeque<>();
    private boolean initializing = true;
    private boolean ready;
    private boolean closed;
    private int sequence;
    private String activeId;
    private String activeLanguage;
    private Consumer<String> onError;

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
                mainThread.post(() -> {
                    if (!id.equals(activeId)) return;
                    Log.d("ZiyaSpeech", "Offline playback finished (" + activeLanguage + ")");
                    activeId = null;
                    if (pending.isEmpty()) {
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

    String play(String text, String language, String chineseDefinition, Consumer<String> onError) {
        if (initializing) return "正在准备语音，请再点一次。";
        stop();
        this.onError = onError;
        if (language.equals("en")) enqueueTranslation(chineseDefinition);
        String error = speak(new Utterance(text, language));
        if (!error.isEmpty()) stop();
        return error;
    }

    private String speak(Utterance utterance) {
        String language = utterance.language();
        Voice voice = ready ? chooseVoice(engine.getVoices(), language) : null;
        if (voice == null) {
            return language.equals("zh") ? "请在系统设置中安装普通话离线语音。" : "请在系统设置中安装英语离线语音。";
        }
        activeId = "ziya-" + ++sequence;
        activeLanguage = language;
        if (engine.setVoice(voice) != TextToSpeech.SUCCESS
                || engine.speak(utterance.text(), TextToSpeech.QUEUE_FLUSH, null, activeId) == TextToSpeech.ERROR) {
            return PLAYBACK_ERROR;
        }
        return "";
    }

    private void enqueueTranslation(String definition) {
        List<String> senses = new ArrayList<>();
        for (String line : definition.split("\\r\\n|\\r|\\n")) {
            String sense = line.trim()
                    .replaceFirst("^(?:[a-zA-Z]{1,8}\\.\\s*|\\[[^\\]]+\\]\\s*|\\d+[.)、]\\s*)+", "")
                    .replaceFirst("[。；！？.!?;]+$", "")
                    .trim();
            if (sense.codePoints().anyMatch(PhotoText::isHan)) senses.add(sense);
        }
        String text = String.join("。", senses);
        int limit = TextToSpeech.getMaxSpeechInputLength();
        for (int start = 0; start < text.length(); ) {
            int end = Math.min(start + limit, text.length());
            if (end < text.length()) {
                int pause = text.lastIndexOf('。', end - 1);
                if (pause >= start + limit / 2) end = pause + 1;
                if (Character.isHighSurrogate(text.charAt(end - 1))) end--;
            }
            pending.addLast(new Utterance(text.substring(start, end), "zh"));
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
