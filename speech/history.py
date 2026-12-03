"""Pronunciation record: which characters were flagged, saved as JSON.

Kept apart from the word book and the dictation progress, which it never changes.
"""

import json
import os
from datetime import datetime

H_DIR = 'data/pronunciation.json'


class History:
    """
    {
        "songs": {"一生中最爱": {"position": 5, "checked": 12, "last": "2026-12-03T12:00:00"}},
        "chars": {"尘": {"jyutping": "can4", "checked": 6, "flagged": 2,
                         "initial": 0, "final": 2, "both": 0, "missing": 0, "unknown": 0, "lazy": 1,
                         "songs": {"一生中最爱": 2}, "last": "2026-12-03T12:00:00"}}
    }
    checked: lines checked for a song, times checked for a character.
    initial ... unknown: how the flags split by kind of error. lazy: flags that were lazy sounds.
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

    def save(self):
        tmp = self.path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=4, ensure_ascii=False)
        os.replace(tmp, self.path)

    def _song(self, name):
        return self.data['songs'].setdefault(name, {'position': 0, 'checked': 0, 'last': None})

    def position(self, name):
        return self.data['songs'].get(name, {}).get('position', 0)

    def set_position(self, name, line):
        self._song(name)['position'] = line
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
        self.save()
