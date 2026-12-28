#!/usr/bin/env bash
# Play sample games locally with a hidden browser. Run on Linux or inside WSL after wsl_setup.sh.
#   scripts/run_local.sh AGENT.py RUN_NAME MINUTES [GAME ...]
#   scripts/run_local.sh data/generalist-gaming-agent/submission/agent.py smoke 1 off_line
# No GAME means all four sample games. Our own games (games/games.json) can be named too, and the practice pack's (D37).
# JOBS games run at once (default 2).
# Results land in runs/RUN_NAME/GAME (gitignored). FRAMES=1 also saves what the agent saw.
set -euo pipefail

REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
AGENT=$(realpath "$1"); FINAL=$REPO/runs/$2; OUT=$HOME/gga/runs/$2; MINUTES=$3; shift 3
GAMES=("$@")
[ ${#GAMES[@]} -gt 0 ] || GAMES=(off_line blarglike asteroid_capitalist cavebots)
for dir in "$OUT" "$FINAL"; do
    if [ -e "$dir" ]; then echo "$dir already exists: pick another run name" >&2; exit 2; fi
done
mkdir -p "$OUT" "$REPO/runs"      # play on the Linux disk: writing to /mnt during a game is slow

export GGA_HEADLESS=1
export PLAYWRIGHT_BROWSERS_PATH=$HOME/gga/comp/kit/browsers
export LD_LIBRARY_PATH=$HOME/gga/syslibs/usr/lib/x86_64-linux-gnu
JOBS=${JOBS:-2}
[ "$JOBS" -le ${#GAMES[@]} ] || JOBS=${#GAMES[@]}
# Software rendering: share the cores between the games instead of letting each take them all.
export LP_NUM_THREADS=${LP_NUM_THREADS:-$(( $(nproc) / JOBS ))}
PY=$HOME/gga/venv/bin/python
"$PY" "$REPO/scripts/add_our_games.py"
"$PY" "$REPO/scripts/add_pack_games.py"
cp "$REPO"/readers/*.py "$HOME/gga/comp/gga/readers/"
cd "$HOME/gga/comp"

failed=0
for ((i = 0; i < ${#GAMES[@]}; i += JOBS)); do
    pids=()
    for game in "${GAMES[@]:i:JOBS}"; do
        "$PY" -m gga.runner --agent "$AGENT" --game "$game" --minutes "$MINUTES" ${FRAMES:+--frames} \
            --out "$OUT/$game" > "$OUT/$game.log" 2>&1 &
        pids+=($!)
    done
    for pid in "${pids[@]}"; do wait "$pid" || failed=1; done
done
cp -r "$OUT" "$FINAL" && rm -r "$OUT"
OUT=$FINAL
"$PY" "$REPO/scripts/summarize.py" "$OUT" || failed=1
exit $failed
