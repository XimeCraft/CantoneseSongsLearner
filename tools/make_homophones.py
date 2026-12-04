"""Write speech/homophones.py: which characters the Mac's Cantonese voice reads as which syllable.

    uv run --python 3.12 --with-requirements requirements.txt tools/make_homophones.py

The voice gives exactly the same audio for characters with the same sound. Every common character
is spoken alone, characters with identical audio form a group, and the dictionary readings of its
members tell which syllable (with its tone) the group is. Takes about 20 minutes; the fingerprints
of the audio are kept in build/, so a second run only renders what is new.
"""

import glob
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import textwrap
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT)
os.chdir(PROJECT)

import ToJyutping                                               # noqa: E402

from learnCantonese import read_lyrics                          # noqa: E402
from speech.lyrics import CJK                                   # noqa: E402

VOICE = 'Sinji'
# Sounds the dictionary readings name wrongly, found by comparing the pitch of every sound with its tone.
# HEARD: a character of the sound and the syllable it really is. LEFT_OUT: no syllable fits for certain.
HEARD = {'落': 'lok6', '烙': 'lok3', '撐': 'caang3', '隊': 'deoi2', '聽': 'ting3', '廳': 'ting1', '命': 'ming6'}
LEFT_OUT = '抖拿撢撩桁案嗑囈率舐咧咯拽曳愧拗奶'
CACHE = 'build/voice_sounds.json'
OUT = 'speech/homophones.py'

HEADER = '''"""Characters the Mac's Cantonese voice (Sinji) reads as a syllable when they stand alone.

Made by tools/make_homophones.py; don't edit by hand. The first character of each entry is the one
to say instead of another: it has no second reading whenever there is such a character.
"""

_TABLE = """
'''
FOOTER = '''
"""

READ_AS = dict(entry.split(':') for entry in _TABLE.split())
'''


def is_frequent(char):
    """Level 1 of Big5: the 5401 most used Traditional characters."""
    code = char.encode('big5', errors='ignore')
    return len(code) == 2 and 0xA440 <= int.from_bytes(code, 'big') <= 0xC67E


def characters():
    """Frequent characters and every character of the downloaded lyrics."""
    chars = {chr(c) for c in range(0x4E00, 0xA000) if is_frequent(chr(c))}
    for path in glob.glob('data/songs/*.txt'):
        for line in read_lyrics(path):
            chars.update(CJK.findall(line))
    return chars


def fingerprint(char):
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, 'voice.wav')
        subprocess.run(['say', '-v', VOICE, '-o', path, '--data-format=LEI16@16000', char], check=True, timeout=60)
        with open(path, 'rb') as f:
            return hashlib.md5(f.read()).hexdigest()[:12]


def fingerprints(chars):
    """{character: fingerprint of its audio}"""
    sounds = {}
    if os.path.exists(CACHE):
        with open(CACHE, encoding='utf-8') as f:
            sounds = json.load(f)
    todo = sorted(chars - sounds.keys())
    print(f'{len(chars)} characters, {len(todo)} to render')
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    with ThreadPoolExecutor(6) as pool:
        for n, (char, sound) in enumerate(zip(todo, pool.map(fingerprint, todo)), 1):
            sounds[char] = sound
            if n % 250 == 0 or n == len(todo):
                print(n, flush=True)
                with open(CACHE, 'w', encoding='utf-8') as f:
                    json.dump(sounds, f, ensure_ascii=False)
    return {char: sounds[char] for char in chars}


def name_groups(groups, readings):
    """[(syllable, characters, sure)], one entry per group that has a reading left.

    The best supported pair of group and syllable is taken first; each group and each syllable is used
    once, so what one group takes helps to tell the others. sure: a member has no other reading.
    """
    pairs = []
    for n, group in enumerate(groups):
        support = Counter(r for char in group for r in readings[char])
        only = Counter(readings[char][0] for char in group if len(readings[char]) == 1)
        first = Counter(readings[char][0] for char in group if readings[char])      # the usual reading
        if any(char in LEFT_OUT for char in group):
            continue
        heard = {HEARD[char] for char in group if char in HEARD}
        for syllable, count in support.items():
            if not heard or syllable in heard:
                pairs.append((len(group) if heard else only[syllable], first[syllable], count, n, syllable))
    pairs.sort(key=lambda p: (-p[0], -p[1], -p[2], p[3], p[4]))

    named, done, used = [], set(), set()
    for only, first, count, n, syllable in pairs:
        if n in done or syllable in used:
            continue
        done.add(n)
        used.add(syllable)
        members = [c for c in groups[n] if syllable in readings[c]]
        # the character to say instead of others comes first: few readings, this one the usual
        members.sort(key=lambda c: (len(readings[c]), readings[c][0] != syllable, not is_frequent(c), c))
        named.append((syllable, members, only > 0))
    return named


def main():
    sounds = fingerprints(characters())
    readings = {char: ToJyutping.get_jyutping_candidates(char)[0][1] for char in sounds}
    groups = defaultdict(list)
    for char, sound in sorted(sounds.items()):
        groups[sound].append(char)
    named = name_groups(list(groups.values()), readings)

    entries = ' '.join(f'{syllable}:{"".join(chars)}' for syllable, chars, _ in sorted(named))
    lines = textwrap.fill(entries, width=100, break_long_words=False)
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(HEADER + lines + FOOTER)
    print(f'{len(groups)} sounds, {len(named)} syllables written to {OUT}, '
          f'{sum(sure for *_, sure in named)} of them with a character that has no other reading')


if __name__ == '__main__':
    main()
