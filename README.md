# 字芽

字芽是给还不太识字的小朋友用的 Android 拍照认字工具。遇到绘本、课本或生活中的生字，家长可以帮忙拍照，让孩子自己点字看拼音、听读音，继续读下去。

**[下载 Android 安装包](https://github.com/wuyin1985/lazy_dict/releases/latest/download/ziya.apk)** · [查看发布记录](https://github.com/wuyin1985/lazy_dict/releases)

支持 Android 9 及以上版本。在安卓手机上下载并打开 `ziya.apk`，按系统提示安装。

## 使用流程

[![使用流程图。拍照或选图，轻点或滑动选字，点手写图标看笔顺，双击打开认字卡。](docs/usage-flow.svg)](docs/usage-flow.svg)

| 首页 | 选字预览 | 认字卡 |
| :---: | :---: | :---: |
| <a href="docs/screenshots/home.png"><img src="docs/screenshots/home.png" width="230" alt="字芽首页，可拍照、选照片或试用样例照片"></a> | <a href="docs/screenshots/selection.png"><img src="docs/screenshots/selection.png" width="230" alt="点选洋字后，预览显示拼音、笔顺编号、方向箭头和手写图标"></a> | <a href="docs/screenshots/character-card.png"><img src="docs/screenshots/character-card.png" width="230" alt="海字认字卡，展开三点水后显示带拼音的同偏旁例字"></a> |

1. **先拍一页。** 在首页点「拍照」，拍下绘本或课本上的文字。也可以点「选照片」，或点「试用样例照片」直接体验。
2. **点一个不认识的字。** 轻点或从文字开始滑动，就能看到当前汉字和拼音。有笔画数据的汉字用黑底白字标出笔顺，用白色箭头标出书写方向。点手写图标可放大并逐笔查看，标记较密的字直接从第一笔开始。选中英文单词时，会显示一条中文意思和它的拼音。提示栏会避开手指。按住空白处可拖动照片，也可以用双指缩放。
3. **查看释义。** 在照片上双击同一个字词，或在笔顺页点「查看释义」。英文和没有笔画数据的汉字可直接点放大镜。汉字认字卡会显示大字和拼音，点「听读音」可以听这个字。收录的常用字会显示一个熟悉的词。点带箭头的偏旁可展开意思相关的同偏旁字，每个例字上方也有拼音。英文释义页可点「听英文」听单词和中文意思。按住释义可以看逐字拼音，松手收起。

字芽识别一张照片里的中英文，中文释义以简体显示。识别和查词都在手机上离线完成。播放读音使用手机已安装的离线语音。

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
- 部件、笔画字形和书写轨迹来自 Make Me a Hanzi。部件数据按 LGPL 3.0 或更新版本授权，笔画字形和轨迹按 Arphic Public License 授权。熟悉的词语和同偏旁例字由本项目选编。 [Make Me a Hanzi 数据快照](https://github.com/skishore/makemeahanzi/tree/bddc96d41bef78427ed0e034e9f7e31d71fd1b92) · [授权文件](app/src/main/assets/licenses)
- 字义图标按统编小学语文教材的识字表和写字表选字。首批 50 张为原创插图。扩充批次使用原创绘图和 OpenMoji 17.0.0 素材，基于 OpenMoji 改编的图标按 CC BY-SA 4.0 授权。 [OpenMoji 素材](https://github.com/hfg-gmuend/openmoji/releases/tag/17.0.0) · [图标授权](app/src/main/assets/licenses/OpenMoji.txt)

更新词库时，安装 Python 的 `opencc-python-reimplemented==0.1.7`，用上游的 `ecdict.csv` 和 Kaikki「汉语」JSONL 重新生成内置数据库：

```powershell
python tools/build_dictionary.py ecdict.csv kaikki-zh.jsonl app/src/main/assets/dictionaries-v3.sqlite3
```

更新拼音表时，安装 Python 的 `pypinyin==0.55.0`，然后执行 `python tools/build_pinyin.py app/src/main/assets/pinyin.tsv`。

更新笔顺和认字卡字形时，先安装 Python 的 Shapely 2，将 Make Me a Hanzi 的 `dictionary.txt` 和 `graphics.txt` 保存到同一个目录。将下列命令中的 `hanzi-source` 换成该目录。脚本会计算编号和箭头的位置，生成供手机离线使用的数据。

```powershell
python tools/build_hanzi.py hanzi-source app/src/main/assets
```

更新字义图标时，安装 Python 的 `Pillow` 和 `resvg-py`，从 [OpenMoji 17.0.0](https://github.com/hfg-gmuend/openmoji/releases/tag/17.0.0) 下载彩色 SVG 压缩包。字表和配图数据在 `tools/hanzi_scenes/`。

```powershell
python tools/build_hanzi_icons.py app/src/main/assets/hanzi-icons --openmoji openmoji-svg-color.zip
```
