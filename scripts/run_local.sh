#!/usr/bin/env bash
# Play sample games locally with a hidden browser. Run inside WSL after wsl_setup.sh.
#   scripts/run_local.sh AGENT.py RUN_NAME [gga.runner options]
#   scripts/run_local.sh data/generalist-gaming-agent/submission/agent.py smoke --game off_line --minutes 1
# Results land in runs/RUN_NAME (gitignored).
set -euo pipefail

REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
AGENT=$(realpath "$1"); NAME=$2; shift 2
export GGA_HEADLESS=1
export PLAYWRIGHT_BROWSERS_PATH=$HOME/gga/comp/kit/browsers
export LD_LIBRARY_PATH=$HOME/gga/syslibs/usr/lib/x86_64-linux-gnu
cd "$HOME/gga/comp"
exec "$HOME/gga/venv/bin/python" -m gga.runner --agent "$AGENT" --out "$REPO/runs/$NAME" "$@"
