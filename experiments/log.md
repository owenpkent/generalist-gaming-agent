# Run log

Newest first. Replays and raw runs stay on the machine that made them (`runs/` is gitignored).

## 2026-12-26: Three brains compared: the skill library wins on all three seeds

**Result: the skill library becomes the base** (D21). It has the highest average, and beats both others on every seed. All 27
runs ended without errors.

| Brain | Asteroid Capitalist, dollars | Off Line | Blarglike | Average score | Per seed (9, 10, 11) |
|---|---|---|---|---|---|
| Skill library | 1220, 1000, 1150 | 56, 94, 66 | 4, 3, 2 | **0.097** | 0.096, 0.099, 0.095 |
| Experimenter | 830, 550, 760 | 57, 53, 82 | 4, 3, 2 | 0.069 | 0.073, 0.055, 0.079 |
| Tryout | 780, 590, 990 | 41, 43, 35 | 2, 3, 3 | 0.063 | 0.063, 0.053, 0.073 |

**Against the predictions:**

- **Asteroid Capitalist: right order, too optimistic.** Ahead on every seed, but 1,123 on average, and only one run of three
  reached the predicted 1,200. The development runs (1,390 and 1,450) were on the lucky side.
- **Off Line: as predicted, about even with the Experimenter** (72 to 64 on average, and behind on two seeds of three).
- **Blarglike: as predicted,** below 0.01 for all. Exploring did not earn more than pressing keys at random.
- **Average: too optimistic,** 0.097 against 0.12.

**What it does and does not show:**

- **Most of the lead comes from one skill in one game:** Aim, in Asteroid Capitalist, gives 87% of the lead over the
  Experimenter and 58% of the lead over Tryout. That is also the skill most likely not to carry over.
- **The three seeds are not independent in Off Line.** The course is the same every time, and the first ten or so rounds of the
  skill library and the Experimenter are nearly identical on all seeds.
- **Repeat gets stuck.** On seed 9 it ended 7 rounds in a row at exactly 53, and on seed 11 it stayed between 59 and 66 for
  the last 11. Varying only the end of the best round is not enough when the mistake was made earlier.
- **Thinking is often too slow in Blarglike:** 26 to 27% of replies take over 0.08 seconds, 14 to 16% of decisions land one
  tick late, and the skill library made 1,035 to 1,053 decisions there against 1,199 for the others.
- **Blarglike ran at 0.62 to 0.65 speed for all three brains,** below our 0.95 limit. Leaving it out changes nothing in the order.
- **When the predictions were written:** just before the first run started, at 5:09 PM. They were committed at 5:19 PM, when two
  of the 27 runs had already finished. The text did not change in between, but the public history alone cannot show that. Next time: commit
  first, then start.

**Independent review, 2026-12-26 (automated, from the files alone): Fix first.** It recomputed the table and confirmed that the
rule was applied correctly, that the agent reads no game names or scores, and that nothing carries over between games. Its
findings, not fixed yet:

1. **Explore can hold on to a real-time game that stands still while nobody presses anything.** In a made-up walk-and-jump game it stayed in
   charge almost all the time and never jumped while walking.
2. **A false game-over alarm can switch a running game to Explore** (from reading only).
3. **Explore thinks too long:** it tries 78 distances for every key press.
4. **Repeat is never dropped for lack of progress,** only when the screens stray.
5. **The tests miss three planted mistakes:** Explore never dropped, no colour preference, and Explore not reset after a round.
6. **Aim is never dropped,** even in a mouse game where clicking does nothing (from reading only).
7. **Some positions and the colour preference were fitted to the games we have seen.** Not a broken rule, but a guess that may not carry over.
8. **A possible division by zero** if two decisions carry the same time (from reading only, unlikely).

Written before the runs. 4 minutes per game, the three games we can score, 3 new salts (`cmp-9` to `cmp-11`, agent seeds 9 to
11), 27 runs, one at a time, on the Linux desktop. All three brains use the same body, which changed slightly today (D20).

**Rule:** the skill library becomes the base if its average over the three games is the highest, and is higher than each of the
others on at least 2 of the 3 seeds. Otherwise the Experimenter stays.

**Predictions:**

- **Asteroid Capitalist:** the skill library is clearly ahead, 1,200 to 1,600 dollars against 700 to 1,000.
- **Off Line:** about even with the Experimenter, 70 to 100. Repeating pays off slowly, and 4 minutes is short for it.
- **Blarglike:** below 0.01 for all three. Explore gets around, but takes 1.2 seconds per step at this machine's 0.6 speed.
- **Average:** about 0.12 for the skill library, 0.07 for the other two.

