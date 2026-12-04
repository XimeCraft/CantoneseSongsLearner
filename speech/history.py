"""Pronunciation record: which characters were flagged, saved as JSON.

Kept apart from the word book and the dictation progress, which it never changes.
"""

import json
import os
from datetime import datetime

from progress import demote_state, new_word_state, review_state, state_is_due

H_DIR = 'data/pronunciation.json'


class History:
    """
    {
        "songs": {"一生中最爱": {"position": 5, "checked": 12, "last": "2026-12-03T12:00:00"}},
        "chars": {"尘": {"jyutping": "can4", "checked": 6, "flagged": 2,
                         "initial": 0, "final": 2, "both": 0, "missing": 0, "unknown": 0, "lazy": 1,
                         "songs": {"一生中最爱": 2}, "last": "2026-12-03T12:00:00"}},
        "cards": {"尘": {"box": 2, "due": "2026-12-05", "reviews": 3, "correct": 2}}
    }
    checked: lines checked for a song, times checked for a character.
    last: when a line of the song was last checked or moved to.
    initial ... unknown: how the flags split by kind of error. lazy: flags that were lazy sounds.
    cards: flashcard state per character, with the same rules as the dictation flashcards.
    """

    def __init__(self, path=H_DIR):
        self.path = path

        try:
            with open(path, encoding='utf-8') as f:
                self.data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.data = {}

        self.data.setdefault('songs', {})
        self.data.setdefault('chars', {})
        self.data.setdefault('cards', {})

    def save(self):
        tmp = self.path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=4, ensure_ascii=False)
        os.replace(tmp, self.path)

    def _song(self, name):
        return self.data['songs'].setdefault(name, {'position': 0, 'checked': 0, 'last': None})

    def position(self, name):
        return self.data['songs'].get(name, {}).get('position', 0)

    def last(self, name):
        """When the song was last practised, None if never."""
        return self.data['songs'].get(name, {}).get('last')

    def set_position(self, name, line):
        s = self._song(name)
        s['position'] = line
        s['last'] = datetime.now().isoformat(timespec='seconds')
        self.save()

    def record_line(self, name, checks):
        """checks: the CharCheck list of one checked line."""
        now = datetime.now().isoformat(timespec='seconds')
        s = self._song(name)
        s['checked'] += 1
        s['last'] = now

        for c in checks:
            entry = self.data['chars'].setdefault(c.reference.char, {
                'jyutping': c.reference.raw, 'checked': 0, 'flagged': 0,
                'initial': 0, 'final': 0, 'both': 0, 'missing': 0, 'unknown': 0, 'lazy': 0,
                'songs': {}, 'last': None})
            entry['checked'] += 1
            if c.flagged:
                entry['flagged'] += 1
                entry[c.verdict.value] += 1
                entry['lazy'] += c.lazy
                entry['songs'][name] = entry['songs'].get(name, 0) + 1
                entry['last'] = now
                if not c.lazy and c.reference.char in self.data['cards']:
                    demote_state(self.data['cards'][c.reference.char])
        self.save()

    def remove_song(self, name):
        self.data['songs'].pop(name, None)
        for entry in self.data['chars'].values():
            entry['songs'].pop(name, None)
        self.save()

    # --------------------------------------------------------------
    #  Characters marked at least once: the pronunciation word book and its flashcards
    # --------------------------------------------------------------

    def marked(self, songs=None):
        """{character: entry}, only those marked in any of the given songs if there are some."""
        return {char: entry for char, entry in self.data['chars'].items()
                if entry['flagged'] and (not songs or entry['songs'].keys() & songs or ('' in songs and not entry['songs']))}

    def songs_with_marks(self):
        return {name for entry in self.data['chars'].values() for name in entry['songs']}

    def card(self, char):
        return self.data['cards'].get(char, new_word_state())

    def is_due(self, char):
        return state_is_due(self.card(char))

    def review(self, char, correct):
        review_state(self.data['cards'].setdefault(char, new_word_state()), correct)
        self.save()

    def order(self, chars):
        """Characters already in review first (least known first), then new ones with the most marks."""
        def key(char):
            state = self.card(char)
            return state['box'] == 0, state['box'], -self.data['chars'][char]['flagged'], state['due'] or ''

        return sorted(chars, key=key)

    def due(self, chars):
        return [char for char in self.order(chars) if self.is_due(char)]

    def next_due(self, chars):
        dates = [self.card(char)['due'] for char in chars if self.card(char)['due']]
        return min(dates) if dates else None

    def remove_char(self, char):
        self.data['chars'].pop(char, None)
        self.data['cards'].pop(char, None)
        self.save()

    def clear_chars(self):
        self.data['chars'] = {}
        self.data['cards'] = {}
        self.save()
