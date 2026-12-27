"""Can a local vision model read a game screen? Local use only, never part of a submission.

    python scripts/read_test.py MODEL RUN_DIR [RUN_DIR ...] [--side 640] [--expect N] [--out answers.json] [--dry]

Shows the model saved frames (FRAMES=1 in run_local.sh saves them) and asks two things a player can see: is the game
being played or waiting to be started, and what is the score. Each answer is marked against what our score reader
logged at the same step. --dry only counts the frames it would ask about, and --expect stops the run when that count
is not the one written down beforehand. It measures reading only: nothing here says the model would choose well.
"""
import argparse
import base64
import hashlib
import io
import json
import re
import statistics
import sys
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from time_model import ask  # noqa: E402

RULES = ("You are looking at one screenshot of a browser game. Answer with two words and nothing else. First word: "
         "PLAYING if the game is being played right now, or WAITING if this is a title, menu, pause or game-over "
         "screen that waits to be started. Second word: the player's current score as a number, or NONE if no score "
         "is shown. Example: PLAYING 120")

STATE_BAR, SCORE_BAR = 0.90, 0.80      # shares that count as reading well enough (the rule is in experiments/log.md)
EACH_MIN = 5                           # a game counts with this many frames of each kind, or different scores
GAMES_MIN = 2                          # games that must count, for each of the two questions
WAITING_MOST, PLAYING_MOST = 20, 40    # frames asked about per game
PER_SCORE = 2                          # frames per score, so a long stretch at 0 does not fill the sample
WAITING = ("menu", "terminal")         # a game-over screen is often the title screen again: both wait for a start


def labelled(run_dirs):
    """One entry per step our reader logged: the frame, whether the game waited, and the score with its slack."""
    out, seen = [], set()
    for run in run_dirs:
        found = sorted(Path(run).glob("*/*/steps.jsonl"))
        if not found:
            sys.exit(f"{run}: no saved steps here, so the frames asked about would not be the ones written down")
        for steps in found:
            rows = [json.loads(line) for line in steps.open(encoding="utf-8")]
            reads = [r for r in rows if r.get("state") in WAITING + ("playing",)]
            for i, r in enumerate(reads):
                frame = steps.parent / "frames" / f"{r['step']:04d}.jpg"
                # The frame is a little older than the reading. Right after a change (a loss, a start) it still shows
                # the screen from before, so a reading counts only when the one before it says the same.
                if i and (reads[i - 1]["state"] in WAITING) != (r["state"] in WAITING):
                    continue
                if not frame.exists():
                    continue
                picture = (steps.parent.name, hashlib.sha256(frame.read_bytes()).hexdigest())
                if picture in seen:                             # the same picture again, in this run or another
                    continue
                seen.add(picture)
                # For the same reason any score from the reading before to the one after counts. Next to a start or
                # an ending that span is a whole round: the score is not marked.
                near = reads[max(i - 1, 0):i + 2]
                sure = all(n["state"] == "playing" and n.get("value") is not None for n in near)
                values = [n["value"] for n in near]
                out.append({"game": steps.parent.name, "frame": str(frame), "waiting": r["state"] in WAITING,
                            "score": r["value"] if sure else None,
                            "low": min(values) if sure else None, "high": max(values) if sure else None})
    return out


