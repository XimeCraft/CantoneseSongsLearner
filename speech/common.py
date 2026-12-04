"""Audio format shared by the recorder and the models, and the model files.

Imported by the window at start, so nothing here may load the speech libraries.
"""

from pathlib import Path

import numpy as np

SAMPLE_RATE = 16_000

MODEL_FILES = (
    'ctcchar.onnx', 'ctcchar.json',
    'whisperjp_encoder.onnx', 'whisperjp_decoder.onnx', 'whisperjp.json', 'whisperjp_mel.npy',
)


def missing_files(model_dir) -> list[str]:
    return [name for name in MODEL_FILES if not (Path(model_dir) / name).exists()]


def check_audio(audio: np.ndarray, sample_rate: int) -> None:
    """Reject input the models would accept silently but decode badly."""
    if sample_rate != SAMPLE_RATE:
        raise ValueError(f"expected {SAMPLE_RATE} Hz audio, got {sample_rate} Hz")
    if audio.ndim != 1:
        raise ValueError(f"expected mono 1-D audio, got shape {audio.shape}")


def shrink_after_run():
    """Run options that give a model's working memory back after the run. Without them onnxruntime
    keeps it for the next one: the app would hold about 1.5 GB instead of 0.9 GB, and be no faster.
    """
    import onnxruntime

    options = onnxruntime.RunOptions()
    options.add_run_config_entry("memory.enable_memory_arena_shrinkage", "cpu:0")
    return options
