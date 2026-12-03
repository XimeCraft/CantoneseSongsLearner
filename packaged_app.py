"""Entry point of the distributable .app built by make_dmg.sh. Not used by app.py or make_app.sh.

The code reads and writes data/... relative to the working directory, so point that at a
per-user folder. Bundled songs are copied there only if missing, so an update never overwrites
anything the user already has.
"""
import os
import shutil
import sys

USER_DIR = os.path.expanduser('~/Library/Application Support/Learning Cantonese')
LOG = os.path.expanduser('~/Library/Logs/LearningCantonese.log')


def use_user_data():
    seed = os.path.join(sys._MEIPASS, 'seed')
    for root, _, files in os.walk(seed):
        target = os.path.join(USER_DIR, os.path.relpath(root, seed))
        os.makedirs(target, exist_ok=True)
        for name in files:
            if not os.path.exists(os.path.join(target, name)):
                shutil.copy(os.path.join(root, name), target)
    os.chdir(USER_DIR)


def check_speech():
    """Load the pronunciation check without opening a window and report to the terminal.

        "/Applications/Learning Cantonese.app/Contents/MacOS/Learning Cantonese" --check-speech

    Shows whether this build's speech libraries load on this Mac and whether the models are in place.
    """
    import platform

    import numpy as np
    import onnxruntime
    import sounddevice

    from app import MODEL_DIR
    from speech.checker import Checker, missing_files
    from speech.lyrics import parse_line

    print(f'{platform.machine()}, macOS {platform.mac_ver()[0]}, onnxruntime {onnxruntime.__version__}, '
          f'{sounddevice.get_portaudio_version()[1]}')
    missing = missing_files(MODEL_DIR)
    if missing:
        print(f'libraries load; models missing in {os.path.abspath(MODEL_DIR)}: {", ".join(missing)}')
        return
    checks = Checker(MODEL_DIR).check(parse_line('你好', 'nei5 hou2'), np.zeros(16000, dtype=np.float32))
    print(f'models load and run: {len(checks)} characters judged')


if __name__ == '__main__':
    if '--check-speech' in sys.argv:
        use_user_data()
        check_speech()
        sys.exit()

    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    sys.stdout = sys.stderr = open(LOG, 'a', buffering=1, encoding='utf-8')
    use_user_data()

    from app import App
    App().mainloop()
