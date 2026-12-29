#!/usr/bin/env bash
# A whole comparison on games that each speak for themselves (the practice pack, D37), with nothing done by hand.
# Run inside WSL on the 5090 machine, in a time window Owen has given, with the model server started
# (scripts/model_server.sh start). One game at a time on cores 0-7.
#   scripts/compare_games.sh NAME MINUTES "SEEDS" "GAMES" AGENT_A AGENT_B ["GAMES WHOSE BRIEFS B'S READING WAS BUILT WITH"]
#   scripts/compare_games.sh cmp_pack 10 "31 32 33" "canvas_cruiser elematter klondike puttlab space_huggers" \
#       skills watchers "canvas_cruiser klondike space_huggers"
# 1. With a seventh word: the reading is marked on fresh texts (scripts/brief_test.py --texts), once. What it printed is
#    kept in runs/NAME_briefs.txt, and its last line says whether the bar was met. The table does not depend on it.
# 2. Every seed and game: the model is asked one word first, so that it is loaded (the server lets go of it after 30
#    minutes), then the pair is played by compare.sh. A model that does not answer stops everything.
# 3. The pairs that do not count (compare_table.py --replay) are played again, once, as NAME_again.
# 4. The table and the rule's line, also kept in runs/NAME_table.txt.
# Meant to run in one go. Started again, it plays the pairs that were never begun: run_local.sh refuses a run that is
# already there, so a run that was stopped inside stays without a result, and its pair goes to the second playing.
set -uo pipefail

REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
NAME=$1; MINUTES=$2; SEEDS=$3; GAMES=$4; A=$5; B=$6; SEEN=${7:-}
export GGA_MODEL_HOST=${GGA_MODEL_HOST:-http://127.0.0.1:11435}
MODEL=${GGA_STYLE_MODEL:-qwen3.5:27b}
PLAY=${GGA_PLAY:-$REPO/scripts/compare.sh}             # the test puts a made-up player here
RUNS=$REPO/runs
mkdir -p "$RUNS"
if pgrep -f "gga[.]runner" > /dev/null; then echo "a game is still running: wait until it has ended"; exit 1; fi

loaded() {      # one short question, as brain 4 asks: an answer means the model is in memory
    curl -s -m 300 "$GGA_MODEL_HOST/api/chat" -d "{\"model\": \"$MODEL\", \"stream\": false, \"think\": false,
        \"options\": {\"num_predict\": 1}, \"messages\": [{\"role\": \"user\", \"content\": \"Say ok.\"}]}" \
        | python3 -c 'import json, sys; sys.exit("message" not in json.load(sys.stdin))' 2> /dev/null
}

pair() {        # NAME SEED GAME
    loaded || { echo "$(date +%H:%M) the model does not answer: stopped before seed $2, $3"; exit 1; }
    SOLO=1 bash "$PLAY" "$1" "$MINUTES" "$2" "$3" "$A" "$B"
}

if [ -n "$SEEN" ]; then
    BRIEFS=$RUNS/${NAME}_briefs.txt
    if [ ! -s "$BRIEFS" ]; then
        python3 "$REPO/scripts/brief_test.py" --texts "$REPO/experiments/briefs_fresh.json" --host "$GGA_MODEL_HOST" \
            --model "$MODEL" > "$BRIEFS.part"
        code=$?
        if [ "$code" != 0 ] && [ "$code" != 3 ]; then
            echo "$(date +%H:%M) the fresh texts could not be marked (exit $code, see $BRIEFS.part): stopped"; exit 1
        fi
        mv "$BRIEFS.part" "$BRIEFS"
    fi
    last=$(tail -n 1 "$BRIEFS")
    echo "$(date +%H:%M) fresh texts, $last"
    case $last in
        "the bar: met"* | "the bar: not met"*) ;;
        *) echo "$(date +%H:%M) $BRIEFS does not end with the bar: stopped"; exit 1 ;;
    esac
fi

table() {
    python3 "$REPO/scripts/compare_table.py" "$NAME" "$A" "$B" --games "$GAMES" --seeds "$SEEDS" --heard --seen "$SEEN" "$@"
}

for seed in $SEEDS; do
    for game in $GAMES; do
        pair "$NAME" "$seed" "$game"
    done
done

mapfile -t REDO < <(table --replay)
echo "$(date +%H:%M) pairs to play again: ${#REDO[@]}"
for line in "${REDO[@]}"; do
    read -r seed game <<< "$line"
    pair "${NAME}_again" "$seed" "$game"
done

table --again "${NAME}_again" | tee "$RUNS/${NAME}_table.txt"
echo "$(date +%H:%M) done"
