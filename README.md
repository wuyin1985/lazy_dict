# 字芽

字芽是一个给孩子用的 Android 拍照字典。适用于 Android 9 及以上版本。

1. 点「拍照」打开相机，或点「选照片」从相册导入。首页也提供一张样例照片。
2. 轻点照片里的字，或按住滑动。顶部提示栏实时显示汉字和拼音，或英文单词、中文简注及简注的拼音。手指靠近提示栏时，提示栏移到底部。可以用双指放大照片。
3. 双击照片上的字或单词查看词条。按住一条释义时，拼音显示在每行对应的汉字上方，松手收起。英文词条的「听英文」读单词，汉字词条的「听读音」读汉字。

OCR 模型和内置词库都随应用安装。识别和查词在本机完成，应用没有网络权限。释义页显示简体中文，原始照片保留原样。

## 词典插件

首页右上角的「词典插件」可启停内置词库，也可导入本地 UTF-8 JSON 文件。导入的词库默认开启。查词时，同一语言的已启用词库按最近导入顺序优先匹配，然后查询内置词库。

```json
{
  "version": 1,
  "name": "我的汉字",
  "language": "zh",
  "entries": [
    {
      "word": "鯨",
      "reading": "jīng",
      "definition": "鯨魚是在海洋裡生活的哺乳動物。",
      "example": "藍鯨是世界上最大的動物。"
    }
  ]
}
```

`language` 为 `zh` 或 `en`。中文词库每条收录一个汉字，英文词库每条收录一个英文单词。`word` 和 `definition` 必填。`reading` 填拼音或音标，`example` 填例句，两项均可省略。单个文件最大 4 MB。

## 构建

用 Android Studio 打开项目，或用 JDK 17 及以上版本和 Android SDK 36 执行：

```powershell
.\gradlew.bat :app:assembleDebug :app:lintDebug
```

APK 路径为 `app/build/outputs/apk/debug/app-debug.apk`。运行时发音依赖系统语音引擎。设备没有对应语音时，可到「文字转语音」系统设置中安装离线语音，也可以安装并打开一次 [eSpeak NG](https://f-droid.org/packages/com.reecedunn.espeak/) 来初始化本地语音。

如需更自然的普通话，可另装 Sherpa‑ONNX 的 Kokoro 1.1 中英双语离线引擎。打开引擎，把 `Speaker ID` 设为 `3` 可试听中文女声 `zf_001`。然后在字芽首页打开「词典插件 → 普通话语音」，选择 `TTS Engine: Next-gen Kaldi`。英文使用系统语音引擎。 [声音样例](https://k2-fsa.github.io/sherpa/onnx/tts/all/Chinese-English/kokoro-multi-lang-v1_1.html) · [Android 引擎安装包](https://k2-fsa.github.io/sherpa/onnx/tts/apk-engine.html)

## 词库来源

- 中文释义主要来自中文维基词典贡献者。应用使用 Kaikki 的 2026-11-01 数据快照，提取单字、普通话拼音和释义，再整理并转为简体。改编的词库数据按 CC BY-SA 4.0 授权。释义页可打开原词条查看编辑记录。标为「字芽基础释义」的词条为本项目编写。 [中文维基词典](https://zh.wiktionary.org/) · [Kaikki 中文词库](https://kaikki.org/zhwiktionary/%E6%BC%A2%E8%AA%9E/index.html) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- 英文词库来自 ECDICT，采用 MIT 授权。 [ECDICT 快照](https://github.com/skywind3000/ECDICT/tree/39cfb9672c0906b63569e0453c2e6abfb9ab182a)
- 简繁字形映射来自 OpenCC，采用 Apache 2.0 授权。 [OpenCC](https://github.com/BYVoid/OpenCC)
- 拼音表来自 pypinyin 0.55.0 的字和词组数据，采用 MIT 授权。 [pypinyin](https://github.com/mozillazg/python-pinyin/tree/v0.55.0)

更新词库时，安装 Python 的 `opencc-python-reimplemented==0.1.7`，用上游的 `ecdict.csv` 和 Kaikki「汉语」JSONL 重新生成内置数据库：

```powershell
python tools/build_dictionary.py ecdict.csv kaikki-zh.jsonl app/src/main/assets/dictionaries-v3.sqlite3
```

更新拼音表时，安装 Python 的 `pypinyin==0.55.0`，然后执行 `python tools/build_pinyin.py app/src/main/assets/pinyin.tsv`。
