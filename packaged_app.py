"""Entry point of the distributable .app built by make_dmg.sh. Not used by app.py or make_app.sh.

The code reads and writes data/... relative to the working directory, so point that at a
per-user folder. Bundled songs are copied there only if missing, so an update never overwrites
anything the user already has. The speech models are large and never change, so they are read from
inside the app.
"""
import os
import shutil
import sys

USER_DIR = os.path.expanduser('~/Library/Application Support/Learning Cantonese')
LOG = os.path.expanduser('~/Library/Logs/LearningCantonese.log')
MODELS = os.path.join(sys._MEIPASS, 'models', 'pronunciation')      # not in the Intel build


def use_user_data():
    seed = os.path.join(sys._MEIPASS, 'seed')
    for root, _, files in os.walk(seed):
        target = os.path.join(USER_DIR, os.path.relpath(root, seed))
        os.makedirs(target, exist_ok=True)
        for name in files:
            if not os.path.exists(os.path.join(target, name)):
                shutil.copy(os.path.join(root, name), target)
    os.chdir(USER_DIR)


def load_app():
    import app
    if os.path.exists(MODELS):
        app.MODEL_DIR = MODELS
    return app


def check_speech():
    """Load the pronunciation check without opening a window and report to the terminal.

        "/Applications/Learning Cantonese.app/Contents/MacOS/Learning Cantonese" --check-speech

    Shows whether this build's speech libraries load on this Mac, whether the models are in place, and
    whether they understand the Mac's own Cantonese voice.
    """
    import platform

    import numpy as np
    import onnxruntime

    model_dir = load_app().MODEL_DIR
    from speech.checker import Checker
    from speech.common import SAMPLE_RATE, missing_files
    from speech.lyrics import parse_line
    import speech.recorder      # noqa: F401  loads the system's recording library
    from speech.voice import Voice

    print(f'{platform.machine()}, macOS {platform.mac_ver()[0]}, onnxruntime {onnxruntime.__version__}')
    missing = missing_files(model_dir)
    if missing:
        print(f'libraries load; models missing in {os.path.abspath(model_dir)}: {", ".join(missing)}')
        return
    print(f'models: {os.path.abspath(model_dir)}')
    samples, rate = Voice().say('我中意听粤语歌')
    times = np.arange(0, len(samples), rate / SAMPLE_RATE)
    audio = np.interp(times, np.arange(len(samples)), samples).astype(np.float32)
    checks = Checker(model_dir).check(parse_line('我中意听粤语歌', 'ngo5 zung1 ji3 teng1 jyut6 jyu5 go1'), audio)
    print(f'the check runs: {sum(not c.flagged for c in checks)} of {len(checks)} characters of the example sound right')


if __name__ == '__main__':
    if '--check-speech' in sys.argv:
        use_user_data()
        check_speech()
        sys.exit()

    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    sys.stdout = sys.stderr = open(LOG, 'a', buffering=1, encoding='utf-8')
    use_user_data()

    load_app().App().mainloop()
