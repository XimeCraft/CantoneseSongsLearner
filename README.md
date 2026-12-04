<p align="center">
  <img src="docs/icon.png" width="128" alt="Learning Cantonese">
</p>

<h1 align="center">Learning Cantonese · 粤语歌学习</h1>

<p align="center">
  <b>用你最爱的粤语歌练粤拼。</b><br>
  看着歌词一行行打出粤拼，打错的字自动进生词本，再用记忆卡片按记忆曲线复习。
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.1%20beta-B26A00" alt="1.1 测试版">
  <img src="https://img.shields.io/github/downloads/XimeCraft/CantoneseSongsLearner/total?label=downloads" alt="下载次数">
  <img src="https://img.shields.io/badge/macOS-10.15%2B%20·%20Apple%20Silicon%20%26%20Intel-333333?logo=apple&logoColor=white" alt="macOS 10.15+，Apple 芯片和 Intel">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12">
</p>

<p align="center">中文 · <a href="README.en.md">English</a></p>

## 两个版本，选一个下载

| 版本 | 简介 | 下载 |
|---|---|---|
| **1.0 稳定版**<br>[查看手册](https://github.com/XimeCraft/CantoneseSongsLearner#readme) | 看着歌词默写粤拼，打错的字自动进生词本，再用闪卡复习。英文界面。 | **[Apple 芯片](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese.dmg)**（37&nbsp;MB）<br>**[Intel 芯片](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese-Intel.dmg)**（51&nbsp;MB） |
| **1.1 测试版**<br>手册：本页 | 1.0 的全部功能，再加上发音练习（录下你唱或读的歌词，标出声母或韵母可能有误的字）和中文界面。 | **[Apple 芯片](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.1/LearningCantonese.dmg)**（626&nbsp;MB）<br>暂无 Intel 版 |

1.1 的安装包大，是因为里面带了评测发音用的语音模型。两个版本在 Mac 上是同一个应用，后装的会替换先装的，生词本和练习记录会保留。

![练习界面：输入一行歌词的粤拼，错的字用绿色标出正确读音](docs/screenshots/zh/practice.png)

> **1.1 的已知问题**
> - **误判偏多。** 唱歌、带伴奏的声音尤其明显，播放原唱也会有字被标错。语音模型只在说话的录音上验证过，没有验证过唱歌，结果只能参考。
> - 发音练习需要 Apple 芯片和 macOS 13.4 或更新的系统。

## 为什么用歌来学

- **旋律早就在脑子里。** 粤语歌你本来就会哼，缺的只是把每个字的读音和拼写对上号。跟着歌词打粤拼，记得牢，也不枯燥。
- **当场知道错在哪。** 每行歌词按回车检查，打错或漏打的字立刻用绿色标出正确读音。
- **错题自动沉淀。** 打错的字自动进生词本，记着它来自哪首歌、错过几次，还能按声母、韵母、声调筛选，专攻薄弱环节。
- **按记忆曲线复习。** 记忆卡片用 Leitner 盒子安排复习间隔，首页直接告诉你今天有多少字到期。
- **内置 58 首经典粤语歌**，还能在 7000 多首歌的索引里按歌名搜索、下载歌词。
- **数据只在你的 Mac 上。** 没有账号，不联网同步，录音也只在本机评测。
- **中文和英文界面。** 首次打开时跟随系统语言，可以随时在设置里切换。深浅色模式也跟随系统。

## 开始之前

本应用使用 **粤拼（Jyutping）**，香港语言学学会制定的粤语拼音方案。练习时只需要打声母和韵母，不用打声调（例如 粤 → `jyut`）。如果你还不了解粤拼，先花 20 分钟看一个入门视频：

- YouTube：https://www.youtube.com/watch?v=y0D7j03GWXc&t=14s
- Bilibili（无法访问 YouTube 时）：https://www.bilibili.com/video/BV1kU4y1r7qR/

顺手收藏两个工具：[粤拼方案表 jyutping.org](https://jyutping.org/) 查声母韵母，[粵典 words.hk](https://words.hk/) 查单字读音和释义。

## 安装

按你的 Mac 芯片选择下载（点屏幕左上角的苹果菜单 → 关于本机，看"芯片"或"处理器"一栏）：

| 你的 Mac | 下载 |
|---|---|
| Apple 芯片（M1、M2、M3、M4…） | **[LearningCantonese.dmg](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.1/LearningCantonese.dmg)** |
| Intel 芯片（处理器一栏写着 Intel），macOS 10.15 及以上 | 1.1 暂无 Intel 版，请下载 1.0：**[LearningCantonese-Intel.dmg](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese-Intel.dmg)** |

1. 打开 DMG，把 Learning Cantonese 拖到 Applications。
2. 双击打开。应用没有经过 Apple 公证，macOS 会拦下，点"完成"（不要点"移到废纸篓"）。
3. 打开"系统设置 → 隐私与安全性"，拉到"安全性"一栏，点 Learning Cantonese 旁边的"仍要打开"，输入开机密码。之后就能正常打开了。

也可以在终端里一行解决：

```bash
xattr -dr com.apple.quarantine "/Applications/Learning Cantonese.app"
```

## 三分钟上手

1. 打开应用，点 **曲库**，双击一首你会唱的歌。（界面是英文的话，点右上角的 **Settings**，选 **中文**。）
2. 看着歌词，把每个字的粤拼打出来，用空格隔开，不打声调，按 **Enter**。
3. 对的字正常显示，错的或漏打的字用绿色标出正确读音。再按 **Enter** 进入下一行。
4. 唱完整首（或随时），点 **在生词本中复习** 看这次错的字，再点 **记忆卡片** 马上复习一遍。
5. 之后每天打开应用，首页会显示今天有多少字待复习，点 **记忆卡片** 复习；**继续练习** 下面的按钮接着上次的歌练。

## 功能手册

### 首页

![首页：统计、上次的歌和两种练法、三个入口](docs/screenshots/zh/home.png)

- 三个数字：歌曲数、生词本字数、今日待复习的字数。
- **继续练习**：上次练的歌。下面两个按钮选练法，各自从停下的那一行继续：**粤拼默写** 打出粤拼，**发音练习** 练读音。按钮下面写着练到第几行、多久以前练的。
- **设置**：切换界面语言，修改录音和播放的快捷键，选择录音方式。
- 菜单栏的 **菜单** 可以随时跳到任意页面。

### 曲库

![曲库：每首歌的练习次数、完成度、错误率](docs/screenshots/zh/songs.png)

- 每首歌一行：练习次数、完成了多少行、错误率、最近练习时间。
- **搜索框**：按歌名过滤本地歌曲。
- **在线搜索**：在搜索框输入完整歌名再点这个按钮，会在内置的歌名索引（7000 多首粤语歌：陈奕迅、张国荣、杨千嬅、李克勤……）里查找。同名歌会列出不同歌手，选一个点 **下载歌词**，歌词（来自翡翠粤语歌词网）下载后直接出现在列表里。
- **粤拼默写**（或双击、Enter）打出粤拼；**发音练习** 练读音；**查看歌词** 看整首带粤拼的歌词；**删除歌曲** 删掉歌曲和它的练习记录。

表格操作（生词本的表格同样适用）：

| 操作 | 效果 |
|---|---|
| 单击表头 | 按这一列排序，再点切换升降序 |
| Shift + 单击表头 | 加一个次级排序 |
| 右键单击表头 | 按值筛选（可多选、可搜索） |
| 拖动表头边界 | 调整列宽 |
| 重置视图 | 恢复默认排序、筛选和列宽 |

### 粤拼默写

![粤拼默写：进度条、当前歌词、输入框和检查结果](docs/screenshots/zh/practice.png)

- 左上角的 **粤拼默写 / 发音练习** 在同一首歌的两种练法之间切换，各记各的行数。
- 顶部是这首歌的进度条和统计：完成行数、错误率、练习次数。
- **输入规则**：一个字一个粤拼，用空格隔开，**不打声调**，大小写不限。有多个读音的字（歌词里写成 `sang1/saang1`）打任意一个都算对。
- **Enter**：检查。结果行里白色的是打对的，绿色的是正确读音（你打错或漏掉的）。
- **再按 Enter**：下一行。输入框为空时按 **← →** 可以前后跳行。进度自动保存，下次从首页的 **继续练习** 接着练。
- 打错的字自动进生词本，错误次数 +1。如果这个字在记忆卡片里已经升到高等级，会被打回第 1 级、今天重新复习。
- 下方列出本次练习错过的字。**在生词本中复习** 打开只包含这些字的生词本视图，从那里可以直接开始记忆卡片。
- 到最后一行时会出现 **回到第 1 行**，可以从头再来一遍。

### 歌词

![歌词：每个字上方的粤拼，生词本里的字是绿色](docs/screenshots/zh/lyrics.png)

- 每个字上方是带声调的粤拼，**显示声调** 可以关掉声调。
- **绿色**的是生词本里的字（你以前错过的），看歌词时顺便再认一遍。
- **粤拼默写** 和 **发音练习** 直接开始练这首歌。

### 生词本

![生词本：粤拼、声母韵母声调、错误次数、来源歌曲、熟练度](docs/screenshots/zh/wordbook.png)

- 每个错过的字一行：粤拼（声调取自歌词）、声母、韵母、声调、错误次数、来源歌曲（在哪些歌里错过几次）、熟练度（●●○○○）、下次复习时间。
- 左上角的下拉框可以只看某一首歌里错的字，按错误次数排序。这时 **记忆卡片** 也只复习这些字。
- 右键筛选很好用：比如只看韵母是 `eoi` 的字，或者所有第 6 声的字，集中攻克。
- **标为重点** 的字在记忆卡片里优先出现；**删除** 删除选中的字；**清空** 清空整个生词本。
- 练完一首歌点 **在生词本中复习**，进入的是“本次答错”视图，多一列 **本次错误**（这次错了几遍）：

![本次答错：练完一首歌后的生词本视图](docs/screenshots/zh/session.png)

### 记忆卡片

![记忆卡片：一个字，输入粤拼，显示带声调的答案](docs/screenshots/zh/flashcards.png)

- 显示一个字，打它的粤拼（不打声调），**Enter** 检查。答对会显示带声调的读音。
- 输入为空时按 Enter，或点 **显示答案**，直接看答案（算答错）。
- 作答之后会显示带这个字的一句歌词，可以听单字或整句的示范，也可以录音评测（用法见下面的发音练习）。这只是额外的练习，不影响熟练度，也不记进发音易错字。
- 每轮最多 20 张，只出今天待复习的字，重点字和熟练度低的字排在前面。答错的字这一轮稍后会再出现，直到答对为止。
- 一轮结束显示首次正确率和需要再次复习的字，**下一轮** 继续。
- 没有待复习的字时会提示下次复习的日期，也可以点 **复习全部** 把所有字过一遍。

![一轮结束：首次正确率和需要再次复习的字](docs/screenshots/zh/flashcards-done.png)

**复习间隔是怎么算的？** 用的是 Leitner 盒子：每个字的熟练度有 1 到 5 级。答对升一级，下次复习分别在 1、2、4、7、15 天后；答错回到第 1 级，今天再来。一轮里只有第一次作答算数。在歌里再次打错也会把这个字打回第 1 级。

### 发音练习

在曲库或歌词页点 **发音练习**。按**空格**开始录音，唱出或读出这一行，再按**空格**结束，大约一秒内逐字标出结果（确定没问题的字先变绿，其余的随后标出）：

- **红色**：声母或韵母可能有误，下面一行是听到的读音。**琥珀色**：懒音（n/l 不分、ng 脱落等）。不评测声调。
- **示范发音**（↑）：用 macOS 自带的粤语嗓音读这一行。**语速** 有四档：1 最慢，2 慢，3 正常，4 快。按数字键 1–4 换到那一档并马上播放。多音字按歌词的粤拼读。它只会读，不会唱。
- **录音回放**（↓）：评测完可以回放刚才的录音。某个字被标红时，和示范对比着听，就知道是真的读错还是误判。
- **设置**（首页右上角也有）：可以改录音、示范发音、整句示范、录音回放这几个键，也可以选录音方式。**点按录音** 是按一下开始、再按一下结束；**长按录音** 是按住说话，松开就结束并评测。
- 录音只在本机评测，不保存，也不上传。
- 被标记的字收录为**发音易错字**，和粤拼默写的生词本分开。在 **生词本** 和 **记忆卡片** 页面左上角用 **粤拼默写 / 发音练习** 切换。
- **发音练习的记忆卡片**不用打字，直接显示一个字、它的粤拼和出错的那一小句。**示范发音**（↑）只读这个字，**整句示范**（P）读整句。按空格录音，读这个字或整句都行，只评测这个字；读整句判断更准。每张卡只有第一次录音算数，升降级规则和粤拼默写的卡片相同。

### 快捷键

| 页面 | 按键 | 作用 |
|---|---|---|
| 粤拼默写 | Enter | 检查；再按一次到下一行 |
| 粤拼默写 | ← / → | 上一行 / 下一行（没有输入，或者已经检查过时） |
| 发音练习 | 空格（可改） | 开始录音；再按一次结束并评测 |
| 发音练习 | ← / → / Enter | 上一行 / 下一行 / 下一行 |
| 发音练习、所有记忆卡片 | ↑ / ↓（可改） | 示范发音 / 录音回放（再按一次停止） |
| 所有记忆卡片 | P（可改） | 整句示范（再按一次停止） |
| 发音练习、所有记忆卡片 | 1–4 | 换到这一档语速，重播刚听的示范 |
| 粤拼默写的卡片 | Enter | 检查；再按一次到下一张；输入为空时显示答案 |
| 粤拼默写的卡片 | ← / → | 上一张 / 下一张（正在输入时移动光标） |
| 发音练习的卡片、粤拼默写的卡片作答后 | 空格（可改） | 开始录音；再按一次结束并评测 |
| 发音练习的卡片 | ← / → / Enter | 上一张 / 下一张 / 下一张 |
| 曲库 | 双击 / Enter | 开始粤拼默写 |
| 表格 | 单击 / Shift + 单击 / 右键单击表头 | 排序 / 多级排序 / 筛选 |
| 筛选弹窗 | Enter / Esc | 应用 / 关闭 |

### 添加自己的歌

在线搜索只能按完整歌名精确匹配。找不到的歌可以手动添加：在歌曲文件夹里新建 `歌名.txt`，一行中文歌词、一行对应的带声调粤拼（空格分开），交替写下去。空行和含 `https` 的行会被忽略，一个字有多个读音用 `/` 连起来。

```
如果痴痴的等某日
jyu4 gwo2 ci1 ci1 dik1 dang2 mau5 jat6
终于可等到一生中最爱
zung1 jyu1 ho2 dang2 dou3 jat1 sang1/saang1 zung1 zeoi3 oi3
```

歌曲文件夹的位置：

- DMG 安装的应用：`~/Library/Application Support/Learning Cantonese/data/songs/`
- 从源码运行：项目里的 `data/songs/`

保存后重新进入曲库就能看到。粤拼可以在 [粵典](https://words.hk/) 或 [翡翠粤语歌词网](https://www.feitsui.com/) 查。

### 你的数据

所有数据都在本机，没有账号，不上传：

| 文件 | 内容 |
|---|---|
| `data/songs/*.txt` | 歌词 |
| `data/new words.json` | 生词本：字、粤拼、错误次数、是否高亮 |
| `data/progress.json` | 粤拼默写：每首歌的练习统计，每个字的熟练度和复习日期 |
| `data/pronunciation.json` | 发音练习：每首歌练到哪一行，被标记的字、熟练度和复习日期 |
| `data/settings.json` | 界面语言、快捷键、录音方式、语速 |

DMG 版放在 `~/Library/Application Support/Learning Cantonese/`，源码运行放在项目的 `data/`。备份就是复制这个文件夹。升级到新版本时数据会保留，内置歌曲只在缺失时才补上，不会覆盖你改过的歌词。出问题时可以看日志 `~/Library/Logs/LearningCantonese.log`。

## 常见问题

**打开时提示"已损坏，无法打开"或"无法验证开发者"？** 应用没有 Apple 签名。按安装第 3 步在"隐私与安全性"里点"仍要打开"，或者运行 `xattr -dr com.apple.quarantine "/Applications/Learning Cantonese.app"`。

**Intel Mac 能用吗？** 能用 1.0，下载 Intel 版 DMG 即可，需要 macOS 10.15 Catalina 或更新。1.1 的发音评测在 Intel 芯片上估计每行要好几秒，也没有在真机上试过，所以暂时没有 Intel 版。

**打了声调为什么算错？** 粤拼默写和记忆卡片都只比对声母和韵母，不要打数字声调。歌词页和检查结果里会显示带声调的读音供参考。

**在线搜索找不到歌？** 需要输入完整歌名（不含歌手）。索引里没有的歌可以按"添加自己的歌"手动加。

**想重新开始？** 曲库里的 **删除歌曲** 会清掉那首歌的记录（内置歌曲下次启动会自动恢复，其他歌可以重新下载）；生词本里的 **清空** 会清空生词本和卡片进度。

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
