"""Can a local vision model point at things on a game screen? Local use only, never part of a submission.

    python scripts/point_test.py MODEL RECORD_DIR [RECORD_DIR ...] [--side 640] [--expect N] [--out answers.json]
                                 [--describe] [--dry] [--sheet PICTURE]

A RECORD_DIR holds one folder for each of our own games, as `scripts/play_ours.sh GAME MINUTES --record
RECORD_DIR/GAME` leaves it: a picture for every decision, and beside it the game's inner state, which says where
things really are. Several folders, one for each seed, are put together game by game.
The model is shown a picture and the game's controls text, and asked two things: where is the thing the player
controls, and where is one thing the player should click on or move to next. Each is asked in two wordings, for a
point and for a box, which the model answers as it was trained to: in JSON, on a grid of 0 to 1000 across the picture
and down it. An answer is right when it (or the middle of its box) lies on the thing, give or take MARGIN.
--describe also gives the model the game's own description, which the contest gives a player too (D33).
--dry only counts the pictures it would ask about, --expect stops the run when that count is not the one written down
beforehand, and --sheet draws the true places on a few of the pictures, to check them by eye. It measures pointing at
our own plain games only: nothing here says the model would point as well in a game it has not seen.
"""
import argparse
import base64
import io
import json
import re
import statistics
import sys
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from time_model import ask  # noqa: E402

ASK = ("This is a screenshot of a browser game. {about}The game's controls: {controls}\n"
       "Locate {thing}, and output its {shape} coordinates in JSON format.")
KINDS = {"self": "the thing that the player controls",
         "target": "one thing that the player should click on or move to next"}
WORDINGS = {"point": "point", "box": "bbox"}     # the two shapes these models are taught to answer with
GRID = 1000                            # and they count both on a grid this wide and this high, whatever the picture

W, H = 800, 500                        # our games' screen: the truth, and every marked answer, is in these pixels
MARGIN = 8                             # an answer this far outside the drawn thing still counts
NEAR = 30                              # and this far outside it is called near: printed, no part of the rule
MOVED_MOST = 40                        # a thing that moved further than this since the row before: picture left out
PER = 40                               # pictures asked about for each game and kind
EACH_MIN = 20                          # a game and kind counts with this many pictures (the rule: experiments/log.md)
ONE_POINT_MOST = 0.60                  # and only when no single place, given for every picture, is right this often
BAR = 0.80                             # the share of answers on the thing that counts as pointing
GAMES_MIN = 2                          # games that must count for a kind, before anything is said about it


def swaps(gems):
    """Every gem that is one end of a swap that lines up three or more, by the game's own rule."""
    n, kind, ends = len(gems), [[g["k"] for g in row] for row in gems], set()

    def lined():
        return any(kind[r][c] and all(r + dr * i < n and c + dc * i < n and kind[r + dr * i][c + dc * i] == kind[r][c]
                                      for i in (1, 2))
                   for r in range(n) for c in range(n) for dr, dc in ((0, 1), (1, 0)))
    for r in range(n):
        for c in range(n):
            for r2, c2 in ((r, c + 1), (r + 1, c)):
                if r2 >= n or c2 >= n:
                    continue
                kind[r][c], kind[r2][c2] = kind[r2][c2], kind[r][c]
                if lined():
                    ends |= {(r, c), (r2, c2)}
                kind[r][c], kind[r2][c2] = kind[r2][c2], kind[r][c]
    return ends


# What each game's state says is on the screen: for each kind, things as (name, x, y, half the drawn width).
# The numbers are the games' own: where a cell is and how large a thing is drawn (games/*.html).
def rooftop_run(s):
    return {"self": [("runner", s["x"], s["y"] - s["size"] / 2, s["size"] / 2)]}


def ice_burrow(s):
    if s["sliding"]:
        return {}
    return {"self": [("mole", 100 + 50 * s["me"]["x"], 80 + 50 * s["me"]["y"], 16)],
            "target": [(f"berry {b['x']} {b['y']}", 100 + 50 * b["x"], 80 + 50 * b["y"], 9) for b in s["berries"]]}


