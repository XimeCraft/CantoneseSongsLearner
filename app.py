import glob
import json
import os
import queue
import re
import threading
import time
import traceback
from datetime import date, datetime
from tkinter import *
from tkinter import font as tkfont, messagebox, ttk

import pandas as pd
from pinyin import get

import jyutping
import language
import learnCantonese as lc
import theme
from language import LANGUAGES, tr
from progress import Progress
from speech.common import SAMPLE_RATE, missing_files
from speech.history import History
from speech.lyrics import CJK, LyricsFormatError, parse_line
from speech.recorder import MAX_SECONDS, Recorder, prepare
from speech.voice import NORMAL_SPEED, SPEEDS, Playback, Voice, spoken, spoken_line
from theme import C, button, font, label
from utils import center_window, menubar


SONG_DIR = 'data/songs'
W_DIR = 'data/new words.json'
INFO_DIR = 'data/songs info.csv'
S_DIR = 'data/settings.json'
MODEL_DIR = 'data/models/pronunciation'
FLASHCARD_SESSION = 20
# Keys the user can change: setting -> (name, default)
KEYS = {
    'record_key': ('Record', 'space'),
    'listen_key': ('Listen', 'Up'),
    'phrase_key': ('Whole phrase', 'p'),            # flashcards only
    'replay_key': ('My recording', 'Down'),
}
# Keys that can't be chosen for them: used on the same pages, or not seen as a plain key
RESERVED_KEYS = ('Left', 'Right', 'Return', 'Escape', 'Tab', 'Caps_Lock', *map(str, SPEEDS),
                 'Control_L', 'Control_R', 'Meta_L', 'Meta_R', '??')


# ------------------------------------------------------------------
#  Helpers
# ------------------------------------------------------------------

def song_path(name):
    return os.path.join(SONG_DIR, f'{name}.txt')

def get_all_songs():
    all_f = glob.glob(os.path.join(SONG_DIR, '*.txt'))
    return sorted([os.path.basename(x)[:-4] for x in all_f], key=get)

def load_song(name):
    """Return Chinese lines and jyutping lines (with tones), paired up."""
    clean_l = lc.read_lyrics(song_path(name))
    cn_l, en_l = clean_l[::2], clean_l[1::2]
    n = min(len(cn_l), len(en_l))
    return cn_l[:n], en_l[:n]

