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
| **粤拼默写** | 1.0 稳定版<br>[查看手册](https://github.com/XimeCraft/CantoneseSongsLearner#readme) | 看着歌词打出每个字的粤拼，打错的字自动进生词本，按记忆曲线复习。英文界面。 | **[Apple 芯片](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese.dmg)**（37&nbsp;MB）<br>**[Intel 芯片](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese-Intel.dmg)**（51&nbsp;MB） |
| **粤拼发音** | 1.1 测试版<br>手册：本页 | 录下你唱或读的歌词，逐字评测声母和韵母，可以听示范、回放录音、复习易错字。包含粤拼默写，有中文界面。 | **[Apple 芯片](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.1/LearningCantonese.dmg)**（626&nbsp;MB）<br>暂无 Intel 版 |

粤拼发音的安装包大，是因为里面带了评测发音用的语音模型，安装后不需要再下载任何东西，没有网络也能用。两个版本在 Mac 上是同一个应用，后装的会替换先装的，生词本和练习记录会保留。

![发音练习：绿色是读对的字，红色是声母或韵母可能有误的字，琥珀色是懒音，下方是听到的读音](docs/screenshots/zh/pronunciation.png)

## 安装

需要 Apple 芯片（M1 及以后）和 macOS 13.4 或更新的系统。

1. 下载 **[LearningCantonese.dmg](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.1/LearningCantonese.dmg)**，打开后把 Learning Cantonese 拖到 Applications。
2. 双击打开。应用没有经过 Apple 公证，macOS 会拦下，点“完成”（不要点“移到废纸篓”）。
3. 打开“系统设置 → 隐私与安全性”，拉到“安全性”一栏，点 Learning Cantonese 旁边的“仍要打开”，输入开机密码。之后就能正常打开了。
4. 第一次录音时 macOS 会询问是否允许使用麦克风，点“允许”。

第 2、3 步也可以在终端里一行解决：

```bash
xattr -dr com.apple.quarantine "/Applications/Learning Cantonese.app"
```

界面是英文的话，点首页右上角的 **Settings**，选 **中文**。

## 快速上手

1. 点 **曲库**，选一首你会唱的歌，点 **发音练习**。
2. 点 **示范发音**，听这一行怎么读。
3. 按**空格**开始录音，唱出或读出这一行，再按**空格**结束。大约一秒内每个字都会标上颜色。
4. 有红色的字，就点 **录音回放** 和示范对比，再录一次。没有问题就按 **→** 到下一行。

歌词上方标的是**粤拼（Jyutping）**，香港语言学学会制定的粤语拼音方案，例如 外 `ngoi6`：`ng` 是声母，`oi` 是韵母，`6` 是声调。看不懂也能练，跟着示范读就行。想了解的话，有 20 分钟的入门视频（[YouTube](https://www.youtube.com/watch?v=y0D7j03GWXc&t=14s)、[Bilibili](https://www.bilibili.com/video/BV1kU4y1r7qR/)）和[粤拼方案表](https://jyutping.org/)。

## 发音练习

有三个入口：曲库里选中一首歌点 **发音练习**；歌词页右上角；首页 **继续练习** 下面的 **发音练习**，会回到上次停下的那一行。

### 听示范

- **示范发音**（↑）用 macOS 自带的粤语嗓音读出这一行。再按一次停止。
- **语速** 有四档：**1** 最慢，**2** 慢，**3** 正常，**4** 快。点数字按钮或按键盘上的数字，会换到那一档并马上重播。选过的语速会记住。
- 有多个读音的字，按歌词上标的粤拼读。
- 示范只会读，不会唱。

### 录音

录音方式有两种，在 **设置** 里选：

| 录音方式 | 怎么录 | 适合 |
|---|---|---|
| **点按录音**（默认） | 按一下开始，再按一下结束并评测 | 歌词较长，想空出手 |
| **长按录音** | 按住说话，松开就结束并评测 | 一句一句快速练 |

- 用快捷键或者用鼠标点录音按钮都可以，两种方式的规则一样。
- 按下后先显示“正在启动麦克风”，等变成红色的 **● 正在录音** 再开口，否则开头的字会漏掉。
- 下面的音量条会跟着声音动。不动就说明没有收到声音。
- 一次最长录 28 秒，到时间会自动结束并评测。长按不到半秒会提示“录音过短”。
- 录到一半按 **← →** 换行，这次录音就作废。
- 录音只在本机评测，不保存，也不上传。

### 看结果

| 颜色 | 意思 |
|---|---|
| **绿色** | 声母和韵母都对 |
| **红色** | 声母或韵母可能有误。只有出错的那部分变红，字下面是应用听到的读音，`—` 表示没听到这个字 |
| **琥珀色** | 懒音：n/l 不分、ng 声母脱落、gw 读成 g、-ng 读成 -n 等。母语者平时也常这样读，所以单独标出来，改不改由你决定 |
| **灰色的数字** | 声调，不评测 |

确定没问题的字会先变绿，其余的随后标出。

上图的例子：碰 `pung3` 的声母读成了 t，所以 `p` 是红色，下面写着 `tung`；外 `ngoi6` 漏了声母 ng，是懒音。

### 回放和重录

- **录音回放**（↓）播放你刚才的录音，再按一次停止。和示范对比着听，就能分清是真的读错还是应用误判。
- 想重录就直接再按录音键，新的结果会替换旧的。每次评测都会计入这个字的评测次数。

### 换行和其他按钮

- **← →** 切换上一行、下一行。练到哪一行会自动保存。
- **显示粤拼**：取消勾选会藏起粤拼，先凭记忆读，评测后才显示。
- **粤拼默写 / 发音练习**：在同一首歌的两种练法之间切换，各记各的行数。
- 页面下方列出 **本次标记的字**，旁边的 **发音易错字** 打开这首歌的易错字表。
- 含英文或者字和粤拼对不上的行不能评测，但可以听示范。

## 发音易错字

![发音易错字：标记次数、主要问题、来源歌曲、熟练度和下次复习](docs/screenshots/zh/pronunciation-book.png)

被标成红色或琥珀色的字会自动收进这里，和粤拼默写的生词本分开。打开方法：首页点 **生词本**，再点左上角的 **发音练习**。

- **标记**：标记次数 / 评测次数。`2 / 2` 就是读了两次，两次都被标记。
- **主要问题**：多数时候错在声母、韵母，还是没有检测到。
- **来源歌曲**：在哪首歌里被标记过几次。左上角的下拉框可以只看一首歌。
- 单击表头排序，右键单击表头筛选，比如只看声母是 `ng` 的字。
- **删除** 去掉选中的字，**清空** 去掉全部。粤拼默写的生词本不受影响。

## 发音练习的记忆卡片

![记忆卡片：一个字、它的粤拼和所在的歌词，只评测这个字](docs/screenshots/zh/pronunciation-card.png)

在易错字表右上角点 **记忆卡片**。每张卡片是一个易错字，下面是它出现的那句歌词。

- **示范发音**（↑）只读这个字，**整句示范**（P）读整句歌词。换语速会重播刚听的那一个。
- 录音时读单字或读整句都可以，**只评测这个字**，同一句里别的字读错不影响结果。读整句判断更准。
- 每轮最多 20 张，只出今天待复习的字。**← →** 可以前后翻看。
- 每个字的熟练度有 1 到 5 级。读对升一级，下次复习分别在 1、2、4、7、15 天后；读错回到第 1 级，今天再来。懒音算读对。
- 一轮里每个字只有第一次录音影响熟练度，之后可以放心多录几次。
- 在歌里再次被标成红色的字，会回到第 1 级。

## 设置

![设置：语言、快捷键和录音方式](docs/screenshots/zh/settings.png)

首页、发音练习和记忆卡片页面的右上角都有 **设置**，也可以按 ⌘ + 逗号。改动马上生效，自动保存。

- **Language · 语言**：切换中文和英文界面。
- **快捷键**：单击右边的按键，再按下你想用的新键。按 Esc 保留原来的键。字母、空格、方向键 ↑ ↓、左右 Option 和左右 Shift 都可以用。← →、Enter、Tab、Control、Command 和数字 1–4 有别的用途，不能选；已经被占用的键会提示换一个。
- **录音方式**：点按录音或长按录音，区别见上面的“录音”。长按录音配合右 Option 这类单独的键比较顺手。

### 默认快捷键

| 按键 | 作用 |
|---|---|
| 空格 | 录音 |
| ↑ | 示范发音 |
| P | 整句示范（记忆卡片） |
| ↓ | 录音回放 |
| ← → | 上一行 / 下一行，上一张 / 下一张 |

前四个都可以在设置里改。

## 让结果更准

发音练习还是测试版，**误判偏多**，结果请当作参考。语音模型只在说话的录音上验证过，没有验证过唱歌。下面几点有帮助：

- 先读，再唱。读出来的判断比唱准。
- 不要放伴奏或原唱，戴耳机练。播放原唱让它评测，也会有字被标错。
- 一次读完整一行，不要拆成单字。
- 同一个字反复被标红，就听示范和回放对比。听起来一样，多半是误判。

## 粤拼默写

![粤拼默写：输入一行歌词的粤拼，错的字用绿色标出正确读音](docs/screenshots/zh/dictation.png)

这个版本也包含粤拼默写：看着歌词打出每个字的粤拼，打错的字进生词本，再用记忆卡片复习。用法和 1.0 一样，详细说明见 **[粤拼默写的手册](https://github.com/XimeCraft/CantoneseSongsLearner#readme)**。1.0 的手册用的是英文按钮名，对应关系如下：

| 1.0 手册里的名称 | 这个版本的中文界面 |
|---|---|
| Select Songs | 曲库 |
| Play Cantonese | 粤拼默写 |
| Word Book | 生词本 |
| Flashcards | 记忆卡片 |
| Show Lyrics | 查看歌词 |
| Search Online | 在线搜索 |

和 1.0 不同的地方：粤拼默写的记忆卡片在作答之后，也可以听示范和录音评测。这只是额外的练习，不影响熟练度，也不记进发音易错字。

## 歌曲

![曲库：每首歌的练习次数、完成度和错误率](docs/screenshots/zh/songs.png)

内置 58 首粤语歌。想练别的歌，在曲库的搜索框里输入完整歌名，点 **在线搜索**，选好歌手后点 **下载歌词**（7000 多首歌的索引，歌词来自翡翠粤语歌词网）。找不到的歌可以[自己添加](https://github.com/XimeCraft/CantoneseSongsLearner#添加自己的歌)。

## 你的数据

所有数据都在本机，没有账号，不上传：

| 文件 | 内容 |
|---|---|
| `data/pronunciation.json` | 发音练习：每首歌练到哪一行，易错字、熟练度和复习日期 |
| `data/new words.json`、`data/progress.json` | 粤拼默写：生词本、练习统计、熟练度和复习日期 |
| `data/settings.json` | 界面语言、快捷键、录音方式、语速 |
| `data/songs/*.txt` | 歌词 |

它们放在 `~/Library/Application Support/Learning Cantonese/`，从源码运行则是项目里的 `data/`。备份就是复制这个文件夹。升级会保留数据。

## 常见问题

**打开时提示“已损坏，无法打开”或“无法验证开发者”？** 应用没有 Apple 签名，按安装第 3 步点“仍要打开”。

**提示“未检测到声音”？** 到“系统设置 → 隐私与安全性 → 麦克风”，打开 Learning Cantonese，再到“系统设置 → 声音”检查输入设备。

**示范发音没有声音，提示没有粤语嗓音？** 在“系统设置 → 辅助功能 → 朗读内容 → 系统嗓音 → 管理嗓音”里添加香港粤语的嗓音（例如 Sinji）。

**为什么不评测声调？** 唱歌时字的高低跟着旋律走，用的两个语音模型也不判断声调，所以只看声母和韵母。

**Intel Mac 能用吗？** 粤拼发音暂时不能，请用[粤拼默写 1.0](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese-Intel.dmg)。在 Intel 芯片上评测估计每行要好几秒，也没有在真机上试过。

**出问题了怎么看日志？** `~/Library/Logs/LearningCantonese.log`。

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
| `uv run --python 3.12 --with-requirements requirements.txt --with pyobjc-framework-Cocoa tools/screenshots.py` | 重新生成 README 截图：英文界面在 `docs/screenshots/`，中文界面在 `docs/screenshots/zh/`。在 `data/` 的临时副本上运行，不会改动你的数据 |
| `uv run --with pillow python tools/make_icon.py assets` | 重绘应用图标（icns / ico / jpg） |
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