**Known limits:** all three games were used while building the skills, so this shows that they work here, not that they carry
over to unseen games. The colour preference in Aim is the likeliest thing not to carry over.

## 2026-12-26: Second to fourth trial of the skill library: all three skills now run

Development runs, one each, `dev-s2` to `dev-s4`. Nothing here ranks the brains.

- **Off Line, 88:** the best round grew from 25 to 53, 66, 73 and 88.
- **Asteroid Capitalist, 1450.** **Ice Burrow, 5** (11 rounds in 4 minutes, up from 4 in 3).
- **Gem Swap:** left the help page after 226, 134 and then 34 seconds, and scored 60 in the last run.
- **Blarglike, 2, 1 and 2.** It took three goes to get Explore running, each fault visible only in the recorded frames:
  the level takes 4 seconds to fade in; its creatures flap while the game waits, so the screen is never quite still; and
  at 0.6 speed a key's effect arrives after the skill had stopped waiting, so each move was credited to the next key.
- **Fixed, with tests:** pauses found later in a game also count, small flapping is ignored, and the skill waits for an
  answer as long as the game has lately needed.
- **Known gaps:** near the top edge the tracking can stick for some moves. A finished exploration does not know what is worth
  collecting. After TIME UP, Gem Swap still takes about 12 seconds.

## 2026-12-26: First trial of the skill library: Aim works, the other two had faults

**Result,** one run of 3 minutes each. Nothing here ranks the brains.

| Game | Raw | Expected | What happened |
|---|---|---|---|
| Asteroid Capitalist | 1390 | above 1500 | the highest in any run so far, and in 3 minutes instead of 4 |
| Off Line | 43 | well above 94 | Repeat works (21, 30, 35, 43) but built on the very first round, before trying anything else |
| Blarglike | 2 | above 4 | Explore was never picked: the level was still loading while the brain watched for stillness |
| Ice Burrow | 3 | above 5 | stuck against a wall, it stopped trusting its own tracking and pressed one useless key for 30 s |
| Gem Swap | never started | no change | worse than before: it aimed at the drifting background and never pressed BACK on the help page |
| Rooftop Run, Cargo Sort | 3, 0 | no change | as expected |

- **Fixed since:** the best round is chosen after up to 12 free rounds. The brain waits for a full second of stillness, and
  leaves Explore if the screen does not come to rest. A wall no longer counts against the tracking. One target in five is something that
  stands still.
- **New tests** for the last two, on made-up games. Checked against the true position, the tracking is right in 203 of 213
  moves on ice, and unknown in 9 of the rest.
- **Next:** a second trial (4 minutes, salt `dev-s2`) of the five games these fixes concern.

A development run, to find faults and not to rank (D20): 3 minutes per game, one seed (salt `dev-s1`), all eight games, one at a
time. A proper comparison on new seeds follows once the faults are out.

**On made-up games** (`tests/test_skills.py`): Explore reached 37 rooms in 100 moves, against 24 at random. Aim hit 195 times
against 8. Repeat lasted 13.2 seconds against 5.4, and gives up when every round is different.

**What I expect:**

- **Off Line:** well above 94, since the course is the same in every round.
- **Asteroid Capitalist:** above 1,500 dollars.
- **Blarglike:** above 4. **Ice Burrow:** above 5.
- **Gem Swap, Cargo Sort, Rooftop Run:** no real change. None of the three skills fits them.

## 2026-12-26: After fixing the restarts, less time is lost, but scores hardly move

**Result: the fixes stay.** All 30 games ran to the end. Both brains now start all four of our games, and nothing got clearly
worse in the sample games. Playing well is now the problem, not starting.

**Our four games,** two seeds each (`ours-2`, `ours-3`). "Before" is one run on `ours-1`.

| Game | Tryout, before | Tryout, now | Experimenter, before | Experimenter, now |
|---|---|---|---|---|
| Rooftop Run, raw | 4 | 3, 3 | 2 | 3, 2 |
| Rooftop Run, seconds per restart | 4.3 | 2.1, 1.7 | 2.5 | 1.9, 1.8 |
| Gem Swap, raw | never started | 0, 30 | never started | 90, 30 |
| Ice Burrow, raw | 2 | 2, 5 | 2 | 2, 5 |
| Ice Burrow, seconds per restart | 16.5 | 7.9, 6.7 | 14.7 | 9.1, 6.0 |
| Cargo Sort, raw | 0 | 0, 0 | 0 | 0, 0 |