def load_settings():
    try:
        with open(S_DIR, encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_settings(settings):
    tmp = S_DIR + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(settings, f, indent=4, ensure_ascii=False)
    os.replace(tmp, S_DIR)

def plain_key(e):
    """The key of an event, the same with and without Shift or Caps Lock."""
    return e.keysym.lower() if len(e.keysym) == 1 else e.keysym

def key_name(keysym):
    """A Tk keysym as shown to the user: 'space' -> 'Space', 'r' -> 'R', 'Up' -> '↑', 'Alt_R' -> 'Right Option'."""
    if keysym in ('Up', 'Down', 'Left', 'Right'):
        return {'Up': '↑', 'Down': '↓', 'Left': '←', 'Right': '→'}[keysym]
    side = re.fullmatch(r'(Alt|Shift)_([LR])', keysym)
    if side:
        return tr('Left {key}' if side[2] == 'L' else 'Right {key}', key={'Alt': 'Option', 'Shift': 'Shift'}[side[1]])
    return keysym.upper() if len(keysym) == 1 else tr(keysym[:1].upper() + keysym[1:])

def syllable_parts(token):
    """(initial, final, tone) of a jyutping token for colouring: 'can4' -> ('c', 'an', '4').
    Tokens with alternatives such as 'sang1/saang1' are kept whole: (token, '', '').
    """
    match = re.fullmatch(r'([a-z]+)(\d*)', token.lower())
    parts = jyutping.split(match.group(1)) if match else None
    if parts is None:
        return token, '', ''
    return parts[0], parts[1], match.group(2)

def is_chinese(char):
    return '\u4e00' <= char <= '\u9fff' or '\u3400' <= char <= '\u4dbf'

def strip_marks(syllable):
    """Brackets and punctuation around a syllable: '(soeng2' -> 'soeng2'."""
    return syllable.strip('()[]{}（）【】,.!?;:~"\'')

def lyric_pairs(cn, en):
    """Characters and syllables of a lyric line, without brackets and punctuation.
    aligned is True when they pair up one to one. Otherwise (English words, odd lines) the raw
    characters are returned and the caller pairs them by position, skipping non-Chinese ones.
    """
    syllables = [s for s in (strip_marks(x).lower() for x in en.split()) if s]
    chars = [c for c in cn if is_chinese(c)]
    if len(chars) == len(syllables):
        return chars, syllables, True
    return list(cn.replace(' ', '')), syllables, False

def tone_index():
    """Map each character to the jyutping (with tones) it has in the downloaded lyrics."""
    index = {}
    for name in get_all_songs():
        for cn, en in zip(*load_song(name)):
            chars, syllables, aligned = lyric_pairs(cn, en)
            if aligned:
                for char, syllable in zip(chars, syllables):
                    index.setdefault(char, set()).add(syllable)
    return index

def with_tones(word, pinyin, index):
    """The word book stores jyutping without tones; look the tones up in the lyrics."""
    toned = sorted(x for x in index.get(word, ()) if lc.split_words_tones([x])[0] == pinyin)
    return ' / '.join(toned) or pinyin

def is_correct(word, answer):
    return word == answer or ('/' in answer and word in answer.split('/'))

def ago(iso):
    if not iso:
        return '—'
    days = (date.today() - datetime.fromisoformat(iso).date()).days
    return {0: tr('today'), 1: tr('yesterday')}.get(days, tr('{n} days ago', n=days))

def ago_exactly(iso):
    """Like ago, with minutes or hours within the last 12 hours."""
    minutes = int((datetime.now() - datetime.fromisoformat(iso)).total_seconds() // 60)
    if not 0 <= minutes < 12 * 60:
        return ago(iso)
    if minutes < 60:
        return tr('{n} min ago', n=minutes) if minutes else tr('just now')
    return tr('{n} h ago', n=minutes // 60)

def until(iso):
    if not iso:
        return tr('new')
    days = (date.fromisoformat(iso) - date.today()).days
    if days <= 0:
        return tr('today')
    return tr('tomorrow') if days == 1 else tr('in {n} days', n=days)

def sound_columns(pinyin, toned):
    """Initial, final and tone columns for a word book entry.
    Words with alternatives like sang/saang list every initial, final and tone.
    """
    parts = [p for p in (jyutping.split(x) for x in pinyin.split('/')) if p is not None]
    initials = list(dict.fromkeys(i for i, _ in parts)) or ['?']
    finals = list(dict.fromkeys(f for _, f in parts)) or ['?']
    tones = list(dict.fromkeys(re.findall(r'\d+', toned))) or ['']
    key = jyutping.sort_key(*parts[0]) if parts else jyutping.sort_key('?', '?')

    return {
        'initial': ' / '.join(i or '—' for i in initials),
        'final': ' / '.join(finals),
        'tone': ' / '.join(tones) or '—',
        '_initials': initials, '_finals': finals, '_tones': tones,
        '_initial_key': key[0], '_final_key': key[1],
        '_tone_key': int(tones[0]) if tones[0] else 99,
    }

def level_dots(box):
    return '●' * box + '○' * (5 - box)


def songs_label(songs):
    """Text for a song filter: a set of song names, '' standing for words recorded without a song."""
    if not songs:
        return tr('All songs')
    if len(songs) == 1:
        return next(iter(songs)) or '—'
    return tr('{n} songs', n=len(songs))

def song_filter(view, songs, known):
    """Put the songs asked for into a table's filters and drop songs that are gone. Returns the filters."""
    filters = view.setdefault('filters', {})
    if songs:
        filters['songs'] = set(songs)
    elif songs is not None:
        filters.pop('songs', None)
    if 'songs' in filters:
        filters['songs'] &= set(known) | {''}
        if not filters['songs']:
            filters.pop('songs')
    return filters

def song_picker(parent, app, songs, command, names=None):
    """Dropdown of songs, by default those with missed words. command gets {song} or None for all songs."""
    names = sorted(app.progress.songs_with_misses() if names is None else names, key=get)
    var = StringVar(value=songs_label(songs))
    box = ttk.Combobox(parent, textvariable=var, values=[songs_label(None)] + names, state='readonly',
                       width=14, font=font(13))

    def on_select(e):
        box.selection_clear()
        command(None if box.current() == 0 else {var.get()})

    box.bind('<<ComboboxSelected>>', on_select)
    return box, var

def words_in_songs(progress, new_w, songs):
    """Word book entries missed in any of the given songs ('' = recorded without a song)."""
    if not songs:
        return dict(new_w)
    by_word = progress.misses_by_word()
    return {w: v for w, v in new_w.items()
            if by_word.get(w, {}).keys() & songs or ('' in songs and w not in by_word)}


def confirm(parent, title, text, yes, default=False):
    """Ask before doing something; True when the user agrees. yes: text of that button. default: what Enter does.
    Used instead of messagebox.askyesno, whose buttons are always in English.
    """
    dialog = Toplevel(parent, bg=C['bg'])
    dialog.title(title)
    dialog.transient(parent.winfo_toplevel())
    dialog.resizable(False, False)
    answer = []

    def close(value):
        answer.append(value)
        dialog.destroy()

    label(dialog, title, size=16, weight='bold').pack(anchor=W, padx=20, pady=(16, 4))
    label(dialog, text, size=13, justify=LEFT, wraplength=420).pack(anchor=W, padx=20)
    row = Frame(dialog)
    row.pack(anchor=E, padx=14, pady=16)
    for name, value in ((tr('Cancel'), False), (yes, True)):
        b = button(row, name, lambda value=value: close(value), width=110, accent=value == default)
        b.config(takefocus=0)
        b.pack(side=LEFT, padx=6)
    dialog.bind('<Return>', lambda e: close(default))
    dialog.bind('<Escape>', lambda e: close(False))

    top = parent.winfo_toplevel()
    dialog.geometry(f'+{top.winfo_rootx() + top.winfo_width() // 2 - 200}+{top.winfo_rooty() + 120}')
    before = dialog.grab_current()
    dialog.grab_set()
    dialog.focus_set()
    parent.wait_window(dialog)
    if before is not None and before.winfo_exists():
        before.grab_set()
    return answer == [True]


class Page(Frame):
    """A screen shown inside the main window. Global key bindings are removed when it closes."""

    def __init__(self, app):
        super().__init__(app, bg=C['bg'])
        self.app = app
        self._global_bindings = []

    def bind_global(self, sequence, func):
        self.app.bind_all(sequence, func)
        self._global_bindings.append(sequence)

    def unbind_keys(self):
        for sequence in self._global_bindings:
            self.app.unbind_all(sequence)
        self._global_bindings.clear()

    def destroy(self):
        self.unbind_keys()
        super().destroy()

    def refocus(self):
        """Take the keyboard back after a dialog."""
        self.focus_force()

    def reopen_at(self):
        """Arguments that open the page where it is now, for a change of the language."""
        return {}


def header(page, title, back, home=False):
    """Title bar with a Back button; home=True adds a Home button for pages two or more steps from home."""
    bar = Frame(page)
    bar.pack(side=TOP, fill=X, padx=16, pady=(14, 6))
    button(bar, tr('Back'), back, width=90).pack(side=LEFT)
    if home:
        button(bar, tr('Home'), lambda: page.app.show(HomePage), width=80).pack(side=LEFT, padx=(8, 0))
    label(bar, title, size=18, weight='bold').pack(side=LEFT, padx=14)
    return bar


def mode_row(page, mode, dictation, pronunciation):
    """Dictation / Pronunciation switch. dictation and pronunciation open the two pages.
    Returns its row, with room on the right.
    """
    row = Frame(page)
    row.pack(fill=X, padx=16, pady=(0, 4))
    for name, text, command in (('dictation', tr('Dictation'), dictation),
                                ('pronunciation', tr('Pronunciation'), pronunciation)):
        b = button(row, text, lambda name=name, command=command: name != mode and command(), width=130, accent=name == mode)
        b.config(takefocus=0)
        b.pack(side=LEFT, padx=(0, 6))
    return row


def song_mode_row(page, mode):
    """The switch on the practice pages of a song. The other mode opens at the line reached there."""
    app, song = page.app, page.song
    return mode_row(page, mode, lambda: resume_dictation(app, song), lambda: app.show(SpeakPage, song=song))


def resume_dictation(app, song):
    app.show(PracticePage, song=song, start=app.progress.song_summary(song, len(load_song(song)[0]))['position'])


class SortableTree(Frame):
    """Treeview with a scrollbar.
    -- Click a header to sort by it, Shift-click to add it as the next sort level
    -- Right-click a header to filter by its values
    -- Drag a header border: the left column gets narrower and the right one wider
    """

    MIN_WIDTH = 36

    def __init__(self, parent, columns, sort_keys, view, default_sort,
                 filter_tokens=None, token_keys=None, on_change=None):
        super().__init__(parent)
        self.columns = columns = [(col, tr(title), width, anchor) for col, title, width, anchor in columns]
        self.titles = {c[0]: c[1] for c in columns}
        self.sort_keys = sort_keys
        self.default_sort = default_sort
        self.filter_tokens = filter_tokens or {}     # col -> values a row can be filtered by
        self.token_keys = token_keys or {}           # col -> order of those values in the filter list
        self.on_change = on_change
        self.rows = []
        self._drag = None
        self._pressed_heading = False

        # sorting, filters and widths are kept by the caller, so they survive page changes
        self.view = view
        view.setdefault('sort', list(default_sort))
        view.setdefault('filters', {})
        view.setdefault('widths', {})

        self.tree = ttk.Treeview(self, columns=[c[0] for c in columns], show='headings', selectmode='browse')
        for col, title, width, anchor in columns:
            self.tree.heading(col, text=title)
            self.tree.column(col, width=view['widths'].get(col, width), minwidth=self.MIN_WIDTH,
                             anchor=anchor, stretch=True)

        scrollbar = ttk.Scrollbar(self, orient=VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side=LEFT, fill=BOTH, expand=1)
        scrollbar.pack(side=RIGHT, fill=Y)

        self.tree.bind('<ButtonPress-1>', self.on_press)
        self.tree.bind('<B1-Motion>', self.on_drag)
        self.tree.bind('<ButtonRelease-1>', self.on_release)
        for sequence in ('<Button-2>', '<Button-3>', '<Control-Button-1>'):
            self.tree.bind(sequence, self.on_right_click)

    # --------------------------------------------------------------
    #  Mouse on the header
    # --------------------------------------------------------------

    def column_at(self, x):
        n = int(self.tree.identify_column(x)[1:]) - 1
        return self.columns[n][0] if 0 <= n < len(self.columns) else None

    def border_at(self, x):
        """Index of the column whose right border is at x (the last column's border can't move)."""
        right = 0
        for n, (col, *_) in enumerate(self.columns[:-1]):
            right += self.tree.column(col, 'width')
            if abs(x - right) <= 6:
                return n
        return None

    def on_press(self, e):
        region = self.tree.identify_region(e.x, e.y)
        self._pressed_heading = region == 'heading'

        if region == 'separator':
            n = self.border_at(e.x)
            if n is not None:
                left, right = self.columns[n][0], self.columns[n + 1][0]
                self._drag = (left, right, e.x, self.tree.column(left, 'width'), self.tree.column(right, 'width'))
            return 'break'

    def on_drag(self, e):
        if self._drag is None:
            return
        left, right, x0, w_left, w_right = self._drag
        delta = max(self.MIN_WIDTH - w_left, min(e.x - x0, w_right - self.MIN_WIDTH))
        self.tree.column(left, width=w_left + delta)
        self.tree.column(right, width=w_right - delta)
        return 'break'

    def on_release(self, e):
        if self._drag is not None:
            self._drag = None
            self.view['widths'] = {c[0]: self.tree.column(c[0], 'width') for c in self.columns}
            return 'break'

        if self._pressed_heading and self.tree.identify_region(e.x, e.y) == 'heading':
            col = self.column_at(e.x)
            if col:
                self.sort_by(col, add=bool(e.state & 0x1))     # 0x1 = Shift held

    def on_right_click(self, e):
        if self.tree.identify_region(e.x, e.y) == 'heading':
            col = self.column_at(e.x)
            if col and col != 'no':
                FilterPopup(self, col, e.x_root, e.y_root)
            return 'break'

    # --------------------------------------------------------------
    #  Sorting and filtering
    # --------------------------------------------------------------

    def sort_by(self, col, add=False):
        """Click: sort by col only (again: reverse).
        Shift-click: add col as the next level (again: reverse, third time: remove it).
        """
        if col not in self.sort_keys:
            return
        sort = self.view['sort']
        cols = [c for c, _ in sort]

        if not add or sort == self.default_sort:
            if cols == [col]:
                sort[0] = (col, not sort[0][1])
            else:
                sort[:] = [(col, False)]
        elif col not in cols:
            sort.append((col, False))
        elif not sort[cols.index(col)][1]:
            sort[cols.index(col)] = (col, True)
        else:
            sort.pop(cols.index(col))
            if not sort:
                sort[:] = list(self.default_sort)

        self.refresh()

    def tokens(self, col, values):
        fn = self.filter_tokens.get(col)
        return fn(values) if fn else [str(values[col])]

    def token_key(self, col):
        return self.token_keys.get(col, lambda t: (0, int(t), '') if t.isdigit() else (1, 0, t))

    def visible_rows(self, skip=None):
        """Rows passing every filter (except the one on column skip)."""
        filters = {c: allowed for c, allowed in self.view['filters'].items() if c != skip}
        return [r for r in self.rows
                if all(any(t in allowed for t in self.tokens(c, r[1])) for c, allowed in filters.items())]

    def reset(self):
        self.view['sort'][:] = list(self.default_sort)
        self.view['filters'].clear()
        self.view['widths'].clear()
        for col, _, width, _ in self.columns:
            self.tree.column(col, width=width)
        self.refresh()

    def refresh(self, select=None):
        rows = self.visible_rows()

        # stable sorts from the last level to the first give a multi-level sort
        sort = self.view['sort']
        for col, reverse in reversed(sort):
            rows.sort(key=lambda r: self.sort_keys[col](r[1]), reverse=reverse)

        levels = {c: (n, reverse) for n, (c, reverse) in enumerate(sort)}
        for col, title, _, _ in self.columns:
            text = title
            if col in levels:
                n, reverse = levels[col]
                text += (' ▼' if reverse else ' ▲') + (str(n + 1) if len(sort) > 1 else '')
            if col in self.view['filters']:
                text += ' ●'
            self.tree.heading(col, text=text)

        self.tree.delete(*self.tree.get_children())
        for n, (iid, values, tags) in enumerate(rows):
            shown = [n + 1 if c == 'no' else values[c] for c, *_ in self.columns]
            self.tree.insert('', END, iid=iid, values=shown, tags=tags)

        if select and self.tree.exists(select):
            self.tree.selection_set(select)
            self.tree.see(select)

        if self.on_change:
            self.on_change(len(rows), len(self.rows))

    def selected(self):
        selection = self.tree.selection()
        return selection[0] if selection else None


class FilterPopup(Toplevel):
    """Checklist of a column's values; only rows with a checked value are shown."""

    def __init__(self, table, col, x, y):
        super().__init__(table, bg=C['bg'])
        self.table, self.col = table, col
        self.title(tr('Filter'))
        self.transient(table.winfo_toplevel())
        self.resizable(False, False)
        self.geometry(f'+{x}+{y}')

        # counts respect the other columns' filters, like a spreadsheet
        counts = {}
        for r in table.visible_rows(skip=col):
            for t in table.tokens(col, r[1]):
                counts[t] = counts.get(t, 0) + 1
        every = {t for r in table.rows for t in table.tokens(col, r[1])}
        self.order = sorted(every, key=table.token_key(col))
        self.counts = counts
        self.checked = set(table.view['filters'].get(col, every))

        label(self, tr('Filter by {column}', column=table.titles[col]), size=15, weight='bold').pack(anchor=W, padx=14, pady=(12, 6))

        self.search = StringVar()
        self.search.trace_add('write', lambda *_: self.fill())
        search_box = Entry(self, textvariable=self.search, width=24)
        search_box.pack(fill=X, padx=14, ipady=3)

        row = Frame(self)
        row.pack(fill=X, padx=14, pady=6)
        button(row, tr('All'), lambda: self.set_all(True), width=70).pack(side=LEFT)
        button(row, tr('None'), lambda: self.set_all(False), width=70).pack(side=LEFT, padx=6)

        listframe = Frame(self)
        listframe.pack(padx=14)
        self.lb = Listbox(listframe, selectmode=MULTIPLE, exportselection=False, activestyle='none',
                          height=min(12, max(len(self.order), 3)), width=26)
        scrollbar = ttk.Scrollbar(listframe, orient=VERTICAL, command=self.lb.yview)
        self.lb.configure(yscrollcommand=scrollbar.set)
        self.lb.pack(side=LEFT)
        scrollbar.pack(side=RIGHT, fill=Y)
        self.lb.bind('<<ListboxSelect>>', self.on_select)

        self.status = label(self, '', size=12, color='muted')
        self.status.pack(anchor=W, padx=14, pady=4)

        buttonframe = Frame(self)
        buttonframe.pack(pady=(2, 12))
        button(buttonframe, tr('Apply'), self.apply, width=90, accent=True).pack(side=LEFT, padx=5)
        button(buttonframe, tr('Clear Filter'), self.clear, width=110).pack(side=LEFT, padx=5)

        self.bind('<Return>', lambda e: self.apply())
        self.bind('<Escape>', lambda e: self.destroy())
        self.fill()
        search_box.focus_set()
        self.grab_set()

    @staticmethod
    def display(token):
        return token if token != '' else '—'

    def fill(self):
        query = self.search.get().strip().lower()
        self.shown = [t for t in self.order if query in self.display(t).lower()]
        self.lb.delete(0, END)
        for n, t in enumerate(self.shown):
            self.lb.insert(END, f'{self.display(t)}    ({self.counts.get(t, 0)})')
            if t in self.checked:
                self.lb.selection_set(n)
        self.update_status()

    def on_select(self, e=None):
        selected = set(self.lb.curselection())
        for n, t in enumerate(self.shown):
            if n in selected:
                self.checked.add(t)
            else:
                self.checked.discard(t)
        self.update_status()

    def set_all(self, on):
        """All / None act on the values currently listed (after search)."""
        for t in self.shown:
            if on:
                self.checked.add(t)
            else:
                self.checked.discard(t)
        self.fill()

    def update_status(self):
        self.status.config(text=tr('{n} of {total} values selected', n=len(self.checked), total=len(self.order)))

    def apply(self):
        if self.checked >= set(self.order):
            self.table.view['filters'].pop(self.col, None)
        else:
            self.table.view['filters'][self.col] = set(self.checked)
        self.destroy()
        self.table.refresh()

    def clear(self):
        self.table.view['filters'].pop(self.col, None)
        self.destroy()
        self.table.refresh()


# ------------------------------------------------------------------
#  Main Page
#  -- Continue the last song in either mode, overview numbers, entry to every page
# ------------------------------------------------------------------

class HomePage(Page):

    def __init__(self, app):
        super().__init__(app)

        songs = get_all_songs()
        new_w = lc.read_new_words(W_DIR)
        due = len(app.progress.due_words(new_w))

        button(self, tr('Settings'), app.open_settings, width=100).place(relx=1, x=-16, y=14, anchor=NE)

        center = Frame(self)
        center.place(relx=0.5, rely=0.45, anchor=CENTER)

        label(center, tr('Learning Cantonese'), size=30, weight='bold').pack()
        label(center, tr('{songs} songs  ·  {words} words in word book  ·  {due} due for review',
                         songs=len(songs), words=len(new_w), due=due), size=14, color='muted').pack(pady=(6, 28))

        song = self.last_song(songs)
        if song is not None:
            self.build_continue(center, song)

        row = Frame(center)
        row.pack()
        button(row, tr('Select Songs'), lambda: app.show(SongsPage), width=150, accent=song is None).pack(side=LEFT, padx=8)
        button(row, tr('Word Book'), lambda: app.show(WordsPage), width=150).pack(side=LEFT, padx=8)
        button(row, tr('Flashcards ({n})', n=due), lambda: app.show(FlashcardPage), width=150).pack(side=LEFT, padx=8)

    def last_song(self, songs):
        """The song practised last, in either mode."""
        last = [(s['last'], name) for record in (self.app.progress, self.app.history)
                for name, s in record.data['songs'].items() if s.get('last') and name in songs]
        return max(last)[1] if last else None

    def build_continue(self, parent, song):
        """The song, and under it one button per mode with the line reached there."""
        app, total = self.app, len(load_song(song)[0])
        dictation = app.progress.song_summary(song, total)
        box = Frame(parent, bg=C['surface'])
        box.pack(pady=(0, 24), ipadx=14, ipady=12)
        Label(box, text=tr('Continue'), bg=C['surface'], fg=C['muted'], font=font(12)).pack(pady=(4, 0))
        Label(box, text=song, bg=C['surface'], font=font(20, 'bold'), wraplength=480).pack(pady=(0, 10))

        row = Frame(box, bg=C['surface'])
        row.pack()
        for text, last, position, command in (
                (tr('Dictation'), dictation['last'], dictation['position'], lambda: resume_dictation(app, song)),
                (tr('Pronunciation'), app.history.last(song), min(app.history.position(song), max(total - 1, 0)),
                 lambda: app.show(SpeakPage, song=song))):
            column = Frame(row, bg=C['surface'])
            column.pack(side=LEFT, padx=10)
            button(column, text, command, width=220, accent=True).pack()
            text = tr('line {n} / {total}  ·  {ago}', n=position + 1, total=total, ago=ago_exactly(last)) if last \
                else tr('not started')
            Label(column, text=text, bg=C['surface'], fg=C['muted'], font=font(12)).pack(pady=(4, 0))


# ------------------------------------------------------------------
#  Settings
#  -- Language, keys for recording and listening, and how to record; every change is saved at once
# ------------------------------------------------------------------

class SettingsDialog(Toplevel):

    MODES = (('toggle', 'Press twice', 'Press the key to start, press it again to stop and check'),
             ('hold', 'Hold', 'Keep the key down while you speak, let go to stop and check'))

    def __init__(self, app, position=None):
        super().__init__(app, bg=C['bg'])
        self.app = app
        self.title(tr('Settings'))
        self.transient(app)
        self.resizable(False, False)
        self.capturing = None           # the setting that waits for its new key
        self.key_buttons = {}

        # the heading is in both languages, to be found again after the wrong choice
        row = Frame(self)
        row.pack(fill=X, padx=20, pady=(16, 0))
        label(row, 'Language · 语言', size=16, weight='bold').pack(side=LEFT)
        self.language = StringVar(self, value=language.current_language())
        for value, name in reversed(LANGUAGES.items()):
            ttk.Radiobutton(row, text=name, value=value, variable=self.language, takefocus=0,
                            command=lambda: self.after_idle(self.set_language)).pack(side=RIGHT, padx=(14, 0))

        label(self, tr('Keys'), size=16, weight='bold').pack(anchor=W, padx=20, pady=(14, 2))
        label(self, tr('For the pronunciation lyrics and all flashcards (Whole phrase: flashcards only)\n'
                       'Click a key to change it'),
              size=12, color='muted', justify=LEFT).pack(anchor=W, padx=20, pady=(0, 6))

        # takefocus=0: the new key must not press a button
        for setting, (name, _) in KEYS.items():
            row = Frame(self)
            row.pack(fill=X, padx=20, pady=4)
            label(row, tr(name)).pack(side=LEFT)
            b = button(row, '', lambda setting=setting: self.capture(setting), width=170)
            b.config(takefocus=0)
            b.pack(side=RIGHT)
            self.key_buttons[setting] = b
        self.status = label(self, '', size=12, color='muted')
        self.status.pack(anchor=E, padx=20, pady=(2, 4))

        label(self, tr('Recording'), size=16, weight='bold').pack(anchor=W, padx=20, pady=(6, 0))
        self.mode = StringVar(self, value=app.settings.get('record_mode', 'toggle'))
        for value, name, text in self.MODES:
            ttk.Radiobutton(self, text=tr(name), value=value, variable=self.mode, takefocus=0,
                            command=self.set_mode).pack(anchor=W, padx=20, pady=(6, 0))
            label(self, tr(text), size=12, color='muted').pack(anchor=W, padx=(44, 20))

        done = button(self, tr('Done'), self.destroy, width=100, accent=True)
        done.config(takefocus=0)
        done.pack(pady=18)

        self.bind('<KeyPress>', self.on_key)
        self.show_keys()
        x, y = position or (app.winfo_rootx() + app.winfo_width() // 2 - 220, app.winfo_rooty() + 80)
        self.geometry(f'+{x}+{y}')
        self.grab_set()
        self.focus_set()

    def show_keys(self, message=''):
        for setting, b in self.key_buttons.items():
            b.config(text=key_name(self.app.key(setting)))
        self.status.config(text=message, fg=C['muted'])

    def capture(self, setting):
        self.capturing = setting
        self.focus_set()
        self.show_keys()
        self.key_buttons[setting].config(text=tr('Press a key…'))
        self.status.config(text=tr('Esc: keep the old key'), fg=C['accent'])

    def on_key(self, e):
        key = plain_key(e)
        if self.capturing is None:
            if key in ('Escape', 'Return'):
                self.destroy()
            return 'break'
        if key == 'Escape':
            self.capturing = None
            self.show_keys()
            return 'break'

        taken = [name for setting, (name, _) in KEYS.items() if setting != self.capturing and self.app.key(setting) == key]
        if key == '??':
            self.status.config(text=tr("This key can't be used, press another one"), fg=C['bad'])
        elif key in RESERVED_KEYS or taken:
            text = '{key} is already used for {name}, press another key  ·  Esc: keep the old key' if taken else \
                '{key} is already used, press another key  ·  Esc: keep the old key'
            self.status.config(text=tr(text, key=key_name(key), name=tr(taken[0]) if taken else ''), fg=C['bad'])
        else:
            self.app.change_setting(self.capturing, key)
            self.capturing = None
            self.show_keys(tr('Saved'))
        return 'break'

    def set_mode(self):
        self.app.change_setting('record_mode', self.mode.get())

    def set_language(self):
        if self.language.get() == language.current_language():
            return
        position = self.winfo_x(), self.winfo_y()
        self.app.change_language(self.language.get())
        self.destroy()
        SettingsDialog(self.app, position)

    def destroy(self):
        super().destroy()
        if self.app.page is not None and self.app.page.winfo_exists():
            self.app.page.refocus()


# ------------------------------------------------------------------
#  Select Song Page
#  -- Table of all songs with practice statistics, sortable by column
#  -- Search local songs, search songs info.csv and download, delete
# ------------------------------------------------------------------

class SongsPage(Page):

    COLUMNS = [
        ('no', '#', 50, CENTER),
        ('song', 'Song', 220, W),
        ('sessions', 'Practiced', 95, CENTER),
        ('completion', 'Completed', 105, CENTER),
        ('error', 'Error rate', 100, CENTER),
        ('last', 'Last practiced', 130, CENTER),
    ]

    SORT_KEYS = {
        'song': lambda v: get(v['song']),
        'sessions': lambda v: v['_sessions'],
        'completion': lambda v: v['_completion'],
        'error': lambda v: -1 if v['_error'] is None else v['_error'],
        'last': lambda v: v['_last'] or '',
    }

    def __init__(self, app, select=None):
        super().__init__(app)

        bar = header(self, tr('Select Songs'), lambda: app.show(HomePage))
        button(bar, tr('Search Online'), self.search_online, width=130).pack(side=RIGHT)
        self.search = StringVar()
        self.search.trace_add('write', lambda *_: self.load_rows())
        search_box = Entry(bar, textvariable=self.search, width=22)
        search_box.pack(side=RIGHT, padx=10, ipady=4)
        label(bar, tr('Search'), size=13, color='muted').pack(side=RIGHT)

        self.table = SortableTree(self, self.COLUMNS, self.SORT_KEYS, app.song_view, [('song', False)])
        self.table.pack(fill=BOTH, expand=1, padx=16, pady=6)
        self.table.tree.bind('<Double-1>', lambda e: self.play())
        self.table.tree.bind('<Return>', lambda e: self.play())

        label(self, tr('Click header: sort  ·  Shift-click: add sort level  ·  right-click: filter  ·  '
                       'drag header border: resize'), size=12, color='muted').pack()

        buttonframe = Frame(self)
        buttonframe.pack(pady=(6, 14))
        button(buttonframe, tr('Dictation'), self.play, width=130, accent=True).pack(side=LEFT, padx=8)
        button(buttonframe, tr('Pronunciation'), self.speak, width=130, accent=True).pack(side=LEFT, padx=8)
        button(buttonframe, tr('Show Lyrics'), self.show_lyrics, width=120).pack(side=LEFT, padx=8)
        button(buttonframe, tr('Delete Song'), self.delete_song, width=120).pack(side=LEFT, padx=8)
        button(buttonframe, tr('Reset View'), self.table.reset, width=110).pack(side=LEFT, padx=8)

        self.load_rows(select)
        search_box.focus_set()

    def reopen_at(self):
        return {'select': self.table.selected()}

    def load_rows(self, select=None):
        query = self.search.get().strip().lower()
        rows = []

        for name in get_all_songs():
            if query and query not in name.lower():
                continue

            total = len(load_song(name)[0])
            s = self.app.progress.song_summary(name, total)
            values = {
                'song': name,
                'sessions': s['sessions'],
                'completion': f'{s["done"]}/{total}  {s["completion"]:.0%}',
                'error': '—' if s['error_rate'] is None else f'{s["error_rate"]:.0%}',
                'last': ago(s['last']),
                '_sessions': s['sessions'], '_completion': s['completion'],
                '_error': s['error_rate'], '_last': s['last'],
            }
            rows.append((name, values, ()))

        self.table.rows = rows
        self.table.refresh(select)

    def selected_song(self):
        name = self.table.selected()
        if name is None:
            messagebox.showinfo(tr('Select a song'), tr('Please select a song first.'), parent=self)
        return name

    def play(self):
        name = self.selected_song()
        if name:
            self.app.show(PracticePage, song=name)

    def speak(self):
        name = self.selected_song()
        if name:
            self.app.show(SpeakPage, song=name)

    def show_lyrics(self):
        name = self.selected_song()
        if name:
            self.app.show(LyricsPage, song=name)

    def delete_song(self):
        name = self.selected_song()
        if name and confirm(self, tr('Delete Song'),
                            tr('Delete “{song}” and its practice statistics?', song=name), tr('Delete')):
            os.remove(song_path(name))
            self.app.progress.remove_song(name)
            self.app.history.remove_song(name)
            self.load_rows()

    def search_online(self):
        query = self.search.get().strip()
        if not query:
            messagebox.showinfo(tr('Search Online'), tr('Type a song name in the search box first.'), parent=self)
            return
        DownloadDialog(self, query, on_done=lambda name: (self.search.set(''), self.load_rows(select=name)))


class DownloadDialog(Toplevel):
    """Show songs info.csv matches for a song name and download the chosen one."""

    def __init__(self, page, query, on_done):
        super().__init__(page.app, bg=C['bg'])
        self.title(tr('Search Online'))
        self.transient(page.app)
        self.resizable(False, False)
        self.on_done = on_done

        song_df = pd.read_csv(INFO_DIR).drop_duplicates(subset='song id').drop_duplicates(subset=['singer', 'song'])
        self.results = song_df[song_df['song'] == query][['song id', 'singer', 'song']].values.tolist()

        label(self, tr('Results for “{query}”', query=query), size=16, weight='bold').pack(anchor=W, padx=16, pady=(14, 6))

        if not self.results:
            label(self, tr('No song with this exact name in songs info.csv.'), color='muted').pack(padx=16, pady=10)
            button(self, tr('Close'), self.destroy, width=100).pack(pady=(4, 14))
            return

        self.lb = Listbox(self, height=min(len(self.results), 8), width=40, activestyle='none')
        for song_id, singer, song in self.results:
            self.lb.insert(END, f'{song}  —  {singer}')
        self.lb.selection_set(0)
        self.lb.pack(padx=16, pady=4)
        self.lb.bind('<Double-1>', lambda e: self.download())

        self.status = label(self, '', size=13, color='muted')
        self.status.pack(pady=4)

        buttonframe = Frame(self)
        buttonframe.pack(pady=(0, 14))
        button(buttonframe, tr('Download Lyric'), self.download, width=140, accent=True).pack(side=LEFT, padx=6)
        button(buttonframe, tr('Cancel'), self.destroy, width=100).pack(side=LEFT, padx=6)

        self.grab_set()

    def download(self):
        if self.lb.curselection() == ():
            return

        song_id, singer, song = self.results[self.lb.curselection()[0]]
        if os.path.exists(song_path(song)) and not confirm(
                self, tr('Song exists'), tr('“{song}” is already downloaded. Download it again?', song=song),
                tr('Download'), default=True):
            return

        self.status.config(text=tr('Downloading…'), fg=C['muted'])
        self.update_idletasks()

        try:
            lc.download_lyric((song_id, singer, song))
        except Exception as e:
            self.status.config(text=tr('Download failed'), fg=C['bad'])
            messagebox.showerror(tr('Download failed'), tr('Could not download “{song}”:\n{error}',
                                                           song=song, error=tr(str(e))), parent=self)
            return

        messagebox.showinfo(tr('Downloaded'), tr('“{song}” by {singer} is ready to practise.',
                                                 song=song, singer=singer), parent=self)
        self.destroy()
        self.on_done(song)


# ------------------------------------------------------------------
#  Lyrics Page
#  -- Jyutping (with tones) above each character; a long line wraps to fit the window
#  -- The jyutping of characters in the word book is highlighted
# ------------------------------------------------------------------

class ScrollFrame(Frame):

    def __init__(self, page):
        super().__init__(page)
        self.canvas = Canvas(self, bg=C['surface'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(self, orient=VERTICAL, command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scrollbar.set)
        self.inner = Frame(self.canvas, bg=C['surface'])
        window = self.canvas.create_window(0, 0, window=self.inner, anchor=NW)

        self.inner.bind('<Configure>', lambda e: self.canvas.configure(scrollregion=self.canvas.bbox(ALL)))
        self.canvas.bind('<Configure>', lambda e: self.canvas.itemconfigure(window, width=e.width))
        page.bind_global('<MouseWheel>', lambda e: self.canvas.yview_scroll(-e.delta, UNITS))

        self.canvas.pack(side=LEFT, fill=BOTH, expand=1)
        scrollbar.pack(side=RIGHT, fill=Y)


class LyricsPage(Page):

    PINYIN_FONT, CHAR_FONT = 22, 12

    def __init__(self, app, song):
        super().__init__(app)
        self.song = song

        bar = header(self, song, lambda: app.show(SongsPage, select=song), home=True)
        button(bar, tr('Pronunciation'), lambda: app.show(SpeakPage, song=song), width=130, accent=True).pack(side=RIGHT)
        button(bar, tr('Dictation'), lambda: app.show(PracticePage, song=song), width=130, accent=True).pack(side=RIGHT, padx=(0, 8))
        self.tones = BooleanVar(value=True)
        ttk.Checkbutton(bar, text=tr('Show tones'), variable=self.tones, command=self.update_tones).pack(side=RIGHT, padx=14)

        label(self, tr('Green jyutping = words in your word book (ones you got wrong before)'),
              size=12, color='muted').pack(anchor=W, padx=16)

        scroll = ScrollFrame(self)
        scroll.pack(fill=BOTH, expand=1, padx=16, pady=(4, 14))

        new_w = lc.read_new_words(W_DIR)
        self.pinyin_labels = []
        cn_l, en_l = load_song(song)

        # room for a line of cells: window width less page padding, frame padding and the scrollbar
        avail = app.winfo_width() - 32 - 40 - 20
        measure = tkfont.Font(font=font(self.PINYIN_FONT)).measure
        probe = Label(self, text='probe', font=font(self.PINYIN_FONT))
        label_pad = probe.winfo_reqwidth() - measure('probe')      # label border and padding
        probe.destroy()

        for cn, en in zip(cn_l, en_l):
            line = Frame(scroll.inner, bg=C['surface'])
            line.pack(anchor=W, padx=20, pady=8)

            chars, syllables, aligned = lyric_pairs(cn, en)

            # Characters and syllables don't line up: show the two lines as they are
            if not aligned:
                self.add_pinyin(line, en, C['fg'], wraplength=avail, justify=LEFT).pack(anchor=W)
                Label(line, text=cn, bg=C['surface'], fg=C['muted'], font=font(self.CHAR_FONT),
                      wraplength=avail, justify=LEFT).pack(anchor=W)
                continue

            # one cell per syllable, packed left to right; a new row when the next one wouldn't fit
            row, used = None, 0
            for char, syllable in zip(chars, syllables):
                width = measure(syllable) + label_pad + 6            # cell padx 3 on each side
                if row is None or used + width > avail:
                    row = Frame(line, bg=C['surface'])
                    row.pack(anchor=W)
                    used = 0
                cell = Frame(row, bg=C['surface'])
                cell.pack(side=LEFT, padx=3, pady=2)
                self.add_pinyin(cell, syllable, C['answer'] if char in new_w else C['fg']).pack()
                Label(cell, text=char, bg=C['surface'], fg=C['muted'], font=font(self.CHAR_FONT)).pack()
                used += width

    def add_pinyin(self, parent, text, color, **kw):
        l = Label(parent, text=text, bg=C['surface'], fg=color, font=font(self.PINYIN_FONT), **kw)
        self.pinyin_labels.append((l, text))
        return l

    def update_tones(self):
        for l, text in self.pinyin_labels:
            l.config(text=text if self.tones.get() else lc.split_words_tones([text])[0])


# ------------------------------------------------------------------
#  Game Page
#  -- A label to display a line of Cantonese lyric
#  -- An Entry to input Cantonese, Enter checks and Enter again goes on
#  -- Wrong syllables show the answer in green and go to the word book
#  -- Words missed in this session can be reviewed in the word book
# ------------------------------------------------------------------

class PracticePage(Page):

    def __init__(self, app, song, start=0):
        super().__init__(app)
        self.song = song
        self.cn_l, en_l = load_song(song)
        # per line: characters, syllables without tones, whether they pair up one to one
        self.lines = [lyric_pairs(cn, lc.split_words_tones([en])[0]) for cn, en in zip(self.cn_l, en_l)]
        self.total = len(self.cn_l)
        self.N = max(0, min(start, self.total - 1))
        self.checked_input = None
        self.session_words = {}         # word -> [pinyin, times missed in this session]
        self.begun = False

        bar = header(self, song, lambda: app.show(SongsPage, select=song), home=True)
        if self.total == 0:
            label(self, tr('This song has no lyrics.'), color='muted').pack(pady=40)
            return

        self.position = label(bar, '', size=14, color='muted')
        self.position.pack(side=RIGHT)

        row = song_mode_row(self, 'dictation')
        self.stats = label(row, '', size=12, color='muted')
        self.stats.pack(side=RIGHT)
        self.bar = ttk.Progressbar(self, maximum=self.total)
        self.bar.pack(fill=X, padx=16, pady=(2, 4))

        frame = Frame(self)
        frame.pack(fill=X, padx=16, pady=6)

        self.display_c_l = StringVar()
        Label(frame, textvariable=self.display_c_l, bg=C['surface2'], font=font(22), height=2).pack(fill=X, pady=5)

        self.e = Entry(frame, font=font(16))
        self.e.pack(fill=X, pady=5, ipady=6)
        self.e.bind('<Return>', lambda e: self.on_return())
        self.e.bind('<Left>', lambda e: self.on_arrow(-1))
        self.e.bind('<Right>', lambda e: self.on_arrow(1))

        self.t = Text(frame, width=1, height=2, font=font(16), wrap=WORD)
        self.t.tag_config('warning', foreground=C['answer'])
        self.t.pack(fill=X, pady=5)

        self.result = label(frame, '', size=14)
        self.result.pack(anchor=W)

        buttonframe = Frame(self)
        buttonframe.pack(pady=6)
        button(buttonframe, '←', lambda: self.move(-1), width=90).pack(side=LEFT, padx=8)
        button(buttonframe, tr('Check'), self.check_lyrics, width=180, accent=True).pack(side=LEFT, padx=8)
        button(buttonframe, '→', lambda: self.move(1), width=90).pack(side=LEFT, padx=8)
        self.restart_button = button(buttonframe, tr('Back to line 1'), self.restart, width=130)    # shown at the end

        row = Frame(self)
        row.pack(fill=X, padx=16, pady=(8, 0))
        label(row, tr('Words to review from this session'), size=13, color='muted').pack(side=LEFT)
        self.review_button = button(row, tr('Review in Word Book ({n})', n=0), self.review_session, width=200)
        self.review_button.config(disabledbackground=C['surface2'], disabledforeground=C['muted'], state=DISABLED)
        self.review_button.pack(side=RIGHT)
        self.t2 = Text(self, width=1, height=4, font=font(14), wrap=WORD)
        self.t2.tag_config('warning', foreground=C['answer'])
        self.t2.pack(fill=BOTH, expand=1, padx=16, pady=(4, 6))

        label(self, tr('Enter: check, Enter again: next line  ·  ← →: change line (nothing typed, or already checked)'),
              size=12, color='muted').pack(pady=(0, 12))

        self.display_new_lyrics()

    def refocus(self):
        if self.total:
            self.e.focus_force()

    def reopen_at(self):
        return {'start': self.N}

    def begin(self):
        """Count the session at the first check or move, not when the page was opened by mistake."""
        if not self.begun:
            self.begun = True
            self.app.progress.start_session(self.song)

    def update_stats(self):
        s = self.app.progress.song_summary(self.song, self.total)
        error = '—' if s['error_rate'] is None else f'{s["error_rate"]:.0%}'
        text = 'Completed {done}/{total} lines ({percent})  ·  error rate {error}  ·  practised {n} time' \
            if s['sessions'] == 1 else \
            'Completed {done}/{total} lines ({percent})  ·  error rate {error}  ·  practised {n} times'
        self.stats.config(text=tr(text, done=s['done'], total=self.total, percent=f'{s["completion"]:.0%}',
                                  error=error, n=s['sessions']))

    def display_new_lyrics(self):
        self.display_c_l.set(self.cn_l[self.N])
        self.position.config(text=tr('Line {n} / {total}', n=self.N + 1, total=self.total))
        self.bar.config(value=self.N + 1)
        self.update_stats()

        self.t.delete('1.0', END)
        self.e.delete(0, END)
        self.result.config(text='')
        self.restart_button.pack_forget()
        self.checked_input = None
        self.e.focus_set()

    def move(self, step):
        if 0 <= self.N + step < self.total:
            self.N += step
            self.begin()
            self.app.progress.set_position(self.song, self.N)
            self.display_new_lyrics()

    def on_arrow(self, step):
        # while an answer is being typed, arrows move the cursor as usual
        if self.e.get() in ('', self.checked_input):
            self.move(step)
            return 'break'

    def on_return(self):
        if self.checked_input is not None and self.e.get() == self.checked_input:
            if self.N < self.total - 1:
                self.move(1)
            else:
                self.finish_song()
        else:
            self.check_lyrics()

    def restart(self):
        self.N = 0
        self.app.progress.set_position(self.song, 0)
        self.display_new_lyrics()

    def finish_song(self):
        self.restart_button.pack(side=LEFT, padx=8)
        n = len(self.session_words)
        if n:
            text = '🎉 You reached the end of the song  ·  {n} word missed this time' if n == 1 else \
                '🎉 You reached the end of the song  ·  {n} words missed this time'
            self.result.config(text=tr(text, n=n), fg=C['good'])
            self.review_button.focus_set()
        else:
            self.result.config(text=tr('🎉 You reached the end of the song  ·  nothing missed this time'), fg=C['good'])

    def check_lyrics(self):
        input_l = self.e.get()
        if input_l.strip() == '':
            self.result.config(text=tr('There is no input'), fg=C['muted'])
            return

        self.begin()
        self.t.delete('1.0', END)

        cn_w, en_l, _ = self.lines[self.N]
        check_words = input_l.lower().split()
        new_w = lc.read_new_words(W_DIR)
        wrong = 0
        missed = []

        # Compare against every syllable of the answer; missing input counts as wrong
        for w in range(len(en_l)):
            word = check_words[w] if w < len(check_words) else ''
            if is_correct(word, en_l[w]):
                self.t.insert(END, f'{en_l[w]}  ')
                continue

            wrong += 1
            self.t.insert(END, en_l[w], 'warning')
            self.t.insert(END, '  ')

            # lines that don't pair up (English words, odd lines) are paired by position
            if w >= len(cn_w) or not is_chinese(cn_w[w]):
                continue

            # add to word book
            lc.add_new_words(new_w, cn_w[w], en_l[w])
            self.app.progress.demote(cn_w[w])
            missed.append(cn_w[w])
            self.session_words.setdefault(cn_w[w], [en_l[w], 0])[1] += 1

        if wrong:
            lc.output_new_words(W_DIR, new_w)
            self.result.config(text=tr('✗ {n} wrong — answers in green  ·  Enter for next line', n=wrong), fg=C['bad'])
        else:
            self.result.config(text=tr('✓ All correct  ·  Enter for next line'), fg=C['good'])

        self.app.progress.record_check(self.song, self.N, len(en_l), wrong, missed)
        self.checked_input = input_l
        self.show_session_words()
        self.update_stats()

    def show_session_words(self):
        self.t2.delete('1.0', END)
        for word, (pinyin, n) in self.session_words.items():
            self.t2.insert(END, f'{word}: ')
            self.t2.insert(END, pinyin, 'warning')
            self.t2.insert(END, (f' ×{n}' if n > 1 else '') + '\t')

        n = len(self.session_words)
        self.review_button.config(text=tr('Review in Word Book ({n})', n=n), state=NORMAL if n else DISABLED)

    def review_session(self):
        if self.session_words:
            misses = {word: n for word, (_, n) in self.session_words.items()}
            self.app.show(WordsPage, session=(self.song, misses))


# ------------------------------------------------------------------
#  Recording pages
#  -- A key or a button starts and stops the recording; two speech models listen to it
#  -- LyricCells draws characters under their jyutping and colours them from a check
#  -- RecordingPage is shared by the lyric lines and the flashcards, CardPage by both kinds of flashcards
# ------------------------------------------------------------------

class LyricCells(Frame):
    """A lyric line, one cell per character: jyutping, character, and what was heard."""

    SYLLABLE_FONT, CHAR_FONT, HEARD_FONT = 18, 26, 13

    def __init__(self, parent, app, bg):
        super().__init__(parent, bg=bg)
        self.app, self.bg = app, bg
        self.cells = []                 # per character: (syllable labels, character label, heard label)

    def clear(self):
        self.cells = []
        for w in self.winfo_children():
            w.destroy()

    def show_plain(self, cn, en):
        """A line whose characters and jyutping don't pair up."""
        self.clear()
        avail = self.app.winfo_width() - 72
        Label(self, text=cn, bg=self.bg, font=font(22), wraplength=avail).pack()
        Label(self, text=en, bg=self.bg, fg=C['muted'], font=font(14), wraplength=avail).pack()

    def show(self, cn, syllables):
        """One cell per syllable, a new row when the next one wouldn't fit; spaces in cn stay as gaps."""
        self.clear()
        bg, avail = self.bg, self.app.winfo_width() - 72
        syllable_width = tkfont.Font(font=font(self.SYLLABLE_FONT)).measure
        char_width = tkfont.Font(font=font(self.CHAR_FONT)).measure('中')
        syllables = iter(syllables)
        row, used = None, 0
        for c in cn:
            if not CJK.fullmatch(c):
                if c.isspace() and row is not None:
                    Frame(row, bg=bg, width=18, height=1).pack(side=LEFT)
                    used += 18
                continue
            s = next(syllables)
            width = max(syllable_width(s.raw), char_width) + 14
            if row is None or used + width > avail:
                row = Frame(self, bg=bg)
                row.pack()
                used = 0
            cell = Frame(row, bg=bg)
            cell.pack(side=LEFT, padx=5, pady=2)
            top = Frame(cell, bg=bg)
            top.pack()
            parts = [Label(top, text=part, bg=bg, font=font(self.SYLLABLE_FONT), padx=0, bd=0)
                     for part in syllable_parts(s.raw)]
            for part in parts:
                part.pack(side=LEFT)
            char = Label(cell, text=s.char, bg=bg, font=font(self.CHAR_FONT))
            char.pack()
            heard = Label(cell, text='', bg=bg, font=font(self.HEARD_FONT))
            heard.pack()
            self.cells.append((parts, char, heard))
            used += width

    def paint(self, checks=None, hidden=False, focus=None):
        """checks: a CharCheck or None (not judged) per character. hidden: hide the jyutping.
        focus: index of the character a flashcard is about.
        """
        for n, ((initial, final, tone), char, heard) in enumerate(self.cells):
            check = checks[n] if checks else None
            plain = self.bg if hidden else C['fg']
            colors = {'initial': plain, 'final': plain, 'char': C['accent'] if n == focus else C['fg'], 'heard': ''}
            if check is not None and not check.flagged:
                colors['initial'] = colors['final'] = C['good']
            elif check is not None:
                mark = C['warn'] if check.lazy else C['bad']
                wrong = {'initial': ['initial'], 'final': ['final']}.get(check.verdict.value, ['initial', 'final'])
                # nothing to colour when the wrong part is empty (zero initial) or the token is kept whole
                if not all(part.cget('text') for part in (initial, final)):
                    wrong = ['initial', 'final']
                colors['initial'] = colors['final'] = C['good']
                for part in wrong:
                    colors[part] = mark
                colors['char'] = mark
                colors['heard'] = check.heard or '—'
                heard.config(fg=mark)
            initial.config(fg=colors['initial'])
            final.config(fg=colors['final'])
            tone.config(fg=self.bg if hidden else C['muted'])
            char.config(fg=colors['char'])
            heard.config(text=colors['heard'])


class RecordingPage(Page):
    """Recording and checking. A subclass calls build_controls() and start(), and fills in the methods below."""

    START_TIMEOUT = 4       # seconds to wait for the microphone to deliver audio
    REPEAT_GAP = 30         # ms
    # ms to go on recording after the key is let go, so the last sound isn't cut: until it is quiet, within these
    HOLD_TAIL = 100, 250
    HOLD_MIN = 0.5          # seconds; a shorter hold was a tap
    PRELOAD = True          # load the speech models when the page opens, not with the first recording
    # texts in English, translated where they are shown
    PROMPT = ''             # what to do once recording, e.g. 'sing or read the line'
    HINT = ''               # the other keys of the page
    CANT_CHECK = ''         # shown when can_record() is False
    LOCKED_HINT = ''        # the keys while the page is locked
    NO_MODELS = 'Speech models not found in {folder}'
    PLAY_KEYS = {'voice': 'listen_key', 'mine': 'replay_key'}       # the sounds of the page and their keys

    def __init__(self, app):
        super().__init__(app)
        self.state = 'loading'          # loading, unavailable, ready, starting, recording, checking
        self.recorder = None            # the recording in progress
        self.result = None              # status text and colour of the check on screen
        self.reason = ''                # why the check is unavailable
        self.key_ups = {}               # key -> job that will take its release as real
        self.release_job = None         # hold mode: the key was let go, the recording is about to end
        self.audio = None               # the last recording of the line or card on screen
        self.playback = None            # the sound being played
        self.playing = None             # which one: 'voice', 'phrase' or 'mine'
        self.listened = 'voice'         # the example heard last, 'voice' or 'phrase': what a new speed is tried on
        self.record_button = None
        self.last_toggle = 0
        self.started_at = 0
        self.closed = False

    # --------------------------------------------------------------
    #  For the subclass
    # --------------------------------------------------------------

    @property
    def locked(self):
        """True while a sound would give the answer away. Keys are typed into the page's entry then."""
        return False

    def on_locked_key(self, e, key):
        """A key while the page is locked."""

    def can_record(self):
        return True

    def clear_check(self):
        """A new recording starts: take the last result off the screen."""

    def checker_job(self):
        """A function from (audio, report) to the result of the check. It runs on another thread and
        may call report with a first result, which goes to show_first.
        """
        raise NotImplementedError

    def show_first(self, value):
        """Show a first result; the check is still running."""

    def show_check(self, value):
        """Show the result of the check and set self.result."""
        raise NotImplementedError

    def spoken_text(self):
        """What the Cantonese voice says."""
        raise NotImplementedError

    def spoken_phrase(self):
        """What it says for the whole phrase, on pages with 'phrase' in PLAY_KEYS."""
        raise NotImplementedError

    def move(self, step):
        """Left and Right."""

    def on_enter(self):
        self.move(1)

    # --------------------------------------------------------------
    #  Widgets
    # --------------------------------------------------------------

    def build_controls(self, side=TOP):
        controls = Frame(self)
        controls.pack(side=side, fill=X)
        self.status = label(controls, '', size=14, wraplength=720)
        self.status.pack(pady=(10, 4))
        self.meter = ttk.Progressbar(controls, maximum=100, length=320)
        self.meter.pack()

        buttonframe = Frame(controls)
        buttonframe.pack(pady=10)
        self.record_button = button(buttonframe, '', lambda: self.hold or self.toggle(), width=240, accent=True)
        self.record_button.bind('<ButtonPress-1>', lambda e: self.hold and self.press(), add='+')
        self.record_button.bind('<ButtonRelease-1>', lambda e: self.release(), add='+')
        left, right = self.build_side_buttons(buttonframe)
        for b in (left, self.record_button, right):
            b.pack(side=LEFT, padx=8)

        playframe = Frame(controls)
        playframe.pack(pady=(0, 10))
        commands = {'voice': self.listen, 'phrase': lambda: self.listen('phrase'), 'mine': self.play_recording}
        self.play_buttons = {kind: button(playframe, '', commands[kind], width=170) for kind in self.PLAY_KEYS}
        for kind in self.PLAY_KEYS:
            if kind != 'mine':
                self.play_buttons[kind].pack(side=LEFT, padx=(0, 8))
        label(playframe, tr('Speed'), size=12, color='muted').pack(side=LEFT)
        self.speed_buttons = {}
        for speed in SPEEDS:
            b = self.speed_buttons[speed] = button(playframe, str(speed), lambda speed=speed: self.change_speed(speed), width=34)
            b.pack(side=LEFT, padx=2)
        self.play_buttons['mine'].pack(side=LEFT, padx=(12, 0))

        # takefocus=0: a focused button would fire on Space, the default record key
        for b in (left, self.record_button, right, *self.play_buttons.values(), *self.speed_buttons.values()):
            b.config(takefocus=0, disabledbackground=C['surface2'], disabledforeground=C['muted'])

    def build_side_buttons(self, parent):
        """The buttons left and right of the record button."""
        return (button(parent, '←', lambda: self.move(-1), width=90),
                button(parent, '→', lambda: self.move(1), width=90))

    def build_settings_button(self, parent, padx=0):
        self.settings_button = button(parent, tr('Settings'), self.app.open_settings, width=100)
        self.settings_button.config(takefocus=0)
        self.settings_button.pack(side=RIGHT, padx=padx)

    def build_hint(self):
        self.hint = label(self, '', size=12, color='muted')
        self.hint.pack(side=BOTTOM, pady=(0, 12))

    def start(self):
        self.bind_global('<KeyPress>', self.on_key)
        self.bind_global('<KeyRelease>', self.on_key_release)
        # another window or app comes to the front: the key's release would never arrive here
        self.bind_global('<Deactivate>', lambda e: self.release())
        self.focus_set()
        self.load_checker()

    def destroy(self):
        self.closed = True
        self.discard_recording()
        if self.playback is not None:
            self.playback.stop()
        super().destroy()

    # --------------------------------------------------------------
    #  Work off the Tk thread
    # --------------------------------------------------------------

    def run_async(self, work, done, progress=None):
        """Run work() on a thread, then done(ok, result or exception) on the Tk thread.
        With progress, work gets a function to call with values; progress(value) gets them on the Tk thread.
        """
        result = queue.Queue()

        def target():
            try:
                result.put((True, work() if progress is None else work(lambda value: result.put((None, value)))))
            except Exception as e:
                traceback.print_exc()
                result.put((False, e))

        def poll():
            if self.closed:
                return
            try:
                ok, value = result.get_nowait()
            except queue.Empty:
                self.after(20, poll)
                return
            if ok is None:
                progress(value)
                poll()
            else:
                done(ok, value)

        threading.Thread(target=target, daemon=True).start()
        poll()

    def load_checker(self):
        if self.app.checker is not None:
            self.set_state('ready')
        elif missing_files(MODEL_DIR):
            self.set_state('unavailable', tr(self.NO_MODELS, folder=os.path.abspath(MODEL_DIR)))
        elif not self.PRELOAD:
            self.set_state('ready')
        else:
            def done(ok, error):
                if ok:
                    self.set_state('ready')
                else:
                    self.set_state('unavailable', tr('Pronunciation check is not available on this Mac: {error}', error=error))

            self.set_state('loading')
            self.run_async(self.app.load_checker, done)

    # --------------------------------------------------------------
    #  State and keys
    # --------------------------------------------------------------

    @property
    def record_key(self):
        return self.app.key('record_key')

    @property
    def speed(self):
        speed = self.app.settings.get('voice_speed')
        return speed if speed in SPEEDS else NORMAL_SPEED

    @property
    def hold(self):
        """True when the key is held while speaking, False when it is pressed twice."""
        return self.app.settings.get('record_mode') == 'hold'

    def settings_changed(self):
        if self.record_button is not None and self.record_button.winfo_exists():
            self.set_state(self.state)

    def set_state(self, state, message=None, color='muted'):
        """Switch state and update the button; message replaces the state's own status text."""
        self.state = state
        key, hold = key_name(self.record_key), self.hold
        text, enabled = {
            'loading': ('Loading speech models…', False),
            'unavailable': ('● Record', False),
            'ready': ('● Hold to record ({key})' if hold else '● Record ({key})', self.can_record()),
            'starting': ('Starting microphone…', False),
            'recording': ('● Let go to check' if hold else '■ Stop and check ({key})', True),
            'checking': ('Checking…', False),
        }[state]
        self.record_button.config(text=tr(text, key=key), state=NORMAL if enabled else DISABLED)
        self.update_play_buttons()
        self.hint.config(text=tr(self.LOCKED_HINT) if self.locked else '  ·  '.join((
            tr('Hold {key}: record' if hold else '{key}: start / stop recording', key=key),
            tr('1–{n}: listen at that speed', n=max(SPEEDS)), tr(self.HINT))))

        if state == 'unavailable' and message is not None:
            self.reason = message
        if message is None:
            message, color = {
                'loading': (tr('Loading speech models…'), 'muted'),
                'unavailable': (self.reason, 'muted'),
                'ready': self.result or (tr('Hold {key} and {prompt}' if hold else 'Press {key}, then {prompt}',
                                            key=key, prompt=tr(self.PROMPT)), 'muted'),
                'starting': (tr('Starting microphone… wait'), 'muted'),
                'recording': (tr('● Recording'), 'bad'),
                'checking': (tr('Listening to your recording…'), 'muted'),
            }[state]
            if self.locked or state == 'ready' and not self.can_record():
                message, color = tr(self.CANT_CHECK), 'muted'
        self.status.config(text=message, fg=C[color])

    def on_key(self, e):
        # not ours: a key for another window (a dropdown's list) and shortcuts with Control or Command
        if not isinstance(e.widget, Misc) or e.widget.winfo_toplevel() is not self.app:
            return None
        modifiers = e.state if isinstance(e.state, int) else 0
        if modifiers & 0x000C:
            return None
        if e.keysym in self.key_ups:            # key repeat, see on_key_release
            self.after_cancel(self.key_ups.pop(e.keysym))
            return 'break'

        key = plain_key(e)
        if self.locked:
            return self.on_locked_key(e, key)
        if key == self.record_key:
            self.press()
        elif key == 'Left':
            self.move(-1)
        elif key == 'Right':
            self.move(1)
        elif key == self.app.key('listen_key'):
            self.listen()
        elif key == self.app.key('phrase_key') and 'phrase' in self.PLAY_KEYS:
            self.listen('phrase')
        elif key == self.app.key('replay_key'):
            self.play_recording()
        elif key.isdigit() and int(key) in SPEEDS:
            self.change_speed(int(key))
        elif key == 'Return':
            self.on_enter()
        else:
            return None
        return 'break'

    def on_key_release(self, e):
        """macOS repeats a held key as release and press at once, so a release counts only when no press follows."""
        keysym, key = e.keysym, plain_key(e)

        def key_up():
            self.key_ups.pop(keysym, None)
            if key == self.record_key:
                self.release()

        if keysym in self.key_ups:
            self.after_cancel(self.key_ups[keysym])
        self.key_ups[keysym] = self.after(self.REPEAT_GAP, key_up)

    def drop_recording(self):
        if self.state in ('starting', 'recording'):
            self.discard_recording()
            self.set_state('ready')

    def can_move(self):
        """Moving on drops a recording in progress; a check that is running is waited for."""
        self.drop_recording()
        return self.state != 'checking'

    # --------------------------------------------------------------
    #  Record and check
    # --------------------------------------------------------------

    def press(self):
        """The record key goes down, or the mouse on the record button."""
        if not self.hold:
            self.toggle()
        elif self.release_job is not None:      # pressed again at once: go on with the same recording
            self.cancel_release()
        elif self.state == 'ready' and self.can_record():
            self.start_recording()

    def release(self):
        """The record key or the mouse button goes up. Ends the recording when the key is to be held."""
        if self.hold and self.state in ('starting', 'recording') and self.release_job is None:
            shortest, longest = self.HOLD_TAIL
            self.release_job = self.after(shortest, self.on_released, time.monotonic() + (longest - shortest) / 1000)

    def on_released(self, latest):
        """End the recording once it is quiet, at the latest at that time."""
        if self.state == 'recording' and not self.recorder.quiet and time.monotonic() < latest:
            self.release_job = self.after(20, self.on_released, latest)
            return
        self.release_job = None
        if self.state == 'recording' and self.recorder.seconds >= self.HOLD_MIN:
            self.stop_recording()
        else:
            self.discard_recording()
            self.set_state('ready', tr('Too short. Keep {key} down until you have finished', key=key_name(self.record_key)), 'bad')

    def cancel_release(self):
        if self.release_job is not None:
            self.after_cancel(self.release_job)
            self.release_job = None

    def toggle(self):
        """Start a recording, or stop it and check."""
        now = time.monotonic()
        if now - self.last_toggle < 0.4:        # a focused button fires on Space as well
            return
        self.last_toggle = now
        if self.state == 'ready' and self.can_record():
            self.start_recording()
        elif self.state == 'recording':
            self.stop_recording()

    # Recorder.start and Recorder.stop never run on the Tk thread: if the audio system hangs,
    # the window keeps working.

    def start_recording(self):
        self.recorder = recorder = Recorder()

        def done(ok, error):
            if not ok and self.recorder is recorder:
                self.recorder = None
                self.set_state('ready', tr('Could not open the microphone: {error}', error=error), 'bad')

        self.stop_playing()
        self.result = self.audio = None
        self.clear_check()
        self.set_state('starting')
        self.started_at = time.monotonic()
        self.run_async(recorder.start, done)
        if self.app.checker is None:            # loads while the user speaks
            self.run_async(self.app.load_checker, lambda ok, error: None)
        self.tick(recorder)

    def discard_recording(self):
        self.cancel_release()
        if self.recorder is not None:
            threading.Thread(target=self.recorder.stop, daemon=True).start()
            self.recorder = None

    def tick(self, recorder):
        """While recording: wait for the microphone, then show the level and the time."""
        if self.closed or self.recorder is not recorder:
            if not self.closed and self.recorder is None:
                self.meter.config(value=0)
            return
        if self.state == 'starting':
            if recorder.started:
                self.set_state('recording')
            elif time.monotonic() - self.started_at > self.START_TIMEOUT:
                self.discard_recording()
                self.set_state('ready', tr('The microphone did not start. Check the input device in System Settings → Sound'),
                               'bad')
                return
        if self.state == 'recording':
            seconds = recorder.seconds
            self.meter.config(value=min(100, recorder.level ** 0.5 * 100))
            text = '● Recording  {seconds} s  ·  {prompt}, then let go of {key}' if self.hold else \
                '● Recording  {seconds} s  ·  {prompt}, then press {key}'
            self.status.config(text=tr(text, seconds=f'{seconds:.1f}', prompt=tr(self.PROMPT), key=key_name(self.record_key)))
            if seconds >= MAX_SECONDS:
                self.stop_recording()
                return
        self.after(50, lambda: self.tick(recorder))

    def stop_recording(self):
        self.cancel_release()
        recorder, check = self.recorder, self.checker_job()
        self.recorder = None
        self.meter.config(value=0)
        self.set_state('checking')

        def work(report):
            """The recording and the result of its check, or None, None when there is no voice in it."""
            audio = prepare(recorder.stop())
            return audio, None if audio is None else check(audio, report)

        self.run_async(work, self.on_checked, self.show_first)

    def on_checked(self, ok, value):
        if not ok:
            self.clear_check()
            self.set_state('ready', tr('The check failed: {error}', error=value), 'bad')
            return
        self.audio, result = value
        if self.audio is None:
            self.set_state('ready', tr('No voice was recorded. If this keeps happening, allow the microphone in '
                                       'System Settings → Privacy & Security → Microphone'), 'bad')
        else:
            self.show_check(result)
            self.set_state('ready')

    # --------------------------------------------------------------
    #  Listen: the Cantonese voice and the own recording
    # --------------------------------------------------------------

    def can_play(self):
        return not self.locked and self.state not in ('starting', 'recording')

    def listen(self, kind='voice'):
        """Play the example: the line or the card's character, or with 'phrase' the whole phrase of the card."""
        if not self.can_play():
            return
        self.listened = kind
        text, speed = self.spoken_phrase() if kind == 'phrase' else self.spoken_text(), self.speed
        self.play(kind, lambda: self.app.voice.say(text, speed))

    def change_speed(self, speed):
        """Change the speed and play the example heard last from the beginning."""
        if not self.can_play():
            return
        self.stop_playing()
        if speed != self.speed:
            self.app.change_setting('voice_speed', speed)
        self.listen(self.listened)

    def play_recording(self):
        audio = self.audio
        if audio is not None:
            self.play('mine', lambda: (audio, SAMPLE_RATE))

    def play(self, kind, source):
        """Play a sound. The same button or key again stops it, another one takes over."""
        if not self.can_play():
            return
        again = kind == self.playing
        self.stop_playing()
        if again:
            return
        self.playback = playback = Playback(source)
        self.playing = kind
        self.update_play_buttons()

        def done(ok, error):
            if self.playback is playback:
                self.stop_playing()
                if not ok:
                    self.status.config(text=tr('Could not play the sound: {error}', error=tr(str(error))), fg=C['bad'])

        self.run_async(playback.run, done)

    def stop_playing(self):
        if self.playback is not None:
            self.playback.stop()
            self.playback = self.playing = None
            self.update_play_buttons()

    def update_play_buttons(self):
        state = NORMAL if self.can_play() else DISABLED
        for kind, setting in self.PLAY_KEYS.items():
            key = key_name(self.app.key(setting)).replace('Option', '⌥').replace('Shift', '⇧')      # short enough to fit
            text = tr('■ Stop') if kind == self.playing else tr('▶ {name} ({key})', name=tr(KEYS[setting][0]), key=key)
            self.play_buttons[kind].config(text=text, state=DISABLED if kind == 'mine' and self.audio is None else state)
        for speed, b in self.speed_buttons.items():
            b.config(bg=C['accent'] if speed == self.speed else C['button'], state=state)


def phrases_with(char, songs):
    """(song, phrase, its syllables, index of char) for the places char occurs in these songs.
    A phrase is the part of a lyric line between spaces, or the whole line when that part is very short.
    """
    found = []
    for song in songs:
        if not os.path.exists(song_path(song)):
            continue
        for cn, en in zip(*load_song(song)):
            try:
                syllables = parse_line(cn, en)
            except LyricsFormatError:
                continue
            start = 0
            for part in cn.split():
                end = start + len(CJK.findall(part))
                chars = [s.char for s in syllables[start:end]]
                if char in chars:
                    if len(chars) >= 3:
                        found.append((song, part, syllables[start:end], chars.index(char)))
                    else:
                        found.append((song, cn, syllables, start + chars.index(char)))
                start = end
    return found


def pick_phrase(char, songs, turn, fits=lambda syllable: True):
    """One of phrases_with, another one each turn; None if there are none. fits: accepts the syllable of char."""
    found = [f for f in phrases_with(char, songs) if fits(f[2][f[3]])]
    return found[turn % len(found)] if found else None


class CardPage(RecordingPage):
    """A flashcard about one character, shown in a phrase of a song. Only that character is judged; the recording
    may hold the whole phrase or the character alone, which is judged less reliably. Both can be listened to.
    """

    PROMPT = 'read the character or the whole phrase'
    HINT = '← →: change card  ·  Enter: next card'
    CHAR_FONT, SMALL_CHAR_FONT = 90, 34
    PLAY_KEYS = {'voice': 'listen_key', 'phrase': 'phrase_key', 'mine': 'replay_key'}

    def build_card(self):
        """The card with its big character and a line about it. Call it last: it gets the room that is left."""
        self.card = Frame(self, bg=C['surface'])
        self.card.pack(fill=BOTH, expand=1, padx=60, pady=6)
        self.char = Label(self.card, text='中', bg=C['surface'], font=font(self.CHAR_FONT))
        self.char.pack(pady=(10, 0))
        self.char_height = self.char.winfo_reqheight()
        self.info = Label(self.card, bg=C['surface'], fg=C['muted'], font=font(13))
        self.info.pack()
        self.card.bind('<Configure>', lambda e: self.fit_card())

    def fit_card(self):
        """Make the big character smaller when the phrase under it would be cut off."""
        self.update_idletasks()
        needed = self.card.winfo_reqheight() - self.char.winfo_reqheight() + self.char_height
        room = self.card.winfo_height()         # 1 until the page is on screen
        self.char.config(font=font(self.SMALL_CHAR_FONT if 1 < room < needed else self.CHAR_FONT))

    def target(self):
        """The syllables of the phrase and the index of the card's character."""
        raise NotImplementedError

    def phrase_text(self):
        """The phrase as written in the lyrics."""
        raise NotImplementedError

    def card_check(self):
        """The last CharCheck of the card on screen, or None."""
        raise NotImplementedError

    def jyutping_hidden(self):
        return False

    def spoken_text(self):
        syllables, index = self.target()
        return spoken(syllables[index].char, syllables[index].raw)

    def spoken_phrase(self):
        return spoken_line(self.phrase_text(), self.target()[0])

    def checker_job(self):
        syllables, index = self.target()
        return lambda audio, report: self.app.load_checker().check_one(syllables, index, audio)

    def paint(self):
        syllables, index = self.target()
        check = self.card_check()
        self.line.paint([check if n == index else None for n in range(len(syllables))],
                        hidden=self.jyutping_hidden() and check is None, focus=index)

    def result_text(self, check):
        if not check.flagged:
            return tr('✓ Sounds right  ·  Enter for next card'), 'good'
        if check.lazy:
            return tr('~ Lazy sound: heard {heard}, counted as right  ·  Enter for next card', heard=check.heard), 'warn'
        text = '✗ {char} {jyutping}: heard {heard}  ·  Listen, then record it again' if check.heard else \
            '✗ {char} {jyutping}: not heard  ·  Listen, then record it again'
        return tr(text, char=check.reference.char, jyutping=check.reference.raw, heard=check.heard), 'bad'


# ------------------------------------------------------------------
#  Pronunciation Page
#  -- A lyric line with its jyutping; a key starts and stops the recording
#  -- A character both models judge wrong is marked, on the part that sounded
#     different (initial or final), with what was heard
#  -- Tones are not checked
#  -- Marked characters go to pronunciation.json; the dictation word book is not touched
# ------------------------------------------------------------------

class SpeakPage(RecordingPage):

    PROMPT = 'sing or read the line'
    HINT = '← →: change line  ·  Enter: next line'
    CANT_CHECK = "This line can't be checked: its characters and jyutping don't pair up one to one"

    def __init__(self, app, song, start=None):
        super().__init__(app)
        self.song = song
        self.cn_l, self.en_l = load_song(song)
        self.total = len(self.cn_l)
        self.N = max(0, min(app.history.position(song) if start is None else start, self.total - 1))
        self.syllables = None           # None when the line can't be checked
        self.checks = None              # result of the last check of this line
        self.session = {}               # character -> [jyutping, times marked in this session, colour tag]

        bar = header(self, song, lambda: app.show(SongsPage, select=song), home=True)
        if self.total == 0:
            label(self, tr('This song has no lyrics.'), color='muted').pack(pady=40)
            return

        self.position = label(bar, '', size=14, color='muted')
        self.position.pack(side=RIGHT)
        row = song_mode_row(self, 'pronunciation')
        self.build_settings_button(row)
        self.show_jyutping = BooleanVar(value=True)
        ttk.Checkbutton(row, text=tr('Show jyutping'), variable=self.show_jyutping, command=self.paint,
                        takefocus=0).pack(side=RIGHT, padx=14)

        self.bar = ttk.Progressbar(self, maximum=self.total)
        self.bar.pack(fill=X, padx=16, pady=(2, 6))

        panel = Frame(self, bg=C['surface2'])
        panel.pack(fill=X, padx=16, pady=4)
        self.line = LyricCells(panel, app, C['surface2'])
        self.line.pack(pady=12)

        label(self, tr('Red: sounded different, with what was heard below  ·  Amber: lazy sound (懒音), common in casual speech'
                       '  ·  Tones are not checked'), size=12, color='muted').pack(pady=(2, 0))
        self.build_controls()
        self.build_hint()

        row = Frame(self)
        row.pack(fill=X, padx=16, pady=(8, 0))
        label(row, tr('Marked in this session'), size=13, color='muted').pack(side=LEFT)
        book = button(row, tr('Pronunciation Book'), lambda: app.show(SpeakBookPage, songs={song}), width=170)
        book.config(takefocus=0)
        book.pack(side=RIGHT)
        self.t2 = Text(self, width=1, height=4, font=font(14), wrap=WORD, state=DISABLED, takefocus=0)
        self.t2.tag_config('bad', foreground=C['bad'])
        self.t2.tag_config('warn', foreground=C['warn'])
        self.t2.pack(fill=BOTH, expand=1, padx=16, pady=(4, 6))

        self.show_line()
        self.start()

    def reopen_at(self):
        return {'start': self.N}

    def show_line(self):
        cn, en = self.cn_l[self.N], self.en_l[self.N]
        self.position.config(text=tr('Line {n} / {total}', n=self.N + 1, total=self.total))
        self.bar.config(value=self.N + 1)
        self.stop_playing()
        self.checks = self.result = self.audio = None
        try:
            self.syllables = parse_line(cn, en)
        except LyricsFormatError:
            self.syllables = None
            self.line.show_plain(cn, en)
            return
        self.line.show(cn, self.syllables)
        self.paint()

    def paint(self):
        self.line.paint(self.checks, hidden=not self.show_jyutping.get() and self.checks is None)

    def move(self, step):
        if not self.can_move():
            return
        if not 0 <= self.N + step < self.total:
            if step > 0 and self.state == 'ready':
                self.status.config(text=tr('🎉 You reached the end of the song'), fg=C['good'])
            return
        self.N += step
        self.app.history.set_position(self.song, self.N)
        self.show_line()
        self.set_state(self.state)

    def spoken_text(self):
        return spoken_line(self.cn_l[self.N], self.syllables)

    def can_record(self):
        return self.syllables is not None

    def clear_check(self):
        self.checks = None
        self.paint()

    def checker_job(self):
        syllables = self.syllables
        return lambda audio, report: self.app.load_checker().check(syllables, audio, report)

    def show_first(self, checks):
        self.checks = checks
        self.paint()

    def show_check(self, checks):
        self.checks = checks
        self.paint()
        self.app.history.record_line(self.song, checks)
        for c in checks:
            if c.flagged:
                entry = self.session.setdefault(c.reference.char, [c.reference.raw, 0, 'warn'])
                entry[1] += 1
                if not c.lazy:
                    entry[2] = 'bad'
        self.show_session()

        lazy = sum(c.lazy for c in checks)
        off = sum(c.flagged for c in checks) - lazy
        if off or lazy:
            parts = ([tr('{n} sounded different', n=off)] if off else []) + \
                    ([tr('{n} lazy sound' if lazy == 1 else '{n} lazy sounds', n=lazy)] if lazy else [])
            self.result = (tr('{marks}  ·  Enter for next line', marks=('✗ ' if off else '~ ') + ' · '.join(parts)),
                           'bad' if off else 'warn')
        else:
            self.result = (tr('✓ Sounds right  ·  Enter for next line'), 'good')

    def show_session(self):
        self.t2.config(state=NORMAL)
        self.t2.delete('1.0', END)
        for word, (pinyin, n, tag) in self.session.items():
            self.t2.insert(END, f'{word}: ')
            self.t2.insert(END, pinyin, tag)
            self.t2.insert(END, (f' ×{n}' if n > 1 else '') + '\t')
        self.t2.config(state=DISABLED)


# ------------------------------------------------------------------
#  New Words Page
#  -- Word book with mistakes and flashcard level, sortable by column
#  -- Songs column: which songs a word was missed in; dropdown filters by song
#  -- Right after practising a song: only the words missed in that session
#  -- Highlight, delete, clear, start flashcards
# ------------------------------------------------------------------

class WordsPage(Page):

    COLUMNS = [
        ('no', '#', 40, CENTER),
        ('word', 'Word', 56, CENTER),
        ('pinyin', 'Pinyin', 96, W),
        ('initial', '声母', 54, CENTER),
        ('final', '韵母', 64, CENTER),
        ('tone', '声调', 50, CENTER),
        ('count', 'Mistakes', 80, CENTER),
        ('songs', 'Songs', 150, W),
        ('level', 'Level', 84, CENTER),
        ('due', 'Next review', 96, CENTER),
    ]

    # shown before Songs right after practising a song: times missed in that session
    SESSION_COLUMN = ('session', 'This time', 80, CENTER)

    SORT_KEYS = {
        'no': lambda v: v['_order'],
        'word': lambda v: get(v['word']),
        'pinyin': lambda v: v['pinyin'],
        # initials and finals in Jyutping table order
        'initial': lambda v: v['_initial_key'],
        'final': lambda v: v['_final_key'],
        'tone': lambda v: v['_tone_key'],
        'count': lambda v: v['count'],
        'session': lambda v: v['session'],
        'level': lambda v: v['_box'],
        'due': lambda v: v['_due'] or '',
    }

    FILTER_TOKENS = {
        'initial': lambda v: v['_initials'],
        'final': lambda v: v['_finals'],
        'tone': lambda v: v['_tones'],
        'songs': lambda v: v['_songs'] or [''],
    }

    TOKEN_KEYS = {
        'initial': lambda t: jyutping.sort_key(t, '')[0],
        'final': lambda t: jyutping.sort_key('b', t)[1],
        'songs': lambda t: (t == '', get(t)),
        'level': lambda t: t.count('●'),
        'due': lambda t: {tr('new'): -2, tr('today'): -1, tr('tomorrow'): 1}.get(t) or int(re.sub(r'\D', '', t) or 0),
    }

    def __init__(self, app, songs=None, session=None):
        """songs: show only words missed in these songs; a set, empty for all (None keeps the last filter).
        session: (song, {word: times missed}) right after practising a song: only those words.
        """
        super().__init__(app)
        self.new_w = lc.read_new_words(W_DIR)
        self.tones = tone_index()
        self.session = session

        if session:
            bar = header(self, tr('{song}  ·  missed this time', song=session[0]),
                         lambda: app.show(SongsPage, select=session[0]), home=True)
            columns = list(self.COLUMNS)
            columns.insert([c[0] for c in columns].index('songs'), self.SESSION_COLUMN)
            view, default_sort = app.session_view, [('session', True)]
        else:
            bar = header(self, tr('Word Book'), lambda: app.show(HomePage))
            columns, view, default_sort = self.COLUMNS, app.word_view, [('no', False)]
            filters = song_filter(view, songs, app.progress.songs_with_misses())
            self.song_box, self.song_var = song_picker(bar, app, filters.get('songs'), self.select_songs)
            self.song_box.pack(side=LEFT)

        button(bar, tr('Flashcards'), self.flashcards, width=130, accent=True).pack(side=RIGHT)
        row = bar if session else mode_row(self, 'dictation', lambda: app.show(WordsPage), lambda: app.show(SpeakBookPage))
        self.summary = label(row, '', size=13, color='muted')
        self.summary.pack(side=RIGHT, padx=14 if session else 0)

        sort_keys = {**self.SORT_KEYS, 'songs': self.songs_key}
        self.table = SortableTree(self, columns, sort_keys, view, default_sort,
                                  self.FILTER_TOKENS, self.TOKEN_KEYS, on_change=self.update_summary)
        self.table.tree.tag_configure('highlight', foreground=C['answer'])
        self.table.pack(fill=BOTH, expand=1, padx=16, pady=6)

        label(self, tr('Click header: sort  ·  Shift-click: add sort level  ·  right-click: filter  ·  '
                       'drag header border: resize'), size=12, color='muted').pack()

        buttonframe = Frame(self)
        buttonframe.pack(pady=(6, 14))
        button(buttonframe, tr('Highlight'), self.highlight_item).pack(side=LEFT, padx=8)
        button(buttonframe, tr('Delete'), self.delete_item).pack(side=LEFT, padx=8)
        button(buttonframe, tr('Clear'), self.clear_items).pack(side=LEFT, padx=8)
        button(buttonframe, tr('Reset View'), self.table.reset, width=110).pack(side=LEFT, padx=8)

        self.load_rows()

    def selected_song(self):
        """The one song the table is filtered to, if any."""
        songs = self.table.view['filters'].get('songs', set()) - {''}
        return next(iter(songs)) if len(songs) == 1 else None

    def songs_key(self, v):
        """Sort key of the Songs column: mistakes in the chosen song, else the first song's name."""
        song = self.selected_song()
        if song:
            return v['_counts'].get(song, 0)
        return (not v['_songs'], get(v['_songs'][0]) if v['_songs'] else '')

    def load_rows(self, select=None):
        by_word = self.app.progress.misses_by_word()
        chosen = self.selected_song()
        rows = []
        for n, (word, (pinyin, count, highlight)) in enumerate(self.new_w.items()):
            if self.session and word not in self.session[1]:
                continue

            state = self.app.progress.word_state(word)
            toned = with_tones(word, pinyin, self.tones)
            songs = by_word.get(word, {})
            if chosen in songs:                 # the chosen song first
                songs = {chosen: songs[chosen], **songs}
            values = {
                'word': word, 'pinyin': toned, 'count': count,
                'songs': ', '.join(f'{s} ×{k}' for s, k in songs.items()) or '—',
                'level': level_dots(state['box']), 'due': until(state['due']),
                '_order': n, '_songs': list(songs), '_counts': songs, '_box': state['box'], '_due': state['due'],
                **sound_columns(pinyin, toned),
            }
            if self.session:
                values['session'] = self.session[1][word]
            rows.append((word, values, ('highlight',) if highlight == 1 else ()))

        self.table.rows = rows
        self.table.refresh(select)

    def update_summary(self, shown, total):
        due = sum(self.app.progress.is_due(word) for word, *_ in self.table.visible_rows())
        count = tr('{n} words', n=total) if shown == total else tr('{shown} of {total} words shown', shown=shown, total=total)
        self.summary.config(text=tr('{count}  ·  {due} due today', count=count, due=due))
        if not self.session:
            self.song_var.set(songs_label(self.table.view['filters'].get('songs')))

    def select_songs(self, songs):
        filters, sort = self.table.view['filters'], self.table.view['sort']
        if songs:
            filters['songs'] = set(songs)
        else:
            filters.pop('songs', None)

        # one song chosen: its most missed words first; back to all songs: drop that sort again
        if self.selected_song():
            sort[:] = [('songs', True)]
        elif sort[0][0] == 'songs':
            sort[:] = list(self.table.default_sort)
        self.load_rows()

    def flashcards(self):
        if self.session:
            self.app.show(FlashcardPage, session=self.session)
        else:
            self.app.show(FlashcardPage, songs=self.table.view['filters'].get('songs'))

    def highlight_item(self):
        word = self.table.selected()
        if word is None:
            return

        self.new_w[word][-1] = 0 if self.new_w[word][-1] == 1 else 1
        lc.output_new_words(W_DIR, self.new_w)
        self.load_rows(select=word)

    def delete_item(self):
        word = self.table.selected()
        if word is None:
            return

        self.new_w.pop(word)
        self.app.progress.remove_word(word)
        lc.output_new_words(W_DIR, self.new_w)
        self.load_rows()

    def clear_items(self):
        if not self.new_w:
            messagebox.showinfo(tr('Clear word book'), tr('The word book is already empty.'), parent=self)
            return

        if confirm(self, tr('Clear word book'),
                   tr('Delete all {n} words from the word book?\n'
                      'Their flashcard progress and song records are removed too.', n=len(self.new_w)), tr('Clear')):
            self.new_w.clear()
            self.app.progress.clear_words()
            lc.output_new_words(W_DIR, self.new_w)
            self.load_rows()


# ------------------------------------------------------------------
#  Flashcard Page
#  -- Shows a character, type its jyutping (no tones)
#  -- Once answered, the card shows a phrase with the character: listen to it, record it and have it
#     checked. That is extra practice: it changes neither the level of the card nor any record
#  -- Leitner boxes decide when a word comes back (see progress.py)
#  -- Words answered wrong come back again later in the same session
#  -- Can be limited to the words missed in chosen songs, or in the song just practised
# ------------------------------------------------------------------

class FlashcardPage(CardPage):

    PRELOAD = False         # many sessions are typing only, and the speech models take 0.9 GB
    CANT_CHECK = 'Answer first, then you can listen to it and record it'
    NO_MODELS = 'Recording needs the speech models, which are not installed. Listen works without them'
    LOCKED_HINT = 'Jyutping without tones  ·  Enter: check  ·  empty Enter: show answer  ·  ← →: change card'

    def __init__(self, app, review_all=False, songs=None, session=None):
        """songs: only words missed in these songs (a set; None or empty for all).
        session: (song, {word: times missed}) right after practising a song: only those words.
        """
        super().__init__(app)
        self.new_w = lc.read_new_words(W_DIR)
        self.tones = tone_index()
        self.songs, self.session = songs, session

        if session:
            self.pool = {w: v for w, v in self.new_w.items() if w in session[1]}
        else:
            self.pool = words_in_songs(app.progress, self.new_w, songs)

        words = app.progress.order_words(self.pool) if review_all else app.progress.due_words(self.pool)
        self.queue = words[:FLASHCARD_SESSION]
        self.idx = 0
        self.answered = set()           # words already scheduled in this session
        self.first_try_correct = 0
        self.missed = []
        self.revealed = False
        self.phrase = None              # (phrase, syllables, index of the character) once answered
        self.check_result = None        # last CharCheck of this card

        bar = header(self, tr('Flashcards'), self.back, home=True)
        if session:
            label(bar, tr('{song}  ·  missed this time', song=session[0]), size=13, color='muted').pack(side=LEFT)
        else:
            song_picker(bar, app, songs, lambda s: app.show(FlashcardPage, songs=s))[0].pack(side=LEFT)
        self.position = label(bar, '', size=14, color='muted')
        self.position.pack(side=RIGHT)
        row = bar if session else \
            mode_row(self, 'dictation', lambda: app.show(FlashcardPage), lambda: app.show(SpeakCardPage))
        self.fixed = len(self.winfo_children())     # header and switch stay when the session ends

        if not self.queue:
            self.empty_state()
            return

        self.build_settings_button(row, padx=(0, 14) if session else 0)
        self.bar = ttk.Progressbar(self)
        self.bar.pack(fill=X, padx=16, pady=(2, 10))

        self.build_hint()
        self.build_controls(side=BOTTOM)
        self.build_card()
        self.e = Entry(self.card, font=font(20), justify=CENTER, width=18)      # until answered
        self.answer = Label(self.card, bg=C['surface'], font=font(18))
        self.answer.pack(pady=(6, 0))
        self.line = LyricCells(self.card, app, C['surface'])                    # once answered

        self.show_card()
        self.start()
        self.refocus()

    def build_side_buttons(self, parent):
        self.unknown_button = button(parent, tr("Don't know"), self.reveal, width=130)
        self.main_button = button(parent, tr('Check'), self.on_return, width=130, accent=True)
        return self.unknown_button, self.main_button

    def refocus(self):
        if self.queue and self.locked:
            self.e.focus_force()
        else:
            super().refocus()

    def back(self):
        if self.session:
            self.app.show(WordsPage, session=self.session)
        else:
            self.app.show(WordsPage, songs=self.songs or set())

    def restart(self, review_all=False):
        self.app.show(FlashcardPage, review_all=review_all, songs=self.songs, session=self.session)

    def empty_state(self):
        center = Frame(self)
        center.place(relx=0.5, rely=0.45, anchor=CENTER)

        if not self.new_w:
            label(center, tr('Your word book is empty'), size=20, weight='bold').pack()
            label(center, tr('Words you get wrong while practising songs show up here.'),
                  color='muted').pack(pady=(6, 20))
            button(center, tr('Select Songs'), lambda: self.app.show(SongsPage), accent=True).pack()
            return

        if not self.pool:
            label(center, tr('No missed words here'), size=20, weight='bold').pack()
            label(center, tr('Pick another song, or review the whole word book.'),
                  color='muted').pack(pady=(6, 20))
            button(center, tr('All songs'), lambda: self.app.show(FlashcardPage), width=160, accent=True).pack()
            return

        label(center, tr('Nothing to review today 🎉'), size=20, weight='bold').pack()
        label(center, tr('Next review: {when}', when=until(self.app.progress.next_due(self.pool))),
              color='muted').pack(pady=(6, 20))
        button(center, tr('Review all words anyway'), lambda: self.restart(review_all=True),
               width=220, accent=True).pack()

    def show_card(self):
        word = self.queue[self.idx]
        state = self.app.progress.word_state(word)

        self.position.config(text=tr('Card {n} / {total}', n=self.idx + 1, total=len(self.queue)))
        self.bar.config(maximum=len(self.queue), value=self.idx)
        self.char.config(text=word)
        info = tr('Wrong {n} times in songs  ·  level {level}', n=self.new_w[word][1], level=level_dots(state['box']))
        if self.session:
            info = tr('Missed {n}× this time', n=self.session[1][word]) + '  ·  ' + info
        self.info.config(text=info)
        self.answer.config(text='')
        self.line.pack_forget()
        self.e.pack(before=self.answer, pady=(20, 0), ipady=6)
        self.e.delete(0, END)
        self.e.focus_set()
        self.fit_card()

        self.stop_playing()
        self.revealed = False
        self.phrase = self.check_result = self.result = self.audio = None
        self.listened = 'voice'
        self.unknown_button.config(state=NORMAL)
        self.main_button.config(text=tr('Check'))

    def find_phrase(self, word):
        """(song, phrase, syllables, index): the word with the reading asked for, first in songs it was missed in."""
        answer = self.new_w[word][0]
        if self.session:
            songs = [self.session[0]]
        else:
            songs = [s for s in self.app.progress.misses_by_word().get(word, {}) if not self.songs or s in self.songs]
        turn = self.app.progress.word_state(word)['reviews']
        fits = lambda syllable: lc.split_words_tones([strip_marks(syllable.raw).lower()])[0] == answer
        return (pick_phrase(word, songs, turn, fits) or pick_phrase(word, get_all_songs(), turn, fits)
                or ('', word, parse_line(word, answer), 0))

    def show_answer(self):
        """Uncover the card: from here on it works like a pronunciation card."""
        song, *self.phrase = self.find_phrase(self.queue[self.idx])
        self.revealed = True
        self.e.pack_forget()
        self.line.show(*self.phrase[:2])
        self.line.pack(after=self.answer, pady=(8, 8))
        self.paint()
        if song:
            self.info.config(text=f'{self.info.cget("text")}  ·  {song}')
        self.fit_card()
        self.unknown_button.config(state=DISABLED)
        self.main_button.config(text=tr('Next'))
        self.focus_set()
        self.set_state(self.state)

    @property
    def locked(self):
        return not self.revealed

    def can_record(self):
        return self.revealed

    def target(self):
        return self.phrase[1:]

    def phrase_text(self):
        return self.phrase[0]

    def card_check(self):
        return self.check_result

    def clear_check(self):
        self.check_result = None
        self.paint()

    def show_check(self, check):
        self.check_result = check
        self.result = self.result_text(check)
        self.paint()

    def on_locked_key(self, e, key):
        if e.widget is not self.e:
            return None
        if key == 'Return':
            self.on_return()
        elif key in ('Left', 'Right') and self.e.get() == '':       # otherwise they move the cursor
            self.move(1 if key == 'Right' else -1)
        else:
            return None
        return 'break'

    def move(self, step):
        if self.can_move() and 0 <= self.idx + step < len(self.queue):
            self.idx += step
            self.show_card()
            self.set_state(self.state)

    def on_enter(self):
        self.on_return()

    def on_return(self):
        if self.revealed:
            if self.can_move():
                self.next_card()
        elif self.e.get().strip() == '':
            self.reveal()
        else:
            self.check()

    def check(self):
        word = self.queue[self.idx]
        answer = self.new_w[word][0]
        typed = self.e.get().strip().lower()

        toned = with_tones(word, answer, self.tones)

        if is_correct(typed, answer):
            self.answer.config(text=f'✓ {toned}', fg=C['good'])
            self.grade(word, True)
        else:
            self.answer.config(text=f'✗ {toned}    ' + tr('(you typed {typed})', typed=typed), fg=C['bad'])
            self.grade(word, False)

    def reveal(self):
        if self.revealed:
            return
        word = self.queue[self.idx]
        self.answer.config(text=tr('Answer: {answer}', answer=with_tones(word, self.new_w[word][0], self.tones)), fg=C['bad'])
        self.grade(word, False)

    def grade(self, word, correct):
        # only the first answer in a session moves the word between boxes
        if word not in self.answered:
            self.answered.add(word)
            self.app.progress.review(word, correct)
            if correct:
                self.first_try_correct += 1
            else:
                self.missed.append(word)

        # a missed word comes back at the end of the queue until it is answered right
        if not correct:
            self.queue.append(word)

        self.show_answer()

    def next_card(self):
        self.idx += 1
        if self.idx < len(self.queue):
            self.show_card()
            self.set_state(self.state)
        else:
            self.finish()

    def finish(self):
        self.stop_playing()
        self.unbind_keys()
        for child in self.winfo_children()[self.fixed:]:
            child.destroy()
        self.position.config(text='')

        total = len(self.answered)
        center = Frame(self)
        center.place(relx=0.5, rely=0.45, anchor=CENTER)
        label(center, tr('Session complete'), size=22, weight='bold').pack()
        label(center, tr('Correct on the first try: {right} / {total}  ({percent})', right=self.first_try_correct,
                         total=total, percent=f'{self.first_try_correct / total:.0%}'), color='muted').pack(pady=(8, 4))
        if self.missed:
            label(center, tr('To review again: {words}', words='  '.join(self.missed)), color='answer').pack(pady=4)

        row = Frame(center)
        row.pack(pady=(20, 0))
        button(row, tr('Next round'), self.restart, width=140, accent=True).pack(side=LEFT, padx=8)
        button(row, tr('Word Book'), self.back, width=140).pack(side=LEFT, padx=8)
        button(row, tr('Home'), lambda: self.app.show(HomePage), width=140).pack(side=LEFT, padx=8)


# ------------------------------------------------------------------
#  Pronunciation Word Book
#  -- The other side of the Dictation / Pronunciation switch on the Word Book page
#  -- Characters marked on the Pronunciation page, how often and for what
# ------------------------------------------------------------------

class SpeakBookPage(WordsPage):

    COLUMNS = [
        ('no', '#', 40, CENTER),
        ('word', 'Word', 56, CENTER),
        ('pinyin', 'Pinyin', 96, W),
        ('initial', '声母', 54, CENTER),
        ('final', '韵母', 64, CENTER),
        ('tone', '声调', 50, CENTER),
        ('marked', 'Marked', 76, CENTER),
        ('kind', 'Mostly', 84, CENTER),
        ('songs', 'Songs', 150, W),
        ('level', 'Level', 84, CENTER),
        ('due', 'Next review', 96, CENTER),
    ]

    SORT_KEYS = {
        **{c: key for c, key in WordsPage.SORT_KEYS.items() if c not in ('count', 'session')},
        'marked': lambda v: (v['_flagged'], v['_flagged'] / v['_checked']),
        'kind': lambda v: v['kind'],
    }

    KINDS = {'initial': '声母', 'final': '韵母', 'both': '声母+韵母', 'missing': 'not heard', 'unknown': 'unclear'}

    def __init__(self, app, songs=None):
        """songs: show only characters marked in these songs; a set, empty for all (None keeps the last filter)."""
        Page.__init__(self, app)
        self.session = None

        bar = header(self, tr('Word Book'), lambda: app.show(HomePage))
        view = app.speak_view
        filters = song_filter(view, songs, app.history.songs_with_marks())
        self.song_box, self.song_var = song_picker(bar, app, filters.get('songs'), self.select_songs,
                                                   app.history.songs_with_marks())
        self.song_box.pack(side=LEFT)
        button(bar, tr('Flashcards'), self.flashcards, width=130, accent=True).pack(side=RIGHT)

        row = mode_row(self, 'pronunciation', lambda: app.show(WordsPage), lambda: app.show(SpeakBookPage))
        self.summary = label(row, '', size=13, color='muted')
        self.summary.pack(side=RIGHT)

        self.table = SortableTree(self, self.COLUMNS, {**self.SORT_KEYS, 'songs': self.songs_key}, view,
                                  [('marked', True)], self.FILTER_TOKENS, self.TOKEN_KEYS, on_change=self.update_summary)
        self.table.pack(fill=BOTH, expand=1, padx=16, pady=6)

        label(self, tr('Marked: times marked / times checked  ·  Click header: sort  ·  right-click: filter  ·  '
                       'drag header border: resize'), size=12, color='muted').pack()

        buttonframe = Frame(self)
        buttonframe.pack(pady=(6, 14))
        button(buttonframe, tr('Delete'), self.delete_item).pack(side=LEFT, padx=8)
        button(buttonframe, tr('Clear'), self.clear_items).pack(side=LEFT, padx=8)
        button(buttonframe, tr('Reset View'), self.table.reset, width=110).pack(side=LEFT, padx=8)

        self.load_rows()

    def load_rows(self, select=None):
        chosen = self.selected_song()
        rows = []
        for n, (char, entry) in enumerate(self.app.history.marked().items()):
            card = self.app.history.card(char)
            songs = dict(sorted(entry['songs'].items(), key=lambda x: -x[1]))
            if chosen in songs:                 # the chosen song first
                songs = {chosen: songs[chosen], **songs}
            toned = entry['jyutping']
            rows.append((char, {
                'word': char, 'pinyin': toned.replace('/', ' / '),
                'marked': f'{entry["flagged"]} / {entry["checked"]}',
                'kind': tr(self.KINDS[max(self.KINDS, key=lambda kind: entry[kind])]),
                'songs': ', '.join(f'{s} ×{k}' for s, k in songs.items()) or '—',
                'level': level_dots(card['box']), 'due': until(card['due']),
                '_order': n, '_flagged': entry['flagged'], '_checked': entry['checked'],
                '_songs': list(songs), '_counts': songs, '_box': card['box'], '_due': card['due'],
                **sound_columns(lc.split_words_tones([toned])[0], toned),
            }, ()))
        self.table.rows = rows
        self.table.refresh(select)

    def update_summary(self, shown, total):
        due = sum(self.app.history.is_due(char) for char, *_ in self.table.visible_rows())
        count = tr('{n} characters', n=total) if shown == total else \
            tr('{shown} of {total} characters shown', shown=shown, total=total)
        self.summary.config(text=tr('{count}  ·  {due} due today', count=count, due=due))
        self.song_var.set(songs_label(self.table.view['filters'].get('songs')))

    def flashcards(self):
        self.app.show(SpeakCardPage, songs=self.table.view['filters'].get('songs'))

    def delete_item(self):
        char = self.table.selected()
        if char is not None:
            self.app.history.remove_char(char)
            self.load_rows()

    def clear_items(self):
        n = len(self.app.history.marked())
        if not n:
            messagebox.showinfo(tr('Clear pronunciation book'), tr('The pronunciation book is already empty.'), parent=self)
        elif confirm(self, tr('Clear pronunciation book'),
                     tr('Delete all {n} characters from the pronunciation book?\n'
                        'Their flashcard progress is removed too. The dictation word book is not touched.', n=n), tr('Clear')):
            self.app.history.clear_chars()
            self.load_rows()


# ------------------------------------------------------------------
#  Pronunciation Flashcards
#  -- The other side of the Dictation / Pronunciation switch on the Flashcards page
#  -- Shows a character and a phrase it was marked in; nothing is covered
#  -- Same Leitner boxes as the dictation cards, kept in pronunciation.json
# ------------------------------------------------------------------

class SpeakCardPage(CardPage):

    def __init__(self, app, review_all=False, songs=None):
        """songs: only characters marked in these songs (a set; None or empty for all)."""
        super().__init__(app)
        self.songs = songs
        self.pool = app.history.marked(songs)
        chars = app.history.order(self.pool) if review_all else app.history.due(self.pool)
        self.cards = [self.make_card(char) for char in chars[:FLASHCARD_SESSION]]
        self.idx = 0
        self.checks = {}                # card number -> last CharCheck
        self.recordings = {}            # card number -> its recording
        self.first = {}                 # character -> whether its first check in this session was right

        bar = header(self, tr('Flashcards'), self.back, home=True)
        song_picker(bar, app, songs, lambda s: app.show(SpeakCardPage, songs=s),
                    app.history.songs_with_marks())[0].pack(side=LEFT)
        self.position = label(bar, '', size=14, color='muted')
        self.position.pack(side=RIGHT)
        self.row = mode_row(self, 'pronunciation', lambda: app.show(FlashcardPage), lambda: app.show(SpeakCardPage))

        if not self.cards:
            self.empty_state()
            return

        self.build_settings_button(self.row)
        self.show_jyutping = BooleanVar(value=True)
        ttk.Checkbutton(self.row, text=tr('Show jyutping'), variable=self.show_jyutping, command=self.paint,
                        takefocus=0).pack(side=RIGHT, padx=14)
        self.bar = ttk.Progressbar(self, maximum=len(self.cards))
        self.bar.pack(fill=X, padx=16, pady=(2, 6))

        self.build_hint()
        self.build_controls(side=BOTTOM)
        self.build_card()
        self.line = LyricCells(self.card, app, C['surface'])
        self.line.pack(pady=(14, 8))

        self.show_card()
        self.start()

    def make_card(self, char):
        """(char, song, phrase, syllables, index), another phrase each time the card comes back."""
        entry = self.app.history.data['chars'][char]
        songs = sorted(entry['songs'], key=lambda s: -entry['songs'][s])
        if self.songs:
            songs = [s for s in songs if s in self.songs] or songs
        found = pick_phrase(char, songs, self.app.history.card(char)['reviews'])
        if found:
            return char, *found
        return char, '', char, parse_line(char, entry['jyutping']), 0       # the song was deleted

    def show_card(self):
        char, song, phrase, syllables, _ = self.cards[self.idx]
        entry = self.pool[char]
        self.position.config(text=tr('Card {n} / {total}', n=self.idx + 1, total=len(self.cards)))
        self.bar.config(value=self.idx + 1)
        self.char.config(text=char)
        info = tr('Marked {n} of {total} times in songs  ·  level {level}', n=entry['flagged'], total=entry['checked'],
                  level=level_dots(self.app.history.card(char)['box']))
        self.info.config(text=f'{info}  ·  {song}' if song else info)
        self.line.show(phrase, syllables)
        self.fit_card()
        self.stop_playing()
        self.result = self.result_text(self.checks[self.idx]) if self.idx in self.checks else None
        self.audio = self.recordings.get(self.idx)
        self.listened = 'voice'
        self.paint()

    def target(self):
        return self.cards[self.idx][3:]

    def phrase_text(self):
        return self.cards[self.idx][2]

    def card_check(self):
        return self.checks.get(self.idx)

    def jyutping_hidden(self):
        return not self.show_jyutping.get()

    def move(self, step):
        if self.can_move() and 0 <= self.idx + step < len(self.cards):
            self.idx += step
            self.show_card()
            self.set_state(self.state)

    def on_enter(self):
        if self.idx < len(self.cards) - 1:
            self.move(1)
        elif self.can_move():
            self.finish()

    def clear_check(self):
        self.checks.pop(self.idx, None)
        self.recordings.pop(self.idx, None)
        self.paint()

    def show_check(self, check):
        char = self.cards[self.idx][0]
        self.checks[self.idx] = check
        self.recordings[self.idx] = self.audio
        self.result = self.result_text(check)
        self.paint()
        if char not in self.first:              # only the first try of a session moves the card
            self.first[char] = not check.flagged or check.lazy
            self.app.history.review(char, self.first[char])

    def back(self):
        self.app.show(SpeakBookPage, songs=self.songs or set())

    def restart(self, review_all=False):
        self.app.show(SpeakCardPage, review_all=review_all, songs=self.songs)

    def empty_state(self):
        center = Frame(self)
        center.place(relx=0.5, rely=0.45, anchor=CENTER)

        if not self.pool:
            label(center, tr('No marked characters here'), size=20, weight='bold').pack()
            label(center, tr('Characters marked on the Pronunciation page of a song show up here.'),
                  color='muted').pack(pady=(6, 20))
            button(center, tr('Select Songs'), lambda: self.app.show(SongsPage), accent=True).pack()
            return

        label(center, tr('Nothing to review today 🎉'), size=20, weight='bold').pack()
        label(center, tr('Next review: {when}', when=until(self.app.history.next_due(self.pool))), color='muted').pack(pady=(6, 20))
        button(center, tr('Review all characters anyway'), lambda: self.restart(review_all=True),
               width=240, accent=True).pack()

    def finish(self):
        if not self.first:
            self.back()
            return
        self.stop_playing()
        self.unbind_keys()
        # the header and the switch stay
        for child in self.winfo_children()[2:] + self.row.winfo_children()[2:] + [self.position]:
            child.destroy()

        right, total = sum(self.first.values()), len(self.first)
        missed = [char for char, ok in self.first.items() if not ok]
        center = Frame(self)
        center.place(relx=0.5, rely=0.45, anchor=CENTER)
        label(center, tr('Session complete'), size=22, weight='bold').pack()
        label(center, tr('Right on the first try: {right} / {total}  ({percent})', right=right, total=total,
                         percent=f'{right / total:.0%}'), color='muted').pack(pady=(8, 4))
        if missed:
            label(center, tr('To review again: {words}', words='  '.join(missed)), color='answer').pack(pady=4)

        row = Frame(center)
        row.pack(pady=(20, 0))
        button(row, tr('Next round'), self.restart, width=140, accent=True).pack(side=LEFT, padx=8)
        button(row, tr('Word Book'), self.back, width=140).pack(side=LEFT, padx=8)
        button(row, tr('Home'), lambda: self.app.show(HomePage), width=140).pack(side=LEFT, padx=8)


# ------------------------------------------------------------------
#  Excution
#  -- One window; pages are swapped inside it
# ------------------------------------------------------------------

class App(Tk):

    def __init__(self):
        super().__init__()
        self.title('Learning Cantonese')
        theme.apply(self)
        center_window(self)

        self.progress = Progress()
        self.history = History()
        self.settings = load_settings()
        language.use_language(self.settings.get('language'))       # the system's until one is chosen
        self.checker = None             # pronunciation models, loaded when first needed
        self.checker_lock = threading.Lock()
        self.voice = Voice()
        self.song_view = {}
        self.word_view = {}
        self.speak_view = {}
        self.session_view = {}
        self.page = None

        self.build_menu()
        self.createcommand('tk::mac::ShowPreferences', self.open_settings)      # Command-comma
        self.show(HomePage)

    def build_menu(self):
        menubar(self, [
            (tr('Home'), lambda: self.show(HomePage)),
            (tr('Select Songs'), lambda: self.show(SongsPage)),
            (tr('Word Book'), lambda: self.show(WordsPage)),
            (tr('Flashcards'), lambda: self.show(FlashcardPage)),
            None,
            (tr('Settings…'), self.open_settings),
        ], tr('Main'), tr('Exit'))

    def show(self, page_cls, **kwargs):
        if self.page is not None:
            self.page.destroy()
        self.page = page_cls(self, **kwargs)
        self.page.pack(fill=BOTH, expand=1)
        self.shown = page_cls, kwargs

    def key(self, setting):
        """The key chosen for one of KEYS."""
        return self.settings.get(setting, KEYS[setting][1])

    def load_checker(self):
        """The pronunciation check. The first call takes over a second, so call it off the Tk thread."""
        with self.checker_lock:
            if self.checker is None:
                # imported here: onnxruntime and the dictionaries are slow to load
                from speech.checker import Checker
                self.checker = Checker(MODEL_DIR)
            return self.checker

    def open_settings(self):
        if any(isinstance(w, SettingsDialog) for w in self.winfo_children()):
            return
        if isinstance(self.page, RecordingPage):
            self.page.drop_recording()
        SettingsDialog(self)

    def change_setting(self, name, value):
        self.settings[name] = value
        save_settings(self.settings)
        if isinstance(self.page, RecordingPage):
            self.page.settings_changed()

    def change_language(self, name):
        """Takes effect at once: the menu and the page on screen are built again."""
        self.change_setting('language', name)
        language.use_language(name)
        # these columns are filtered by their text, which is now another one
        for view in (self.song_view, self.word_view, self.speak_view, self.session_view):
            for col in ('last', 'due', 'kind'):
                view.get('filters', {}).pop(col, None)
        self.build_menu()
        page_cls, kwargs = self.shown
        self.show(page_cls, **{**kwargs, **self.page.reopen_at()})


if __name__ == '__main__':
    App().mainloop()
