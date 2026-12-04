"""Make the pictures of the README: docs/screenshots/, the Chinese ones in docs/screenshots/zh/ (run from the
project folder).

    uv run --python 3.12 --with-requirements requirements.txt --with pyobjc-framework-Quartz tools/screenshots.py

The app is driven through its pages inside this process and each page is rendered with AppKit, so no
screen-recording permission is needed. Notes and arrows are placed from the positions of the widgets
(tools/figures.py). It works on a copy of data/ in a temporary folder: your word book and practice
progress are never touched. The pictures follow the system's light or dark appearance. Instead of a microphone the Mac's Cantonese voice reads the lyrics, with
some characters replaced by others, and the speech models judge that: they have to be in data/models/.
"""
import json
import os
import shutil
import sys
import tempfile
import time
import types

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(PROJECT, 'docs', 'screenshots')
FOLDERS = {'en': '', 'zh': 'zh'}        # language of the interface -> folder in OUT
SONG = '一生中最爱'
TITLE = 'Learning Cantonese'
WIDTH = 880
# (line of SONG, what is read for it): the marks on the screenshots come from the characters read wrong
READ_WRONG = [(0, '如果痴痴的等冒日'), (2, '谁介意你我这团情'), (3, '每每痛上了意爱不清楚未来')]
READ_WRONG_LATER = [(5, '每天要高单看海'), (8, '留意到你我这团情')]

# uv's standalone Python only finds the Tcl/Tk scripts next to the interpreter itself
_lib = os.path.join(sys.base_prefix, 'lib')
os.environ.setdefault('TCL_LIBRARY', os.path.join(_lib, 'tcl8.6'))
os.environ.setdefault('TK_LIBRARY', os.path.join(_lib, 'tk8.6'))

import numpy as np                                                       # noqa: E402
from tkinter import END                                                  # noqa: E402
from AppKit import NSApplication                                         # noqa: E402

from figures import Figure, around, capture, spot                        # noqa: E402


