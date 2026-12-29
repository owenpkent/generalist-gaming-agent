"""python3 tests/test_compare_table.py  (no game needed). Tables made of made-up runs."""
import contextlib
import io
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from compare_table import (again_list, collect, failures, fitted, main as table, per_game, per_seed, same,  # noqa: E402
                           verdict, verdict_games, why)

BRAINS = ("skills", "thinker")


def run(root, seed, game, agent, score, speed=1.0, status="ok", skills=("aim", "aim", "aim", "aim"), name="cmp", raw=5,
        heard=None, brief={"added": []}):
    folder = root / f"{name}_s{seed}_{game}_{agent}" / game / game
    folder.mkdir(parents=True)
    (folder / "episode.json").write_text(json.dumps({"status": status, "raw_best": raw, "score": score, "minutes": 10,
                                                     "render_stats": {"speed": speed}}))
    (folder / "steps.jsonl").write_text("".join(
        json.dumps({"tool": "skip" if s is None else "click", "params": {"way": s},
                    "meta": ({"skill": s} if s else {}) | ({"heard": {"brief": brief}} if i == heard else {})}) + "\n"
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
    """--games: every game speaks for itself, from raw values, and a pair counts only when all it needs is shown."""
    brains = ("skills", "watchers")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)

        def pair(seed, game, a, b, speeds=(1.0, 1.0), status=("ok", "ok"), heard=1, play=3, name="pk", brief={"added": []}):
            run(root, seed, game, "skills", 0.5, raw=a, speed=speeds[0], status=status[0], name=name)
            run(root, seed, game, "watchers", 0.1, raw=b, speed=speeds[1], status=status[1], name=name,
                skills=(None,) * (4 - play) + ("aim",) * play, heard=heard, brief=brief)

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
        three("never", ((None, None),) * 3)                               # neither got anywhere: a tie
        three("slow_alike", ((0, 3),) * 3, speeds=((0.91, 0.93), (1.0, 0.97), (0.85, 0.88)))
        three("apart", ((0, 3),) * 3, speeds=((1.0, 0.86), (0.86, 1.0), (1.0, 1.0)))      # the play made one run slower
        pair(34, "up", 9, 0), pair(34, "level", 0, 9)                     # a seed that was not to be played
        three("crawl", ((0, 3),) * 3, speeds=((0.84, 0.86), (0.86, 0.84), (0.86, 0.86)))
        three("failed_a", ((0, 3),) * 3, status=(("ok", "ok"), ("ok", "ok"), ("error", "ok")))
        three("failed_b", ((0, 3),) * 3, status=(("ok", "ok"), ("ok", "action_error"), ("ok", "error")))
        three("unheard", ((0, 3),) * 3, heard=(1, None, 1))               # one run of B without its model's reading
        three("unread", ((0, 3),) * 3, brief=({"added": []}, None, {"added": []}))     # an answer that could not be read
        three("gone_b", ((0, 3),) * 3)
        (root / "pk_s33_gone_b_watchers" / "gone_b" / "gone_b" / "episode.json").write_text("{")      # no result to read
        three("keys", ((0, 3),) * 3, brief=({"added": []}, {"added": ["z", "x"]}, {"added": ["z"]}))
        three("seen_plain", ((0, 3),) * 3)
        pair(31, "once", 0, 3)
        pair(32, "unheard", 0, 3, name="pk2"), pair(32, "failed_b", 0, 3, name="pk2")      # played again
        pair(31, "up", 9, 0, name="pk2")                                  # played again though it had counted

        names = ("up", "level", "down", "mixed", "fraction", "started", "lost_start", "never", "slow_alike", "apart",
                 "crawl", "failed_a", "failed_b", "unheard", "unread", "gone_b", "keys", "seen_plain", "once", "unplayed")
        keys = lambda *games: [(seed, game) for game in games for seed in (31, 32, 33)]
        pairs = collect("pk", brains, root)
        reason = lambda seed, game, heard=True: why(pairs[seed, game], brains, heard)
        assert reason(31, "up") is None and reason(32, "slow_alike") is None and reason(31, "never") is None
        assert reason(31, "apart") is None and reason(32, "apart") is None             # speeds apart are no reason
        assert reason(31, "crawl") == "skills under 0.85" and reason(32, "crawl") == "watchers under 0.85"
        assert reason(33, "failed_a") == "skills error" and reason(32, "failed_b") == "watchers action_error"
        assert reason(32, "unheard") == "watchers no reading" and reason(32, "unheard", False) is None
        assert reason(32, "unread") == "watchers answer not read" and reason(32, "unread", False) is None
        assert reason(33, "gone_b") == "watchers no result"
        assert pairs[32, "keys"]["watchers"]["added"] == ["z", "x"] and pairs[32, "unread"]["watchers"]["heard"] is None
        assert pairs[31, "up"]["watchers"]["heard"] == 1 and pairs[31, "up"]["skills"]["heard"] is None

        found = per_game(pairs, brains, names, heard=True)
        assert found["up"] == [(0, 10), (0, 1), (5, 6), (9, 0)] and found["started"][0] == (None, 0), found
        found = per_game({k: p for k, p in pairs.items() if k[0] != 34}, brains, names, heard=True)
        assert [len(found[g]) for g in names] == [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 2, 2, 3, 3, 1, 0], found
        assert len(per_game(pairs, brains, names)["unheard"]) == 3        # without --heard it is not asked for
        line, said = verdict_games(found)
        assert said == dict.fromkeys(names) | {"up": "higher", "level": "same", "down": "lower", "mixed": "same",
                                               "fraction": "higher", "started": "higher", "lost_start": "lower",
                                               "never": "same", "slow_alike": "higher", "apart": "higher",
                                               "keys": "higher", "seen_plain": "higher"}, said
        assert line == 3                                                  # seven higher, and two lower
        assert again_list(pairs, brains, keys("up", "crawl", "unheard", "unplayed"), True) == [
            (31, "crawl"), (32, "crawl"), (32, "unheard"), (31, "unplayed"), (32, "unplayed"), (33, "unplayed")]
        assert again_list(pairs, brains, keys("up", "unheard")) == []
        assert failures(pairs, "watchers", keys("failed_b")) == 2 and failures(pairs, "skills", keys("failed_a")) == 1
        assert failures(pairs, "watchers", keys("up", "failed_a")) == 0 and failures(pairs, "watchers", keys("gone_b")) == 1
        assert failures(pairs, "watchers", keys("unplayed")) == 3         # never played is not shown to have ended ok
        assert fitted(pairs, "watchers", names, ("keys", "seen_plain", "unplayed")) == {"keys"}
        assert fitted(pairs, "watchers", names, ("seen_plain", "up")) == set()         # keys were added, in a game not seen

        def printed(*words, seeds=("--seeds", "31 32 33")):
            said = io.StringIO()
            with contextlib.redirect_stdout(said), contextlib.redirect_stderr(io.StringIO()):
                table(["pk", *brains, *words, *(seeds if "--games" in words else ())], root)
            return said.getvalue().splitlines()

        out = printed("--games", "up level fraction started unheard", "--heard")
        assert out[-1] == "the rule's line: 1" and out[-2] == "watchers higher in 3 games, lower in 0, of 4 counted", out
        assert out[-7].split() == ["up", "higher", "0/10", "0/1", "5/6", "in", "play", "100%/58%"], out[-7]
        assert out[-5].split()[:3] == ["fraction", "higher", "0.052/0.183"], out[-5]
        assert out[-4].split()[:4] == ["started", "higher", "none/0", "none/0"], out[-4]
        assert out[-3].split()[:3] == ["unheard", "not", "counted"], out
        assert sum("watchers heard at 1" in row for row in out) == 54, out               # every run but three
        assert [row.split()[:2] for row in out if "DOES NOT COUNT" in row] == [["unheard", "32"]], out
        assert any(row.endswith("DOES NOT COUNT: watchers no reading") for row in out) and "skills slow" not in "".join(out), out
        assert any(row.split()[:4] == ["fraction", "31", "0.052", "0.5000"] and "0.183" in row for row in out), out
        out = printed("--games", "up level fraction started unheard")
        assert out[-1] == "the rule's line: 1" and out[-2].endswith("higher in 4 games, lower in 0, of 5 counted"), out
        assert printed("--games", "up crawl unheard unplayed", "--heard", "--replay") == [
            "31 crawl", "32 crawl", "32 unheard", "31 unplayed", "32 unplayed", "33 unplayed"]
        assert printed("--games", "up level", "--heard", "--replay") == []
        out = printed("--games", "up level fraction started unheard", "--heard", "--again", "pk2")
        assert out[-1] == "the rule's line: 1" and out[-2].endswith("higher in 4 games, lower in 0, of 5 counted"), out
        assert sum("played again" in row and "left out" not in row for row in out) == 1, out
        assert "played again though the first pair counted, and left out: up 31" in out, out
        assert out[-7].split()[:3] == ["up", "higher", "0/10"], out[-7]                   # not the 9/0 of the second playing
        out = printed("--games", "up level fraction started failed_b")
        assert out[-1] == "the rule's line: 3" and "not shown to have ended ok in 2 runs" in out[-2], out
        out = printed("--games", "up level fraction started failed_b", "--again", "pk2")   # one failure is left
        assert out[-1] == "the rule's line: 3" and "not shown to have ended ok in 1 runs" in out[-2], out
        out = printed("--games", "up level fraction started gone_b")                       # a result that cannot be read
        assert out[-1] == "the rule's line: 3" and "not shown to have ended ok in 1 runs" in out[-2], out
        assert any(row.endswith("DOES NOT COUNT: watchers no result") for row in out), out
        out = printed("--games", "up level fraction started unplayed")                     # a game that was never played
        assert out[-1] == "the rule's line: 3" and "not shown to have ended ok in 3 runs" in out[-2], out
        assert sum(row.endswith("DOES NOT COUNT: never played") for row in out) == 3, out
        out = printed("--games", "keys up level never mixed", "--heard", "--seen", "keys level")
        assert out[-1] == "the rule's line: 3" and out[-2].endswith("(keys): higher there does not count for line 1"), out
        assert out[-8].split()[-7:] == ["added", "x", "z", "its", "brief", "was", "seen"] and "seen" not in out[-6], out
        out = printed("--games", "keys up level never mixed", "--heard")                 # the same games, none of them seen
        assert out[-1] == "the rule's line: 1" and "built with" not in out[-2], out
        out = printed("--games", "seen_plain up level never mixed", "--heard", "--seen", "seen_plain")
        assert out[-1] == "the rule's line: 1" and "built with" not in out[-2], out      # seen, but the reading added nothing
        assert printed()[-1] == "the rule's line: none, too few whole seeds"                # the other rule, without --games
        try:
            printed("--games", "up level", seeds=())
            raise AssertionError("--games without --seeds was taken")
        except SystemExit:
            pass

    up, down, level, short = [(0, 1)] * 3, [(1, 0)] * 3, [(1, 1)] * 3, [(0, 1)] * 2
    line = lambda *rows, failed=False, seen=(): verdict_games(dict(enumerate(rows)), failed, seen)[0]
    assert line(up, up, level, level, level) == 1 and line(up, up, up, up, up) == 1
    assert line(up, level, level, level, level) == 3 and line(down, level, level, level, level) == 3   # one game is not enough
    assert line(up, up, down, level, level) == 3 and line(down, down, up, level, level) == 3
    assert line(down, down, level, level, level) == 2 and line(level, level, level, level, level) == 3
    assert line(up, up, level, level, short) == 1                         # four games counted are enough
    assert line(up, up, level, short, short) == 0 and line(up, up, up) == 0
    assert line(up, up, short, short, short) == 0                         # two higher, of two counted: nothing said
    assert line(up, up, level, level, level, failed=True) == 3            # a brain that failed is not put forward
    assert line(down, down, level, level, level, failed=True) == 2 and line(up, up, short, short, failed=True) == 0
    assert line(up, up, level, level, level, seen={1}) == 3 and line(up, up, up, level, level, seen={1}) == 1
    assert line(up, up, level, level, seen={0, 1}) == 3 and line(up, up, level, level, seen={3}) == 1
    assert line(down, down, level, level, seen={0, 1}) == 2               # lower counts wherever it is
    assert line(down, down, up, level, level, seen={2}) == 3              # and a higher that does not count still is no lower


if __name__ == "__main__":
    main()
