#!/usr/bin/env bash
# Set up the game runner on Linux or inside WSL Ubuntu. No sudo: everything goes under ~/gga.
# Needs data/ unpacked, and uv on the PATH or in tools/uv-linux/bin (see README.md). Safe to run again.
set -euo pipefail

REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
SRC=$REPO/data/generalist-gaming-agent
HOME_DIR=$HOME/gga
UV=$HOME_DIR/bin/uv
mkdir -p "$HOME_DIR/bin" "$HOME_DIR/comp/kit/browsers" "$HOME_DIR/debs" "$HOME_DIR/syslibs"

# The competition files the runner uses, on the Linux filesystem (much faster than /mnt).
cp "$(command -v uv || echo "$REPO/tools/uv-linux/bin/uv")" "$UV"
cp -r "$SRC/gga" "$SRC/assets" "$SRC/games.json" "$SRC/assets.sha256" "$HOME_DIR/comp/"
cp -r "$SRC/kit/browsers/chromium_headless_shell-1223" "$SRC/kit/browsers/ffmpeg-1011" \
    "$HOME_DIR/comp/kit/browsers/"
chmod +x "$UV" "$HOME_DIR"/comp/kit/browsers/ffmpeg-1011/ffmpeg* \
    "$HOME_DIR"/comp/kit/browsers/chromium_headless_shell-1223/chrome-headless-shell-linux64/chrome-headless-shell

# Libraries the bundled Chromium needs, unpacked locally instead of installed, if this Ubuntu lacks them.
if ldd "$HOME_DIR"/comp/kit/browsers/chromium_headless_shell-1223/chrome-headless-shell-linux64/chrome-headless-shell \
    | grep -q 'not found'; then
    cd "$HOME_DIR/debs"
    apt-get download libnspr4 libnss3 libasound2t64
    for deb in *.deb; do dpkg -x "$deb" "$HOME_DIR/syslibs"; done
fi

# Python 3.13 and the Playwright version that matches the bundled Chromium.
"$UV" python install 3.13
[ -x "$HOME_DIR/venv/bin/python" ] || "$UV" venv --python 3.13 "$HOME_DIR/venv"
"$UV" pip install --python "$HOME_DIR/venv/bin/python" \
    playwright==1.60.0 fastapi uvicorn pillow numpy

cd "$HOME_DIR/comp" && "$HOME_DIR/venv/bin/python" -m gga.assets verify
echo "libraries still missing: $(LD_LIBRARY_PATH=$HOME_DIR/syslibs/usr/lib/x86_64-linux-gnu \
    ldd kit/browsers/chromium_headless_shell-1223/chrome-headless-shell-linux64/chrome-headless-shell \
    | awk '/not found/ {n++} END {print n+0}')"
