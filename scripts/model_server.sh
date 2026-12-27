#!/usr/bin/env bash
# The model server for local games with brain 3 (D29). Run inside WSL, where the games run. Nothing here needs sudo,
# and the Ollama in Windows (port 11434) is left alone.
#   scripts/model_server.sh install    Ollama into ~/ollama and the model into ~/ollama/models (about 5 GB to fetch)
#   scripts/model_server.sh start      serve on 127.0.0.1:11435
#   scripts/model_server.sh stop       stop the server this script started, which gives the card back
# Then:  GGA_MODEL_HOST=http://127.0.0.1:11435 ... bash scripts/run_local.sh agents/thinker.py RUN_NAME MINUTES
set -euo pipefail

VERSION=0.40.26                 # the version the reading test was made with (experiments/log.md, 2026-12-27)
MODEL=qwen3.5:4b
DEST=$HOME/ollama
export OLLAMA_HOST=127.0.0.1:11435 OLLAMA_MODELS=$DEST/models OLLAMA_KEEP_ALIVE=30m

running() { [ -f "$DEST/serve.pid" ] && kill -0 "$(cat "$DEST/serve.pid")" 2>/dev/null; }

start() {
    if running; then echo "already running, pid $(cat "$DEST/serve.pid")"; return; fi
    # Cores 8-15: a game gets 0-7 (D22).
    setsid nohup taskset -c 8-15 "$DEST/bin/ollama" serve > "$DEST/serve.log" 2>&1 < /dev/null &
    echo $! > "$DEST/serve.pid"
    for _ in $(seq 1 30); do
        if curl -s -m 2 "http://$OLLAMA_HOST/api/version" > /dev/null; then echo "serving, pid $(cat "$DEST/serve.pid")"; return; fi
        sleep 1
    done
    echo "no answer from the server: see $DEST/serve.log" >&2; exit 1
}

stop() {
    if ! running; then echo "not running"; return; fi
    kill "$(cat "$DEST/serve.pid")"
    for _ in $(seq 1 20); do running || break; sleep 0.5; done
    echo "stopped"
}

install() {
    mkdir -p "$DEST/dl" "$DEST/models"
    if [ ! -x "$DEST/bin/ollama" ]; then
        cd "$DEST/dl"
        base=https://github.com/ollama/ollama/releases/download/v$VERSION
        curl -fL --retry 3 -sS -o ollama-linux-amd64.tar.zst "$base/ollama-linux-amd64.tar.zst"
        curl -fL --retry 3 -sS -o sha256sum.txt "$base/sha256sum.txt"
        sha256sum -c --ignore-missing sha256sum.txt
        # Python 3.14 reads .tar.zst by itself; the zstd tool would need sudo to install.
        python3 -c 'import sys, tarfile; tarfile.open(sys.argv[1], "r:zst").extractall(sys.argv[2], filter="data")' \
            ollama-linux-amd64.tar.zst "$DEST"
    fi
    start
    "$DEST/bin/ollama" pull "$MODEL"
    stop
}

case "${1:-}" in
    install|start|stop) "$1" ;;
    *) sed -n 2,7p "$0"; exit 2 ;;
esac
