"""python3 tests/test_compare_table.py  (no game needed). Tables made of made-up runs."""
import contextlib
import io
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from compare_table import collect, failures, main as table, per_game, per_seed, same, verdict, verdict_games  # noqa: E402

BRAINS = ("skills", "thinker")


def run(root, seed, game, agent, score, speed=1.0, status="ok", skills=("aim", "aim", "aim", "aim"), name="cmp", raw=5,
        heard=None):
    folder = root / f"{name}_s{seed}_{game}_{agent}" / game / game
    folder.mkdir(parents=True)
    (folder / "episode.json").write_text(json.dumps({"status": status, "raw_best": raw, "score": score, "minutes": 10,
                                                     "render_stats": {"speed": speed}}))
    (folder / "steps.jsonl").write_text("".join(
        json.dumps({"tool": "skip" if s is None else "click", "params": {"way": s},
                    "meta": ({"skill": s} if s else {}) | ({"heard": {}} if i == heard else {})}) + "\n"
        for i, s in enumerate(skills)))


def main():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for seed in (1, 2, 3, 4, 5):
            run(root, seed, "off_line", "skills", 0.1)
            run(root, seed, "asteroid_capitalist", "skills", 0.3), run(root, seed, "asteroid_capitalist", "thinker", 0.3)
            run(root, seed, "off_line", "thinker", 0.3, skills=("aim", "aim", "free", None))
            run(root, seed, "cavebots", "skills", None), run(root, seed, "cavebots", "thinker", None, speed=0.5)
        for seed in (1, 2, 3, 4):                                   # seed 5: a game that was never played
            run(root, seed, "blarglike", "skills", 0.2, speed=0.94 if seed == 2 else 0.95)
            run(root, seed, "blarglike", "thinker", 0.0, status="error" if seed == 3 else "ok")
        run(root, 1, "off_line", "skills", 9.0, name="cmp_other")   # another comparison, whose name starts the same
        (root / "cmp_s4_blarglike_thinker" / "blarglike" / "blarglike" / "episode.json").write_text("{")   # broken

        pairs = collect("cmp", BRAINS, root)
        assert len(pairs) == 19 and pairs[4, "blarglike"]["thinker"] is None
        seeds = per_seed(pairs, BRAINS)
        # 2 was slow, 3 ended badly, 4 cannot be read, 5 has a hole. Cavebots, with no reader and slow, costs nothing.
        assert list(seeds) == [1], seeds
        assert [round(v, 6) for v in seeds[1]] == [0.2, 0.2], seeds
        one = pairs[1, "off_line"]
        assert one["thinker"]["free"] == 1 / 3 and one["skills"]["free"] == 0       # the skip in a menu is not play
        assert same(one["skills"], one["thinker"]) == 2
        assert same(one["skills"], one["skills"]) == 4
        assert one["thinker"]["reads"] == 0
        assert one["thinker"]["heard"] is None and one["thinker"]["play"] == 0.75 and one["skills"]["play"] == 1
        # A whole game that failed everywhere: no seed is whole, instead of an average over the other two.
        assert per_seed({k: v for k, v in pairs.items() if k[1] != "blarglike"}, BRAINS) == {}

    better, worse, level = (0.1, 0.2), (0.2, 0.1), (0.1, 0.1)
    some, none = {"off_line": 0.0, "blarglike": 0.05}, {"off_line": 0.0, "blarglike": 0.049}
    line = lambda *found, free=some: verdict(dict(enumerate(found)), free)
    assert line(better, better, better) == (0, False)                                 # three whole seeds: nothing said
    assert line(*[better] * 5, worse) == (1, False) and line(*[better] * 4, worse, worse) == (3, False)
    assert line(*[worse] * 5, better) == (2, False) and line(*[better] * 4, level, level) == (3, False)
    assert line(*[better] * 5, (0.9, 0.1)) == (3, False)                              # ahead on five, lower on average
    assert line(*[level] * 6, free=none) == (3, True) and line(*[level] * 6) == (3, False)
    games()
    print("ok")


