#!/bin/bash
# Build a standalone copy of the app to send to other Macs.
#   ./make_dmg.sh          dist/LearningCantonese.dmg        Apple Silicon (M-series)
#   ./make_dmg.sh intel    dist/LearningCantonese-Intel.dmg  Intel; built with an x86_64 Python under Rosetta
# It uses its own build/ environment, so .venv, data/ and the app from make_app.sh are left alone.
# Only the songs and the song index are bundled, never the word book or practice progress.
# The speech models for the pronunciation check (about 740 MB) are not bundled either.
set -euo pipefail

PROJECT="$(cd "$(dirname "$0")" && pwd)"
NAME="Learning Cantonese"
VERSION=1.1

case "${1:-arm}" in
    arm)
        BUILD="$PROJECT/build"; DMG_NAME=LearningCantonese.dmg
        PYTHON=3.12; RUN=(); PLATFORM=() ;;
    intel)
        # Rosetta runs the x86_64 Python, pip picks x86_64 wheels and PyInstaller builds an x86_64 app
        arch -x86_64 /usr/bin/true 2>/dev/null || { echo "Rosetta is needed: softwareupdate --install-rosetta" >&2; exit 1; }
        BUILD="$PROJECT/build/intel"; DMG_NAME=LearningCantonese-Intel.dmg
        PYTHON=cpython-3.12-macos-x86_64-none; RUN=(arch -x86_64)
        # pick wheels that run on macOS 10.15+ (the Python build's own minimum), not just on this Mac's macOS
        export MACOSX_DEPLOYMENT_TARGET=10.15
        PLATFORM=(--python-platform x86_64-apple-darwin)
        # onnxruntime's Intel wheel is tagged macOS 13 (its libraries ask for 13.4). It is installed on its own
        # with that target, so the other packages keep their 10.15 wheels: on an older Intel Mac only the
        # pronunciation check is off.
        ORT_TARGET=13.0 ;;
    *)
        echo "usage: $0 [arm|intel]" >&2; exit 1 ;;
esac

DIST="$PROJECT/dist"
VENV="$BUILD/venv"
DMG="$DIST/$DMG_NAME"

# PyInstaller needs lipo; use Xcode's if the default command line tools are missing
if ! lipo -info /bin/ls >/dev/null 2>&1; then
    export DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer
fi
export PYINSTALLER_CONFIG_DIR="$BUILD/pyinstaller-cache"

cd "$PROJECT"
rm -rf "$BUILD/pyinstaller" "$DMG"
mkdir -p "$BUILD" "$DIST"

[ -x "$VENV/bin/python" ] || uv venv --python "$PYTHON" "$VENV"
if [ -n "${ORT_TARGET:-}" ]; then
    grep -v '^onnxruntime' requirements.txt > "$BUILD/requirements-base.txt"
    uv pip install --quiet --python "$VENV/bin/python" "${PLATFORM[@]}" -r "$BUILD/requirements-base.txt" pyinstaller
    MACOSX_DEPLOYMENT_TARGET="$ORT_TARGET" uv pip install --quiet --python "$VENV/bin/python" "${PLATFORM[@]}" \
        "$(grep '^onnxruntime' requirements.txt)"
else
    uv pip install --quiet --python "$VENV/bin/python" -r requirements.txt pyinstaller
fi
# same Tcl/Tk link as the README's setup, needed for uv's standalone Python
PY_LIB="$(${RUN[@]+"${RUN[@]}"} "$VENV/bin/python" -c 'import sys; print(sys.base_prefix)')/lib"
ln -sfn "$PY_LIB/tcl8.6" "$VENV/lib/tcl8.6"
ln -sfn "$PY_LIB/tk8.6" "$VENV/lib/tk8.6"

${RUN[@]+"${RUN[@]}"} "$VENV/bin/pyinstaller" --noconfirm --clean --windowed \
    --name "$NAME" \
    --icon "$PROJECT/assets/windowIcon.icns" \
    --osx-bundle-identifier com.ximecraft.learningcantonese.dist \
    --python-option "X utf8_mode=1" \
    --collect-all tkmacosx \
    --collect-data pinyin \
    --collect-data opencc \
    --collect-data ToJyutping \
    --add-data "$PROJECT/data/songs:seed/data/songs" \
    --add-data "$PROJECT/data/songs info.csv:seed/data" \
    --distpath "$BUILD/pyinstaller/dist" \
    --workpath "$BUILD/pyinstaller/work" \
    --specpath "$BUILD/pyinstaller" \
    packaged_app.py

# macOS refuses the microphone to an app that does not say why it wants it.
# Changing Info.plist breaks PyInstaller's ad-hoc signature, so sign again.
APP="$BUILD/pyinstaller/dist/$NAME.app"
plutil -insert NSMicrophoneUsageDescription \
    -string "Learning Cantonese records your voice to check your pronunciation. Recordings stay on this Mac and are not saved." \
    "$APP/Contents/Info.plist"
plutil -replace CFBundleShortVersionString -string "$VERSION" "$APP/Contents/Info.plist"
codesign --force --deep --sign - "$APP"

STAGE="$BUILD/pyinstaller/stage"
mkdir -p "$STAGE"
cp -R "$APP" "$STAGE/"
ln -s /Applications "$STAGE/Applications"
cat > "$STAGE/首次打开必读.txt" <<'TXT'
安装：把 Learning Cantonese 拖到 Applications 文件夹。

首次打开：这个应用没有经过 Apple 公证，第一次打开会被 macOS 拦下。
1. 双击应用，看到提示后点“完成”（不要点“移到废纸篓”）。
2. 打开“系统设置 → 隐私与安全性”，拉到“安全性”一栏。
3. 点 Learning Cantonese 旁边的“仍要打开”，再输入开机密码确认。
之后就可以正常打开了。

咬字练习（Pronunciation）：第一次录音时 macOS 会问是否允许使用麦克风，请点“允许”。
如果点了“不允许”，到“系统设置 → 隐私与安全性 → 麦克风”里打开。
录音只在本机检查，不会保存，也不会上传。
咬字练习需要 macOS 13.4 或更新的系统；更旧的系统上其他功能不受影响。

你的生词和练习记录保存在：
~/Library/Application Support/Learning Cantonese/
TXT

hdiutil create -quiet -volname "$NAME" -srcfolder "$STAGE" -format UDZO -ov "$DMG"
echo "Built: $DMG ($(file -b "$STAGE/$NAME.app/Contents/MacOS/$NAME" | grep -o 'arm64\|x86_64'))"
