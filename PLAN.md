# Plan: Generalist Gaming Agent

Written 2026-12-24. Reasons and rejected options are in [DECISIONS.md](DECISIONS.md). Enter by 2027-02-22, final submission by 2027-03-01.

## Recommendation

**Direction (Owen, 2026-12-25):** this is a project to show. We build our own agent, try four different ideas
for how it should think, and compare them openly with replays. Score matters, but it comes second. A prize
looks unlikely.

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

**One body, four brains.** The body ([gga_agent/body.py](gga_agent/body.py)) starts a game, notices when it
has stopped, and starts it again. It is never told which game it is playing. The brain decides what to do in
between, and brains can be swapped:

| Brain | Idea | Needs a model |
|---|---|---|
| Tryout | Presses the listed controls at random. The floor to beat. Built | no |
| 1. Experimenter | Tests what each control does, then plays from what it learned. Built | no |
| 2. Skill library | General skills (dodge, aim, steer, explore), and something picks between them. Built with three skills: aim, explore, repeat. The base since 2026-12-26 (D21). A second version, built around finding the player, was dropped (D24) | no, so far |
| 3. Thinker | A small vision model looks every few seconds and writes one line: which skill, where to point, the score it reads. The skill library does the pressing (D25). A first version is built, in which the model reads only the score and a pick that earns nothing gives way to free play (D28). In 10 minutes on each sample game it played almost exactly as brain 2 does, and scored no differently (D32). Neither the 4B model nor a 27B one points well enough on our own games, so "where to point" stays out (D30, D34). Until 2026-12-27 this was one fast model pressing the keys itself, which needs training (D26) | yes |
| 4. Watchers | A slow model writes small programs that watch every frame and react. A first stage is built, with no model yet: the skill library, which also right-clicks, presses a key over a thing and drags, each only when the brief names it (D36). Played on made-up games only. A second stage reads the controls text with a local model and may only add keys (D38, 2026-12-28): reviewed from the files as ready, tried in single runs on the building games, not compared with brain 2. Acting on what the model says about a screen was built the same day and taken out after review; it is kept on a local branch | yes, two roles; not yet |

This order needs the least hardware first, and later brains can reuse earlier parts.

**Hardware catch:** both teams run a 125B model. At 4 bits that is roughly 62 GB of weights, which
fits Kaggle's 96 GB card but not our 32 GB RTX 5090. We would develop here with a smaller model and
test the large one on Kaggle's weekly GPU quota. A 4B vision model answers one screenshot here in about 130 ms
at 640 pixels and 300 ms at 1600 ([log](experiments/log.md)), so a model can look about as often as the game
asks (every 200 ms) only on small pictures. How well it plays is not measured. Brain 3 does not depend on that speed:
its thought runs beside the play (D25). In a first test the model read the score well enough at 640 pixels, in the two games
that could be marked, and could not tell play from a waiting screen in one of them ([log](experiments/log.md)).
In a second test, on pictures of our own games, it did not point well enough to build on (nor did a 27B model, D34, which
takes about 0.9 s an answer and 19.5 GB): it finds the player's own
thing roughly, and not a thing to go for (D30). Picture size mattered there: in one game the answers sat on the
thing at full size and 30 pixels beside it at 640.

## If a model is trained

Not now (D8). The plan is on record so that the choice, when it comes, is between known steps (D26).

| Step | Stop if |
|---|---|
| 1. Brain 3 passes the reading test ([log](experiments/log.md): passed for the score, 2026-12-27) and still scores no higher than the skill library on Kaggle (not submitted yet) | it scores higher (it picks well enough as it is), or it fails the reading test (training the keys would not help it see) |
| 2. The rules page allows outside training data (it does, if the data is free and public: read 2026-12-27) | it does not |
| 3. Open models already trained to press keys (Lumine 2, NitroGen), tried as they are on our frames | one plays our kind of game: use it, train nothing |
| 4. One hour recorded from the scripted players (`play_ours.sh GAME MINUTES --record DIR`), and one training pass timed on the 5090 | a useful amount would take longer than the weeks left |
| 5. Train on three of our games. The fourth says when to stop training, and nothing else (D11). Then the sample games, never trained on, are the check | the sample games are played no better than by the skill library |
| 6. More games with a changing look, more hours, then one Kaggle submission (D4) | it scores no higher than brain 3 untrained: the trained model is dropped |

## Scoring locally

The download has no score readers, but the harness accepts ones we write.

- **Off Line, Asteroid Capitalist, Blarglike:** the score is a plain variable in the game code.
- **Cavebots:** compiled code, so we would time survival from the screen.
- **Our own games:** four small ones with awkward menus and endings, for building only, never for ranking. See
  [experiments/games.md](experiments/games.md).
