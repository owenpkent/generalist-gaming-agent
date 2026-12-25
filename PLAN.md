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

A score of 1 on a game means matching its human reference, and 0 is doing nothing. The organisers'
benchmark site uses another scale, where 1 is the optimal score and a human gets 0.701, so its numbers
may not compare directly with Kaggle's.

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
- **Practice games:** add 8 openly licensed browser games in other genres: 2 for tuning, along with the
  four sample games, and 6 for comparing versions, never debugged on or watched for ideas. Each needs
  a score reader, its do-nothing score as zero and a human reference score as one.
- **Comparing versions:** see [experiments/README.md](experiments/README.md).

## Working rules

Carried over from earlier research projects. None has been tested on these games yet.

1. **The model chooses, scripts act.** The model picks short, named actions; the reflex layer carries
   them out. In the StarCraft II papers we reviewed, every agent that beat the built-in AI used
   macro actions or a hierarchy.
2. **Report every game separately,** with its range across seeds. An average can hide a game that fails.
3. **The score decides.** Smarter-looking play may explain a result but never justifies keeping a
   change by itself.
4. **Test games wear out.** Log each use of the comparing games and each Kaggle submission. Submit
   whole versions, not small tweaks to climb the public board.
5. **Every layer must earn its place.** The vision model must beat the no-model base, and the coach must
   beat no coach.
6. **Test the scoring code with planted mistakes.** Break a copy of each reader on purpose (wrong
   variable, score kept after a restart, wrong reference) and confirm the checks catch it.

## Steps

| By | Outcome | Stop if |
|---|---|---|
| Jan 4 | Rules confirmed (open). Score readers working for three games, all four games run here (done 2026-12-24). | the rules block our approach |
| Jan 11 | No-model base plays every tune game without getting stuck. First Kaggle submission. | |
| Jan 24 | Small vision model and reflex layer running locally, beating the base on the comparing games. | |
| Jan 31 | Large model submitted on Kaggle. **Go/no-go.** | best version without sample-game scripts scores less than 0.05 above the no-model base |
| Feb 21 | Coach added, best version picked and frozen. Entry confirmed. | |
| Mar 1 | Final submission: up to two versions selected. | |

The 0.05 bar is a judgement call: below it, a month is probably too short to catch the pack. It replaced
"public score under 0.30" on 2026-12-25, because scripts for the four sample games can reach about 0.196
alone (a participant's report).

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
