#!/usr/bin/env bash
# Play two brains against each other, side by side: the same game and the same seed at the same time, each on its own
# 8 cores, so that both meet the same machine. Run inside WSL on the 5090 machine, in a time window Owen has given.
#   scripts/compare.sh NAME MINUTES "SEEDS" "GAMES" AGENT_A AGENT_B
#   scripts/compare.sh cmp_x 10 "21 22" "off_line blarglike" skills thinker
# The brains swap cores on even seeds. SOLO=1 plays one at a time, on cores 0-7, for the games that fall under 0.95 of
# full speed side by side: Blarglike and Cavebots (experiments/log.md, 2026-12-27).
# Seed N means the salt cmp-N and the agent seed N. Results land in runs/NAME_sN_GAME_AGENT.
set -uo pipefail

REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
NAME=$1; MINUTES=$2; read -ra SEEDS <<< "$3"; read -ra GAMES <<< "$4"; A=$5; B=$6
export GGA_MODEL_HOST=${GGA_MODEL_HOST:-http://127.0.0.1:11435}

play() {   # AGENT CORES SEED GAME
    JOBS=1 LP_NUM_THREADS=8 GGA_SEED_SALT=cmp-$3 GGA_AGENT_SEED=$3 nice -n 5 taskset -c "$2" \
        bash "$REPO/scripts/run_local.sh" "$REPO/agents/$1.py" "${NAME}_s$3_$4_$1" "$MINUTES" "$4" 2>&1 \
        | tail -n 1 | sed "s/^/$(date +%H:%M) seed $3 $1 (cores $2): /"
}

for seed in "${SEEDS[@]}"; do
    if (( seed % 2 == 0 )); then first=$B; second=$A; else first=$A; second=$B; fi
    for game in "${GAMES[@]}"; do
        if [ -n "${SOLO:-}" ]; then
            play "$first" 0-7 "$seed" "$game"; play "$second" 0-7 "$seed" "$game"
        else
            play "$first" 0-7 "$seed" "$game" &
            sleep 3                                    # both copy the readers into the runner first: not at once
            play "$second" 8-15 "$seed" "$game" &
            wait
        fi
    done
done
echo "$(date +%H:%M) done"
