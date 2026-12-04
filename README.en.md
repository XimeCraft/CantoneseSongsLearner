<p align="center">
  <img src="docs/icon.png" width="128" alt="Learning Cantonese">
</p>

<h1 align="center">Learning Cantonese · 粤语歌学习</h1>

<p align="center">
  <b>Learn Jyutping with the Cantonese songs you love.</b><br>
  Type the Jyutping of each lyric line, let your mistakes build a word book, then review them with spaced-repetition flashcards.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.1%20beta-B26A00" alt="1.1 beta">
  <img src="https://img.shields.io/github/downloads/XimeCraft/CantoneseSongsLearner/total?label=downloads" alt="Downloads">
  <img src="https://img.shields.io/badge/macOS-10.15%2B%20·%20Apple%20Silicon%20%26%20Intel-333333?logo=apple&logoColor=white" alt="macOS 10.15+, Apple Silicon and Intel">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12">
</p>

<p align="center"><a href="README.md">中文</a> · English</p>

## Two versions, pick one

| Version | What it is | Download |
|---|---|---|
| **1.0 stable**<br>[manual](https://github.com/XimeCraft/CantoneseSongsLearner/blob/main/README.en.md) | Type the Jyutping of the lyrics, collect your mistakes in a word book and review them with flashcards. English interface. | **[Apple Silicon](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese.dmg)** (37&nbsp;MB)<br>**[Intel](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese-Intel.dmg)** (51&nbsp;MB) |
| **1.1 beta**<br>manual: this page | Everything in 1.0, plus pronunciation practice (record yourself singing or reading a line, and characters whose initial or final may be off are marked) and a Chinese interface. | **[Apple Silicon](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.1/LearningCantonese.dmg)** (626&nbsp;MB)<br>no Intel version yet |

1.1 is larger because it contains the speech models that check your pronunciation. On your Mac both versions are the same app: the one installed last replaces the other, and your word book and practice records are kept.

![Practice page: type the Jyutping of a lyric line, wrong syllables show the answer in green](docs/screenshots/practice.png)

> **Known issues of 1.1**
> - **Many false alarms**, above all with singing and backing music: even the original recording of a song gets characters marked. The models have been validated on speech only, not on singing, so treat the result as a hint.
> - The Pronunciation page needs Apple silicon and macOS 13.4 or later.

## Why learn with songs

- **The melody is already in your head.** You can hum these songs already. What's missing is matching each character to its sound and spelling. Typing Jyutping along with the lyrics makes that stick, and it never gets boring.
- **Instant feedback.** Press Enter after each line and every wrong or missing syllable is shown with the correct reading in green.
- **Mistakes collect themselves.** Every character you get wrong goes into the word book with the song it came from and how often you missed it. Filter by initial, final or tone to work on your weak spots.
- **Review on a schedule.** Flashcards use Leitner boxes to space out reviews. The home page tells you how many words are due today.
- **58 classic Cantonese songs built in**, plus an index of 7,000+ songs you can search and download lyrics from.
- **Your data stays on your Mac.** No account, no sync, and recordings are checked on the Mac itself.
- **English and Chinese interface.** It starts in the system's language and can be changed in Settings at any time. Light and dark mode follow the system too.

## Before you start

The app uses **Jyutping**, the Cantonese romanisation scheme of the Linguistic Society of Hong Kong. While practising you type only the initial and final, never the tone (粤 → `jyut`). If Jyutping is new to you, spend 20 minutes on an introduction first:

- YouTube: https://www.youtube.com/watch?v=y0D7j03GWXc&t=14s
- Bilibili (if YouTube is unavailable): https://www.bilibili.com/video/BV1kU4y1r7qR/

Two handy references: the [Jyutping chart at jyutping.org](https://jyutping.org/) for initials and finals, and the [words.hk dictionary](https://words.hk/) for readings and meanings.

## Install

Pick the download for your Mac's chip (Apple menu → About This Mac, look at "Chip" or "Processor"):

| Your Mac | Download |
|---|---|
| Apple silicon (M1, M2, M3, M4…) | **[LearningCantonese.dmg](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.1/LearningCantonese.dmg)** |
| Intel (the Processor line says Intel), macOS 10.15 or later | No Intel version of 1.1 yet, use 1.0: **[LearningCantonese-Intel.dmg](https://github.com/XimeCraft/CantoneseSongsLearner/releases/download/v1.0/LearningCantonese-Intel.dmg)** |

1. Open the DMG and drag Learning Cantonese to Applications.
2. Open the app. It isn't notarised by Apple, so macOS blocks it: click "Done" (not "Move to Trash").
3. Go to System Settings → Privacy & Security, scroll to Security, click "Open Anyway" next to Learning Cantonese and enter your password. It opens normally from then on.

Or do it in one line in Terminal:

```bash
xattr -dr com.apple.quarantine "/Applications/Learning Cantonese.app"
```

## Three minutes to get going

1. Open the app, click **Select Songs** and double-click a song you can sing.
2. Read the lyric line and type the Jyutping of each character, separated by spaces, without tones. Press **Enter**.
3. Correct syllables stay white; wrong or missing ones show the correct reading in green. Press **Enter** again for the next line.
4. At the end of the song (or any time), click **Review in Word Book** to see what you missed, then **Flashcards** to drill them straight away.
5. From then on, the home page shows how many words are due each day. Click **Flashcards** to review, or use the buttons under **Continue** to pick up the last song where you left off.

## Manual

### Home

![Home: statistics, the last song with its two modes, and the three sections](docs/screenshots/home.png)

- Three numbers: songs, words in the word book, and words due for review today.
- **Continue** shows the song you practised last. Its two buttons choose the mode, and each goes on at the line you stopped on: **Dictation** to type the Jyutping, **Pronunciation** to practise saying it. Under each button is the line you reached and how long ago that was.
- **Settings** changes the language, the keys for recording and listening, and how to record.
- The **Main** menu in the menu bar jumps to any page.

### Select Songs

![Select Songs: sessions, completion and error rate for every song](docs/screenshots/songs.png)

- One row per song: how often you practised it, how many lines you completed, your error rate and when you last practised.
- **Search box**: filters the local songs by name.
- **Search Online**: type the full song name in the search box, then click this button to look it up in the built-in index of 7,000+ Cantonese songs (Eason Chan, Leslie Cheung, Miriam Yeung, Hacken Lee and many more). Songs with the same title list each singer; pick one and click **Download Lyric**. The lyrics (from feitsui.com, 翡翠粤语歌词网) appear in the list as soon as they're downloaded.
- **Dictation** (or double-click / Enter) starts typing the Jyutping; **Pronunciation** practises saying it; **Show Lyrics** shows the whole song with Jyutping; **Delete Song** removes the song and its statistics.

Table controls (the word book works the same way):

| Action | Effect |
|---|---|
| Click a header | Sort by that column; click again to reverse |
| Shift + click a header | Add a secondary sort level |
| Right-click a header | Filter by value (multi-select, searchable) |
| Drag a header border | Resize the column |
| Reset View | Back to the default sort, filters and widths |

### Dictation

![Practice: progress bar, current line, input box and the checked result](docs/screenshots/practice.png)

- **Dictation / Pronunciation** at the top left switches between the two modes of the same song. Each keeps its own line.
- The top shows the song's progress bar and statistics: lines completed, error rate, number of sessions.
- **Input rules**: one Jyutping syllable per character, separated by spaces, **no tones**, any case. Characters with several readings (written `sang1/saang1` in the lyrics) accept either one.
- **Enter** checks the line. In the result, white syllables are correct and green ones are the correct reading of what you got wrong or left out.
- **Enter again** moves to the next line. With the input box empty, **← →** jump between lines. Your position is saved, so Continue on the home page brings you back.
- Every wrong character goes into the word book and its mistake count goes up. If it had already climbed to a high flashcard level, it drops back to level 1 and is due today.
- The words missed in this session are listed below. **Review in Word Book (n)** opens a word book view with just those words, from where you can start flashcards.
- Reaching the last line shows 🎉; **Back to line 1** starts the song over.

### Lyrics

![Lyrics: Jyutping above every character, word book characters in green](docs/screenshots/lyrics.png)

- Jyutping with tones above every character; **Show tones** switches the tone numbers off.
- **Green** syllables are characters in your word book (ones you got wrong before), so you revisit them as you read.
- **Dictation** and **Pronunciation** start practising this song.

### Word Book

![Word Book: Jyutping, initial, final, tone, mistakes, songs and flashcard level](docs/screenshots/wordbook.png)

- One row per missed character: Jyutping (tones taken from the lyrics), initial (声母), final (韵母), tone (声调), mistake count, which songs it was missed in and how often, flashcard level (●●○○○) and the next review date.
- The dropdown at the top left limits the table to the words missed in one song, most missed first. **Flashcards** then reviews only those.
- Right-click filtering is handy here: show only characters with the final `eoi`, or everything in tone 6, and drill them together.
- **Highlight** marks a word as important (it comes up first in flashcards); **Delete** removes the selected word; **Clear** empties the whole word book.
- Opening the word book from Review in Word Book after a song shows the "missed this time" view, with an extra **This time** column:

![Missed this time: the word book view after practising a song](docs/screenshots/session.png)

### Flashcards

![Flashcards: a character, your answer and the reading with tones](docs/screenshots/flashcards.png)

- A character is shown; type its Jyutping (no tones) and press **Enter**. A correct answer shows the reading with tones.
- Enter on an empty box, or **Don't know**, reveals the answer (counted as wrong).
- Once you have answered, the card shows a lyric phrase with the character. You can listen to the character or the whole phrase and record yourself to have it checked (see Pronunciation below). This is extra practice: it changes neither the level nor the pronunciation word book.
- Up to 20 cards per round, only words due today, with highlighted words and low levels first. A card you get wrong comes back later in the same round until you get it right.
- The end of a round shows your first-try accuracy and the words to review again; **Next round** continues.
- When nothing is due, the page shows the next review date, and **Review all words anyway** lets you go through everything.

![Round finished: first-try accuracy and the words to review again](docs/screenshots/flashcards-done.png)

**How is the schedule worked out?** With Leitner boxes: each word has a level from 1 to 5. A correct answer moves it up one level, and the next review comes 1, 2, 4, 7 or 15 days later. A wrong answer sends it back to level 1, due today. Only the first answer in a round counts. Getting the character wrong again in a song also sends it back to level 1.

### Pronunciation

Click **Pronunciation** on the song table or the lyrics page. Press **Space** to start recording, sing or read the line, and press **Space** again to stop. Within about a second each character is marked (those that are certainly right turn green first, the others follow):

- **Red**: the initial or final sounded different, with what was heard below. **Amber**: a lazy sound (n/l, dropped ng and so on). Tones are not checked.
- **Hear it**: **Listen** (↑) reads the line with the Cantonese voice built into macOS. **Speed** has four steps: 1 slowest, 2 slow, 3 normal, 4 fast. The number keys 1–4 change to that speed and read the line at once. Characters with several readings follow the jyutping of the lyrics. The voice reads, it doesn't sing.
- **Hear yourself**: after a check, **My recording** (↓) plays what you recorded. When a character is marked, compare the two to tell a real mistake from a false alarm.
- **Settings** (also at the top right of the home page) changes the keys for recording, listening, the whole phrase and your own recording, and how to record: **Press twice** to start and stop, or **Hold** the key while you speak and let go to check.
- Recordings are checked on your Mac, not saved and not uploaded.
- Marked characters go to a **pronunciation word book**, separate from the dictation one. Switch with **Dictation / Pronunciation** at the top left of the **Word Book** and **Flashcards** pages.
- **Pronunciation flashcards** need no typing: they show a character, its Jyutping and a phrase it was marked in. **Listen** (↑) reads just that character, **Whole phrase** (P) reads all of it. Press Space and read the character or the whole phrase; only that character is judged, more reliably when you read the phrase. Only the first recording of a card counts, and the levels work as in the dictation flashcards.

### Keyboard shortcuts

| Page | Key | Action |
|---|---|---|
| Dictation | Enter | Check; press again for the next line |
| Dictation | ← / → | Previous / next line (nothing typed, or the line already checked) |
| Pronunciation | Space (can be changed) | Start recording; press again to stop and check |
| Pronunciation | ← / → / Enter | Previous / next / next line |
| Pronunciation, all flashcards | ↑ / ↓ (can be changed) | Spoken example / your recording (again to stop) |
| All flashcards | P (can be changed) | Spoken example of the whole phrase (again to stop) |
| Pronunciation, all flashcards | 1–4 | Change to that speed and repeat the example heard last |
| Flashcards | Enter | Check; press again for the next card; empty input reveals the answer |
| Flashcards | ← / → | Previous / next card (moves the cursor while you type) |
| Pronunciation flashcards, dictation flashcards once answered | Space (can be changed) | Start recording; press again to stop and check |
| Pronunciation flashcards | ← / → / Enter | Previous / next / next card |
| Select Songs | Double-click / Enter | Start dictation |
| Tables | Click / Shift + click / right-click a header | Sort / multi-level sort / filter |
| Filter popup | Enter / Esc | Apply / close |

### Adding your own songs

Search Online needs the exact song title. For anything else, add the song by hand: create `<song name>.txt` in the songs folder with a line of Chinese lyrics followed by a line of Jyutping with tones (space-separated), alternating all the way down. Blank lines and lines containing `https` are ignored; alternative readings of a character are joined with `/`.

```
如果痴痴的等某日
jyu4 gwo2 ci1 ci1 dik1 dang2 mau5 jat6
终于可等到一生中最爱
zung1 jyu1 ho2 dang2 dou3 jat1 sang1/saang1 zung1 zeoi3 oi3
```

Where the songs folder is:

- App installed from the DMG: `~/Library/Application Support/Learning Cantonese/data/songs/`
- Running from source: `data/songs/` in the project

Reopen Select Songs and the song is there. Look up Jyutping at [words.hk](https://words.hk/) or [feitsui.com](https://www.feitsui.com/).

### Your data

Everything stays on your Mac. There is no account and nothing is uploaded:

| File | Contents |
|---|---|
| `data/songs/*.txt` | Lyrics |
| `data/new words.json` | Word book: character, Jyutping, mistake count, highlight flag |
| `data/progress.json` | Dictation: per-song practice statistics, each word's flashcard level and review date |
| `data/pronunciation.json` | Pronunciation: the line reached in each song, marked characters with their flashcard level and review date |
| `data/settings.json` | Language, keys, how to record, speed of the spoken examples |

The DMG app keeps them in `~/Library/Application Support/Learning Cantonese/`; running from source uses the project's `data/`. To back up, copy that folder. Updating the app keeps your data: bundled songs are only added when missing, so lyrics you edited are never overwritten. If something goes wrong, check the log at `~/Library/Logs/LearningCantonese.log`.

## FAQ

**macOS says the app is damaged or can't verify the developer.** The app isn't signed by Apple. Use "Open Anyway" in Privacy & Security as in step 3 of the install guide, or run `xattr -dr com.apple.quarantine "/Applications/Learning Cantonese.app"`.

**Does it run on an Intel Mac?** 1.0 does. Download the Intel DMG; it needs macOS 10.15 Catalina or later. The pronunciation check of 1.1 would take an estimated several seconds per line there and was never tried on a real Intel Mac, so there is no Intel version of 1.1 for now.

**Why is my answer wrong when I type the tone?** Practice and flashcards compare only initials and finals; leave the tone numbers out. The lyrics page and the check results show the readings with tones for reference.

**Search Online finds nothing.** It needs the full song title, without the singer. Songs missing from the index can be added by hand as described above.

**How do I start over?** Delete Song in Select Songs clears that song's records (bundled songs come back on the next launch, others can be downloaded again); Clear in the Word Book removes the word book and all flashcard progress.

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
