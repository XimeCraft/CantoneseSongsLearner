<p align="center">
  <img src="docs/icon.png" width="128" alt="Learning Cantonese">
</p>

<h1 align="center">Learning Cantonese · 粤语歌学习</h1>

<p align="center">
  <b>Learn to pronounce every character of Cantonese song lyrics.</b><br>
  Record yourself singing or reading a line and see at once which initials or finals may be off.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.1%20beta-B26A00" alt="1.1 beta">
  <img src="https://img.shields.io/github/downloads/XimeCraft/CantoneseSongsLearner/total?label=downloads" alt="Downloads">
  <img src="https://img.shields.io/badge/macOS-13.4%2B%20·%20Apple%20Silicon-333333?logo=apple&logoColor=white" alt="macOS 13.4+, Apple Silicon">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12">
</p>

<p align="center"><a href="README.md">中文</a> · English</p>

This app does one thing: it helps you pronounce the lyrics of Cantonese songs. It is not a Cantonese course and teaches no vocabulary, grammar or conversation.

## Two versions, pick one

**Jyutping Pronunciation already contains everything in Jyutping Dictation, so it is the one to download for most people.** Take the small Jyutping Dictation if you don't need the pronunciation part and don't want such a large app.

| Name | Version | What it is | Download |
|---|---|---|---|
| **Jyutping Dictation** | 1.0 stable<br>[manual](https://github.com/XimeCraft/CantoneseSongsLearner/blob/main/README.en.md) | Type the Jyutping of each character in the lyrics, collect your mistakes in a word book and review them on a schedule. English interface. | **[Apple Silicon](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese.dmg)** (39&nbsp;MB)<br>**[Intel](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese-Intel.dmg)** (54&nbsp;MB) |
| **Jyutping Pronunciation** | 1.1 beta<br>manual: this page | Record yourself singing or reading the lyrics and have the initial and final of each character checked, with spoken examples, playback and review. Includes Jyutping Dictation. English and Chinese interface. | **[Apple Silicon](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.1/LearningCantonese.dmg)** (629&nbsp;MB)<br>no Intel version yet |

Jyutping Pronunciation is larger because it contains the speech models that check your pronunciation. Nothing else is downloaded after installing, and it works offline. On your Mac both versions are the same app: the one installed last replaces the other, and your word book and practice records are kept.

![Five steps for a line: listen, record, look at the colours, hear yourself, next line](docs/screenshots/practice.png)

## Install

You need Apple silicon and macOS 13.4 or later.

1. Download **[LearningCantonese.dmg](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.1/LearningCantonese.dmg)**, open it and drag Learning Cantonese to Applications.
2. Open the app. macOS blocks it: click "Done" (not "Move to Trash").
3. Go to System Settings → Privacy & Security, scroll to Security and click "Open Anyway". It opens normally from then on.

## 1. Choose a song

Click **Select Songs** on the home page:

![Choose a song: search, click a song, click Pronunciation](docs/screenshots/choose-song.png)

Next time, go on from the home page:

![Home: go on where you stopped, pick a new song, marked characters, settings](docs/screenshots/home.png)

## 2. Record

![Recording: press Space, start reading when it is red, press Space again](docs/screenshots/record.png)

The first time, macOS asks whether the app may use the microphone. Click "Allow". Recordings are checked on your Mac, not saved and not uploaded.

## 3. Read the result

![The colours: green is right, red is off, amber is a lazy sound, grey numbers are tones](docs/screenshots/colours.png)

- Above the lyrics is [Jyutping](https://jyutping.org/): first the initial, then the final, then the number of the tone. You can practise without knowing it, just repeat the example.
- **Lazy sounds** (懒音) are common among native speakers, so you decide whether to change them.
- Marked red although you think it was right? Compare **Listen** with **My recording**. If they sound the same, it is probably a false alarm.

## 4. Review the marked characters

Characters marked red or amber are collected in the word book:

![Marked characters: how often, the main problem, the level, and the button for the flashcards](docs/screenshots/marked.png)

Click **Flashcards** to practise them one by one:

![Flashcard: only its character is judged; listen to the character, the phrase or your recording](docs/screenshots/card.png)

A right answer moves the character up one level, and it comes back after 1, 2, 4, 7 or 15 days. A wrong one sends it back to level 1, due today. Only the first recording in a round counts, so repeat it as often as you like.

## Settings

![Settings: language, keys, and whether to press twice or hold](docs/screenshots/settings.png)

← → go to the previous and next line. These two can't be changed.

## Getting better results

The pronunciation check is a beta with **many false alarms**, so treat the result as a hint.

- Read first, then sing. The speech models have been validated on speech only, and singing gets more false alarms.
- Don't play the backing track or the original; practise with headphones.
- Read the whole line in one go.

## Jyutping dictation

![Dictation: type the Jyutping of a lyric line, wrong syllables show the answer in green](docs/screenshots/dictation.png)

Type the Jyutping of each character while looking at the lyrics, and your mistakes go into the word book. See the **[manual of Jyutping Dictation](https://github.com/XimeCraft/CantoneseSongsLearner/blob/main/README.en.md)**. The button called Play Cantonese there is **Dictation** here.

## FAQ

<details>
<summary>No sound, the app won't open, where the data is…</summary>

**"No voice was recorded".** Turn on Learning Cantonese in System Settings → Privacy & Security → Microphone, then check the input device in System Settings → Sound.

**There is no Cantonese voice.** Add one for Hong Kong, such as Sinji, in System Settings → Accessibility → Spoken Content → System Voice → Manage Voices.

**There is no "Open Anyway", or the app is "damaged".** Run `xattr -dr com.apple.quarantine "/Applications/Learning Cantonese.app"` in Terminal.

**Why are tones not checked?** In a song the pitch follows the melody, and the two speech models don't judge tones either.

**Some lines can't be recorded.** Lines with English words, or whose characters and Jyutping don't pair up, can't be checked, but you can listen to them.

**My song can't be found.** You can [add it by hand](https://github.com/XimeCraft/CantoneseSongsLearner/blob/main/README.en.md#adding-your-own-songs).

**Does it run on an Intel Mac?** Not yet. Use [Jyutping Dictation 1.0](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese-Intel.dmg). The check would take an estimated several seconds per line on Intel and was never tried on a real Intel Mac.

**Where is my data?** On your Mac in `~/Library/Application Support/Learning Cantonese/`. There is no account and nothing is uploaded. To back up, copy that folder; updating keeps it. The log is `~/Library/Logs/LearningCantonese.log`.

</details>

## Developers

<details>
<summary>Run from source, build, helper scripts</summary>

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.txt
# uv's standalone Python can't locate Tcl/Tk from inside a venv; link them in:
PY_LIB="$(.venv/bin/python -c 'import sys; print(sys.base_prefix)')/lib"
ln -s "$PY_LIB/tcl8.6" "$PY_LIB/tk8.6" .venv/lib/

.venv/bin/python app.py
```

The speech models are not in the repository (some files are over GitHub's 100 MB limit). To use the pronunciation check when running from source, copy the folder `Learning Cantonese.app/Contents/Resources/models/pronunciation` from the 1.1 app into `data/models/`.

Scripts:

| Command | What it does |
|---|---|
| `./make_app.sh` | Creates `~/Applications/Learning Cantonese.app`, which runs `app.py` from this folder: code changes take effect immediately and data stays in `data/` |
| `./make_dmg.sh` | Builds a standalone Apple silicon app with PyInstaller into `dist/LearningCantonese.dmg` (with the songs and the speech models from `data/models/pronunciation/`, never your word book or progress) |
| `./make_dmg.sh intel` | Builds the Intel version `dist/LearningCantonese-Intel.dmg` on an Apple silicon Mac through Rosetta; runs on macOS 10.15+. It has no speech models, so it can't check pronunciation |
| `uv run --python 3.12 --with-requirements requirements.txt --with pyobjc-framework-Quartz tools/screenshots.py` | Regenerates the pictures of the README with their boxes, arrows and notes: English in `docs/screenshots/`, Chinese in `docs/screenshots/zh/`. Runs on a temporary copy of `data/`, so your data is untouched |
| `uv run --with pillow --with numpy python tools/make_icon.py assets/icon.png assets` | Makes the app icon (icns / ico / jpg) and `docs/icon.png` from `assets/icon.png` |
| `uv run --python 3.12 --with onnx --with numpy tools/shorten_whisper.py` | Rewrites the Jyutping model in `data/models/pronunciation/` to listen to the length of the recording instead of always 30 seconds, which makes the check about twice as fast. Run it again after exporting the models from WhisperPOC |
| `.venv/bin/python tools/backfill_song_misses.py` | One-off: attributes early word book mistakes to songs from the git history |

Publishing a release:

```bash
./make_dmg.sh
gh release create v1.1 dist/LearningCantonese.dmg --prerelease --target v1.1-pronunciation --title "v1.1" --notes "What changed"
```

Publish 1.1 with `--prerelease`: the download links on main point at the latest release, and a pre-release never becomes the latest, so those links stay on 1.0.

Project layout:

```
app.py               UI: home, song table, dictation, pronunciation, lyrics, word book, flashcards, settings
language.py          Chinese texts of the interface
progress.py          Practice statistics and Leitner state for flashcards (data/progress.json)
learnCantonese.py    Reads lyrics, reads/writes the word book, downloads lyrics
jyutping.py          Splits Jyutping syllables into initial and final, LSHK table order
theme.py             Light/dark palette, fonts, buttons
utils.py             Window centering, menu bar
speech/              Pronunciation check: recording, two speech models (onnxruntime), per-character verdicts, history; spoken examples (macOS voice)
packaged_app.py      Entry point of the DMG app: points the data folder at ~/Library/Application Support, reads the speech models from inside the app
data/songs/*.txt     Lyrics (Chinese + Jyutping with tones)
data/songs info.csv  Song index used by Search Online
```

</details>

## Where the speech models come from

The pronunciation check uses two models trained by others, both under the Apache License 2.0:

- [ctl/wav2vec2-large-xlsr-cantonese](https://huggingface.co/ctl/wav2vec2-large-xlsr-cantonese)
- [AlienKevin/whisper-small-jyutping-without-tones-all](https://huggingface.co/AlienKevin/whisper-small-jyutping-without-tones-all)

This project converted them to ONNX and quantized them to int8, without any further training. Details and the full licence are in [docs/licenses](docs/licenses).