def gem_swap(s):
    if s["wait"] > 0 or s["chosen"]:
        return {}
    gems = s["gems"]
    return {"target": [(f"gem {r} {c}", gems[r][c]["x"], gems[r][c]["y"], 17) for r, c in sorted(swaps(gems))],
            "board": [[g["k"] for g in row] for row in gems]}


def cargo_sort(s):
    if s["dragging"] is not None:
        return {}
    return {"target": [(f"crate {c['id']}", c["x"], s["belt"], 28) for c in s["crates"]
                       if MARGIN - 28 <= c["x"] <= W + 28 - MARGIN]}       # on the screen, if only in part


GAMES = {f.__name__: f for f in (rooftop_run, ice_burrow, gem_swap, cargo_sort)}


def labelled(records):
    """One entry per picture and kind that can be marked: the picture, and the boxes an answer may land in."""
    out, seen, found = [], set(), []
    for record in records:
        here = sorted(p for p in Path(record).glob("*/steps.jsonl") if p.parent.name in GAMES)
        if not here:
            sys.exit(f"{record}: no recorded games here, so the pictures asked about would not be the ones written down")
        found += here
    for steps in sorted(found, key=lambda p: p.parent.name):         # game by game, the seeds in the order given
        game = steps.parent.name
        rows = [json.loads(line)["state"] for line in steps.open(encoding="utf-8")]
        for i in range(1, len(rows)):
            frame = steps.parent / f"{i:05}.jpg"
            # The picture is a little older than the state saved beside it: a thing may be anywhere between where
            # the row before had it and where this row has it. So both rows must be play, and show the same things.
            if any(r["state"] != "playing" or r.get("page") for r in rows[i - 1:i + 1]) or not frame.exists():
                continue
            before, now = GAMES[game](rows[i - 1]), GAMES[game](rows[i])
            if before.get("board") != now.get("board"):
                continue
            # A game that stands still shows the same things in the same places many times: asked about once.
            # Only within one recording: on another seed the same places hold other things, in another look.
            same = (str(steps.parent), json.dumps([before, now]))
            if same in seen:
                continue
            seen.add(same)
            for kind in KINDS:
                was, things = {t[0]: t for t in before.get(kind, [])}, now.get(kind, [])
                if not things or set(was) != {t[0] for t in things}:
                    continue
                if any(max(abs(x - was[name][1]), abs(y - was[name][2])) > MOVED_MOST for name, x, y, _ in things):
                    continue
                boxes = [(min(x, was[name][1]) - half - MARGIN, min(y, was[name][2]) - half - MARGIN,
                          max(x, was[name][1]) + half + MARGIN, max(y, was[name][2]) + half + MARGIN)
                         for name, x, y, half in things]
                out.append({"frame": str(frame), "game": game, "kind": kind, "boxes": boxes})
    return out


