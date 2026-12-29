"""compare_table.py NAME AGENT_A AGENT_B [--again NAME2] [--minutes N]: the runs of compare.sh side by side.
compare_table.py NAME AGENT_A AGENT_B --games "G1 G2 ..." --seeds "S1 S2 ..." [--heard] [--seen "G1 ..."]
                 [--reading-holds] [--again NAME2] [--replay]: the same for games that each speak for themselves.

Only GAMES count; any other game (Cavebots has no reader) is shown. `free` is the share of the play in which brain 3 gave
the game to free play, and `reads` how many numbers its model read: with none, no model answered and brain 3 was brain 2.
`same` is how many decisions the two brains made alike before the first difference. --again names a second batch, whose
pairs take the place of the same pairs in the first. The last line is the rule in experiments/log.md (2026-12-27).

--games names games whose values cannot be averaged, as in the practice pack, where the references are guesses (D37).
Each game then speaks for itself, from its raw values, and the last line is the rule in experiments/log.md
(2026-12-28, brain 4 against brain 2). There a pair counts only when everything it needs is shown (`why`), and the
table says of every other pair what is missing. --seeds names the seeds that were to be played, so that a pair never
played is missed. --heard: B's run needs a reading of its model that could be used. --again: only a pair that did not
count is replaced, and --replay prints those pairs, one "seed game" a line, for scripts/compare_games.sh. --seen names
the games whose briefs B's reading was built with: where the reading added a key in one of them, "higher" counts for
line 1 only with --reading-holds, which compare_games.sh gives when scripts/brief_test.py met its bar on fresh texts.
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
            **reading(steps),
            "play": len(playing) / len(steps) if steps else 0.0,
            "did": [(s["tool"], s["params"]) for s in steps]}


def reading(steps):
    """What brain 4's record says of its model: `heard`, the decision at which a reading that could be used arrived;
    `unread`, an answer came and could not be read; `added`, the keys the reading added to brain 2's."""
    said = next(((i, s["meta"]["heard"]) for i, s in enumerate(steps) if "heard" in (s.get("meta") or {})), None)
    brief = said[1].get("brief") if said and isinstance(said[1], dict) else None
    usable = isinstance(brief, dict)
    return {"heard": said[0] if usable else None, "unread": bool(said) and not usable,
            "added": list(brief.get("added") or []) if usable else []}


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


def why(pair, agents, heard=False):
    """Why a pair does not count, or None if it does. It counts when both runs are there and ended "ok", neither too
    slow, at nearly the same speed, and, with `heard`, B had a reading of its model that could be used. MIN_SPEED is
    not asked for: some pack games stay under it here for every brain."""
    for a in agents:
        r = pair.get(a)
        if not r:
            return f"{a} no result"
        if r["status"] != "ok":
            return f"{a} {r['status']}"
        if r["speed"] < SPEED_LEAST:
            return f"{a} under {SPEED_LEAST}"
    if round(abs(pair[agents[0]]["speed"] - pair[agents[1]]["speed"]), 4) > SPEED_APART:
        return "speeds apart"
    if heard and pair[agents[1]]["heard"] is None:
        return f"{agents[1]} {'answer not read' if pair[agents[1]]['unread'] else 'no reading'}"
    return None


def again_list(pairs, agents, keys, heard=False):
    """The (seed, game) of `keys` to play again: those that do not count as they stand, and those never played."""
    return [k for k in keys if k not in pairs or why(pairs[k], agents, heard)]


def per_game(pairs, agents, games, heard=False):
    """{game: [(raw of A, raw of B), ...]} over the seeds whose pair counts."""
    return {game: [tuple(p[a]["raw"] for a in agents) for (_, g), p in sorted(pairs.items())
                   if g == game and why(p, agents, heard) is None] for game in games}


def failures(pairs, agent, keys):
    """How many runs of this agent, as they now stand, are not shown to have ended "ok": one with no result is among
    them, and so is one never played. A run played again takes the first one's place."""
    return sum(not (pairs.get(k) or {}).get(agent) or pairs[k][agent]["status"] != "ok" for k in keys)


def fitted(pairs, agent, games, seen):
    """The games of `seen` in which the reading added a key: there B plays a brief its reading was built with."""
    return {g for g in games if g in seen and any(p[agent] and p[agent]["added"] for (_, game), p in pairs.items() if game == g)}


def verdict_games(found, failed=False, unproven=()):
    """The rule's line for --games, and what each game says of B: "higher" or "lower" (on every counted seed), "same",
    or None with too few counted seeds. 1: B is higher in GAMES_NEED games and lower in none. 2: the reverse.
    3: no difference shown. 0: too few games counted to say anything. A B with a failed run cannot have line 1, and
    "higher" in a game of `unproven` does not count towards it, though it still stands against line 2."""
    said = {game: None if len(rows) < SEEDS_GAME else "higher" if all(rank(b) > rank(a) for a, b in rows)
            else "lower" if all(rank(b) < rank(a) for a, b in rows) else "same" for game, rows in found.items()}
    if sum(v is not None for v in said.values()) < GAMES_MIN:
        return 0, said
    up, down = (sum(v == way for v in said.values()) for way in ("higher", "lower"))
    shown = sum(v == "higher" and game not in unproven for game, v in said.items())
    line = 1 if shown >= GAMES_NEED and not down else 2 if down >= GAMES_NEED and not up else 3
    return (3 if line == 1 and failed else line), said


