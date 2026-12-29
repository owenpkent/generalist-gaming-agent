"""compare_table.py NAME AGENT_A AGENT_B [--again NAME2] [--minutes N] [--games "G1 G2 ..." [--heard]]: the runs of
compare.sh side by side.

Only GAMES count; any other game (Cavebots has no reader) is shown. `free` is the share of the play in which brain 3 gave
the game to free play, and `reads` how many numbers its model read: with none, no model answered and brain 3 was brain 2.
`same` is how many decisions the two brains made alike before the first difference. --again names a second batch, whose
pairs take the place of the same pairs in the first. The last line is the rule in experiments/log.md (2026-12-27).

--games names games whose values cannot be averaged, as in the practice pack, where the references are guesses (D37).
Each game then speaks for itself, from its raw values, and the last line is the rule in experiments/log.md
(2026-12-28, brain 4 against brain 2). `heard at` is the decision at which brain 4 had its model's reading, and with
--heard a run of B without one does not count: it was not B that played.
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
SEEDS_GAME = 3             # --games: a game says higher or lower only with this many counted seeds, all of them alike
GAMES_MIN = 4              # --games: with fewer games counted nothing is said
GAMES_NEED = 2             # --games: so many games one way, and none the other
SPEED_APART = 0.03         # --games: a pair counts when its two runs were this close in speed,
SPEED_LEAST = 0.85         #          and neither was slower than this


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
            "heard": next((i for i, s in enumerate(steps) if "heard" in (s.get("meta") or {})), None),
            "play": len(playing) / len(steps) if steps else 0.0,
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


def rank(value):
    """For comparing: a run that never got a value did not reach the scored part of the game, and is under any number."""
    return (value is not None, value or 0)


def num(value):
    return "none" if value is None else f"{value:.0f}" if float(value).is_integer() else f"{value:.3f}"


def per_game(pairs, agents, games, heard=False):
    """{game: [(raw of A, raw of B), ...]} over the seeds whose pair counts: both runs ended "ok", neither too slow, at
    nearly the same speed, and at least one has a value. With `heard`, B must also have had its model's reading.
    MIN_SPEED is not asked for: some pack games stay under it here for every brain."""
    fine = lambda r: r and r["status"] == "ok" and r["speed"] >= SPEED_LEAST
    near = lambda p: round(abs(p[agents[0]]["speed"] - p[agents[1]]["speed"]), 4) <= SPEED_APART
    told = lambda p: not heard or p[agents[1]]["heard"] is not None
    valued = lambda p: any(p[a]["raw"] is not None for a in agents)
    return {game: [tuple(p[a]["raw"] for a in agents) for (_, g), p in sorted(pairs.items())
                   if g == game and all(fine(p[a]) for a in agents) and near(p) and told(p) and valued(p)] for game in games}


def failures(pairs, agent, games):
    """How many runs of this agent, as they now stand, did not end "ok". A run played again takes the first one's place."""
    return sum(bool(p[agent]) and p[agent]["status"] != "ok" for (_, g), p in pairs.items() if g in games)


def verdict_games(found, failed=False):
    """The rule's line for --games, and what each game says of B: "higher" or "lower" (on every counted seed), "same",
    or None with too few counted seeds. 1: B is higher in GAMES_NEED games and lower in none. 2: the reverse.
    3: no difference shown. 0: too few games counted to say anything. A B with a failed run cannot have line 1."""
    said = {game: None if len(rows) < SEEDS_GAME else "higher" if all(rank(b) > rank(a) for a, b in rows)
            else "lower" if all(rank(b) < rank(a) for a, b in rows) else "same" for game, rows in found.items()}
    if sum(v is not None for v in said.values()) < GAMES_MIN:
        return 0, said
    up, down = (sum(v == way for v in said.values()) for way in ("higher", "lower"))
    line = 1 if up >= GAMES_NEED and not down else 2 if down >= GAMES_NEED and not up else 3
    return (3 if line == 1 and failed else line), said


def show_games(pairs, agents, games, heard=False):
    """The part of the table that --games adds."""
    found = per_game(pairs, agents, games, heard)
    failed = failures(pairs, agents[1], games)
    line, said = verdict_games(found, bool(failed))
    print(f"\nraw values of the pairs that count, {agents[0]}/{agents[1]}, and the share of decisions made in play")
    for game in games:
        runs = [p for (_, g), p in sorted(pairs.items()) if g == game]
        play = ["none" if not any(p[a] for p in runs) else f"{mean(p[a]['play'] for p in runs if p[a]):.0%}" for a in agents]
        print(f"{game:<21}{said[game] or 'not counted':<13}" + "".join(f"{num(a)}/{num(b)}".rjust(20) for a, b in found[game])
              + f"   in play {play[0]}/{play[1]}" + "   no run found" * (not runs))
    print(f"{agents[1]} higher in {sum(v == 'higher' for v in said.values())} games, "
          f"lower in {sum(v == 'lower' for v in said.values())}, of {sum(v is not None for v in said.values())} counted")
    if failed:
        print(f"{agents[1]} did not end ok in {failed} runs: line 1 is not taken while that stands")
    print(f"the rule's line: {line or 'none, too few games counted'}")


def main(argv=None, runs=RUNS):
    ap = argparse.ArgumentParser()
    for word in ("name", "a", "b"):
        ap.add_argument(word)
    ap.add_argument("--again", help="a second batch, whose pairs replace the same pairs of the first")
    ap.add_argument("--minutes", type=float, help="say so when a run had another length")
    ap.add_argument("--games", help="games that each speak for themselves, from raw values (the practice pack)")
    ap.add_argument("--heard", action="store_true", help="with --games: B's run counts only with its model's reading")
    args = ap.parse_args(argv)
    agents = (args.a, args.b)
    pairs = collect(args.name, agents, runs)
    again = collect(args.again, agents, runs) if args.again else {}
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
            line += f"{num(r['raw']) if args.games else show(r['raw'], 0):>15}{show(r['score']):>8}{r['speed']:>7.2f}"
            notes += [f"{a} {r['status']}"] * (r["status"] != "ok") + [f"{a} {r['errors']} errors"] * bool(r["errors"])
            notes += [f"{a} slow"] * (r["speed"] < MIN_SPEED)
            notes += [f"{a} {r['minutes']} min"] * bool(args.minutes and r["minutes"] != args.minutes)
            notes += [f"{a} heard at {r['heard']}"] * (r["heard"] is not None)
        if all(pair.values()):
            line += f"{pair[args.b]['free']:>7.1%}{pair[args.b]['reads']:>7}{same(*(pair[a] for a in agents)):>7}"
        print(line + ("  " + ", ".join(notes) if notes else ""))
    if args.games:
        return show_games(pairs, agents, args.games.split(), args.heard)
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
