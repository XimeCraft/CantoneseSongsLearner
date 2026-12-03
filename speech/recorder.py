"""Record the microphone as 16 kHz mono float32, the format the models expect."""

import numpy as np

from speech.common import SAMPLE_RATE

MAX_SECONDS = 28    # the Jyutping model hears at most 30 s
MIN_SECONDS = 0.3
SILENT_PEAK = 0.005     # below this the recording holds no voice: muted mic or no permission
TARGET_PEAK = 0.9


class Recorder:

    def __init__(self):
        self.stream = None
        self.chunks = []
        self.level = 0.0    # peak of the latest block, 0 to 1, for a level meter

    @property
    def started(self):
        """True once the device delivers audio. Tell the user to start only after this:
        a device can take over a second to start, and what is said before then is lost.
        """
        return bool(self.chunks)

    @property
    def seconds(self):
        return sum(len(c) for c in self.chunks) / SAMPLE_RATE

    def start(self):
        import sounddevice as sd    # loads PortAudio; imported here so the app starts without it

        self.chunks = []
        self.level = 0.0
        self.stream = sd.InputStream(samplerate=SAMPLE_RATE, channels=1, dtype='float32',
                                     callback=self._on_audio)
        self.stream.start()

    def _on_audio(self, indata, frames, time, status):
        # called on PortAudio's thread
        self.chunks.append(indata[:, 0].copy())
        self.level = float(np.abs(indata).max())

    def stop(self):
        """Stop and return what was recorded."""
        if self.stream is not None:
            self.stream.stop()
            self.stream.close()
            self.stream = None
        audio = np.concatenate(self.chunks) if self.chunks else np.zeros(0, dtype=np.float32)
        self.chunks = []
        self.level = 0.0
        return audio


def prepare(audio):
    """Cut the silence around the voice and bring the level up.

    Returns the audio to check, or None when there is no voice in it.
    """
    if len(audio) == 0 or float(np.abs(audio).max()) < SILENT_PEAK:
        return None
    start, end = voiced_range(audio)
    audio = audio[start:end]
    if len(audio) < MIN_SECONDS * SAMPLE_RATE:
        return None
    return (audio * (TARGET_PEAK / float(np.abs(audio).max()))).astype(np.float32)


def voiced_range(audio, pad=0.25, frame=0.02):
    """(start, end) samples from the first to the last voiced frame, with `pad` seconds around.

    Loudness is judged relative to the recording itself: the noise floor is the 10th
    percentile of frame levels and a frame is voiced when it is 30% of the way from that
    floor to the loud end (99th percentile) or more.
    """
    hop = int(frame * SAMPLE_RATE)
    n = len(audio) // hop
    if n == 0:
        return 0, len(audio)
    rms = np.sqrt((audio[:n * hop].reshape(n, hop) ** 2).mean(axis=1))
    db = 20 * np.log10(rms + 1e-10)
    floor, loud = np.percentile(db, 10), np.percentile(db, 99)
    voiced = np.flatnonzero(db > floor + 0.3 * (loud - floor))
    if len(voiced) == 0:
        return 0, len(audio)
    pad_n = int(pad * SAMPLE_RATE)
    return max(0, voiced[0] * hop - pad_n), min(len(audio), (voiced[-1] + 1) * hop + pad_n)
