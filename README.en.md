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
| **Jyutping Dictation** | 1.0 stable<br>[manual](https://github.com/XimeCraft/CantoneseSongsLearner/blob/main/README.en.md) | Type the Jyutping of each character in the lyrics, collect your mistakes in a word book and review them on a schedule. English interface. | **[Apple Silicon](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese.dmg)** (37&nbsp;MB)<br>**[Intel](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese-Intel.dmg)** (51&nbsp;MB) |
| **Jyutping Pronunciation** | 1.1 beta<br>manual: this page | Record yourself singing or reading the lyrics and have the initial and final of each character checked, with spoken examples, playback and review. Includes Jyutping Dictation. English and Chinese interface. | **[Apple Silicon](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.1/LearningCantonese.dmg)** (626&nbsp;MB)<br>no Intel version yet |

Jyutping Pronunciation is larger because it contains the speech models that check your pronunciation. Nothing else is downloaded after installing, and it works offline. On your Mac both versions are the same app: the one installed last replaces the other, and your word book and practice records are kept.

![Pronunciation: green characters are right, red ones have an initial or final that may be off, amber ones are lazy sounds, with what was heard below](docs/screenshots/pronunciation.png)

## Install

You need Apple silicon (M1 or later) and macOS 13.4 or later.

1. Download **[LearningCantonese.dmg](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.1/LearningCantonese.dmg)**, open it and drag Learning Cantonese to Applications.
2. Open the app. It isn't notarised by Apple, so macOS blocks it: click "Done" (not "Move to Trash").
3. Go to System Settings → Privacy & Security, scroll to Security, click "Open Anyway" next to Learning Cantonese and enter your password. It opens normally from then on.
4. The first time you record, macOS asks whether the app may use the microphone. Click "Allow".

Steps 2 and 3 also work as one line in Terminal:

```bash
xattr -dr com.apple.quarantine "/Applications/Learning Cantonese.app"
```

## Getting started

1. Click **Select Songs**, pick a song you can sing and click **Pronunciation**.
2. Click **Listen** to hear how the line is read.
3. Press **Space** to start recording, sing or read the line, and press **Space** again to stop. Within about a second every character has a colour.
4. If something is red, compare **My recording** with **Listen** and record again. If not, press **→** for the next line.

The syllables above the lyrics are **Jyutping**, the Cantonese romanisation of the Linguistic Society of Hong Kong. In 外 `ngoi6`, `ng` is the initial, `oi` the final and `6` the tone. You can practise without knowing it: just repeat the example. To learn more, there is a 20-minute introduction ([YouTube](https://www.youtube.com/watch?v=y0D7j03GWXc&t=14s), [Bilibili](https://www.bilibili.com/video/BV1kU4y1r7qR/)) and a [Jyutping chart](https://jyutping.org/).

## Pronunciation

There are three ways in: select a song in the song table and click **Pronunciation**, use the button at the top right of the lyrics page, or click **Pronunciation** under **Continue** on the home page, which goes on at the line you stopped on.

### Listen to the example

- **Listen** (↑) reads the line with the Cantonese voice built into macOS. Press it again to stop.
- **Speed** has four steps: **1** slowest, **2** slow, **3** normal, **4** fast. Click a number or press it on the keyboard to change to that speed and hear the example again. Your choice is remembered.
- Characters with several readings follow the Jyutping of the lyrics.
- The voice reads, it doesn't sing.

### Record

There are two ways to record. Choose one in **Settings**:

| Way to record | How it works | Good for |
|---|---|---|
| **Press twice** (default) | Press once to start and again to stop and check | Long lines, hands free |
| **Hold** | Hold the key while you speak, let go to stop and check | Going quickly from line to line |

- The key and the record button on screen work in the same way.
- After pressing, the app shows "Starting microphone". Wait for the red **● Recording** before you begin, or the first characters are lost.
- The level bar moves with your voice. If it doesn't, no sound is coming in.
- A recording stops by itself after 28 seconds and is checked. Holding the key for less than half a second gives "Too short".
- **← →** during a recording changes the line and drops the recording.
- Recordings are checked on your Mac, not saved and not uploaded.

### Read the result

| Colour | Meaning |
|---|---|
| **Green** | Initial and final are right |
| **Red** | The initial or final may be off. Only the wrong part turns red, and below the character is what the app heard, or `—` when it did not hear the character |
| **Amber** | A lazy sound (懒音): n and l mixed up, a dropped initial ng, gw as g, -ng as -n and so on. Native speakers often talk like this, so these are marked separately and you decide whether to change them |
| **Grey number** | The tone, which is not checked |

Characters that are certainly right turn green first, the others follow.

In the picture above, 碰 `pung3` was read with a t, so the `p` is red with `tung` below it. 外 `ngoi6` lost its initial ng, which is a lazy sound.

### Play back and record again

- **My recording** (↓) plays what you just recorded; press it again to stop. Compare it with the example to tell a real mistake from a false alarm.
- To try again, just press the record key. The new result replaces the old one. Every check counts towards the number of checks of a character.

### Change the line and other buttons

- **← →** go to the previous or next line. The line you reached is saved.
- **Show jyutping**: untick it to hide the Jyutping and read from memory. It appears once the line has been checked.
- **Dictation / Pronunciation** switches between the two modes of the same song. Each keeps its own line.
- The characters **marked in this session** are listed at the bottom. **Pronunciation Book** next to them opens the book for this song.
- Lines with English words, or whose characters and Jyutping don't pair up, can't be checked, but you can listen to them.

## Pronunciation book

![Pronunciation book: times marked, main problem, songs, level and next review](docs/screenshots/pronunciation-book.png)

Characters marked red or amber are collected here, apart from the dictation word book. To open it, click **Word Book** on the home page and then **Pronunciation** at the top left.

- **Marked**: times marked / times checked. `2 / 2` means you read it twice and it was marked both times.
- **Mostly**: whether the initial (声母), the final (韵母) or not being heard was the usual problem.
- **Songs**: where it was marked and how often. The dropdown at the top left limits the table to one song.
- Click a header to sort, right-click it to filter, for example to see only characters with the initial `ng`.
- **Delete** removes the selected character, **Clear** removes them all. The dictation word book is not touched.

## Pronunciation flashcards

![Flashcard: a character, its Jyutping and the lyric it is in; only that character is judged](docs/screenshots/pronunciation-card.png)

Click **Flashcards** at the top right of the book. Each card is one marked character with the lyric phrase it appears in.

- **Listen** (↑) reads just the character, **Whole phrase** (P) reads the whole phrase. Changing the speed repeats the one you heard last.
- Record the character alone or the whole phrase: **only that character is judged**, and mistakes in the rest of the phrase don't matter. Reading the phrase gives a more reliable result.
- Up to 20 cards per round, only characters due today. **← →** go back and forth.
- Every character has a level from 1 to 5. A right answer moves it up one level, and the next review comes 1, 2, 4, 7 or 15 days later. A wrong one sends it back to level 1, due today. Lazy sounds count as right.
- Only the first recording of a character in a round changes its level, so you can repeat it freely afterwards.
- A character marked red in a song again also goes back to level 1.

## Settings

![Settings: language, keys and how to record](docs/screenshots/settings.png)

**Settings** is at the top right of the home page, the Pronunciation page and the flashcards, or press ⌘ + comma. Changes take effect at once and are saved.

- **Language · 语言**: English or Chinese interface.
- **Keys**: click a key on the right, then press the new one. Esc keeps the old key. Letters, Space, ↑ ↓, and the left and right Option and Shift keys all work. ← →, Enter, Tab, Control, Command and the numbers 1–4 have other uses and can't be chosen, and you are told when a key is already taken.
- **Recording**: press twice or hold, see "Record" above. Holding works well with a key of its own, such as the right Option key.

### Default keys

| Key | Action |
|---|---|
| Space | Record |
| ↑ | Listen |
| P | Whole phrase (flashcards) |
| ↓ | My recording |
| ← → | Previous / next line or card |

The first four can be changed in Settings.

## Getting better results

The pronunciation check is a beta with **many false alarms**, so treat the result as a hint. The speech models have been validated on speech only, not on singing. This helps:

- Read first, then sing. Reading is judged more reliably than singing.
- Don't play the backing track or the original; practise with headphones. Even the original recording gets characters marked.
- Read the whole line in one go instead of single characters.
- If a character keeps turning red, compare the example with your recording. If they sound the same, it is probably a false alarm.

## Jyutping dictation

![Dictation: type the Jyutping of a lyric line, wrong syllables show the answer in green](docs/screenshots/dictation.png)

This version also contains the dictation: type the Jyutping of each character while looking at the lyrics, and review your mistakes with the word book and flashcards. It works as in 1.0 and is described in the **[manual of Jyutping Dictation](https://github.com/XimeCraft/CantoneseSongsLearner/blob/main/README.en.md)**. The button called Play Cantonese there is **Dictation** here.

One thing is new: once you have answered a dictation flashcard, you can listen to it and record it as well. That is extra practice. It changes neither the level nor the pronunciation book.

## Songs

![Select Songs: sessions, completion and error rate for every song](docs/screenshots/songs.png)

58 Cantonese songs are built in. For others, type the full song name in the search box of the song table, click **Search Online**, pick the singer and click **Download Lyric** (an index of 7,000+ songs, with lyrics from feitsui.com). Songs that are not in the index can be [added by hand](https://github.com/XimeCraft/CantoneseSongsLearner/blob/main/README.en.md#adding-your-own-songs).

## Your data

Everything stays on your Mac. There is no account and nothing is uploaded:

| File | Contents |
|---|---|
| `data/pronunciation.json` | Pronunciation: the line reached in each song, marked characters, their levels and review dates |
| `data/new words.json`, `data/progress.json` | Dictation: word book, practice statistics, levels and review dates |
| `data/settings.json` | Language, keys, how to record, speed |
| `data/songs/*.txt` | Lyrics |

They are in `~/Library/Application Support/Learning Cantonese/`, or in the project's `data/` when running from source. To back up, copy that folder. Updating the app keeps your data.

## FAQ

**macOS says the app is damaged or can't verify the developer.** The app isn't signed by Apple. Use "Open Anyway" as in step 3 of the install guide.

**"No voice was recorded".** Turn on Learning Cantonese in System Settings → Privacy & Security → Microphone, then check the input device in System Settings → Sound.

**Listen says there is no Cantonese voice.** Add one for Hong Kong, such as Sinji, in System Settings → Accessibility → Spoken Content → System Voice → Manage Voices.

**Why are tones not checked?** In a song the pitch follows the melody, and the two speech models don't judge tones either. Only initials and finals are compared.

**Does it run on an Intel Mac?** Not yet. Use [Jyutping Dictation 1.0](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese-Intel.dmg). The check would take an estimated several seconds per line on Intel and was never tried on a real Intel Mac.

**Where is the log?** `~/Library/Logs/LearningCantonese.log`.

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
| `uv run --python 3.12 --with-requirements requirements.txt --with pyobjc-framework-Cocoa tools/screenshots.py` | Regenerates the README screenshots: the English interface in `docs/screenshots/`, the Chinese one in `docs/screenshots/zh/`. Runs on a temporary copy of `data/`, so your data is untouched |
| `uv run --with pillow python tools/make_icon.py assets` | Redraws the app icon (icns / ico / jpg) |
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
