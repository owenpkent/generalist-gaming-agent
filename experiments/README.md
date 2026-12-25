# Experiments

**DRAFT 2, 2026-12-25. Not frozen, nothing run.** Revised after two independent reviews (see the end).
Each experiment is frozen by a commit before its first scored run; later changes go in a dated note.

## How we decide

We submit whichever version has the **higher average score**. We do not wait for proof: adopting a useless
change costs about nothing, while missing a real gain costs its full size.

[power.py](power.py) shows the trade. Chance of choosing the better version when its true gain is 0.05, with
3 runs per game:

| Rule | 6 games | 12 games |
|---|---|---|
| Higher average | 72 to 87% | 82 to 95% |
| t test at 5% | 4 to 13% | 11 to 35% |

The ranges cover two estimates of how much a gain varies between games: 0.18 (the organisers' own per-game
results) and 0.10 (a published browser-game agent).

- **Near ties** (under 0.01 apart): take the version with fewer crashes, then the simpler one.
- **Claims are stricter.** Writing "X helps" needs the t test, with games as the unit. Otherwise write
  "X scored higher".
- **Two scoreboards.** Local practice games first. Then Kaggle, which is the better test: real hidden games,
  real GPU, and a repeat of the same notebook moves only 0.001 to 0.01 according to the data page.
- **Kaggle is for whole versions, not small tweaks.** Its 12 hidden public games are not the 16 that decide
  the ranking. Log every submission here with its reason.
- **Local runs:** 10 minutes each, `JOBS=1`, versions interleaved, same `--salt`. Use at least three
  salts. The GPU is shared: a batch starts only in a time window Owen gives.

## E0. Can we trust the local scores? (no model, first)

1. Play one fixed key script twice with the same `--salt`. The scores should match: the data page says the
   games are repeatable.
2. Measure the do-nothing score of every practice game and use it as that game's zero.
3. Plant mistakes in one copy of each reader (wrong variable, score kept after a restart). The checks must
   catch them.

**Gate:** a game that fails is fixed or dropped. Nothing is compared on it before then.

## E1. What is the floor? (1 submission, by mid January)

Submit the no-model base (starts a game, restarts it, notices when it is stuck) with no scripts for the sample
games. Every later version is measured against it.

## E2. Which model? (the biggest choice)

The same simple loop, with no coach and no sample-game scripts, for each candidate that fits the 96 GB card:
Gemma 4 31B (the official starter) and Qwen3.8-Flash-Next (used by several teams near 0.38). Decision models
are left out: the eight on the organisers' leaderboard all score 0.06 or less.

- One submission each. Record reply time and refused actions as well as the score.
- **Decides:** the model everything else is built on.
- **Go/no-go for Jan 31:** go if the best one beats the E1 base by at least 0.05. This replaced
  "public score under 0.30" (Owen, 2026-12-25), which sample-game scripts distort: a participant reports 0.196 from scripts
  alone. The 0.05 is a judgement call.

## E3. Do a coach and watchers help? (by mid February)

| Version | Fast model | Slow coach |
|---|---|---|
| A | called constantly | none |
| B | called constantly | latest plan only, marked with its age |
| C | called when a watcher fires; constantly in self-paced games | as B, and it writes the watchers |

- 6 practice games x 3 runs x 3 versions: 54 runs, 9 hours of game time. Then submit all three.
- Build B first. Build C only if B is at least as good as A.
- Average the per-game results over the local games and Kaggle's result (counted as 12 games), and keep the
  best version.
- **Prediction:** C beats A by 0.05 to 0.10, mostly in live games. Games are labelled live or self-paced
  before any run.

## E4. Does memory between games help? (2 submissions, only if time allows)

The best version with memory kept, and with memory cleared between games. Keep it by default, with a size cap.
Only a full 32-game session shows this properly, so it runs on Kaggle.

## Practice games

8 new ones: 2 for tuning, with the four sample games, and 6 for comparing. The 6 are never used for debugging
or ideas. There is no separate final set: Kaggle's hidden games do that job better than a few of our own.

## Dropped after review

- The wrong-plan version of E3: it explains why a coach works, but changes no decision.
- Rollback to the best plan: expected gain about 0.03, and it needs a progress signal we do not have.
- The local-versus-Kaggle model check: E2 and E3 now run on Kaggle directly.

## Order

E0 and E1 by mid January, E2 before Jan 31, E3 by mid February, E4 if time allows. Final versions are frozen
before the Mar 1 deadline; two can be selected.

## Still unknown

Kaggle's weekly GPU quota, whether submissions count against it, and the daily submission limit (a participant
says 5). Check these on the rules page before E1.

## Review record, 2026-12-25

Two reviewers worked separately on draft 1, without the author's reasoning. They are AI models of the same
family as the author, so shared blind spots are possible.

- **Design: Fix first.** Defaulting to the simpler version throws away score; the go/no-go sum could not be
  computed; the January schedule was impossible; the power table was too optimistic; no experiment chose the
  model. All five are addressed above.
- **Facts:** the runner does take a seed (`--salt`), and a Kaggle score of 1 is the human baseline. Both were
  wrong in our files and are corrected.

## Sources

- Kaggle's data page, read through [a participant's copy](https://github.com/LeowBrandon/Generalist-Gaming-Agent):
  scoring, repeat variation, the public and private split, two final submissions.
- The 0.196 figure: the same participant's README, second-hand.
- Per-game leaderboard results: [generalistgaming.org](https://generalistgaming.org/), dated 2026-11-21.
