# Experiments

**DRAFT 4, 2026-12-25.** E0 is partly run. E1 to E4 are not frozen and not run. Each is frozen by a commit
before its first scored submission; later changes go in a dated note.

## How we decide

- **Kaggle decides between versions that need a model.** We submit whichever scores higher. For those, local games
  only catch crashes and stuck games. Brains without a model run here in full, so we compare them locally first. One participant's scores on 24 local games did not track their Kaggle scores across nine
  versions (correlation -0.22), and the model we would submit does not fit our own GPU.
- **Every submission carries the same two parts:** the no-model base starts playing at once and hands over
  when the model has loaded, and the base plays the four sample games. Differences then come only from the 12
  hidden public games, so a gain there is 16/12 of the public gain.
- **Failed loads:** a model version within 0.01 of the base is treated as a failed load. Check the log, fix it
  and resubmit; it is not a result. One participant's model took 44 minutes to load, against a 15 minute limit.
- **Close calls:** repeats of one notebook scored 0.374, 0.388 and 0.365. If two versions are within 0.02,
  submit each once more and compare the averages. If they are still within 0.01, take the simpler one.
- **Whole versions only, no small tweaks.** The 12 hidden public games are not the 16 that decide the ranking.
  Log every submission here with its reason.
- **Claims are stricter.** Write "X scored higher", not "X helps": one average per submission cannot support
  more. [power.py](power.py) shows how little even 12 games can prove.

## E0. Can we trust the local setup? (partly done)

| Step | Result, 2026-12-25 |
|---|---|
| 1. Same script, same `--salt`, twice | **Pass.** All 599 frames and the final score identical in all three games |
| 2. Doing nothing scores 0 | **Pass** in all three games |
| 3. Reader matches the screen at the end | **Match:** Asteroid Capitalist 240 and Blarglike 2 exactly. Off Line last read 42, and the screen showed 45 two steps later |
| 4. Planted reader mistakes are caught | **Not run.** There is no automatic check to test yet |

- Runs were 2 minutes, not 10, on a Linux desktop (GTX 1070, Intel graphics doing the drawing, half the
  cores). Agents: `agents/probe.py` and `agents/nothing.py`. Cavebots was left out: it has no reader.
- **Blarglike ran at 0.59 to 0.68 of real time on this machine.** Do not use it here for anything that depends
  on speed. The other two ran at 0.96 or better. On the 5090 machine with 8 cores it ran at 0.98 (one 2-minute
  run, [log](log.md)).
- Off Line's score reading varied slightly mid-run between identical runs; the final score did not.
- A different salt changed Asteroid Capitalist (990 to 1050), but not Blarglike's frames.

## E1. What is the floor? (1 submission, by mid January)

The no-model base on all 32 games: starts a game, restarts it, notices when it is stuck. One participant
reports 0.02 for a no-model entry.

## E2. Which brain plays best? (one submission each, January to mid February)

Tryout, Experimenter, Skill library, Thinker (D25), Watchers. Same body and same rules for all of them, so
only the brain differs. See [PLAN.md](../PLAN.md) for what each one is.

- **Decides:** which two become the final submissions, and what the results page says.
- **Also report:** replays of the same four games for every brain, including the bad runs.
- **Fair comparison:** the two model-based brains use the same model on the same GPU.
- **Prediction:** Watchers do best in fast games, and the Experimenter beats Tryout everywhere.
- **Go/no-go on Jan 31:** 0.05 above the base, as agreed.

## E3. Does the pieces-together version beat the best single brain? (1 submission, if time allows)

Combine the parts that worked, for example the Experimenter's opening with Watchers afterwards. Built only
from parts that did well in E2.

## E4. Does memory between games help? (2 submissions, if time allows)

The best version with memory kept, and with memory cleared between games. Same close-call rule.

## Final choice, before Mar 1

Two submissions can be selected and the better private score counts. Pick the best version, and the strongest
one that works differently from it.

## Tests of a model on saved pictures (note, 2026-12-27)

These are not among E0 to E4 and rank no brain. They ask what a model can see, on pictures where we know the
answer, before anything is built on it. The same discipline holds: the prediction and the rule go in the
[log](log.md) before the run, the pictures are fixed before the model is asked (for pointing, from seeds not used
while building), the marking script is tested with planted mistakes, and a reviewer who did not write it checks
the result from the saved answers.

| Test | Truth comes from | Result for `qwen3.5:4b`, 2026-12-27 |
|---|---|---|
| Reading ([read_test.py](../scripts/read_test.py)) | our readers' log of the sample games | the score is read at 640 pixels in both games that counted; play is taken for a menu in Off Line |
| Pointing ([point_test.py](../scripts/point_test.py)) | the inner state of our own games, recorded with each picture | its own thing found roughly, a target not; no pointing is built (D30) |
| Pointing, `qwen3.5:27b`, 2026-12-28 | the same, on new pictures | its own thing found, a target in one game of three; no pointing is built (D33) |
| The same, told what the game is about, 2026-12-28 | the same, on new pictures again | no better at finding a target; no pointing is built (D34) |

A larger or a trained model takes the pointing test again, on new seeds, before any pointing is built on it (D30).

## Practice games

The four sample games, plus four of our own for finding crashes and stuck states ([games.md](games.md)). Our own are
never used to rank versions.

## Still unknown

Kaggle's weekly GPU quota, whether submissions count against it, and whether reusing a published agent is allowed.
The rules page (read 2026-12-27) says none of these. It does give the daily submission limit: 1, not the 5 a
participant mentioned ([plan](../PLAN.md)).

## Review record, 2026-12-25

Two reviewers worked separately on draft 1 and a third on draft 2, from the files alone. All three were automated
reviews, so shared blind spots are possible. Drafts 3 and 4 have
not been reviewed.

- **Design: Fix first.** Defaulting to the simpler version throws away score; the go/no-go sum could not be
  computed; the January schedule was impossible; the power table was too optimistic; no experiment chose the
  model. All five are addressed above.
- **Facts:** the runner does take a seed (`--salt`), and a Kaggle score of 1 is the human baseline. Both were
  wrong in our files and are corrected.
- **Draft 2: Fix first.** Local games cannot rank agents that only run on Kaggle; a public agent
  should be reproduced first; nothing handled a failed model load; the 0.05 bar was too easy; C was blocked by
  B's result. Draft 4 keeps our own agent (Owen's choice) and
  the 0.05 bar (kept by default). See [DECISIONS.md](../DECISIONS.md).

## Sources

- Kaggle's data page, read through [a participant's copy](https://github.com/LeowBrandon/Generalist-Gaming-Agent):
  scoring, repeat variation, the public and private split, two final submissions.
- The 0.196 figure: the same participant's README, second-hand.
- The 24-game comparison: the third reviewer's calculation from [cyber-winner](https://github.com/cyber-winner/generalist-gaming-agent)'s
  version table. Load time and repeat scores: [Nurlybay](https://github.com/Nurlybay/Kaggle-GGA). No-model 0.02:
  [priyanshuanubis](https://github.com/priyanshuanubis/Generalist-Gaming-Agent).
- Per-game leaderboard results: [generalistgaming.org](https://generalistgaming.org/), dated 2026-11-21.