- **Comparing versions:** see [experiments/README.md](experiments/README.md).

## Working rules

Carried over from earlier research projects. None has been tested on these games yet.

1. **The model chooses, scripts act.** The model picks short, named actions; the reflex layer carries
   them out. In the StarCraft II papers we reviewed, every agent that beat the built-in AI used
   macro actions or a hierarchy.
2. **Report every game separately,** with its range across seeds. An average can hide a game that fails.
3. **The score decides.** Smarter-looking play may explain a result but never justifies keeping a
   change by itself.
4. **Test games wear out.** Log each comparison and each Kaggle submission. Submit
   whole versions, not small tweaks to climb the public board.
5. **Every layer must earn its place.** The vision model must beat the no-model base, and the coach must
   beat no coach.
6. **Test the scoring code with planted mistakes.** Break a copy of each reader on purpose (wrong
   variable, score kept after a restart, wrong reference) and confirm the checks catch it.

## Steps

| By | Outcome | Stop if |
|---|---|---|
| Jan 4 | Rules page read (done 2026-12-27: nothing in it blocks our approach). Body starts and restarts all four sample games (done 2026-12-25). | the rules block our approach |
| Jan 11 | Four practice games built and played. Experimenter beats Tryout. First Kaggle submission: brain 2, before brain 4 is built (D35, [steps](experiments/submitting.md)): done 2026-12-28, public score 0.041. | |
| Jan 24 | Skill library and thinker (brain 3) playing locally. The skill library is the base (2026-12-26, D21). A first thinker plays (2026-12-27, D28), and scores no differently from the skill library in 42 games of 10 minutes (2026-12-28, D32). The submission notebook is made and checked here, not uploaded (D31). | |
| Jan 31 | Thinker on Kaggle. **Go/no-go.** | best version without sample-game scripts scores less than 0.05 above the no-model base (0.041, so under 0.091; that base was played on a slow machine and may be replaced, D35) |
| Feb 14 | Watchers playing. All four compared, with replays. | |
| Feb 22 | Entry confirmed. Best two versions picked. | |
| Mar 1 | Final submission, and a results page with replays. | |

The 0.05 bar is a judgement call: below it, a month is probably too short to catch the pack. It replaced
"public score under 0.30" on 2026-12-25, because scripts for the four sample games can reach about 0.196
alone (a participant's report).

## From the Kaggle rules and overview pages

Read in full on 2026-12-27. Before that, these points came from participants' reports: one was wrong (5 submissions a day) and one was split (the licence).

- **Submissions: 1 a day,** not the 5 a participant mentioned. Two final submissions are picked for judging.
- **Ranking:** every submission plays all 32 games. The public board is the mean over 16 of them, with the four
  sample games among them. The private board is the mean over the other 16, and it alone decides the ranking.
- **Outside data and pretrained models: allowed** if free and open to every participant.
- **Licence:** a submission and its source are licensed MIT, not only a winning one. A pretrained model with
  another licence is exempt.
- **The notebook:** at most 9 hours of run time, no internet, one 96 GB GPU.
- **Dates:** enter and merge teams by 2027-02-22, final submission by 2027-03-01, both 23:59 UTC.
- **Team:** at most 5.
- **Contest files must not be passed on** to anyone outside the contest. This repo holds none (AGENTS.md).
- **Sharing code:** not allowed in private outside a team. In public it is allowed "if made available to all
  Participants on the forums". This repo is public on GitHub and was posted there on 2026-12-28
  ([topic](https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/773819), D35).
- **Not said:** the weekly GPU quota, and whether a published agent may be reused. A submission must be the
  entrant's own original work.

## Sources

- Lumine ([arXiv 2511.08892](https://arxiv.org/abs/2511.08892)): the shape of brain 3 and of the training plan. Other papers: [references/README.md](references/README.md).

- The supplied code: `games.json`, `gga/`, `kaggle_evaluation/gga_gateway.py`, `submission/agent.py`.
- [Kaggle competition page](https://www.kaggle.com/competitions/generalist-gaming-agent) (rules and
  overview read in full on 2026-12-27; the board figures above are from a search summary) and the [organisers' site](https://generalistgaming.org/competition/).
- Participants, self-reported: [AshishGautamX](https://github.com/AshishGautamX/generalist-gaming-agent),
  [cyber-winner](https://github.com/cyber-winner/generalist-gaming-agent),
  [klaus-gamer](https://github.com/Pavogani/klaus-gamer),
  [Aridio Silva](https://aridiosilva.com/challenges/challenge004/).
