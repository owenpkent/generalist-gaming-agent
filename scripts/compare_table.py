"""compare_table.py NAME AGENT_A AGENT_B [--minutes N]: the runs of compare.sh side by side, game by game and seed by seed.

A game without a reader (Cavebots) is shown but never counted. `free` is the share of the play in which brain 3 gave
the game to free play. `same` is how many decisions the two brains made alike before the first difference.
"""
import argparse
import json
import re
from pathlib import Path
from statistics import mean

RUNS = Path(__file__).resolve().parents[1] / "runs"
MIN_SPEED = 0.95           # as in summarize.py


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
    """{seed: (average score of A, of B)} over the games that have a score. A seed is left out when
    one of its runs is missing, did not end well or was too slow."""
    fine = lambda r: r and r["status"] == "ok" and r["score"] is not None and r["speed"] >= MIN_SPEED
    seeds, scored = {}, {game for (_, game), pair in pairs.items() if any(r and r["score"] is not None for r in pair.values())}
    for seed in sorted({s for s, _ in pairs}):
        rows = [pairs.get((seed, game)) for game in sorted(scored)]
        if rows and all(p and all(fine(p[a]) for a in agents) for p in rows):
            seeds[seed] = tuple(mean(p[a]["score"] for p in rows) for a in agents)
    return seeds


def main():
    ap = argparse.ArgumentParser()
    for word in ("name", "a", "b"):
        ap.add_argument(word)
    ap.add_argument("--minutes", type=float, help="say so when a run had another length")
    args = ap.parse_args()
    agents = (args.a, args.b)
    pairs = collect(args.name, agents)
    show = lambda v, n=4: "none" if v is None else f"{v:.{n}f}"
    print(f"{'game':<21}{'seed':>5}" + "".join(f"{a + ' raw':>15}{'score':>8}{'speed':>7}" for a in agents) + f"{'free':>7}{'same':>7}")
    for (seed, game), pair in sorted(pairs.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        line, notes = f"{game:<21}{seed:>5}", []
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
            line += f"{max(pair[a]['free'] for a in agents):>7.0%}{same(*(pair[a] for a in agents)):>7}"
        print(line + ("  " + ", ".join(notes) if notes else ""))
    seeds = per_seed(pairs, agents)
    print(f"\naverage score over the games with a reader\n{'seed':>5}" + "".join(f"{a:>12}" for a in agents))
    for seed, (a, b) in seeds.items():
        print(f"{seed:>5}{a:>12.4f}{b:>12.4f}")
    if seeds:
        print(f"{'all':>5}" + "".join(f"{mean(v[i] for v in seeds.values()):>12.4f}" for i in (0, 1)))
        print(f"{args.b} higher on {sum(b > a for a, b in seeds.values())} of {len(seeds)} seeds, "
              f"lower on {sum(b < a for a, b in seeds.values())}")


if __name__ == "__main__":
    main()