def show_games(pairs, agents, games, keys, heard=False, seen=(), holds=False):
    """The part of the table that --games adds."""
    found = per_game(pairs, agents, games, heard)
    failed = failures(pairs, agents[1], keys)
    fit = fitted(pairs, agents[1], games, seen)
    line, said = verdict_games(found, bool(failed), () if holds else fit)
    print(f"\nraw values of the pairs that count, {agents[0]}/{agents[1]}, and the share of decisions made in play")
    for game in games:
        runs = [p for (_, g), p in sorted(pairs.items()) if g == game]
        play = ["none" if not any(p[a] for p in runs) else f"{mean(p[a]['play'] for p in runs if p[a]):.0%}" for a in agents]
        added = sorted({k for p in runs if p[agents[1]] for k in p[agents[1]]["added"]})
        print(f"{game:<21}{said[game] or 'not counted':<13}" + "".join(f"{num(a)}/{num(b)}".rjust(20) for a, b in found[game])
              + f"   in play {play[0]}/{play[1]}" + f"   added {' '.join(added)}" * bool(added)
              + "   its brief was seen" * (game in fit) + "   no run found" * (not runs))
    print(f"{agents[1]} higher in {sum(v == 'higher' for v in said.values())} games, "
          f"lower in {sum(v == 'lower' for v in said.values())}, of {sum(v is not None for v in said.values())} counted")
    if fit:
        print(f"the reading added keys in games whose briefs it was built with ({' '.join(sorted(fit))}): "
              + ("it met its bar on fresh texts, so they count" if holds else "higher there does not count for line 1"))
    if failed:
        print(f"{agents[1]} is not shown to have ended ok in {failed} runs: line 1 is not taken while that stands")
    print(f"the rule's line: {line or 'none, too few games counted'}")


def main(argv=None, runs=RUNS):
    ap = argparse.ArgumentParser()
    for word in ("name", "a", "b"):
        ap.add_argument(word)
    ap.add_argument("--again", help="a second batch, whose pairs replace the same pairs of the first")
    ap.add_argument("--minutes", type=float, help="say so when a run had another length")
    ap.add_argument("--games", help="games that each speak for themselves, from raw values (the practice pack)")
    ap.add_argument("--seeds", help="with --games: the seeds that were to be played")
    ap.add_argument("--heard", action="store_true", help="with --games: B's run counts only with its model's reading")
    ap.add_argument("--seen", default="", help="with --games: the games whose briefs B's reading was built with")
    ap.add_argument("--reading-holds", action="store_true", help="with --seen: the reading met its bar on fresh texts")
    ap.add_argument("--replay", action="store_true", help="with --games: print only the pairs to play again")
    args = ap.parse_args(argv)
    agents = (args.a, args.b)
    pairs = collect(args.name, agents, runs)
    again = collect(args.again, agents, runs) if args.again else {}
    if args.games:
        if not args.seeds:
            ap.error("--games needs --seeds")
        games = args.games.split()
        keys = [(int(seed), game) for game in games for seed in args.seeds.split()]
        redo = again_list(pairs, agents, keys, args.heard)
        if args.replay:
            return print("".join(f"{seed} {game}\n" for seed, game in redo), end="")
        left = sorted(k for k in again if k in keys and k not in redo)
        again = {k: v for k, v in again.items() if k in redo}       # a pair that counted is not played into a new result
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
            notes += [f"{a} slow"] * (r["speed"] < MIN_SPEED and not args.games)
            notes += [f"{a} {r['minutes']} min"] * bool(args.minutes and r["minutes"] != args.minutes)
            notes += [f"{a} heard at {r['heard']}"] * (r["heard"] is not None)
        if all(pair.values()):
            line += f"{pair[args.b]['free']:>7.1%}{pair[args.b]['reads']:>7}{same(*(pair[a] for a in agents)):>7}"
        if args.games and (seed, game) in keys and why(pair, agents, args.heard):
            notes.append(f"DOES NOT COUNT: {why(pair, agents, args.heard)}")
        print(line + ("  " + ", ".join(notes) if notes else ""))
    if args.games:
        for seed, game in keys:
            if (seed, game) not in pairs:
                print(f"{game:<21}{seed:>5}  DOES NOT COUNT: never played")
        if left:
            print("played again though the first pair counted, and left out: " + ", ".join(f"{g} {s}" for s, g in left))
        return show_games(pairs, agents, games, keys, args.heard, args.seen.split(), args.reading_holds)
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
