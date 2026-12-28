"""compare_table.py NAME AGENT_A AGENT_B [--again NAME2] [--minutes N]: the runs of compare.sh side by side.

Only GAMES count; any other game (Cavebots has no reader) is shown. `free` is the share of the play in which brain 3 gave
the game to free play, and `reads` how many numbers its model read: with none, no model answered and brain 3 was brain 2.
`same` is how many decisions the two brains made alike before the first difference. --again names a second batch, whose
pairs take the place of the same pairs in the first. The last line is the rule in experiments/log.md (2026-12-27).
"""
import argparse
import json
import re
from pathlib import Path
from statistics import mean

RUNS = Path(__file__).resolve().parents[1] / "runs"
MIN_SPEED = 0.95           # as in summarize.py
GAMES = ("asteroid_capitalist", "blarglike", "off_line")      # the games with a reader: a seed needs all of them
SEEDS_MIN = 4              # with fewer whole seeds nothing is said
FREE_LITTLE = 0.05         # free play under this share in every counted game: the model has too little to do


def load(folder, game):
    """One run: its result and its decisions. None if it did not end with a result."""
    try:
        end = json.loads((folder / game / game / "episode.json").read_text())
        steps = [json.loads(line) for line in (folder / game / game / "steps.jsonl").read_text().splitlines()]
    except (OSError, ValueError):
        return None
    playing = [s for s in steps if (s.get("meta") or {}).get("skill")]
    free = [s for s in playing if s["meta"]["skill"] == "free"]
    return {"status": end["status"], "raw": end.get("raw_best"), "score": end.get("score"),
            "speed": (end.get("render_stats") or {}).get("speed") or 0, "minutes": end["minutes"],
            "errors": (end.get("agent_errors") or 0) + (end.get("action_errors") or 0),
            "free": len(free) / len(playing) if playing else 0.0,
            "reads": sum("read" in (s.get("meta") or {}) for s in steps),
            "did": [(s["tool"], s["params"]) for s in steps]}


def same(a, b):
    """How many decisions are alike before the first that is not."""
    for i, (x, y) in enumerate(zip(a["did"], b["did"])):
        if x != y:
            return i
    return min(len(a["did"]), len(b["did"]))


def collect(name, agents, runs=RUNS):
    """{(seed, game): {agent: run or None}} for every pair of which at least one run was started."""
    pairs = {}
    for folder in sorted(runs.glob(f"{name}_s*")):
        found = re.fullmatch(re.escape(name) + r"_s(\d+)_(\w+)_(" + "|".join(agents) + ")", folder.name)
        if found:
            seed, game, agent = int(found[1]), found[2], found[3]
            pairs.setdefault((seed, game), dict.fromkeys(agents))[agent] = load(folder, game)
    return pairs


def per_seed(pairs, agents):
    """{seed: (average score of A, of B)} over GAMES. A seed is left out when one of its runs is missing, did not end
    well or was too slow."""
    fine = lambda r: r and r["status"] == "ok" and r["score"] is not None and r["speed"] >= MIN_SPEED
    seeds = {}
    for seed in sorted({s for s, _ in pairs}):
        rows = [pairs.get((seed, game)) for game in GAMES]
        if all(p and all(fine(p[a]) for a in agents) for p in rows):
            seeds[seed] = tuple(mean(p[a]["score"] for p in rows) for a in agents)
    return seeds


def verdict(seeds, free):
    """The rule's line: 1 (B is better), 2 (B is worse), 3 (no difference shown), or 0 (too few seeds to say anything).
    With 3, also whether free play had too little to do. A tie on a seed counts for neither."""
    if len(seeds) < SEEDS_MIN:
        return 0, False
    a, b = (mean(v[i] for v in seeds.values()) for i in (0, 1))
    need = len(seeds) - 1
    if b > a and sum(y > x for x, y in seeds.values()) >= need:
        return 1, False
    if b < a and sum(y < x for x, y in seeds.values()) >= need:
        return 2, False
    return 3, all(share < FREE_LITTLE for share in free.values())


def main():
    ap = argparse.ArgumentParser()
    for word in ("name", "a", "b"):
        ap.add_argument(word)
    ap.add_argument("--again", help="a second batch, whose pairs replace the same pairs of the first")
    ap.add_argument("--minutes", type=float, help="say so when a run had another length")
    args = ap.parse_args()
    agents = (args.a, args.b)
    pairs = collect(args.name, agents)
    again = collect(args.again, agents) if args.again else {}
    pairs |= again
    show = lambda v, n=4: "none" if v is None else f"{v:.{n}f}"
    print(f"{'game':<21}{'seed':>5}" + "".join(f"{a + ' raw':>15}{'score':>8}{'speed':>7}" for a in agents) + f"{'free':>7}{'reads':>7}{'same':>7}")
    for (seed, game), pair in sorted(pairs.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        line, notes = f"{game:<21}{seed:>5}", ["played again"] * ((seed, game) in again)
        for a in agents:
            r = pair[a]
            if r is None:
                line += f"{'no result':>15}{'':>15}"
                continue
            line += f"{show(r['raw'], 0):>15}{show(r['score']):>8}{r['speed']:>7.2f}"
            notes += [f"{a} {r['status']}"] * (r["status"] != "ok") + [f"{a} {r['errors']} errors"] * bool(r["errors"])
            notes += [f"{a} slow"] * (r["speed"] < MIN_SPEED)
            notes += [f"{a} {r['minutes']} min"] * bool(args.minutes and r["minutes"] != args.minutes)
        if all(pair.values()):
            line += f"{pair[args.b]['free']:>7.1%}{pair[args.b]['reads']:>7}{same(*(pair[a] for a in agents)):>7}"
        print(line + ("  " + ", ".join(notes) if notes else ""))
    seeds = per_seed(pairs, agents)
    print(f"\naverage score over the games with a reader\n{'seed':>5}" + "".join(f"{a:>12}" for a in agents))
    for seed, (a, b) in seeds.items():
        print(f"{seed:>5}{a:>12.4f}{b:>12.4f}")
    if seeds:
        print(f"{'all':>5}" + "".join(f"{mean(v[i] for v in seeds.values()):>12.4f}" for i in (0, 1)))
        print(f"{args.b} higher on {sum(b > a for a, b in seeds.values())} of {len(seeds)} seeds, "
              f"lower on {sum(b < a for a, b in seeds.values())}")
    free = {game: mean(pairs[seed, game][args.b]["free"] for seed in seeds) for game in GAMES if seeds}
    print("free play, average per game:", ", ".join(f"{game} {share:.2%}" for game, share in free.items()) or "no whole seed")
    line, little = verdict(seeds, free)
    print(f"the rule's line: {line or 'none, too few whole seeds'}" + ", with too little for the model to do" * little)


if __name__ == "__main__":
    main()
