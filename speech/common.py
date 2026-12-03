"""Audio format shared by the recorder and the models."""

import numpy as np

SAMPLE_RATE = 16_000


def check_audio(audio: np.ndarray, sample_rate: int) -> None:
    """Reject input the models would accept silently but decode badly."""
    if sample_rate != SAMPLE_RATE:
        raise ValueError(f"expected {SAMPLE_RATE} Hz audio, got {sample_rate} Hz")
    if audio.ndim != 1:
        raise ValueError(f"expected mono 1-D audio, got shape {audio.shape}")