def pick(entries):
    """Up to PER pictures for each game and kind, spread evenly over the recording."""
    out = []
    for key in sorted({(x["game"], x["kind"]) for x in entries}):
        mine = [x for x in entries if (x["game"], x["kind"]) == key]
        out += mine if len(mine) <= PER else [mine[len(mine) * i // PER] for i in range(PER)]
    return out


def read(text):
    """The place an answer names, in our games' pixels: (x, y), or None. The first list of two or of four numbers in
    the answer counts: two are a point, four a box, whose middle is taken."""
    lists = [[float(v) for v in re.split(r"[\s,]+", found)]
             for found in re.findall(r"(?<![\w.])\d+(?:\.\d+)?(?:[\s,]+\d+(?:\.\d+)?)*(?!\w)", text)]
    n = next((n for n in lists if len(n) in (2, 4)), None)
    if n is None:
        return None
    if len(n) == 4:
        n = [(n[0] + n[2]) / 2, (n[1] + n[3]) / 2]
    return n[0] * W / GRID, n[1] * H / GRID


def inside(point, boxes):
    return point is not None and any(a <= point[0] <= c and b <= point[1] <= d for a, b, c, d in boxes)


def off(point, boxes):
    """How far a place is from the nearest box, in pixels: 0 inside it."""
    return min(max(a - point[0], point[0] - c, b - point[1], point[1] - d, 0) for a, b, c, d in boxes)


def one_point(entries):
    """The share of pictures the best single place would be right for: what an answer that never looks earns."""
    if not entries:
        return None
    # Where the most boxes lie over each other, one of them has its left edge and one its top edge.
    lefts = {min(max(box[0], 0), W) for e in entries for box in e["boxes"]}
    tops = {min(max(box[1], 0), H) for e in entries for box in e["boxes"]}
    return max(sum(inside((x, y), e["boxes"]) for e in entries) for x in lefts for y in tops) / len(entries)


def mark(picked, answers):
    """For each game, kind and wording: how many answers landed on the thing. answers: {frame|kind|wording: text}."""
    table = {}
    for game, kind in sorted({(x["game"], x["kind"]) for x in picked}):
        mine = [x for x in picked if (x["game"], x["kind"]) == (game, kind)]
        for wording in WORDINGS:
            said = [(x, answers[f"{x['frame']}|{kind}|{wording}"]) for x in mine]
            got = [(x, text, read(text)) for x, text in said]
            misses = [off(p, x["boxes"]) for x, _, p in got if p is not None and not inside(p, x["boxes"])]
            table[f"{game}/{kind}/{wording}"] = {
                "n": len(mine),
                "things": statistics.median(len(x["boxes"]) for x in mine),
                "hit": sum(inside(p, x["boxes"]) for x, _, p in got) / len(mine),
                "near": sum(p is not None and off(p, x["boxes"]) <= NEAR for x, _, p in got) / len(mine),
                "one_point": one_point(mine),
                "unread": sum(p is None for _, _, p in got),
                "outside": sum(p is not None and not (0 <= p[0] <= W and 0 <= p[1] <= H) for _, _, p in got),
                "different": len({p for _, _, p in got if p is not None}),
                "miss_by": statistics.median(misses) if misses else None,
                "wrong": [(x["frame"], text) for x, text, p in got if not inside(p, x["boxes"])],
            }
    return table


def verdict(table):
    """For each wording, the line of the rule written before the run that applies: 1, 2 or 3, or None when too few
    games count to say."""
    out = {}
    for wording in WORDINGS:
        pointed = {kind: [g["hit"] >= BAR for key, g in table.items()
                          if key.split("/")[1:] == [kind, wording] and g["n"] >= EACH_MIN
                          and g["one_point"] <= ONE_POINT_MOST] for kind in KINDS}
        if len(pointed["target"]) < GAMES_MIN:
            out[wording] = None
        elif sum(pointed["target"]) >= GAMES_MIN:
            out[wording] = 1
        elif len(pointed["self"]) < GAMES_MIN:
            out[wording] = None
        else:
            out[wording] = 2 if all(pointed["self"]) else 3
    return out


def overall(lines):
    """The line the rule is read from: the lowest that any wording reaches. None when no wording can be judged."""
    return min((line for line in lines.values() if line is not None), default=None)


def sheet(picked, path):
    """Two pictures of each game and kind, with the boxes an answer may land in drawn on them."""
    from PIL import Image, ImageDraw
    tiles = []
    for key in sorted({(x["game"], x["kind"]) for x in picked}):
        mine = [x for x in picked if (x["game"], x["kind"]) == key]
        for x in (mine[len(mine) // 4], mine[3 * len(mine) // 4]):
            im = Image.open(x["frame"]).convert("RGB")
            for box in x["boxes"]:
                ImageDraw.Draw(im).rectangle(box, outline=(255, 0, 0), width=2)
            tiles.append(im)
    page = Image.new("RGB", (2 * W, H * (len(tiles) // 2)))
    for n, im in enumerate(tiles):
        page.paste(im, ((n % 2) * W, (n // 2) * H))
    page.save(path, quality=88)


def pct(x):
    return "none" if x is None else f"{x * 100:.0f}%"


def question(game, kind, shape, describe=False):
    """The words asked about one picture. `game` is the game's entry in games.json."""
    about = f"What the game is about: {game['description']} " if describe else ""
    return ASK.format(about=about, controls=game["controls"], thing=KINDS[kind], shape=shape)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("model")
    p.add_argument("records", nargs="+", help="folders of recorded games, such as runs/point_test_a")
    p.add_argument("--side", type=int, default=640, help="shrink the longer side to this many pixels (0: as saved)")
    p.add_argument("--expect", type=int, help="stop unless exactly this many pictures and kinds are picked")
    p.add_argument("--out", help="write every answer here, as JSON; never over an earlier result")
    p.add_argument("--describe", action="store_true", help="give the model the game's description as well")
    p.add_argument("--dry", action="store_true", help="count the pictures and stop: no model is asked")
    p.add_argument("--sheet", help="draw the true places on a few pictures and save them here")
    p.add_argument("--host", default="http://127.0.0.1:11434")
    a = p.parse_args()

    picked = pick(labelled(a.records))
    for game, kind in sorted({(x["game"], x["kind"]) for x in picked}):
        mine = [x for x in picked if (x["game"], x["kind"]) == (game, kind)]
        print(f"{game}, {kind}: {len(mine)} pictures; one place for all would be right in {pct(one_point(mine))}")
    if a.sheet:
        sheet(picked, a.sheet)
    if a.expect is not None and len(picked) != a.expect:
        sys.exit(f"{len(picked)} picked, not the {a.expect} written down: a recording is missing or has changed")
    if a.dry or not picked:
        return
    if a.out and (Path(a.out).exists() or not Path(a.out).parent.is_dir()):
        sys.exit(f"{a.out}: already there, or its folder is missing. Nothing was asked")

    from PIL import Image
    about = json.loads((Path(__file__).resolve().parents[1] / "games" / "games.json").read_text(encoding="utf-8"))
    answers, walls, size = {}, [], (W, H)
    for i, x in enumerate(picked):
        im = Image.open(x["frame"]).convert("RGB")
        if im.size != (W, H):
            sys.exit(f"{x['frame']}: {im.size[0]} x {im.size[1]}, not the {W} x {H} the true places are counted in")
        if a.side:
            im.thumbnail((a.side, a.side))
        size, buf = im.size, io.BytesIO()
        im.save(buf, "JPEG", quality=85)
        for wording, shape in WORDINGS.items():
            words = question(about[x["game"]], x["kind"], shape, a.describe)
            try:
                wall, r = ask(a.host, {"model": a.model, "stream": False, "think": False,
                                       "options": {"temperature": 0, "num_predict": 60},
                                       "messages": [{"role": "user", "content": words,
                                                     "images": [base64.b64encode(buf.getvalue()).decode()]}]})
            except (urllib.error.URLError, OSError) as e:
                sys.exit(f"no answer from {a.host} at picture {i + 1} of {len(picked)} ({e}). Nothing was saved")
            answers[f"{x['frame']}|{x['kind']}|{wording}"] = r["message"]["content"].strip()
            if len(answers) > 1:                                # the first one loaded the model
                walls.append(wall)
    ask(a.host, {"model": a.model, "messages": [], "keep_alive": 0})          # give the card back

    table = mark(picked, answers)
    print(f"\n{a.model}{', told what the game is about' if a.describe else ''}, image {size[0]} x {size[1]}, "
          f"{len(picked)} pictures and kinds, each asked in "
          f"{len(WORDINGS)} wordings, median answer {statistics.median(walls) * 1000:.0f} ms")
    for key, g in table.items():
        print(f"{key}: on a thing {pct(g['hit'])} of {g['n']}, on or near one {pct(g['near'])} (one place for all: "
              f"{pct(g['one_point'])}; things "
              f"that count in a picture: {g['things']:.0f}); "
              f"{g['different']} different places named, {g['unread']} answers not understood, {g['outside']} outside "
              f"the picture; a miss is off by {'none' if g['miss_by'] is None else round(g['miss_by'])} px (median)")
        for frame, said in g["wrong"][:3]:
            print(f"    wrong: {frame}: said {' '.join(said.split())[:60]!r}")
    lines = verdict(table)
    for wording, line in lines.items():
        print(f"By the rule, in {wording}: " + ("too few games count to say" if line is None else f"line {line}"))
    print("The rule is read from the wording that reaches the lower line: "
          + ("nothing can be said" if overall(lines) is None else f"line {overall(lines)}"))
    if a.out:
        Path(a.out).write_text(json.dumps({"model": a.model, "describe": a.describe, "size": size,
                                           "answers": answers, "table": table, "lines": lines, "line": overall(lines)}, indent=1), encoding="utf-8", newline="\n")
        print("answers saved to", a.out)


if __name__ == "__main__":
    main()
