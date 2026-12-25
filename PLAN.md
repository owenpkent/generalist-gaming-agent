# Plan: Generalist Gaming Agent

Written 2026-12-24. Enter by 2027-02-22, final submission by 2027-03-01.

## Recommendation

Enter as a time-boxed learning project, with a go/no-go on 2027-01-31. Matching the public pack
looks reachable. A prize looks unlikely.

| Marker | Public score | Source |
|---|---|---|
| Template agent on Off Line (3 of 781 points in 1 minute) | about 0.004 on that game | our run, 2026-12-24 |
| Three participant teams | 0.38 to 0.40 | self-reported |
| Best public notebook, 2026-12-08 | 0.43 | search summary; the repo is now gone |
| Leader, same date | 0.59 | search summary; the repo is now gone |

A score of 1 on a game means matching its human reference.

## What decides the result

- **The final ranking uses 16 hidden games.** All four sample games count only on the public board,
  so scripts tuned to them cannot improve the final rank.
- **Offline gains may not transfer.** One team scored 0.51 on its own practice games and 0.37 on
  the public board.
- **Speed matters.** The game never pauses and can take an action every 200 ms.

## Agent to build

The two teams whose code notes we could read both use this shape:

1. **Reflex layer** (no model, under 200 ms): tracks motion, steers, dodges, holds keys.
2. **Fast vision model** (about 0.25 s): reads the screen and picks the next short action.
3. **Slow coach** (6 to 12 s, in the background): works out the rules and rewrites the plan.

Plus a no-model base that every game needs: start the game, notice a game over and restart, and
notice when nothing on screen is changing. The template fails here: it died within seconds on Off
Line and sat on the menu for the rest of the minute.

**Hardware catch:** both teams run a 125B model. At 4 bits that is roughly 62 GB of weights, which
fits Kaggle's 96 GB card but not our 32 GB RTX 5090. We would develop here with a smaller model and
test the large one on Kaggle's weekly GPU quota.

## Scoring locally

The download has no score readers, but the harness accepts ones we write.

- **Off Line, Asteroid Capitalist, Blarglike:** the score is a plain variable in the game code.
- **Cavebots:** compiled code, so we would time survival from the screen.
- **Practice games:** add 8 to 12 openly licensed browser games in other genres. Tune on half, and
  keep the other half untouched as the check on whether a change generalises.
- Compare versions over several seeds per game, never on one run.

## Steps

| By | Outcome | Stop if |
|---|---|---|
| Jan 4 | Rules confirmed (open). Score readers working for three games, all four games run here (done 2026-12-24). | the rules block our approach |
| Jan 11 | No-model base plays every practice game without getting stuck. First Kaggle submission. | |
| Jan 24 | Small vision model and reflex layer running locally, beating the base on untouched games. | |
| Jan 31 | Large model submitted on Kaggle. **Go/no-go.** | public score under 0.30 |
| Feb 21 | Coach added, best version chosen on untouched games. Entry confirmed. | |
| Mar 1 | Final submission. | |

The 0.30 bar is a judgement call: below it, a month is probably too short to catch the pack.

## Confirm on the Kaggle rules page

- Pretrained models: reportedly allowed if public and free.
- Winning code: MIT according to one source, any OSI-approved licence according to another.
- Submissions: one team mentions 5 a day.
- Team size limit: not found.

## Sources

- The supplied code: `games.json`, `gga/`, `kaggle_evaluation/gga_gateway.py`, `submission/agent.py`.
- [Kaggle competition page](https://www.kaggle.com/competitions/generalist-gaming-agent) (read through
  a search summary only) and the [organisers' site](https://generalistgaming.org/competition/).
- Participants, self-reported: [AshishGautamX](https://github.com/AshishGautamX/generalist-gaming-agent),
  [cyber-winner](https://github.com/cyber-winner/generalist-gaming-agent),
  [klaus-gamer](https://github.com/Pavogani/klaus-gamer),
  [Aridio Silva](https://aridiosilva.com/challenges/challenge004/).
