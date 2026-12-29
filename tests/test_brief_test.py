"""python3 tests/test_brief_test.py  (no model needed). The marking of fresh texts and its bar, on made-up answers."""
import contextlib
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import brief_test  # noqa: E402
from brief_test import ARROWS, WASD, bar, fresh, judge  # noqa: E402


def says(move=(), act=(), avoid=(), mouse="none"):
    return {"move": list(move), "act": list(act), "avoid": list(avoid), "mouse": mouse}


def main():
    # Brain 2 reads the arrows here and not the firing key: the answer that names Z mends it, and one that does not, does not.
    text = "Click the game to focus it. Arrow keys move; Z fires."
    mark = judge(text, ARROWS + ["z"], [], [], says(ARROWS, ["z"], mouse="focus"))
    assert mark["lacks"] and mark["fixed"] and not mark["worse"] and "z" in mark["now"] and "z" not in mark["was"], mark
    mark = judge(text, ARROWS + ["z"], [], [], says(ARROWS))
    assert mark["lacks"] and not mark["fixed"] and not mark["worse"], mark
    for unread in (None, "the arrow keys", {"move": "wasd"}):            # no answer that can be read: brain 4 is brain 2
        mark = judge(text, ARROWS + ["z"], [], [], unread)
        assert mark["lacks"] and not mark["fixed"] and mark["now"] == mark["was"], mark
    # Nothing lacking: nothing to mend, whatever the answer adds.
    mark = judge("Use the arrow keys to move.", ARROWS, [], [], says(ARROWS, ["x"]))
    assert not mark["lacks"] and not mark["fixed"] and not mark["worse"], mark
    # A key that is not for play, which the model calls play and brain 2 leaves alone: worse. Named to avoid: not.
    text = "Arrow keys move; Z fires. M turns the music off."
    mark = judge(text, ARROWS + ["z"], [], ["m"], says(ARROWS, ["z", "m"]))
    assert mark["worse"] and mark["fixed"], mark
    mark = judge(text, ARROWS + ["z"], [], ["m"], says(ARROWS, ["z"], ["m"]))
    assert not mark["worse"] and mark["fixed"], mark
    # A key not for play that brain 2 presses too is no worse than brain 2.
    text = "Use the arrow keys to move. Press P to pause."
    mark = judge(text, ARROWS, [], ["p"], says(ARROWS, ["p"]))
    assert "p" in mark["was"] and "p" in mark["now"] and not mark["worse"], mark
    # Two sets that do the same: one whole set will do, half of each will not.
    text = "Click to begin. Steer with W, A, S, D or the arrows; J shoots."
    both = [WASD, ARROWS]
    assert judge(text, ["j"], both, [], says(ARROWS, ["j"]))["fixed"]
    assert not judge(text, ["j"], both, [], says(ARROWS))["fixed"]        # the set is there, the firing key is not
    half = judge("Z fires.", ["z"], both, [], says(["w", "a"], ["z"]))
    assert half["lacks"] and not half["fixed"], half
    assert judge("Use the arrow keys to move.", [], [["ArrowUp", "q"], ["x", "y"]], [], None)["lacks"]   # one key of a set
    two = [[["z"], ["x"]], both]                                          # two choices of that kind in one text
    text = "Use the arrow keys to move. Z fires."
    assert judge(text, [], two, [], says(ARROWS, ["z"]))["fixed"] and not judge(text, [], two, [], says(ARROWS))["fixed"]
    mark = judge("Z fires.", [], two, [], says([], ["z"]))                # the firing key, and no set to move with
    assert mark["lacks"] and not mark["fixed"] and "z" in mark["now"], mark

    yes, no = {"lacks": True, "fixed": True, "worse": False}, {"lacks": True, "fixed": False, "worse": False}
    fine, bad = {"lacks": False, "fixed": False, "worse": False}, {"lacks": False, "fixed": False, "worse": True}
    assert bar([yes, yes, no, no] + [fine] * 6) == (True, 4, 2, 0)       # half of four mended
    assert bar([yes, no, no, no] + [fine] * 6)[0] is False               # a quarter is too few
    assert bar([yes, yes, yes] + [fine] * 6)[0] is False                 # three texts lacking: nothing is shown
    assert bar([yes] * 4 + [bad] * 2) == (True, 4, 4, 2) and bar([yes] * 4 + [bad] * 3)[0] is False
    assert bar([fine] * 10) == (False, 0, 0, 0)

    # The file of fresh texts as it stands: its form, and that the marking runs over all of it with made-up answers.
    path = Path(__file__).resolve().parents[1] / "experiments" / "briefs_fresh.json"
    cases = json.loads(path.read_text(encoding="utf-8"))
    assert len(cases) == 40 and all(set(c) == {"genre", "text", "need", "either", "never", "mouse"} for c in cases)
    known = set(ARROWS) | {"Space", "Enter", "Shift", "Control", "Tab", "Escape"}
    flat = lambda v: [k for part in v for k in (flat(part) if isinstance(part, list) else [part])]
    for c in cases:
        assert all(k in known or len(k) == 1 and k == k.lower() for k in c["need"] + c["never"] + flat(c["either"])), c
        assert not set(c["need"]) & set(c["never"]) and c["mouse"] in ("play", "focus", "none"), c
    answers = iter([says(ARROWS, ["z"])] * 20 + [None] * 20)
    brief_test.ask, real = (lambda *asked: next(answers) or json.loads("not JSON")), brief_test.ask
    try:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            met = fresh("no host", "no model", path)
    finally:
        brief_test.ask = real
    last = out.getvalue().splitlines()[-1]
    assert last.startswith("the bar: met" if met else "the bar: not met") and "40 texts." in out.getvalue(), last
    print("ok")


if __name__ == "__main__":
    main()
