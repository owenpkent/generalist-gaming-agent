"""python3 tests/test_compare_table.py  (no game needed). Tables made of made-up runs."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from compare_table import collect, per_seed, same, verdict  # noqa: E402

BRAINS = ("skills", "thinker")


def run(root, seed, game, agent, score, speed=1.0, status="ok", skills=("aim", "aim", "aim", "aim"), name="cmp"):
    folder = root / f"{name}_s{seed}_{game}_{agent}" / game / game
    folder.mkdir(parents=True)
    (folder / "episode.json").write_text(json.dumps({"status": status, "raw_best": 5, "score": score, "minutes": 10,
                                                     "render_stats": {"speed": speed}}))
    (folder / "steps.jsonl").write_text("".join(
        json.dumps({"tool": "skip" if s is None else "click", "params": {"way": s}, "meta": {"skill": s} if s else {}}) + "\n"
        for s in skills))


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
    print("ok")


if __name__ == "__main__":
    main()