def games():
    """--games: every game speaks for itself, from raw values, and a pair counts when its two runs can be compared."""
    brains = ("skills", "watchers")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)

        def pair(seed, game, a, b, speeds=(1.0, 1.0), status=("ok", "ok"), heard=1, play=3, name="pk"):
            run(root, seed, game, "skills", 0.5, raw=a, speed=speeds[0], status=status[0], name=name)
            run(root, seed, game, "watchers", 0.1, raw=b, speed=speeds[1], status=status[1], name=name,
                skills=(None,) * (4 - play) + ("aim",) * play, heard=heard)

        def three(game, values, **more):
            for i, (seed, (a, b)) in enumerate(zip((31, 32, 33), values)):
                pair(seed, game, a, b, **{k: v[i] for k, v in more.items()})

        three("up", ((0, 10), (0, 1), (5, 6)), play=(3, 1, 3))            # higher on every seed, the score says nothing
        three("level", ((0, 10), (4, 4), (5, 60)))                        # a tie on one seed: the same
        three("down", ((9, 1), (9, 8), (1, 0)))
        three("mixed", ((1, 0), (0, 5), (0, 6)))
        three("fraction", ((0.052381, 0.183333),) * 3)
        three("started", ((None, 0), (None, 0), (-2, -1)))                # no value: the scored part was never reached
        three("lost_start", ((0, None), (-1, None), (7, None)))
        three("never", ((None, None),) * 3)                               # nothing to compare
        three("slow_alike", ((0, 3),) * 3, speeds=((0.91, 0.93), (1.0, 0.97), (0.85, 0.88)))
        three("apart", ((0, 3),) * 3, speeds=((1.0, 0.96), (0.96, 1.0), (1.0, 1.0)))
        three("crawl", ((0, 3),) * 3, speeds=((0.84, 0.86), (0.86, 0.84), (0.86, 0.86)))
        three("failed_a", ((0, 3),) * 3, status=(("ok", "ok"), ("ok", "ok"), ("error", "ok")))
        three("failed_b", ((0, 3),) * 3, status=(("ok", "ok"), ("ok", "action_error"), ("ok", "error")))
        three("unheard", ((0, 3),) * 3, heard=(1, None, 1))               # one run of B without its model's reading
        pair(31, "once", 0, 3)
        pair(32, "unheard", 0, 3, name="pk2"), pair(32, "failed_b", 0, 3, name="pk2")      # played again

        names = ("up", "level", "down", "mixed", "fraction", "started", "lost_start", "never", "slow_alike", "apart",
                 "crawl", "failed_a", "failed_b", "unheard", "once", "unplayed")
        pairs = collect("pk", brains, root)
        found = per_game(pairs, brains, names, heard=True)
        assert found["up"] == [(0, 10), (0, 1), (5, 6)] and found["started"][0] == (None, 0), found
        assert [len(found[g]) for g in names] == [3, 3, 3, 3, 3, 3, 3, 0, 3, 1, 1, 2, 1, 2, 1, 0], found
        assert len(per_game(pairs, brains, names)["unheard"]) == 3        # without --heard it is not asked for
        line, said = verdict_games(found)
        assert said == dict.fromkeys(names) | {"up": "higher", "level": "same", "down": "lower", "mixed": "same",
                                               "fraction": "higher", "started": "higher", "lost_start": "lower",
                                               "slow_alike": "higher"}, said
        assert line == 3                                                  # four higher, and two lower
        assert pairs[31, "up"]["watchers"]["heard"] == 1 and pairs[31, "up"]["skills"]["heard"] is None
        assert failures(pairs, "watchers", names) == 2 and failures(pairs, "skills", names) == 1
        assert failures(pairs, "watchers", ("up", "failed_a")) == 0

        def printed(*words):
            said = io.StringIO()
            with contextlib.redirect_stdout(said):
                table(["pk", *brains, *words], root)
            return said.getvalue().splitlines()

        out = printed("--games", "up level fraction started unheard unplayed", "--heard")
        assert out[-1] == "the rule's line: 1" and out[-2] == "watchers higher in 3 games, lower in 0, of 4 counted", out
        assert out[-8].split() == ["up", "higher", "0/10", "0/1", "5/6", "in", "play", "100%/58%"], out[-8]
        assert out[-6].split()[:3] == ["fraction", "higher", "0.052/0.183"], out[-6]
        assert out[-5].split()[:4] == ["started", "higher", "none/0", "none/0"], out[-5]
        assert out[-4].split()[:3] == ["unheard", "not", "counted"] and out[-3].endswith("none/none   no run found"), out
        assert sum("watchers heard at 1" in row for row in out) == 42, out
        assert any(row.split()[:4] == ["fraction", "31", "0.052", "0.5000"] and "0.183" in row for row in out), out
        out = printed("--games", "up level fraction started unheard unplayed")
        assert out[-1] == "the rule's line: 1" and out[-2].endswith("higher in 4 games, lower in 0, of 5 counted"), out
        out = printed("--games", "up level fraction unheard", "--heard", "--again", "pk2")
        assert out[-1] == "the rule's line: 1" and out[-2].endswith("higher in 3 games, lower in 0, of 4 counted"), out
        assert sum("played again" in row for row in out) == 2, out
        out = printed("--games", "up level fraction started failed_b")
        assert out[-1] == "the rule's line: 3" and out[-2].startswith("watchers did not end ok in 2 runs"), out
        out = printed("--games", "up level fraction started failed_b", "--again", "pk2")   # one failure is left
        assert out[-1] == "the rule's line: 3" and out[-2].startswith("watchers did not end ok in 1 runs"), out
        assert printed()[-1] == "the rule's line: none, too few whole seeds"                # the other rule, without --games

    up, down, level, short = [(0, 1)] * 3, [(1, 0)] * 3, [(1, 1)] * 3, [(0, 1)] * 2
    line = lambda *rows, failed=False: verdict_games(dict(enumerate(rows)), failed)[0]
    assert line(up, up, level, level, level) == 1 and line(up, up, up, up, up) == 1
    assert line(up, level, level, level, level) == 3 and line(down, level, level, level, level) == 3   # one game is not enough
    assert line(up, up, down, level, level) == 3 and line(down, down, up, level, level) == 3
    assert line(down, down, level, level, level) == 2 and line(level, level, level, level, level) == 3
    assert line(up, up, level, level, short) == 1                         # four games counted are enough
    assert line(up, up, level, short, short) == 0 and line(up, up, up) == 0
    assert line(up, up, short, short, short) == 0                         # two higher, of two counted: nothing said
    assert line(up, up, level, level, level, failed=True) == 3            # a brain that failed is not put forward
    assert line(down, down, level, level, level, failed=True) == 2 and line(up, up, short, short, failed=True) == 0


if __name__ == "__main__":
    main()
