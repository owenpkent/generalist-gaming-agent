"""How many practice games and runs does a comparison need? Standard library only.

    python3 experiments/power.py

Game-to-game spread comes from a published stand-in, because we have no runs of our own yet:
ViCoR (arXiv 2611.18723) Table B.1, 20 real-time browser games, progress in percent as mean and SD
over three seeds, for the VISTA harness and for ViCoR. Replace ROWS with our own numbers after E0.

Each simulated study draws G games from the 20 and N runs of each version per game. Game effects are
shifted so that the average effect over all 20 games equals the stated true gain.

Known simplifications: normal run noise, no clipping to 0..1, games drawn with replacement, and
ViCoR's SDs are over seeds of five episodes each, so one 10-minute run may be noisier than this.
"""
import random
from statistics import fmean as mean


def stdev(xs):          # statistics.stdev is exact and about 20 times slower
    xs = list(xs)
    m = mean(xs)
    return (sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) ** 0.5


# game: (VISTA mean, VISTA SD, ViCoR mean, ViCoR SD)
ROWS = {
    "Boxel Rebound": (87.1, 1.3, 100.0, 0.0), "Breakout": (18.8, 3.6, 18.4, 5.1),
    "Chrome Dino": (30.2, 1.7, 26.5, 1.2), "Core Ball": (32.5, 6.6, 31.7, 8.8),
    "Cubefield": (100.0, 0.0, 98.9, 1.0), "Doodle Jump": (75.7, 6.7, 79.3, 12.0),
    "Edge Surf": (61.3, 20.3, 100.0, 0.0), "Flappy Bird": (0.0, 0.0, 0.0, 0.0),
    "GeoDash": (30.0, 0.0, 34.0, 6.9), "Google Snake": (16.7, 0.0, 14.4, 3.8),
    "Hextris": (68.0, 11.2, 72.9, 24.0), "Mario Game": (0.0, 0.0, 23.3, 15.3),
    "NS-Shaft": (97.7, 2.0, 98.4, 2.4), "Pac-Man": (39.5, 11.0, 43.4, 10.7),
    "Restless Wing": (0.0, 0.0, 0.0, 0.0), "Run 3": (57.5, 6.5, 61.1, 5.4),
    "Stack": (12.9, 2.8, 26.2, 14.6), "Temple Run 2": (45.3, 0.1, 49.1, 6.4),
    "Tetris": (5.9, 3.0, 13.7, 8.4), "Wolfenstein 3D": (22.2, 3.8, 20.0, 13.3),
}
GAMES = [((b - a) / 100, sa / 100, sb / 100) for a, sa, b, sb in ROWS.values()]
CENTRE = mean(d for d, _, _ in GAMES)
T95 = {2: 2.920, 5: 2.015, 11: 1.796}   # one-sided 5%, by degrees of freedom
SIMS = 4000


def study(rng, games, runs, gain, stretch):
    """Per-game mean differences, and the run-only standard error of their average."""
    diffs, var = [], 0.0
    for d, sa, sb in rng.choices(GAMES, k=games):
        a = [rng.gauss(0, sa) for _ in range(runs)]
        b = [rng.gauss((d - CENTRE) * stretch + gain, sb) for _ in range(runs)]
        diffs.append(mean(b) - mean(a))
        var += (stdev(a) ** 2 + stdev(b) ** 2) / runs
    return diffs, var ** 0.5 / games


def old_rule(diffs, se):
    """The withdrawn rule: gain of 0.03 or more, and a 90% interval over runs above zero."""
    return mean(diffs) >= 0.03 and mean(diffs) - 1.645 * se > 0


def t_test(diffs, se):
    """Games are the unit: one-sided 5% t test on the per-game differences."""
    s = stdev(diffs)
    return s > 0 and mean(diffs) / (s / len(diffs) ** 0.5) > T95[len(diffs) - 1]


def higher_mean(diffs, se):
    """Pick whichever version scored higher."""
    return mean(diffs) > 0


def main():
    rng = random.Random(20261225)
    spread = stdev(d for d, _, _ in GAMES)
    # 0.18: median spread between two reasoning settings of one model on the 32 contest games
    # (21 pairs scoring 0.10 or more, organisers' results.json, 2026-11-21).
    print("share of simulated studies that choose the new version, by its true average gain")
    gains = (0.0, 0.03, 0.05, 0.10)
    print(f"{'rule':<13}{'games':>6}{'runs':>5}{'spread':>8}" + "".join(f"{g:>7.2f}" for g in gains))
    for name, rule, games, runs in (("old rule", old_rule, 3, 10), ("t test", t_test, 6, 3),
                                    ("higher mean", higher_mean, 6, 3), ("t test", t_test, 12, 3),
                                    ("higher mean", higher_mean, 12, 3)):
        for target in (spread, 0.18):
            share = [mean(rule(*study(rng, games, runs, g, target / spread)) for _ in range(SIMS))
                     for g in gains]
            print(f"{name:<13}{games:>6}{runs:>5}{target:>8.2f}" + "".join(f"{s:>7.2f}" for s in share))


if __name__ == "__main__":
    main()
