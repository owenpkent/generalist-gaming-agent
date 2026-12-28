"""python3 tests/test_point_test.py  (no game and no model needed). Marks made-up answers on made-up recordings."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from point_test import (labelled, mark, one_point, overall, pick, question, read, swaps, verdict, PER, WORDINGS)  # noqa: E402

# An answer becomes a place in our games' 800 x 500 pixels: the model counts on a grid of 1000 each way.
assert read('```json\n[\n  {"point_2d": [500, 500], "label": "thing_1"}\n]\n```') == (400, 250)  # no 2 from the name
assert read('[{"bbox_2d": [100, 200, 300, 400], "label": "gem"}, {"bbox_2d": [270, 83, 349,') == (160, 150)
assert read('{"bbox_2d": [500, 500], "label": "one"}') == (400, 250)           # asked for a box, given a point
assert read('{"label": "crate 1", "point_2d": [500, 500]}') == (400, 250)      # a lone number is passed over
assert read("500 500") == (400, 250)
assert read("p1 500 500") == (400, 250)                                      # a digit in a name is no number
assert read("(0,250,500,750)") == (200, 250)                                 # a box: its middle
assert read("the blue circle") is None
assert read("[1, 2, 3]") is None


# The question without a description is the one asked on 2026-12-27, word for word.
GAME = {"controls": "Arrow keys.", "description": "Collect every berry."}
assert question(GAME, "target", "point") == (
    "This is a screenshot of a browser game. The game's controls: Arrow keys.\nLocate one thing that the player should "
    "click on or move to next, and output its point coordinates in JSON format.")
assert question(GAME, "self", "bbox", describe=True) == (
    "This is a screenshot of a browser game. What the game is about: Collect every berry. The game's controls: Arrow keys."
    "\nLocate the thing that the player controls, and output its bbox coordinates in JSON format.")


def gems(kinds):
    return [[{"k": k, "x": 100 + 50 * c, "y": 100 + 50 * r} for c, k in enumerate(row)] for r, row in enumerate(kinds)]


LINE = [[1, 1, 2], [3, 4, 1], [5, 6, 7]]                    # one swap lines up the top row: the two gems on the right
LINE2 = [[1, 1, 2], [3, 4, 1], [5, 6, 8]]                   # the same swap, on a board that differs elsewhere
assert swaps(gems(LINE)) == {(0, 2), (1, 2)}
assert swaps(gems([[1, 2, 3], [4, 5, 6], [7, 8, 9]])) == set()
assert swaps(gems([[0, 0, 1], [2, 3, 0], [4, 5, 6]])) == set()                 # empty cells line up with nothing


def record(root, game, states, seed="seed"):
    """A recording as scripted_play.py leaves it: a picture and a row of state for every decision."""
    folder = root / seed / game
    folder.mkdir(parents=True)
    for i in range(len(states)):
        (folder / f"{i:05}.jpg").write_bytes(b"not a picture")
    (folder / "steps.jsonl").write_text("".join(json.dumps({"t": i, "state": s}) + "\n" for i, s in enumerate(states)))


def run(y):
    return {"state": "playing", "page": None, "x": 160, "size": 30, "y": y}


def ice(me, berries, sliding=False):
    return {"state": "playing", "page": None, "me": dict(zip("xy", me)), "sliding": sliding,
            "berries": [dict(zip("xy", b)) for b in berries]}


def belt(crates, dragging=None):
    return {"state": "playing", "page": None, "belt": 130, "dragging": dragging,
            "crates": [{"id": i, "x": x} for i, x in crates]}


def board(kinds, wait=0.0, chosen=None):
    return {"state": "playing", "page": None, "wait": wait, "chosen": chosen, "gems": gems(kinds)}


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    record(root, "rooftop_run", [
        {"state": "menu", "page": None},
        run(300),                       # the row before was the menu: left out
        run(300),                       # standing: one box round the runner
        run(300),                       # the same again: left out
        run(280),                       # moved a little: the box covers both places
        run(200),                       # moved too far to say where the picture has it: left out
        run(195),
        run(215),                       # and back down: the box covers both places again
        {"state": "over", "page": None},
        run(300),                       # the row before was an ending: left out
    ])
    record(root, "ice_burrow", [
        ice((0, 0), [(1, 1), (2, 2)]),
        ice((0, 0), [(1, 1), (2, 2)]),                  # still: the mole, and both berries
        ice((0, 0), [(1, 1), (2, 2)], sliding=True),    # sliding: left out
        ice((5, 0), [(1, 1), (2, 2)]),                  # the row before was sliding: left out
        ice((5, 0), [(1, 1), (2, 2)]),
        ice((5, 0), [(2, 2)]),                          # a berry gone since the row before: the mole only
    ])
    record(root, "cargo_sort", [
        belt([(1, 700)]),
        belt([(1, 680)]),                               # the box covers where the crate was and is
        belt([(1, 660), (2, 840)]),                     # the second crate is not on the screen yet
        belt([(1, 640), (2, 819)]),                     # a crate more than in the row before: left out
        belt([(1, 620), (2, 799)]),                     # the second shows only in part, and counts
        belt([(1, 600), (2, 779)], dragging=1),         # a crate in the hand: left out
        belt([(2, 759)]),
    ])
    record(root, "gem_swap", [
        board(LINE),
        board(LINE),                                    # still: the two gems of the one swap
        board(LINE2),                                   # the board changed since the row before: left out
        board(LINE2, wait=0.2),                         # gems falling: left out
        board([[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
        board([[1, 2, 3], [4, 5, 6], [7, 8, 9]]),       # no swap lines anything up: nothing to point at
        board(LINE2),
        board(LINE2, chosen={"r": 0, "c": 0}),          # a gem already picked: left out
    ])
    record(root, "some_other_game", [run(300), run(300)])                      # not one of ours: not looked at

    entries = labelled([root / "seed"])
    by = {}
    for e in entries:
        by.setdefault((e["game"], e["kind"]), []).append(e)
    assert {k: len(v) for k, v in by.items()} == {
        ("rooftop_run", "self"): 4, ("ice_burrow", "self"): 3, ("ice_burrow", "target"): 2,
        ("cargo_sort", "target"): 3, ("gem_swap", "target"): 1}, {k: len(v) for k, v in by.items()}
    # The runner is drawn 30 wide with its feet at y, and an answer may be 8 outside it.
    assert [e["boxes"] for e in by["rooftop_run", "self"]] == [
        [(137, 262, 183, 308)], [(137, 242, 183, 308)], [(137, 157, 183, 208)], [(137, 157, 183, 223)]]
    assert [Path(e["frame"]).name for e in by["rooftop_run", "self"]] == [
        "00002.jpg", "00004.jpg", "00006.jpg", "00007.jpg"]
    assert by["ice_burrow", "self"][0]["boxes"] == [(76, 56, 124, 104)]
    assert by["ice_burrow", "self"][1]["boxes"] == [(326, 56, 374, 104)]
    assert by["ice_burrow", "target"][0]["boxes"] == [(133, 113, 167, 147), (183, 163, 217, 197)]
    assert [e["boxes"] for e in by["cargo_sort", "target"]] == [
        [(644, 94, 736, 166)], [(624, 94, 716, 166)], [(584, 94, 676, 166), (763, 94, 855, 166)]]
    assert by["gem_swap", "target"][0]["boxes"] == [(175, 75, 225, 125), (175, 125, 225, 175)]

    # A second seed is put beside the first, game by game. The same places on another seed are another picture:
    # with nobody playing, the crates of Cargo Sort are in the same places on every seed.
    record(root, "rooftop_run", [run(250), run(250)], seed="more")
    record(root, "cargo_sort", [belt([(1, 700)]), belt([(1, 680)]), belt([(1, 680)]), belt([(1, 680)])], seed="more")
    both = labelled([root / "seed", root / "more"])
    assert len(both) == len(entries) + 3 and [e["game"] for e in both] == sorted(e["game"] for e in both)
    assert [Path(e["frame"]).parts[-3:] for e in both if e["game"] == "cargo_sort"][3:] == [
        ("more", "cargo_sort", "00001.jpg"), ("more", "cargo_sort", "00002.jpg")]
    # A folder with no recording stops the run.
    (root / "empty").mkdir()
    try:
        labelled([root / "seed", root / "empty"])
        raise AssertionError("a folder with no recording went unnoticed")
    except SystemExit:
        pass

    # The best single place: the four runner boxes share ground two by two.
    assert one_point(by["rooftop_run", "self"]) == 0.5
    assert one_point(by["cargo_sort", "target"]) == 1.0
    # It is found wherever it is, not only on round numbers: these two share a strip one pixel wide.
    assert one_point([{"boxes": [(101, 203, 131, 233)]}, {"boxes": [(131, 233, 161, 263)]}]) == 1.0
    assert one_point([{"boxes": [(-30, 203, 5, 233)]}, {"boxes": [(-9, 100, 3, 204)]}]) == 1.0     # at the edge
    assert one_point([{"boxes": [(-50, 0, -10, 50)]}, {"boxes": [(-60, 0, -20, 50)]}]) == 0        # no place off the screen

    def middle(e, wording, box=0):
        a, b, c, d = (round(v * grid) for v, grid in zip(e["boxes"][box], (1.25, 2, 1.25, 2)))
        if wording == "box":
            return json.dumps([{"bbox_2d": [a, b, c, d], "label": "thing"}])
        return json.dumps([{"point_2d": [(a + c) // 2, (b + d) // 2], "label": "thing"}])

    picked = pick(entries)
    assert len(picked) == len(entries)
    right = {f"{e['frame']}|{e['kind']}|{w}": middle(e, w) for e in picked for w in WORDINGS}
    table = mark(picked, right)
    assert len(table) == 10 and all(g["hit"] == 1 and not g["wrong"] and g["miss_by"] is None for g in table.values())
    assert table["ice_burrow/target/point"]["n"] == table["ice_burrow/target/point"]["things"] == 2
    assert table["rooftop_run/self/box"]["one_point"] == 0.5

    # Either berry counts. An answer counted in the picture's own pixels, off the picture, or in words does not.
    second = by["ice_burrow", "target"][0]
    said = dict(right)
    said[f"{second['frame']}|target|point"] = middle(second, "point", box=1)
    assert mark(picked, said)["ice_burrow/target/point"]["hit"] == 1
    first, last = by["rooftop_run", "self"][0], by["rooftop_run", "self"][2]
    said[f"{first['frame']}|self|point"] = '[{"point_2d": [160, 285]}]'         # on the grid that is 128, 142.5
    said[f"{last['frame']}|self|point"] = "over there"
    said[f"{first['frame']}|self|box"] = '[{"bbox_2d": [1100, 500, 1200, 600]}]'
    table = mark(picked, said)
    g = table["rooftop_run/self/point"]
    assert g["hit"] == 0.5 and g["unread"] == 1 and g["outside"] == 0 and len(g["wrong"]) == 2
    assert g["miss_by"] == 119.5, g["miss_by"]                                  # from y 142.5 down to the box at 262
    g = table["rooftop_run/self/box"]
    assert g["hit"] == 0.75 and g["outside"] == 1 and g["unread"] == 0 and g["different"] == 4
    # A miss is measured to the nearest of the things: here 33 left of the first berry, further from the second.
    said[f"{by['ice_burrow', 'target'][1]['frame']}|target|point"] = '[{"point_2d": [125, 260]}]'
    g = mark(picked, said)["ice_burrow/target/point"]
    assert g["hit"] == 0.5 and g["miss_by"] == 33 and g["near"] == 0.5, g
    said[f"{by['ice_burrow', 'target'][1]['frame']}|target|point"] = '[{"point_2d": [130, 260]}]'
    g = mark(picked, said)["ice_burrow/target/point"]
    assert g["hit"] == 0.5 and g["miss_by"] == 29 and g["near"] == 1, g             # near is reported, not judged

    many = [dict(first, frame=f"{i}.jpg") for i in range(3 * PER)]
    assert [e["frame"] for e in pick(many)] == [f"{3 * i}.jpg" for i in range(PER)]


def table_of(target, self, wording="point"):
    """A marked table from (share on the thing, pictures, share for one place) for each made-up game."""
    out = {}
    for kind, games in (("target", target), ("self", self)):
        for i, g in enumerate(games):
            hit, n, one = g + (40, 0.3)[len(g) - 1:] if isinstance(g, tuple) else (g, 40, 0.3)
            out[f"game{i}/{kind}/{wording}"] = {"hit": hit, "n": n, "one_point": one}
    return out


def line(target, self):
    return verdict(table_of(target, self))["point"]


assert line([0.9, 0.85, 0.2], [0.1, 0.1]) == 1                   # things to click found in two games: line 1
assert line([0.8, 0.8, 0.0], []) == 1                            # the bar itself counts, and line 1 needs no other kind
assert line([0.9, 0.79, 0.2], [0.9, 0.8]) == 2                   # only the player's own thing found: line 2
assert line([0.9, 0.5, 0.2], [0.9, 0.7]) == 3                    # not even that, in one game: line 3
assert line([0.9, (0.9, 40, 0.7), 0.2], [0.9, 0.9]) == 2         # one place for all does too well there: not counted
assert line([0.9, (0.9, 19), 0.2], [0.9, 0.9]) == 2              # too few pictures there: not counted
assert line([0.9, (0.9, 19)], [0.9, 0.9]) is None                # one game left for the first question: nothing said
assert line([0.9, 0.2], [0.9, (0.9, 19)]) is None                # one game left for the second: nothing said
assert line([(0.9, 20, 0.6), (0.9, 20, 0.6)], []) == 1           # the limits themselves count
mixed = verdict({**table_of([0.9, 0.9], [0.1, 0.1]), **table_of([0.1, 0.1], [0.9, 0.1], "box")})
assert mixed == {"box": 3, "point": 1}, mixed              # each wording is judged by itself
assert overall(mixed) == 1                                     # and the rule is read from the lower line
assert overall({"box": None, "point": 3}) == 3 and overall({"box": None, "point": None}) is None

print("point test ok")