def spread(items, most):
    return items if len(items) <= most else [items[len(items) * i // most] for i in range(most)]


def pick(labels):
    """The frames to ask about: the same ones every time, never chosen by chance."""
    out = []
    for game in sorted({x["game"] for x in labels}):
        mine = [x for x in labels if x["game"] == game]
        out += spread([x for x in mine if x["waiting"]], WAITING_MOST)
        by_score = {}
        for x in mine:
            if not x["waiting"]:
                by_score.setdefault(x["score"], []).append(x)
        scores = sorted(by_score, key=lambda s: (s is None, s or 0))
        out += spread([x for s in scores for x in spread(by_score[s], PER_SCORE)], PLAYING_MOST)
    return out


def read(text):
    """(waiting, score) from an answer; None for a part that is not there."""
    text = text.upper().replace(",", "")
    word = re.search(r"\b(PLAYING|WAITING)\b", text)
    number = re.search(r"\d+", text)
    return (word.group(1) == "WAITING") if word else None, int(number.group()) if number else None


def share(rows, right):
    return sum(1 for x in rows if right(x)) / len(rows) if rows else None


def mark(picked, answers):
    """Per game: how often each kind of screen was named, and how often the score was read."""
    table = {}
    for game in sorted({x["game"] for x in picked}):
        mine = [x for x in picked if x["game"] == game]
        got = {x["frame"]: read(answers[x["frame"]]) for x in mine}
        waiting, playing = [x for x in mine if x["waiting"]], [x for x in mine if not x["waiting"]]
        scored = [x for x in playing if x["score"] is not None]
        table[game] = {
            "waiting_n": len(waiting), "playing_n": len(playing), "scored_n": len(scored),
            "waiting": share(waiting, lambda x: got[x["frame"]][0] is True),
            "playing": share(playing, lambda x: got[x["frame"]][0] is False),
            "in_range": share(scored, lambda x: got[x["frame"]][1] is not None
                              and x["low"] <= got[x["frame"]][1] <= x["high"]),
            "exact": share(scored, lambda x: got[x["frame"]][1] == x["score"]),
            # What always saying the same number would get, at best. The model has to beat this.
            "one_answer": max((share(scored, lambda x: x["low"] <= s <= x["high"])
                               for s in {x["score"] for x in scored}), default=None),
            "different": len({x["score"] for x in scored}),
            "unread": sum(1 for x in mine if got[x["frame"]][0] is None),
            "wrong": [(x["frame"], "WAITING" if x["waiting"] else f"PLAYING {x['low']} to {x['high']}",
                       answers[x["frame"]]) for x in mine
                      if got[x["frame"]][0] is not x["waiting"] or (x["score"] is not None and not (
                          got[x["frame"]][1] is not None and x["low"] <= got[x["frame"]][1] <= x["high"]))],
        }
    return table


def verdict(table):
    """(state, score) by the rule written before the run: True, False, or None when too few games can be marked."""
    states = [(g["waiting"] + g["playing"]) / 2 for g in table.values()
              if g["waiting_n"] >= EACH_MIN and g["playing_n"] >= EACH_MIN]
    scores = [g["in_range"] for g in table.values() if g["different"] >= EACH_MIN]
    return (min(states) >= STATE_BAR if len(states) >= GAMES_MIN else None,
            min(scores) >= SCORE_BAR if len(scores) >= GAMES_MIN else None)


def pct(x):
    return "none" if x is None else f"{x * 100:.0f}%"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("model")
    p.add_argument("runs", nargs="+", help="run folders, such as runs/probe1")
    p.add_argument("--side", type=int, default=0, help="shrink the longer side to this many pixels (0: as saved)")
    p.add_argument("--expect", type=int, help="stop unless exactly this many frames are picked")
    p.add_argument("--out", help="write every answer here, as JSON; never over an earlier result")
    p.add_argument("--dry", action="store_true", help="count the frames and stop: no model is asked")
    p.add_argument("--host", default="http://127.0.0.1:11434")
    a = p.parse_args()

    picked = pick(labelled(a.runs))
    for game in sorted({x["game"] for x in picked}):
        mine = [x for x in picked if x["game"] == game]
        print(f"{game}: {sum(x['waiting'] for x in mine)} waiting, {sum(not x['waiting'] for x in mine)} playing, "
              f"{len({x['score'] for x in mine if x['score'] is not None})} different scores")
    if a.expect is not None and len(picked) != a.expect:
        sys.exit(f"{len(picked)} frames picked, not the {a.expect} written down: a run folder is missing or has changed")
    if a.dry or not picked:
        return
    if a.out and (Path(a.out).exists() or not Path(a.out).parent.is_dir()):
        sys.exit(f"{a.out}: already there, or its folder is missing. Nothing was asked")

    from PIL import Image
    answers, walls, seen, size = {}, [], [], (0, 0)
    for i, x in enumerate(picked):
        im = Image.open(x["frame"]).convert("RGB")
        if a.side:
            im.thumbnail((a.side, a.side))
        size, buf = max(size, im.size), io.BytesIO()
        im.save(buf, "JPEG", quality=85)
        try:
            wall, r = ask(a.host, {"model": a.model, "stream": False, "think": False,
                                   "options": {"temperature": 0, "num_predict": 12},
                                   "messages": [{"role": "system", "content": RULES},
                                                {"role": "user", "content": "The screenshot:",
                                                 "images": [base64.b64encode(buf.getvalue()).decode()]}]})
        except (urllib.error.URLError, OSError) as e:
            sys.exit(f"no answer from {a.host} at frame {i + 1} of {len(picked)} ({e}). Nothing was saved: run it again")
        answers[x["frame"]] = r["message"]["content"].strip()
        seen.append(r.get("prompt_eval_count", 0))
        if i:                                                   # the first one loaded the model
            walls.append(wall)
    ask(a.host, {"model": a.model, "messages": [], "keep_alive": 0})          # give the card back

    table = mark(picked, answers)
    print(f"\n{a.model}, largest image {size[0]} x {size[1]}, {len(picked)} frames, "
          f"median answer {statistics.median(walls) * 1000:.0f} ms, most tokens read for one frame {max(seen)}")
    for game, g in table.items():
        print(f"{game}: waiting named {pct(g['waiting'])} of {g['waiting_n']}, playing named {pct(g['playing'])} of "
              f"{g['playing_n']}; score read {pct(g['in_range'])} of {g['scored_n']} (exactly {pct(g['exact'])}, "
              f"one answer for all would get {pct(g['one_answer'])}, {g['different']} different scores); "
              f"{g['unread']} answers not understood")
        for frame, truth, said in g["wrong"][:5]:
            print(f"    wrong: {frame}: was {truth}, said {said[:40]!r}")
    result = verdict(table)
    words = {True: "read well enough", False: "not read well enough", None: "too few games could be marked to say"}
    print(f"By the rule, at this size: state {words[result[0]]}; score {words[result[1]]}")
    if a.out:
        Path(a.out).write_text(json.dumps({"model": a.model, "side": a.side, "rules": RULES, "verdict": result,
                                           "table": table, "answers": answers}, indent=1), encoding="utf-8",
                               newline="\n")


if __name__ == "__main__":
    main()
