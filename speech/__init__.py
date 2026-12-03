"""Pronunciation check for a sung or spoken lyric line.

    recorder.py      record the microphone at 16 kHz
    checker.py       run both models on a recording and flag characters
    history.py       which characters were flagged, saved as JSON
    lyrics.py        reference Jyutping of a lyric line
    scoring.py       align what a model heard to the reference and judge each character
    to_jyutping.py   readings of the characters a model wrote
    onnx_ctc.py      model that writes Chinese characters
    onnx_whisper.py  model that writes Jyutping

The models and the scoring come from the WhisperPOC project, where they were chosen and
validated. Nothing here imports torch or transformers: the models run on onnxruntime.
"""