**Sample games,** two seeds each (`cmp-7`, `cmp-8`). Average score: Tryout 0.075, Experimenter 0.074 (last time 0.069 and
0.071). Still too close to separate.

| Game | Tryout, raw | Experimenter, raw | Tryout, score | Experimenter, score |
|---|---|---|---|---|
| Off Line | 37, 39 | 94, 53 | 0.049 | 0.094 |
| Asteroid Capitalist | 710, 1290 | 700, 740 | 0.174 | 0.125 |
| Blarglike (0.63 to 0.65 speed) | 4, 2 | 3, 2 | 0.002 | 0.002 |

**Predictions:**

- **Rooftop Run, wrong on time:** 86 and 67 seconds at game over (Tryout), 76 and 77 (Experimenter), not under 60. Rounds
  last about 4 seconds, so quicker restarts also mean more of them. Seconds per restart would have been the better measure.
- **Ice Burrow, mostly wrong on time:** 71 and 60, 73 and 54. Only one of four is under 60. Seeing that a still, turn-based
  game has ended is now the slow part.
- **Gem Swap, right:** started after 13 to 74 seconds. Leaving TIME UP took 9 to 36 seconds, and once 1 second.
- **Scores in our games, right:** all below 10 in Rooftop Run and Ice Burrow, 0 in Cargo Sort.
- **Sample scores, right:** no clear change. Asteroid Capitalist varies a lot (710 and 1290 for the same brain).
- **Blarglike, right:** 8% of decisions spent starting, down from 17 to 20%.
- **Time at game over in the sample games, wrong:** Off Line got slightly worse, 61 and 62 seconds for Tryout (was 49 to 58)
  and 40 and 49 for the Experimenter (was 35 to 46). The first restart of each run takes about 7 seconds, because the
  body looks once for a better start button (the known cost in D19).

**Speed:** several of our games ran at 0.89 to 0.95, below the 0.95 bar, Gem Swap in every run. These games never rank versions, so
the runs stand.

Written before the runs. 4 minutes per game, both brains, new salts: `ours-2` and `ours-3` for our four games, `cmp-7` and
`cmp-8` for the three sample games we can score, plus Cavebots once each. Agent seed as the salt number. One at a time.

**Changed in the body** (D19):

- What worked last is tried first, then the keys the brief names. The rule that demoted "quiet" starts is gone.
- A still screen counts against the game after any tap or click, not only while a key is held.
- When checking for life, it skips keys the brain has just tried.
- A mouse-only game is called over only after 20 clicks without any change.
- If a start led to a screen that hardly ever changed, the next visit to that menu tries the other ways first.
- A restart that changes very little is now recognised, if the screen was still before.

