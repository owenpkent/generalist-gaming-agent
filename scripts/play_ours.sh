#!/usr/bin/env bash
# Let the scripted player play one of our own games in the contest's runner, with a hidden browser.
#   scripts/play_ours.sh GAME MINUTES [--record DIR [--rest N]]
set -euo pipefail
REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
export GGA_HEADLESS=1
export PLAYWRIGHT_BROWSERS_PATH=$HOME/gga/comp/kit/browsers
export LD_LIBRARY_PATH=$HOME/gga/syslibs/usr/lib/x86_64-linux-gnu
export LP_NUM_THREADS=${LP_NUM_THREADS:-4}
PY=$HOME/gga/venv/bin/python
"$PY" "$REPO/scripts/add_our_games.py"
cp "$REPO"/readers/*.py "$HOME/gga/comp/gga/readers/"
exec "$PY" "$REPO/scripts/scripted_play.py" "$@"
