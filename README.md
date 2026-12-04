<p align="center">
  <img src="docs/icon.png" width="128" alt="Learning Cantonese">
</p>

<h1 align="center">Learning Cantonese · 粤语歌学习</h1>

<p align="center">
  <b>学会粤语歌词里每个字的发音。</b><br>
  录下你唱或读的一行歌词，马上看到哪个字的声母或韵母可能没读准。
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.1%20beta-B26A00" alt="1.1 测试版">
  <img src="https://img.shields.io/github/downloads/XimeCraft/CantoneseSongsLearner/total?label=downloads" alt="下载次数">
  <img src="https://img.shields.io/badge/macOS-13.4%2B%20·%20Apple%20Silicon-333333?logo=apple&logoColor=white" alt="macOS 13.4+，Apple 芯片">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12">
</p>

<p align="center">中文 · <a href="README.en.md">English</a></p>

这个应用只做一件事：帮你把粤语歌词的每个字读准。它不是粤语课程，不教词汇、语法和会话。

## 两个版本，选一个下载

**粤拼发音已经包含粤拼默写的全部功能，一般下载粤拼发音就够了。** 如果你不需要发音功能，又不想装这么大的应用，再选轻量的粤拼默写。

| 名称 | 版本 | 简介 | 下载 |
|---|---|---|---|
| **粤拼默写** | 1.0 稳定版<br>[查看手册](https://github.com/XimeCraft/CantoneseSongsLearner#readme) | 看着歌词打出每个字的粤拼，打错的字自动进生词本，按记忆曲线复习。英文界面。 | **[Apple 芯片](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese.dmg)**（39&nbsp;MB）<br>**[Intel 芯片](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese-Intel.dmg)**（54&nbsp;MB） |
| **粤拼发音** | 1.1 测试版<br>手册：本页 | 录下你唱或读的歌词，逐字评测声母和韵母，可以听示范、回放录音、复习易错字。包含粤拼默写，有中文界面。 | **[Apple 芯片](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.1/LearningCantonese.dmg)**（629&nbsp;MB）<br>暂无 Intel 版 |

粤拼发音的安装包大，是因为里面带了评测发音用的语音模型，安装后不需要再下载任何东西，没有网络也能用。两个版本在 Mac 上是同一个应用，后装的会替换先装的，生词本和练习记录会保留。

![练一行歌词的五步：听示范、录音、看颜色、听自己的录音、下一行](docs/screenshots/zh/practice.png)

## 安装

需要 Apple 芯片和 macOS 13.4 或更新的系统。

1. 下载 **[LearningCantonese.dmg](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.1/LearningCantonese.dmg)**，打开后把 Learning Cantonese 拖到 Applications。
2. 双击打开，macOS 会拦下，点“完成”（不要点“移到废纸篓”）。
3. 打开“系统设置 → 隐私与安全性”，拉到“安全性”，点“仍要打开”。以后就能正常打开了。
4. 界面是英文的话，点右上角的 **Settings**，选 **中文**。

## 1. 选一首歌

在首页点 **曲库**：

![选歌：搜歌名，点一首歌，点发音练习](docs/screenshots/zh/choose-song.png)

下次从首页接着练：

![首页：接着上次那一行练、选新歌、发音易错字、设置](docs/screenshots/zh/home.png)

## 2. 录音

![录音：按一下空格，变红后开口读，再按一下空格](docs/screenshots/zh/record.png)

第一次录音时，macOS 会问是否允许使用麦克风，点“允许”。录音只在本机评测，不保存，也不上传。

## 3. 看结果

![颜色的意思：绿色读对了，红色读错了，琥珀色是懒音，灰色数字是声调](docs/screenshots/zh/colours.png)

- 歌词上方是[粤拼](https://jyutping.org/)：开头是声母，后面是韵母，数字是声调。看不懂也能练，跟着示范读就行。
- **懒音**是母语者平时也常有的读法，改不改由你决定。
- 觉得自己读对了却被标红？把 **示范发音** 和 **录音回放** 对比着听。听起来一样，多半是误判。

## 4. 复习易错字

标红和标琥珀色的字会自动收进生词本：

![发音易错字：标记次数、主要问题、熟练度，以及进入记忆卡片的按钮](docs/screenshots/zh/marked.png)

点 **记忆卡片**，一个字一个字地练：

![记忆卡片：只评测卡片上的这个字，可以听单字、整句和自己的录音](docs/screenshots/zh/card.png)

读对升一级，过 1、2、4、7、15 天再出现；读错回到第 1 级，今天再来。每轮只有第一次录音算数，之后可以放心多练。

## 设置

![设置：切换语言、修改快捷键、选择点按或长按录音](docs/screenshots/zh/settings.png)

← → 切换上一行和下一行，是固定的，不能改。

## 让结果更准

发音练习还是测试版，**误判偏多**，结果请当作参考。

- 先读，再唱。语音模型只在说话的录音上验证过，唱歌更容易误判。
- 不要放伴奏或原唱，戴耳机练。
- 一次读完整一行。

## 粤拼默写

![粤拼默写：输入一行歌词的粤拼，错的字用绿色标出正确读音](docs/screenshots/zh/dictation.png)

看着歌词打出每个字的粤拼，打错的字进生词本。用法见 **[粤拼默写的手册](https://github.com/XimeCraft/CantoneseSongsLearner#readme)**，手册里的 Play Cantonese 就是这里的 **粤拼默写**。

## 常见问题

<details>
<summary>没有声音、打不开、数据放在哪里……</summary>

**提示“未检测到声音”？** 到“系统设置 → 隐私与安全性 → 麦克风”，打开 Learning Cantonese，再到“系统设置 → 声音”检查输入设备。

**提示没有粤语嗓音？** 在“系统设置 → 辅助功能 → 朗读内容 → 系统嗓音 → 管理嗓音”里添加香港粤语的嗓音（例如 Sinji）。

**找不到“仍要打开”，或提示“已损坏”？** 在终端里运行 `xattr -dr com.apple.quarantine "/Applications/Learning Cantonese.app"`。

**为什么不评测声调？** 唱歌时字的高低跟着旋律走，用的两个语音模型也不判断声调。

**有的行不能录音？** 含英文，或者字和粤拼对不上的行不能评测，但可以听示范。

**想练的歌搜不到？** 可以[自己添加](https://github.com/XimeCraft/CantoneseSongsLearner#添加自己的歌)。

**Intel Mac 能用吗？** 暂时不能，请用[粤拼默写 1.0](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese-Intel.dmg)。在 Intel 芯片上评测估计每行要好几秒，也没有在真机上试过。

**我的数据在哪里？** 都在本机的 `~/Library/Application Support/Learning Cantonese/`，没有账号，不上传。备份就是复制这个文件夹，升级会保留。出问题时的日志在 `~/Library/Logs/LearningCantonese.log`。

</details>

## 开发者

<details>
<summary>从源码运行、打包、工具脚本</summary>

需要 [uv](https://docs.astral.sh/uv/)。

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.txt
# uv 的独立 Python 在 venv 里找不到 Tcl/Tk，链接进去：
PY_LIB="$(.venv/bin/python -c 'import sys; print(sys.base_prefix)')/lib"
ln -s "$PY_LIB/tcl8.6" "$PY_LIB/tk8.6" .venv/lib/

.venv/bin/python app.py
```

仓库里没有语音模型（单个文件超过 GitHub 的 100 MB 上限）。从源码运行也想用发音评测的话，把 1.1 应用里的 `Learning Cantonese.app/Contents/Resources/models/pronunciation` 整个文件夹复制到 `data/models/`。

脚本：

| 命令 | 作用 |
|---|---|
| `./make_app.sh` | 在 `~/Applications` 生成 Learning Cantonese.app，直接运行本目录的 `app.py`：改代码即时生效，数据仍在 `data/` |
| `./make_dmg.sh` | 用 PyInstaller 打包成独立应用，生成 Apple 芯片版 `dist/LearningCantonese.dmg`（带歌词和 `data/models/pronunciation/` 里的语音模型，不带你的生词本和进度） |
| `./make_dmg.sh intel` | 在 Apple 芯片 Mac 上借助 Rosetta 打包 Intel 版 `dist/LearningCantonese-Intel.dmg`，最低支持 macOS 10.15。不带语音模型，不能评测发音 |
| `uv run --python 3.12 --with-requirements requirements.txt --with pyobjc-framework-Quartz tools/screenshots.py` | 重新生成 README 的图，包括上面的框、箭头和标注：英文在 `docs/screenshots/`，中文在 `docs/screenshots/zh/`。在 `data/` 的临时副本上运行，不会改动你的数据 |
| `uv run --with pillow --with numpy python tools/make_icon.py assets/icon.png assets` | 用 `assets/icon.png` 生成应用图标（icns / ico / jpg）和 `docs/icon.png` |
| `uv run --python 3.12 --with onnx --with numpy tools/shorten_whisper.py` | 改写 `data/models/pronunciation/` 里的拼音模型，让它只听录音的长度，不再固定听 30 秒，检查快一倍左右。从 WhisperPOC 重新导出模型后要再跑一次 |
| `.venv/bin/python tools/backfill_song_misses.py` | 一次性脚本：根据 git 历史把早期的错字归属到歌曲 |

发布新版本：

```bash
./make_dmg.sh
gh release create v1.1 dist/LearningCantonese.dmg --prerelease --target v1.1-pronunciation --title "v1.1" --notes "更新说明"
```

1.1 要带 `--prerelease` 发布：main 分支的下载链接指向 latest，预发布版本不会成为 latest，那些链接就一直是 1.0。

项目结构：

```
app.py               界面：首页、曲库、粤拼默写、发音练习、歌词、生词本、记忆卡片、设置
language.py          界面文字的中文翻译
progress.py          练习统计和记忆卡片的 Leitner 状态（data/progress.json）
learnCantonese.py    读歌词、生词本读写、在线下载歌词
jyutping.py          粤拼声母 / 韵母拆分，按 LSHK 表顺序排序
theme.py             深浅色配色、字体、按钮
utils.py             窗口居中、菜单栏
speech/              发音评测：录音、两个语音模型（onnxruntime）、逐字判定、记录；示范发音（macOS 自带语音）
packaged_app.py      DMG 版入口：把数据目录指向 ~/Library/Application Support，从应用内部读语音模型
data/songs/*.txt     歌词（中文 + 带声调粤拼）
data/songs info.csv  在线搜索用的歌名索引
```

</details>

## 语音模型的来源

发音评测用到两个别人训练的模型，许可证都是 Apache License 2.0：

- [ctl/wav2vec2-large-xlsr-cantonese](https://huggingface.co/ctl/wav2vec2-large-xlsr-cantonese)
- [AlienKevin/whisper-small-jyutping-without-tones-all](https://huggingface.co/AlienKevin/whisper-small-jyutping-without-tones-all)

本项目把它们转换成 ONNX 并量化成 int8，没有再训练。详细说明和许可证全文在 [docs/licenses](docs/licenses)。