**An idea the recordings ruled out:** telling a live game from a dead one by watching whether the screen changes more
after an input than without one. In 10 recorded runs it changed about as often either way (Gem Swap's menu: 72% and 71%).

**Tests:** seven made-up games instead of two. 15 of 19 planted mistakes are caught. Not caught: a much coarser
`CELL_CHANGED`, ignoring that Escape only backs out, tapping already-tried keys, and one list kept between games.

**Predictions:**

- **Rooftop Run:** under 60 of 240 seconds at game over (was 118 and 92). Scores stay below 10.
- **Gem Swap:** every run starts the game within 2 minutes. After TIME UP it is still slow to press AGAIN.
- **Ice Burrow:** under 60 seconds at game over (was 108 and 103). Scores stay below 10.
- **Cargo Sort:** still 0 or 1.
- **Sample games:** no clear change in score, and no more time at game over than last time. Blarglike spends less than
  17% of decisions starting.
- **If a sample game gets clearly worse,** the fixes are not kept as they are.

## 2026-12-26: First run of our own four games: the agent does badly, for reasons we can fix

Best raw score in 4 minutes, one run each, same seed. Nothing has been fixed since.

| Game | Scripted player | Tryout | Experimenter | Doing nothing |
|---|---|---|---|---|
| Rooftop Run | 117 | 4 | 2 | 0 |
| Gem Swap | 4,100 | never started | never started | 0 |
| Ice Burrow | 201 | 2 | 2 | 0 |
| Cargo Sort | 128 | 0 | 0 | 0 |

**Corrected by an independent review the same day** (checked in the run records):

- **Rooftop Run and Ice Burrow restart slowly for one shared reason,** missed below. The body demotes a way to start
  when less than half the steps after it showed movement, which is normal in short rounds and turn-based games. So the
  key that had just worked goes behind Escape, BACK and most of the clicks: Enter came eighth, N as late as twelfth.
- **Falls are noticed late** because a still screen only counts while a key is held, and the brains mostly tap.
- **A mouse-only game has no keys to test,** so the check for "no key does anything" always says the game is over. Not yet
  seen in a real run.
- **The body tests are weak:** by the review's count, 3 of 12 planted mistakes were caught.

**Faults found,** from the run records and, for Gem Swap, the frames:

- **Gem Swap, the wrong button counts as a start.** The body clicks the middle of the screen, which is HOW TO PLAY.
  The screen changes, so it believes the game has begun. Each time it is back at the menu it clicks the same button
  again, because that "worked". Both brains spent all 4 minutes in the menus.
- **Rooftop Run, slow to notice a fall.** 118 (Tryout) and 92 (Experimenter) of 240 seconds at game over. A frozen
  scene is noticed only after about 4 seconds, and Enter then sometimes takes 7 more.
- **Ice Burrow, slow restarts and wasted moves.** 108 and 103 seconds at game over, because N is tried last (about 10
  seconds each time). Trying every key on a still screen also uses up moves, and a live game was twice declared over.
- **Cargo Sort, no aim.** Rounds restart well, but neither brain can drag to a chosen place or right-click.

**Predictions:** right for Rooftop Run, Cargo Sort and doing nothing. Wrong for Gem Swap (PLAY was never found, so its
end screen is still untested) and for Ice Burrow (not the best of the four).

**The games themselves:** all four run at 0.96 speed or better, scripted players repeat their score exactly on the same seed,
and beat Tryout by far more than three times. One flaw: in Rooftop Run the restart line is dark text over dark
buildings and hard to read.

**A mistake caught by the replay page:** the scripted players first ignored the salt and played the public default seed
(116, 3,890, 200, 128). They now read it, and the table shows the rerun on the agent's seed.

Written before the runs. 4 minutes per game, salt `ours-1`, agent seed 1, one run each of the scripted player, Tryout and
Experimenter, on the Linux desktop. Also 1 minute of doing nothing, and the scripted players twice on one seed. This
is to find faults, not to rank the brains (D11). Nothing gets fixed until the result is written here.

**Predictions:**

- **Rooftop Run:** both brains start and restart it, and reach fewer than 10 rooftops.
- **Gem Swap:** both find PLAY. Random clicks clear a few lines. The end screen is not recognised, so the agent
  gets going again only when a click happens to land on AGAIN.
- **Ice Burrow:** the best of the four for both, since random slides collect berries. N restarts it after a few tries.
- **Cargo Sort:** 0 or 1 for both, because neither brain can drag to a chosen place or right-click.
- **Doing nothing** scores 0 in all four.

## 2026-12-25: After fixing the body, the two brains are about even

**Result: Experimenter 0.071, Tryout 0.069** (average score over the three games). By seed, Experimenter was level on
4 (0.0723 to 0.0722), behind on 5 (0.067 to 0.070) and ahead on 6 (0.075 to 0.065). Three runs each cannot separate
them.

| Game | Tryout, raw | Experimenter, raw | Tryout, score | Experimenter, score |
|---|---|---|---|---|
| Off Line | 39, 42, 26 | 94, 82, 53 | 0.046 | 0.098 |
| Asteroid Capitalist | 960, 900, 930 | 550, 550, 900 | 0.161 | 0.116 |
| Blarglike (0.61 to 0.64 speed) | 1, 2, 2 | 2, 2, 1 | 0.001 | 0.001 |

- **The body fixes worked.** Off Line now fits 27 to 47 rounds into 4 minutes, up from 16 to 20, and sits at game over
  for 35 to 58 seconds instead of 99 to 182. Asteroid Capitalist sits in its menu for 5 to 7 seconds instead of 43 to 121.
- **Predictions, two right and one half right:** the Experimenter won Off Line and (barely) the average, and Blarglike
  stayed below 0.01. But only Tryout improved in Off Line; the Experimenter went from 94 each time to 94, 82 and 53.
- **Tryout gained more from the fixes,** in both games. The earlier lead was partly the old body's slow restarts.
- **Still wasteful:** starting and restarting takes 17 to 20% of decisions in Blarglike. The body often takes the
  restarted game for a start screen and needs 2 seconds to see it was wrong.
- **Decision:** D17.

Written before the runs. Same set-up as below: 4 minutes, the three games we can score, 3 new salts (`cmp-4` to
`cmp-6`, agent seeds 4 to 6), 18 runs, one at a time.

**Fixed first,** with a test that failed before and passes now (`tests/test_body.py`, two made-up games):

- **Game over behind a moving background:** the body remembers the screens it started from and notices when the
  screen looks like one again. A wrong guess costs about 1.6 seconds and is not repeated for that screen.
- **Walls taken for game over:** before giving up on a still screen, it taps every listed key once.
- **The Experimenter's loop:** a loss is blamed on the previous pattern once at most.

**Predictions:** both brains score higher than last time in Off Line. The Experimenter still wins Off Line and the
average. Asteroid Capitalist is open. Blarglike stays below 0.01 for both.

**Known gap:** a game-over screen that looks nothing like the start screen, with a moving background, is still
missed. None of the sample games does this.

## 2026-12-25: Experimenter beats Tryout, but not everywhere

**Result: Experimenter 0.068, Tryout 0.053** (average score over the three games). Experimenter was higher on all
three seeds, though on seed 2 only by 0.0006. The whole lead comes from Off Line.

**Not adopted yet.** An independent review the same evening found a bug behind the Blarglike row, confirmed in the runs:

- **Blarglike loop:** walking into a wall leaves the screen still, so the body decides the game has ended. The
  Experimenter then blames the wrong pattern and picks the same one again. 945 of 1,199 decisions (79%) in every
  run went on trying to start a game that was already running.
- **Asteroid Capitalist:** the body never notices game over. The game sat in its menu for 43 to 121 of 240 seconds,
  for both brains, until a click happened to restart it.
- **Off Line:** slow restarts. It sat at game over for 161 to 182 seconds (Tryout) and 99 to 102 (Experimenter).
- **Next:** fix these three, then run the comparison again.

| Game | Tryout, raw | Experimenter, raw | Tryout, score | Experimenter, score |
|---|---|---|---|---|
| Off Line | 19, 24, 23 | 94, 94, 94 | 0.028 | 0.120 |
| Asteroid Capitalist | 770, 830, 640 | 530, 330, 590 | 0.130 | 0.084 |
| Blarglike (0.63 to 0.66 speed) | 2, 2, 4 | 2, 1, 1 | 0.002 | 0.000 |

- **Prediction half right:** Off Line was a clear win, but Asteroid Capitalist was a loss, not a tie.
- **Likely cause, not tested:** time spent on weak patterns such as resting. Menu time was about the same for both
  brains (75 and 78 seconds on average), so it does not explain the gap.
- **Off Line gives 94 every time,** but its course never changes, so this is closer to one result than three.
- **Speed:** Tryout's Off Line runs were just under our 0.95 bar (0.94).

Written before the runs: 4 minutes per game, 3 fresh salts (`cmp-1` to `cmp-3`, with matching agent seeds), the
three games we can score, on the Linux desktop. 18 runs, one at a time, versions interleaved.

- **Prediction:** Experimenter wins Off Line clearly, and roughly ties in Asteroid Capitalist and Blarglike.
- **It becomes the base for later brains** if its average score over the three games is higher.
- **Known limits:** both were built on these games, and Blarglike runs slowly on this machine.
- **Development run before this:** the first version reached 94 in Off Line but only 140 dollars in Asteroid
  Capitalist in 3 minutes, because every pattern looked equally good to it. It now defaults to mixing all controls.

## 2026-12-25: the body starts and restarts all four games

One minute per game, one run each, salt `e1-dev`. These are the games the body was built on, so this shows that
it works, not how well it will do on unseen games.

| Game | Organisers' template | Our body with Tryout |
|---|---|---|
| Off Line | 3 points | 32 points |
| Asteroid Capitalist | never left the menu | 520 dollars |
| Blarglike | 0 | 1, which still scores 0.000 |
| Cavebots | not scored | started and stayed in the game, not scored |

- **Fixed along the way:** the first version took about 5 seconds to notice a game over, and kept choosing
  Settings in the Cavebots menu. It now notices in about 2 seconds and goes back to whichever start led to action.
- **Next to fix:** in Off Line it lasts 3 to 6 seconds per attempt, because random steering leaves the line.
