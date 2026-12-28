# Our own practice games

Four games, written 2026-12-25. Their rules pass `node tests/test_games.mjs`, and all four run in the
contest's runner. First results are in [log.md](log.md).
Why four and not twelve: D11 to D13 in [DECISIONS.md](../DECISIONS.md).

## Why build them

- **We own them:** no licence question, and they can be published with the project.
- **Scoring is built in:** no reader to reverse-engineer for each game.
- **Free examples of good play:** each game gets a scripted player that can see the game's inner state. It gives
  a high reference score and, if we ever train a model, any number of good recordings. The recordings also
  hold the true place of every thing in each picture, which is what the pointing test marks a model against (D30).
- **Variety:** colours, font and layout of play change with the seed, so an agent cannot memorise one look.

## The main risk

Games by one author feel alike, so doing well here may not carry over to the hidden games. Therefore:

- **Ours are for building only,** and possibly training later. They never rank versions.
- **What does rank them** is in [README.md](README.md).

## The four games

| Game | Genre | Skill | Controls | Starts with | Ends with |
|---|---|---|---|---|---|
| [Rooftop Run](../games/rooftop_run.html) | Runner | timing a jump | Space | Enter | a frozen scene and one small line; Enter |
| [Gem Swap](../games/gem_swap.html) | Puzzle | reading a grid | click | PLAY, below another button | a moving screen unlike the menu; AGAIN, bottom right |
| [Ice Burrow](../games/ice_burrow.html) | Turn-based | planning ahead | arrows | any arrow key | one small line; only N |
| [Cargo Sort](../games/cargo_sort.html) | Simulation | dragging, right-click | mouse | a click anywhere | its title, by itself, after 3 seconds |

Colours, font and layout of play change with the seed. Menus are fixed per game, so that each brief can be exact.

**Ideas for later,** only if these four expose faults the sample games did not: brick breaker, platformer, dodging,
aiming, keys and doors, shop orders, circuit racing, tower defence, rhythm, air hockey.

## Every game must

1. Be one HTML file plus the shared [kit.js](../games/kit.js), with no downloads, light enough for full speed here.
2. Score nothing when nothing is done, and last up to 10 minutes counting restarts.
3. Take its randomness only from the seed, so the same seed gives the same game.
4. Expose its state and score to our reader, and never show the agent anything a player would not see.
5. Come with a brief in the contest's style: what to do, how it is scored, which controls.
6. Use original names, art and levels. No copies of the sample games.

## A game is done when

- Doing nothing scores 0, and the scripted player scores at least three times Tryout.
- The same seed twice gives the same result.
- It runs at 0.95 speed or better on the Linux desktop.
- A planted mistake is caught: a score kept after a restart.

## Next

The first faults (wrong menu button, slow restarts) are fixed and rerun: see [log.md](log.md).

1. A brain that plays better: aiming, timing and dragging. Starting is no longer what holds scores down.
2. Recognise an end screen like Gem Swap's TIME UP, which looks nothing like the menu.
3. Make Rooftop Run's restart line readable.

Play one with `scripts/run_local.sh agents/tryout.py NAME 4 gem_swap`, or watch the scripted player score with
`scripts/play_ours.sh gem_swap 1`. Add `--record DIR` to save each picture with the game's inner state, and
`--rest N` to make the player wait N decisions after each move, so that the recording also shows the game
standing still. A run with `--rest` gives no reference score.
