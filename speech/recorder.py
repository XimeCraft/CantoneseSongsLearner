"""Record the microphone as 16 kHz mono float32, the format the models expect.

Uses Apple's AudioQueue through ctypes. PortAudio (the sounddevice package) was used first and
froze the app: its stop call and CoreAudio's I/O thread can each wait for a lock the other holds.
"""

import ctypes
import threading
from ctypes import POINTER, byref, c_double, c_int32, c_uint32, c_void_p

import numpy as np

from speech.common import SAMPLE_RATE

MAX_SECONDS = 28    # the Jyutping model hears at most 30 s
MIN_SECONDS = 0.3
SILENT_PEAK = 0.005     # below this the recording holds no voice: muted mic or no permission
TARGET_PEAK = 0.9
QUIET = 0.1             # of the peak, 20 dB below it

BUFFER_SECONDS = 0.05
BUFFERS = 20            # a second of slack while Python is busy, so no audio is dropped


class _Format(ctypes.Structure):            # AudioStreamBasicDescription
    _fields_ = [('sample_rate', c_double), ('format_id', c_uint32), ('flags', c_uint32),
                ('bytes_per_packet', c_uint32), ('frames_per_packet', c_uint32), ('bytes_per_frame', c_uint32),
                ('channels', c_uint32), ('bits_per_channel', c_uint32), ('reserved', c_uint32)]


class _Buffer(ctypes.Structure):            # AudioQueueBuffer
    _fields_ = [('capacity', c_uint32), ('data', c_void_p), ('size', c_uint32), ('user_data', c_void_p),
                ('packet_capacity', c_uint32), ('packets', c_void_p), ('packet_count', c_uint32)]


_Callback = ctypes.CFUNCTYPE(None, c_void_p, c_void_p, POINTER(_Buffer), c_void_p, c_uint32, c_void_p)

_LINEAR_PCM = int.from_bytes(b'lpcm', 'big')
_FLOAT_PACKED = 1 | 8


def _load():
    lib = ctypes.CDLL('/System/Library/Frameworks/AudioToolbox.framework/AudioToolbox')
    for name, args in {
        'AudioQueueNewInput': [POINTER(_Format), _Callback, c_void_p, c_void_p, c_void_p, c_uint32, POINTER(c_void_p)],
        'AudioQueueAllocateBuffer': [c_void_p, c_uint32, POINTER(POINTER(_Buffer))],
        'AudioQueueEnqueueBuffer': [c_void_p, POINTER(_Buffer), c_uint32, c_void_p],
        'AudioQueueStart': [c_void_p, c_void_p],
        'AudioQueueStop': [c_void_p, ctypes.c_ubyte],
        'AudioQueueDispose': [c_void_p, ctypes.c_ubyte],
    }.items():
        getattr(lib, name).argtypes = args
        getattr(lib, name).restype = c_int32
    return lib


_audio = _load()


def _check(status, action):
    if status != 0:
        raise OSError(f'could not {action} (CoreAudio error {status})')


class Recorder:
    """One recording: start(), then stop(). Use a new Recorder for the next one.

    start() and stop() talk to the audio system and may take a while, so call them off the Tk
    thread. stop() may be called at any time, also before or while start() runs: the microphone
    is closed afterwards in every case.
    """

    def __init__(self):
        self.chunks = []
        self.level = 0.0    # peak of the latest buffer, 0 to 1, for a level meter
        self.peak = 0.0     # the highest level so far
        self._queue = None
        self._stopped = False
        self._lock = threading.Lock()
        self._callback = _Callback(self._on_audio)      # must live as long as the queue

    @property
    def started(self):
        """True once the device delivers audio. Tell the user to start only after this:
        a device can take over a second to start, and what is said before then is lost.
        """
        return bool(self.chunks)

    @property
    def quiet(self):
        """True when the latest buffer holds no voice, judged by the loudest one."""
        return self.level < QUIET * self.peak

    @property
    def seconds(self):
        return sum(len(c) for c in self.chunks) / SAMPLE_RATE

    def start(self):
        with self._lock:
            if self._stopped:
                return
            fmt = _Format(SAMPLE_RATE, _LINEAR_PCM, _FLOAT_PACKED, 4, 1, 4, 1, 32, 0)
            queue = c_void_p()
            # no run loop given: the callback runs on a thread of the queue's own
            _check(_audio.AudioQueueNewInput(byref(fmt), self._callback, None, None, None, 0, byref(queue)),
                   'open the microphone')
            try:
                for _ in range(BUFFERS):
                    buffer = POINTER(_Buffer)()
                    _check(_audio.AudioQueueAllocateBuffer(queue, int(BUFFER_SECONDS * SAMPLE_RATE) * 4, byref(buffer)),
                           'allocate a recording buffer')
                    _check(_audio.AudioQueueEnqueueBuffer(queue, buffer, 0, None), 'queue a recording buffer')
                _check(_audio.AudioQueueStart(queue, None), 'start the microphone')
            except OSError:
                _audio.AudioQueueDispose(queue, 1)
                raise
            self._queue = queue

    def _on_audio(self, user_data, queue, buffer, start_time, packet_count, packets):
        # called on the queue's thread
        size = buffer.contents.size
        if size:
            chunk = np.frombuffer(ctypes.string_at(buffer.contents.data, size), dtype=np.float32)
            self.chunks.append(chunk)
            self.level = float(np.abs(chunk).max())
            self.peak = max(self.peak, self.level)
        if not self._stopped:
            _audio.AudioQueueEnqueueBuffer(queue, buffer, 0, None)

    def stop(self):
        """Close the microphone and return what was recorded."""
        self._stopped = True
        with self._lock:
            if self._queue is not None:
                _audio.AudioQueueStop(self._queue, 1)
                _audio.AudioQueueDispose(self._queue, 1)
                self._queue = None
        self.level = 0.0
        return np.concatenate(self.chunks) if self.chunks else np.zeros(0, dtype=np.float32)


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
