"""Render the README screenshots into docs/screenshots/, the Chinese ones into docs/screenshots/zh/
(run from the project folder).

    uv run --python 3.12 --with-requirements requirements.txt --with pyobjc-framework-Cocoa tools/screenshots.py

The app is driven through its pages inside this process and each page is rendered with AppKit,
so no screen-recording permission is needed. It works on a copy of data/ in a temporary folder:
your word book and practice progress are never touched. The screenshots follow the system's
light or dark appearance. Instead of a microphone the Mac's Cantonese voice reads the lyrics, with
some characters replaced by others, and the speech models judge that: they have to be in data/models/.
"""
import json
import os
import shutil
import sys
import tempfile
import time

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(PROJECT, 'docs', 'screenshots')
FOLDERS = {'en': '', 'zh': 'zh'}        # language of the interface -> folder in OUT
SONG = '一生中最爱'
TITLE = 'Learning Cantonese'
# (line of SONG, what is read for it): the marks on the screenshots come from the characters read wrong
READ_WRONG = [(0, '如果痴痴的等冒日'), (2, '谁介意你我这团情'), (3, '每每痛上了意爱不清楚未来')]
READ_WRONG_LATER = [(5, '每天要高单看海'), (6, '宁愿一身都不说话'), (7, '都不想讲假说话欺变你'), (8, '留意到你我这团情')]

# uv's standalone Python only finds the Tcl/Tk scripts next to the interpreter itself
_lib = os.path.join(sys.base_prefix, 'lib')
os.environ.setdefault('TCL_LIBRARY', os.path.join(_lib, 'tcl8.6'))
os.environ.setdefault('TK_LIBRARY', os.path.join(_lib, 'tk8.6'))

import numpy as np                                                       # noqa: E402
from tkinter import END                                                  # noqa: E402
from AppKit import NSApplication, NSBitmapImageRep, NSCalibratedRGBColorSpace   # noqa: E402
from Foundation import NSMakeSize                                        # noqa: E402

PNG = 4     # NSBitmapImageFileTypePNG


def ns_window(title=TITLE):
    for w in NSApplication.sharedApplication().windows():
        if w.title() == title and w.isVisible():
            return w
    raise RuntimeError(f'no visible window titled {title!r}')


def render(path, title=TITLE):
    """Draw the whole window (title bar included) into a PNG at 1x."""
    view = ns_window(title).contentView().superview()
    b = view.bounds()
    w, h = int(b.size.width), int(b.size.height)
    rep = NSBitmapImageRep.alloc().initWithBitmapDataPlanes_pixelsWide_pixelsHigh_bitsPerSample_samplesPerPixel_hasAlpha_isPlanar_colorSpaceName_bytesPerRow_bitsPerPixel_(
        None, w, h, 8, 4, True, False, NSCalibratedRGBColorSpace, 0, 0)
    rep.setSize_(NSMakeSize(w, h))
    view.cacheDisplayInRect_toBitmapImageRep_(b, rep)
    rep.representationUsingType_properties_(PNG, None).writeToFile_atomically_(path, True)


def main(language):
    out = os.path.join(OUT, FOLDERS[language])
    work = tempfile.mkdtemp(prefix='learning-cantonese-shots-')
    for name in ('data', 'assets'):
        shutil.copytree(os.path.join(PROJECT, name), os.path.join(work, name),
                        ignore=shutil.ignore_patterns('.DS_Store', 'new words copy.json', 'models', 'settings.json'))
    models = os.path.join(PROJECT, 'data', 'models')
    if os.path.exists(models):
        os.symlink(models, os.path.join(work, 'data', 'models'))
    os.chdir(work)
    with open('data/settings.json', 'w', encoding='utf-8') as f:
        json.dump({'language': language}, f)
    sys.path.insert(0, PROJECT)
    import app as A

    root = A.App()
    root.update()
    root.lift()
    root.focus_force()

    def settle(n=4):
        for _ in range(n):
            root.update_idletasks()
            root.update()
            time.sleep(0.2)

    settle()
    win = ns_window()
    if win.tabGroup() is not None and win.tabGroup().isTabBarVisible():     # "prefer tabs" setting
        win.toggleTabBar_(None)
        settle(8)

    os.makedirs(out, exist_ok=True)

    def shoot(name, title=TITLE):
        NSApplication.sharedApplication().activateIgnoringOtherApps_(True)     # active title bar
        settle()
        render(os.path.join(out, f'{name}.png'), title)
        print('wrote', os.path.relpath(os.path.join(out, f'{name}.png'), PROJECT))

    def read(text, check):
        """Let the Mac's voice read text and show the result of check(audio), as after a recording."""
        samples, rate = root.voice.say(text)
        times = np.arange(0, len(samples), rate / A.SAMPLE_RATE)
        audio = A.prepare(np.interp(times, np.arange(len(samples)), samples).astype(np.float32))
        root.page.on_checked(True, (audio, check(audio)))

    def read_line(line, text):
        p = root.page
        p.N = line
        root.history.set_position(SONG, line)
        p.show_line()
        read(text, lambda audio: root.checker.check(p.syllables, audio))

    # song table
    root.show(A.SongsPage)
    shoot('songs')

    # dictation: a few lines in, the current line checked with two mistakes
    root.show(A.PracticePage, song=SONG)
    p = root.page
    for text in ['jyu gwo ci ci dik dang mou jat',                        # 某 wrong
                 'zung jyu ho dang dou jat sang zung zeoi oi',
                 'seoi gaai ji nei ngo ze dyun cing']:
        p.e.delete(0, END)
        p.e.insert(0, text)
        p.check_lyrics()
        root.update()
        p.move(1)
    p.e.insert(0, 'mui mui pong soeng liu ji oi bat cing co mei loi')      # 碰, 外 wrong
    p.check_lyrics()
    shoot('dictation')

    # pronunciation: the line on screen with a wrong character and a lazy sound
    root.history.clear_chars()
    root.load_checker()
    root.show(A.SpeakPage, song=SONG)
    for line, text in READ_WRONG:
        read_line(line, text)
    shoot('pronunciation')

    # its word book and flashcards, after some more lines
    for line, text in READ_WRONG_LATER:
        read_line(line, text)
    root.show(A.SpeakBookPage)
    shoot('pronunciation-book')
    root.show(A.SpeakCardPage)
    p = root.page
    read(p.phrase_text(), lambda audio: root.checker.check_one(*p.target(), audio))
    shoot('pronunciation-card')

    root.show(A.SpeakPage, song=SONG)
    root.open_settings()
    dialog = next(w for w in root.winfo_children() if isinstance(w, A.SettingsDialog))
    shoot('settings', dialog.title())
    dialog.destroy()

    root.destroy()
    os.chdir(PROJECT)
    shutil.rmtree(work, ignore_errors=True)


if __name__ == '__main__':
    for language in FOLDERS:
        main(language)
