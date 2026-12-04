"""Say lyrics with the Mac's own Cantonese voice, and play sounds.

The voice picks the reading of a character itself, which is not always the one in the lyrics:
it reads 里 as lei5 where a song has leoi5. Characters with the same sound give exactly the same
audio, so such a character is replaced by one the voice reads the way the lyrics say.
"""

import os
import re
import subprocess
import tempfile
import threading
import wave

import numpy as np

from speech.homophones import READ_AS
from speech.lyrics import CJK, Syllable

RATE = 22050                # the voice's own sample rate
# Speed -> words per minute for `say`, None for the voice's own. The lengths against normal are
# 1.8, 1.4, 1 and 0.74; below 50 the voice gets no slower.
SPEEDS = {1: 50, 2: 100, 3: None, 4: 200}
NORMAL_SPEED = 3
LEAD_SECONDS = 0.15         # silence before a sound: an output device that wakes up swallows the start
SAY_TIMEOUT = 6             # seconds; `say` takes under one, but very rarely never ends

Sound = tuple[np.ndarray, int]      # mono float32 samples, sample rate


class NoVoiceError(Exception):
    pass


def reading_of(token: str) -> str | None:
    """The reading to say for a lyrics token: the first of several, in 'gok3/gaau3' as in 'wai46'.
    None when the token has no tone.
    """
    match = re.match(r'\(?([a-z]+\d)', token.lower())
    return match.group(1) if match else None


def spoken(char: str, token: str) -> str:
    """`char`, or a character the voice reads as the lyrics' `token` when it would read char differently."""
    same = READ_AS.get(reading_of(token), char)
    return char if char in same else same[0]


def spoken_line(line: str, syllables: tuple[Syllable, ...] | None) -> str:
    """The text to say for a lyric line; its spaces stay. syllables is None when they don't pair up."""
    if syllables is None:
        return line
    rest = iter(syllables)
    return ''.join(spoken(c, next(rest).raw) if CJK.fullmatch(c) else c for c in line)


def run_say(*args, text=None) -> str:
    """Run `say`, a second time when it hangs."""
    for _ in range(2):
        try:
            # the text goes in through stdin, so it can't be taken for an option
            return subprocess.run(['say', *args], input=text, capture_output=True, text=True, encoding='utf-8',
                                  timeout=SAY_TIMEOUT, check=True).stdout
        except subprocess.TimeoutExpired:
            continue
    raise TimeoutError("the Mac's voice did not answer, try again")


class Voice:
    """The Cantonese voice. say() takes about 0.6 s, so call it off the Tk thread."""

    def __init__(self):
        self.name = None
        self.cache = {}

    def find(self) -> str:
        names = re.findall(r'^(.+?)\s+zh_HK\s', run_say('-v', '?'), re.MULTILINE)
        if not names:
            raise NoVoiceError('This Mac has no Cantonese voice. Add one in System Settings → Accessibility → '
                               'Spoken Content → System Voice → Manage Voices')
        # a better version the user downloaded has its quality in brackets: 'Sinji (Enhanced)'
        return max([n for n in names if n.startswith('Sinji')] or names[:1], key=len)

    def say(self, text: str, speed=NORMAL_SPEED) -> Sound:
        if (text, speed) not in self.cache:
            if self.name is None:
                self.name = self.find()
            with tempfile.TemporaryDirectory() as folder:
                path = os.path.join(folder, 'voice.wav')
                rate = SPEEDS[speed]
                run_say('-v', self.name, '-o', path, f'--data-format=LEI16@{RATE}',
                        *([] if rate is None else ['-r', str(rate)]), text=text)
                with wave.open(path) as w:
                    samples = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
            self.cache[text, speed] = samples.astype(np.float32) / 32768, RATE
        return self.cache[text, speed]


class Playback:
    """Play one sound: run() on a thread of its own, stop() from anywhere and at any time.

    The sound is played by macOS's afplay in its own process, so a stop can't hang the app.
    """

    def __init__(self, source):
        self.source = source            # function that returns the Sound; it may take a while
        self._process = None
        self._stopped = False
        self._lock = threading.Lock()

    def run(self):
        """Returns when the sound has ended or was stopped."""
        samples, rate = self.source()
        samples = np.concatenate([np.zeros(int(LEAD_SECONDS * rate), dtype=np.float32), samples])
        with tempfile.TemporaryDirectory() as folder:       # a recording is never left on disk
            path = os.path.join(folder, 'sound.wav')
            with wave.open(path, 'wb') as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(rate)
                w.writeframes((np.clip(samples, -1, 1) * 32767).astype(np.int16).tobytes())
            with self._lock:
                if self._stopped:
                    return
                self._process = subprocess.Popen(['afplay', path], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
            error = self._process.communicate()[1]
        if self._process.returncode and not self._stopped:
            raise OSError(error.decode(errors='replace').strip() or 'the sound could not be played')

    def stop(self):
        with self._lock:
            self._stopped = True
            if self._process is not None and self._process.poll() is None:
                self._process.kill()