def ns_window(title=TITLE):
    for w in NSApplication.sharedApplication().windows():
        if w.title() == title and w.isVisible():
            return w
    raise RuntimeError(f'no visible window titled {title!r}')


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
    root.minsize(1, 1)

    def settle(n=3):
        for _ in range(n):
            root.update_idletasks()
            root.update()
            time.sleep(0.15)

    settle()
    win = ns_window()
    if win.tabGroup() is not None and win.tabGroup().isTabBarVisible():     # "prefer tabs" setting
        win.toggleTabBar_(None)
        settle(8)
    os.makedirs(out, exist_ok=True)

    def t(zh, en):
        return zh if language == 'zh' else en

    def show(page, height, **kwargs):
        root.geometry(f'{WIDTH}x{height}')
        settle()
        root.show(page, **kwargs)
        settle()
        return root.page

    def whole(height):
        """The page as a figure to put notes on, and how it looks without them."""
        image = capture(win)
        figure = Figure(WIDTH, height, image)
        figure.piece(image, (0, 0, WIDTH, height))
        return figure, image

    def save(figure, name):
        figure.save(os.path.join(out, f'{name}.png'))
        print('wrote', os.path.join(FOLDERS[language], f'{name}.png'))

    def find(text, parent=None):
        """The button or label with this text (in English) on the page."""
        for w in (parent or root.page).winfo_children():
            if 'text' in w.keys() and w.cget('text') == A.tr(text):
                return w
            found = find(text, w)
            if found is not None:
                return found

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

    # dictation: a few lines in, the current line checked with two mistakes
    p = show(A.PracticePage, 520, song=SONG)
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
    settle()
    save(whole(520)[0], 'dictation')

    # choose a song
    p = show(A.SongsPage, 380)
    p.table.tree.config(height=5)
    p.search.set('一生')
    p.table.tree.selection_set(SONG)
    settle()
    f, _ = whole(380)
    tree, tx, ty = p.table.tree, *spot(p.table.tree, 0)[:2]
    x, y, w, h = tree.bbox(SONG, 'song')
    row = (tx + x, ty + y, w, h)
    entry = next(w for w in find('Search').master.winfo_children() if isinstance(w, A.Entry))
    last = row[1] + row[3]
    b = around(spot(find('Search')), spot(entry))
    f.note(t('搜歌名', 'Search'), b[0] - 40, b[1] + b[3] / 2, 'right', to=b, number=1)
    f.note(t('点一首歌', 'Click a song'), row[0] + 10, last + 60, to=row, number=2)
    f.pointer(row)
    b = spot(find('Pronunciation'))
    f.note(t('点“发音练习”', 'Click Pronunciation'), b[0] + b[2] / 2, last + 116, 'middle', to=b, number=3)
    f.pointer(b)
    b = spot(find('Search Online'))
    f.note(t('没有这首歌？', 'Not in the list?'), b[0] + b[2], last + 60, 'right', to=b,
           detail=t('输入完整歌名，从这里下载', 'Type the full name\nand download it here'))
    save(f, 'choose-song')

    # a line with a wrong character and a lazy sound
    root.history.clear_chars()
    root.load_checker()
    p = show(A.SpeakPage, 560, song=SONG)
    for line, text in READ_WRONG:
        read_line(line, text)
    settle()
    f, image = whole(560)
    record, play = spot(p.record_button), {k: spot(b) for k, b in p.play_buttons.items()}
    speeds = around(*(spot(b, 3) for b in p.speed_buttons.values()))
    f.note(t('先听示范', 'Listen first'), 14, play['voice'][1] + 20, to=play['voice'], number=1)
    f.note(t('录音', 'Record'), 14, record[1] - 30, to=record, number=2, detail=t('按空格开始，再按结束', 'Space: start, then stop'))
    panel = spot(p.line.master, 0)
    f.box(panel)
    pill = f.note(t('看颜色', 'Look at the colours'), WIDTH - 20, record[1] - 44, 'right', number=3)
    f.arrow((WIDTH - 40, pill[1]), (WIDTH - 40, panel[1] + panel[3]))        # right of the text between them
    f.note(t('听自己的录音', 'Hear yourself'), WIDTH - 14, play['mine'][1] + 20, 'right', to=play['mine'], number=4)
    b = spot(next(w for w in p.record_button.master.winfo_children() if w.cget('text') == '→'))
    f.note(t('下一行', 'Next line'), WIDTH - 14, b[1] + 20, 'right', to=b, number=5)
    f.note(t('换语速', 'Speed'), speeds[0] + speeds[2] / 2, speeds[1] + speeds[3] + 34, 'middle', to=speeds)
    b = spot(find('Show jyutping'))
    f.note(t('藏起粤拼，凭记忆读', 'Hide it, read from memory'), b[0] - 40, b[1] + b[3] / 2, 'right', to=b)
    save(f, 'practice')

    # the colours, enlarged
    cells = p.line.cells
    first, after = cells[1], cells[6]
    crop = around(*(spot(w, 8) for w in (*first[0], first[1], first[2], *after[0], after[1], after[2])))
    zoom, left, top = 2, 0, 88
    left = (WIDTH - crop[2] * zoom) / 2
    f = Figure(WIDTH, top + crop[3] * zoom + 84, image)
    place = f.piece(capture(win, 2 * zoom), crop, left, top, zoom)
    bottom = top + crop[3] * zoom

    def part(cell, n):
        return place(spot(cells[cell][0][n], 0))

    def middle(r):
        return r[0] + r[2] / 2

    green, wrong, lazy, tone = around(part(1, 0), part(1, 1)), part(2, 0), part(6, 0), part(3, 2)
    f.note(t('绿色：读对了', 'Green: right'), middle(green) - 60, 34, 'middle', to=green)
    f.note(t('红色：声母 p 读错了', 'Red: the initial p is off'), middle(wrong) + 50, 34, 'middle', to=wrong)
    f.note(t('琥珀色：懒音，漏了 ng', 'Amber: lazy sound, no ng'), middle(lazy) + 30, 34, 'middle', to=lazy)
    f.note(t('应用听到的读音', 'What the app heard'), middle(place(spot(cells[2][2], 0))), bottom + 44, 'middle', to=place(spot(cells[2][2], 2)))
    f.note(t('灰色数字：声调，不评测', 'Grey: the tone, not checked'), middle(tone) + 60, bottom + 44, 'middle', to=tone)
    save(f, 'colours')

    # recording, step by step: the status, the level bar and the record button
    p.clear_check()
    p.result = p.audio = None
    states = []
    p.set_state('ready')
    settle(1)
    states.append(capture(win))
    p.set_state('recording')
    p.recorder = recorder = types.SimpleNamespace(seconds=2.4, level=0.42, stop=lambda: None)
    p.tick(recorder)
    root.update_idletasks()
    bar = spot(p.meter)
    states.append(capture(win))
    p.recorder = None
    p.meter.config(value=0)
    p.set_state('checking')
    settle(1)
    states.append(capture(win))
    p.set_state('ready')
    crop = (WIDTH / 2 - 270, spot(p.status)[1] - 4, 540, record[1] + record[3] + 6 - spot(p.status)[1])
    step, left = crop[3] + 34, 290
    f = Figure(WIDTH, 3 * step - 6, image)
    for n, (state, text, detail) in enumerate(zip(states, (
            t('按一下空格', 'Press Space'), t('变红了，开口读', 'Red: start reading'), t('再按一下空格', 'Press Space again')), (
            t('或者点这个按钮', 'or click the button'), t('音量条在动，说明录到了', 'The bar moves: it hears you'),
            t('大约一秒出结果', 'The result takes a second')))):
        place = f.piece(state, crop, left, 16 + n * step)
        b = place(bar if n == 1 else record)
        # higher than the record button, or the arrow would cross the button on its left
        f.note(text, 20, b[1] + (b[3] / 2 if n == 1 else -26), number=n + 1, detail=detail, to=b)
        if n == 0:
            f.pointer(b)
    save(f, 'record')

    # the characters marked, after some more lines
    for line, text in READ_WRONG_LATER:
        read_line(line, text)
    root.speak_view['sort'] = [('marked', False)]       # the one marked twice last, next to the notes
    p = show(A.SpeakBookPage, 460)
    p.table.tree.config(height=8)
    settle()
    f, _ = whole(460)
    tree, tx, ty = p.table.tree, *spot(p.table.tree, 0)[:2]
    rows = tree.get_children()

    def cell(iid, column):
        x, y, w, h = tree.bbox(iid, column)
        return tx + x + 3, ty + y + 2, w - 6, h - 4

    last = cell(rows[-1], 'word')[1] + 26
    b = spot(p.song_box)
    f.note(t('只看一首歌', 'One song only'), b[0] + b[2] + 40, b[1] + b[3] / 2, to=b)
    b = spot(find('Flashcards'))
    f.note(t('开始复习', 'Review them'), b[0] - 40, b[1] + b[3] / 2, 'right', to=b)
    marked, kind, level = (cell(rows[-1], c) for c in ('marked', 'kind', 'level'))
    f.note(t('读了 2 次，2 次被标记', 'Read twice, marked twice'), marked[0] + 50, last + 44, 'right', to=marked)
    f.note(t('多半错在声母', 'Mostly the initial'), middle(kind) + 10, last + 44, 'middle' if language == 'zh' else 'left', to=kind)
    f.note(t('熟练度', 'Level'), WIDTH - 24, last + 44, 'right', to=level, detail=t('读对就升一级', 'up one when right'))
    save(f, 'marked')

    # its flashcard
    p = show(A.SpeakCardPage, 640)
    read(p.phrase_text(), lambda audio: root.checker.check_one(*p.target(), audio))
    settle()
    play = {k: spot(b) for k, b in p.play_buttons.items()}
    end = play['voice'][1] + play['voice'][3] + 8
    image = capture(win)
    f = Figure(WIDTH, end + 70, image)
    f.piece(image, (0, 0, WIDTH, end))
    index = p.target()[1]
    target = around(*(spot(w, 3) for w in (*p.line.cells[index][0], p.line.cells[index][1])))
    big = spot(p.char, 0)
    f.note(t('这张卡练的字', 'The character of this card'), big[0] - 40, big[1] + big[3] / 2, 'right', to=big)
    f.note(t('只评测这个字', 'Only this one is judged'), target[0] + target[2] + 60, target[1] + target[3] + 40,
           to=target, detail=t('读单字或整句都行', 'Read it alone or the whole phrase'))
    f.note(t('只读这个字', 'Just the character'), middle(play['voice']), end + 38, 'middle', to=play['voice'])
    f.note(t('读整句', 'The whole phrase'), middle(play['phrase']), end + 38, 'middle', to=play['phrase'])
    f.note(t('听自己的录音', 'Your recording'), middle(play['mine']), end + 38, 'middle', to=play['mine'])
    save(f, 'card')

    # settings
    root.geometry(f'{WIDTH}x560')
    show(A.SpeakPage, 560, song=SONG)
    root.open_settings()
    dialog = next(w for w in root.winfo_children() if isinstance(w, A.SettingsDialog))
    settle()
    w, h = dialog.winfo_width(), dialog.winfo_height()
    image = capture(ns_window(dialog.title()))
    f = Figure(w + 330, h, image)
    f.piece(image, (0, 0, w, h))
    radios = {b.cget('text'): b for b in descendants(dialog) if isinstance(b, A.ttk.Radiobutton)}
    x = w + 40
    b = around(*(spot(radios[name]) for name in A.LANGUAGES.values()))
    f.note(t('切换语言', 'Language'), x, b[1] + b[3] / 2, to=b)
    keys = [spot(b) for b in dialog.key_buttons.values()]
    f.note(t('单击，再按你想用的键', 'Click, then press a new key'), x, keys[0][1] + 20, to=around(*keys),
           detail=t('例如右边的 Option', 'For example the right Option key'))
    f.pointer(keys[0])
    for name, text in (('Press twice', t('按一下开始，再按一下结束', 'Press to start, press to stop')),
                       ('Hold', t('按住说话，松开就评测', 'Hold while you speak'))):
        b = spot(radios[A.tr(name)])
        f.note(text, x, b[1] + b[3] / 2, to=b)
    save(f, 'settings')
    dialog.destroy()

    # the way in from the home page
    p = show(A.HomePage, 470)
    f, _ = whole(470)
    b = spot(find('Pronunciation'))
    f.note(t('接着上次那一行练', 'Go on where you stopped'), WIDTH - 14, b[1] - 34, 'right', to=b)
    b = spot(find('Select Songs'))
    f.note(t('选一首新歌', 'Pick a new song'), 14, b[1] + b[3] + 36, to=b)
    b = spot(find('Word Book'))
    f.note(t('发音易错字在这里', 'Marked characters'), middle(b), b[1] + b[3] + 36, 'middle', to=b)
    b = spot(find('Settings'))
    f.note(t('语言、快捷键、录音方式', 'Language, keys, how to record'), b[0] - 40, b[1] + b[3] / 2, 'right', to=b)
    save(f, 'home')

    root.destroy()
    os.chdir(PROJECT)
    shutil.rmtree(work, ignore_errors=True)


def descendants(widget):
    return [c for w in widget.winfo_children() for c in (w, *descendants(w))]


if __name__ == '__main__':
    for language in FOLDERS:
        main(language)
