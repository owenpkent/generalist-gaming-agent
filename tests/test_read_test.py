"""python3 tests/test_read_test.py  (no game and no model needed). Marks made-up answers on a made-up run."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from read_test import labelled, mark, pick, read, verdict  # noqa: E402

assert read("PLAYING 120") == (False, 120)
assert read("Waiting, $1,050.") == (True, 1050)
assert read("WAITING NONE") == (True, None)
assert read("a spaceship") == (None, None)


def made_up_run(root, game, states, run="run"):
    """A run folder as the runner leaves it: a reading every fifth step, and a frame for every step."""
    folder = root / run / game / game
    (folder / "frames").mkdir(parents=True)
    rows = []
    for i in range(len(states) * 5):
        state, value = states[i // 5] if i % 5 == 0 else (None, None)
        rows.append({"step": i + 1, "state": state, "value": value})
        (folder / "frames" / f"{i + 1:04d}.jpg").write_bytes(f"not a picture, but no two alike: {game} {i}".encode())
    (folder / "steps.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    rounds = [("menu", 0)] * 3 + [("playing", v) for v in (0, 3, 9, 14, 20, 26, 31)] + [("terminal", 31)] * 3
    made_up_run(root, "alpha", rounds * 2)
    made_up_run(root, "beta", [("menu", 0)] * 6 + [("playing", v * 10) for v in range(12)])
    made_up_run(root, "gamma", [("playing", 1)] * 8)                      # never waits, and its score hardly moves
    labels = labelled([root / "run"])
    picked = pick(labels)
    assert picked == pick(labels), "the frames asked about must be the same every time"
    made_up_run(root, "alpha", rounds * 2, run="again")
    assert labelled([root / "run", root / "again"]) == labels, "the same pictures from a second run must add nothing"
    try:
        labelled([root / "run", root / "not there"])
        raise AssertionError("a missing run folder must stop the test, not shrink it quietly")
    except SystemExit:
        pass

    by_frame = {x["frame"]: x for x in picked}
    # The frame is older than its reading: the first reading after a start or a loss may show the screen from before.
    mine = [x["frame"][-8:-4] for x in labels if x["game"] == "alpha"]
    assert "0001" in mine and "0006" in mine, "the first reading of a run, and one that repeats the last, are kept"
    assert "0016" not in mine and "0051" not in mine, "the first reading after a start, or after a loss, is left out"
    before_loss = next(x for x in labels if x["game"] == "alpha" and x["frame"].endswith("0046.jpg"))
    assert not before_loss["waiting"] and before_loss["score"] is None, "next to an ending the score is not marked"
    climbing = next(x for x in labels if x["game"] == "alpha" and x["score"] == 9)
    assert (climbing["low"], climbing["high"]) == (3, 14), climbing

    def answers(say):
        return {frame: say(x) for frame, x in by_frame.items()}

    def right(x):
        return "WAITING NONE" if x["waiting"] else f"PLAYING {x['score'] if x['score'] is not None else 0}"

    table = mark(picked, answers(right))
    for game in ("alpha", "beta"):
        g = table[game]
        assert (g["waiting"], g["playing"], g["in_range"], g["exact"], g["wrong"]) == (1, 1, 1, 1, []), (game, g)
        assert g["one_answer"] < 0.8, "one number for every frame must not pass for reading"
    assert verdict(table) == (True, True)
    assert table["gamma"]["waiting"] is None and table["gamma"]["different"] == 1

    # A frame a little older than its reading still shows the score from just before: in range, but not exact.
    late = mark(picked, answers(lambda x: "WAITING" if x["waiting"] else f"PLAYING {x['low'] or 0}"))
    assert late["beta"]["in_range"] == 1 and late["beta"]["exact"] < 0.5, late["beta"]
    assert verdict(late) == (True, True)

    # Answers that must fail: the same thing for every frame, the two words swapped, every score wrong, no answer.
    same = mark(picked, answers(lambda x: "PLAYING 0"))
    assert same["alpha"]["waiting"] == 0 and same["alpha"]["playing"] == 1 and verdict(same) == (False, False)
    swapped = mark(picked, answers(lambda x: right(x).replace("WAITING", "X").replace("PLAYING", "WAITING")
                                   .replace("X", "PLAYING")))
    assert swapped["beta"]["waiting"] == 0 and swapped["beta"]["playing"] == 0 and verdict(swapped) == (False, True)
    off = mark(picked, answers(lambda x: "WAITING" if x["waiting"] else f"PLAYING {(x['high'] or 0) + 1000}"))
    assert off["alpha"]["playing"] == 1 and off["alpha"]["in_range"] == 0 and verdict(off) == (True, False)
    silent = mark(picked, answers(lambda x: "I cannot tell"))
    assert silent["alpha"]["unread"] == len([x for x in picked if x["game"] == "alpha"])
    assert verdict(silent) == (False, False)

    # With one game left that can be marked, the rule says nothing instead of yes.
    alone = [x for x in picked if x["game"] != "beta"]
    assert verdict(mark(alone, {x["frame"]: right(x) for x in alone})) == (None, None)

print("read test ok")
