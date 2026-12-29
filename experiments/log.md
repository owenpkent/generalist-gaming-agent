# Run log

Newest first. Replays and raw runs stay on the machine that made them (`runs/` is gitignored).

## 2026-12-28: What the 0.041 is made of: the four sample games account for it, the machine's speed for little

**From Kaggle's pages and from runs already saved. Nothing was played, submitted or downloaded.** Owen asked for
the 0.041 to be looked at before anything is built on it. A first version of this entry, written the same evening
and never pushed, blamed a slow machine. A review from the files alone answered "Fix first", its findings were
checked against the code and the records, and this entry replaces that version. What changed is listed at the end.

- **Kaggle does not show the scored run.** The notebook's Logs tab holds the 30 seconds of the saved version only:
  no values game by game, no speeds.
- **The four sample games are 4 of the 16 public games,** each a sixteenth of the score, and the private 16 hold
  none of them (participants, citing the rules: [topic](https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/761698)).
- **Cavebots has a score after all,** in the contest's own `games.json`, which we had: `survival_seconds` against
  600, read from the battle clock. We have no reader for it, so it was left out of every count here until now.
- **What the sample games pay brain 2 here,** at full speed, in 10 minutes:

  | Game | Runs | Score | From |
  |---|---|---|---|
  | Asteroid Capitalist | 6 | 0.238 | `long_20261227`, seeds 21 to 26, the contest's reader |
  | Off Line | 6 | 0.111 | the same |
  | Blarglike | 6 | 0.003 | the same |
  | Cavebots | 3 | 0.30, 0.52, 0.50 | see below |

  - **Cavebots was read from the saved videos,** one frame every 20 s, seeds 21 to 23. Brain 2 is defeated after
    2 to 5 minutes and starts again: defeat screens read 2:02 and about 1:52 (seed 21) and 4:35 (seed 23). The
    longest battle lasted about 180, 310 and 300 s, taken from the body's record of when play began again, to
    within 20 s. The scores above hold if the longest battle counts. The contest's file does not say which counts.
  - Together about 0.79 game points, which is 0.049 on the board. **The submission scored 0.041, which is 0.66.**
- **So the sample games alone can account for the whole score, and the twelve hidden public games paid brain 2
  little or nothing.** That is the reading the numbers support best. It is not shown: the sample games may have
  paid less on Kaggle than here, and then the hidden ones paid something.
  - It fits one participant's figure: his agent with no model got 0.004 from the twelve hidden games together
    ([notebook](https://www.kaggle.com/code/dariushafshar/gga-cpu-only-0-196-public-lb-sample-games-alone)).
  - It does not fit the pack's building games, which paid brain 2 a mean of 0.046 here (0, 0, 0.172, 0.085, 0.016
    and 0; one run of 4 minutes each, references guessed by the pack's author). Twelve games at that rate would
    add 0.03 to the board. Either Kaggle's hidden games are harder for it, or their references are.
  - On the private board, which has no sample games, brain 2 would then score close to nothing.
- **Why the guess before the submission (about 0.10) was wrong:** it took the hidden games to be worth what the
  sample games are worth here, and it left Cavebots out.
- **The machine's speed, by other people's measure.** One participant's notebook (section 2, version 27) timed
  the sample games on Kaggle's machines, in game seconds per second of the clock:

  | Machine | CPUs | Sessions | Off Line | Asteroid Capitalist | Blarglike | Cavebots |
  |---|---|---|---|---|---|---|
  | No accelerator, as ours was sent | 4 | 5 | 1.00 | 0.40 to 0.59 | 0.36 to 0.51 | 0.41 to 0.61 |
  | GPU RTX Pro 6000 | 46 | 1 | 1.00 | 1.00 | 1.00 | 1.00 |

  - Four of the five rows on the first machine are 60 game seconds with an agent that does nothing, and the row
    on the second is 30. His scripts for the sample games scored 0.198 from the first machine and 0.254 from the
    second, one pair. He calls the clock "the candidate reason" and says the scoring machine "is not visible".
  - The contest's harness agrees as far as it goes: the browser draws in software on the CPU, and a game gets a
    fixed slice of the clock (`gga/browser.py`, `gga/game.py`). Here a 10-minute game gets 840 s. If Kaggle gives
    the same, a game at 0.45 gets about 370 of its 600 seconds. What Kaggle gives is not visible.
  - For slowness in our own run: it took between 6.5 and 8.25 hours. 32 games at full speed need about 5.6, and
    32 full slices about 7.5.
- **What a slow machine cost brain 2: about 0.002 on the board, if that.**
  - The body counts game time, not the clock: every wait in `gga_agent/body.py` is measured in `obs.elapsed_s`,
    which the contest defines as game seconds. At half speed it plays the same game, and less of it.
  - Asteroid Capitalist had 91% of its final score by 300 s (the six runs above). Off Line runs at full speed on
    both machines. Blarglike pays nothing either way.
  - Cavebots: the longest battle begins inside the first 370 s in all three runs, so about the same.
- **So brain 2 is not sent again.** From the fast machine it is expected to score about the same, and a
  difference under about 0.06 could not be told from the spread between repeats, which is unmeasured for this
  agent. That is Claude's advice against Claude's own first advice. The decision is Owen's and is not made.
- **Later versions go from the GPU RTX Pro 6000 machine** ([steps](submitting.md)). Claude's default, not yet
  put to Owen. A brain with a model needs it in any case, and scores from one machine can be compared. The cost:
  the same participant's notebook says saving a version there counts against the week's GPU allowance. Whether
  the scored run of 6 to 8 hours counts too is not known, and it would limit how often brain 4 can be sent.
- **Also read on the forum,** all of it participants' word:
  - Agents with a large model on a GPU and no scripts for the sample games: 0.102, 0.115, 0.13 to 0.15, about
    0.16 on average with one draw at 0.196, and 0.195 ([topic](https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/772997)).
    That is the measure of what brain 4 has to reach on games it has not seen.
  - Repeats of one notebook with a model: 0.319 and 0.389; 0.395, 0.367 and 0.332. With scripts only: 0.002 apart.
  - A team that added a detector for game over with a restart, one that asks a model, fell from about 0.36 to
    0.227 and 0.219. Simple reflexes on the picture that overrode the model cost them 0.06
    ([topic](https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/766295)). Both are close to work planned here.
  - The board: 0.041 is place 3,574 of about 3,900. About fifty teams sit between 0.037 and 0.043.
- **Seen on the way, in Cavebots:** at 281 s of seed 23 the body called a real defeat a false alarm ("still
  playing"). Play went on because a click of the brain's happened to press OK. And the picture is often far from
  the base, over empty rock.
- **What the review changed** (a reviewer that had not written the entry, from the files and the pages):
  - "The body counts wall time" was wrong, and the worry built on it is withdrawn.
  - "It settles that the games are drawn on the notebook's own machine" said more than the source. Now above as
    the participant's own caution.
  - "It had about half the game" was not shown. Now the slice, with its "if".
  - The advice to send brain 2 again was not supported by our own records. Checking that led to the Cavebots
    videos and to the table above.
  - That the GPU allowance "was not looked up" was untrue in part: the cited notebook says it.
- **Not checked:** the participant's timing was not repeated. His "GGA Game Clock" notebook was not opened. Which
  battle counts in Cavebots. The corrected entry has not been reviewed again.

## 2026-12-28: The first submission scored 0.041 on the public board

Brain 2 from commit `0dcb24a`, no model (D35). Kaggle shows the run as "Succeeded" with a public score of 0.041.
Read at about 21:10; at 19:30, six and a half hours after it was sent, it was still running.

- **Against what was written before it** (two entries further down): expected about 0.10, between 0.05 and 0.15.
  Wrong: it is under the range. It is above 0.03, the line under which the number was to be taken as a fault, so by
  that rule it stands as weak play. It is close to that line.
- **Why the guess was too high,** as far as one number can say: it took the unknown games to be worth about what
  the sample games are worth here. 0.041 is 0.66 points over 16 games. The three sample games with a reader gave
  0.35 together here. If they gave that on Kaggle too, the other 13 games gave 0.30 together, or 0.023 each. Whether
  they did is not known: Kaggle shows one average, not the games.
- **Not checked:** the log of the scored run on Kaggle, whether it gives values game by game, and whether the games
  ran at full speed there (the open question in the entry on sending it).
- **What follows from rules written earlier:** the go/no-go asks the best later version for 0.05 above this, so
  0.091 ([PLAN.md](../PLAN.md)). One participant reported 0.02 for an entry with no model.
- **One score, one run.** The same notebook sent again typically moves by 0.001 to 0.01 (the contest's Data page).

## 2026-12-28: Where the saved runs lose time: less in menus than in play that is none

**From the records of runs already made. No game was played.** Owen chose getting out of menus and game overs as
the next work, so the saved runs were read first for where time is lost. Every run of 2 minutes or more that ended
"ok" was used: the four sample games (brains 2, 3 and 4; up to 12 runs a game and brain, 2 and 10 minutes) and the
six building games of the pack (1 to 5 runs of 4 minutes). Counted by a helper with a script of its own, and not
recounted, except for the lines marked "looked at" below. The sample-game averages mix versions of the body.

| Game | Brain | Runs | Decisions spent starting | Stops in 10 min | Until play again, median and longest | Play in which the score stood still for 60 s |
|---|---|---|---|---|---|---|
| Asteroid Capitalist | 2 | 9 | 2% | 7 | 0.8 s, 5 s | 0% |
| Blarglike | 2 | 12 | 7% | 29 | 1.6 s, 5 s | 4% |
| Cavebots | 2 | 6 | 2% | 4 | 0.8 s, 7 s | no reader |
| Off Line | 2 | 9 | 9% | 54 | 0.8 s, 7 s | 0% |
| Off Line | 4 | 4 | 15% | 75 | 0.8 s, 6 s | 1% |
| `black_hole_square` | 2 and 4 | 1 and 4 | 1% | 0 | none | 100% |
| `canvas_td` | 2 | 1 | 22% | 23 | 6.4 s, 7 s | 100% |
| `canvas_td` | 4 | 3 | 12% | 8 | 6.4 s, 7 s | 35% |
| `g2048` | 2 | 1 | 4% | 5 | 1.6 s, 2 s | 1% |
| `progress_knight` | 2 | 1 | 3% | 0 | none | 2% |
| `radius_raid` | 2 | 1 | 3% | 3 | 4.8 s, 5 s | 0% |
| `zero_volt_x` | 2 | 1 | 6% | 5 | 5.2 s, 7 s | 100% |

- **Where the body knows it is not playing, little is lost:** 1 to 9% of the decisions in nine of the twelve rows.
  Play is back in a second or two in the sample games and `g2048`, and in 5 to 6 s in three games of the pack
  (corrected after a review, 2026-12-28: this said "a second or two" of all).
- **The larger loss is time the body takes for play.** Four kinds, each seen in one game:
  - **The button is out of reach.** `canvas_td`, brain 2 (looked at): 261 of 1,199 decisions spent starting, and
    all 47 clicks made while starting are at x = 800 of 1,600. The last picture shows the game in the top left
    quarter of the window, about 800 by 560, with "Game over! You scored 0" and a small "Play again" link at about
    (45, 541). The middle of the window is the right edge of the game. Enemies still move, so the screen is never
    still. Our reader says game over for 185 of the 240 s, and for 158 of those the body believed it was playing.
  - **The screen asks for something the body never does.** `black_hole_square` (looked at): the body is "started
    by Space" after 8 decisions and then plays for 1,191 on a page that says "Swipe left to start".
  - **A game over is noticed late.** Off Line, brain 2: about 73% of the time our reader says the game is over
    (405 of 558 s) has passed before the body notices. Space then restarts it every time, 356 times of 356.
  - **False alarms.** Blarglike, brain 2: 109 of 207 stops are a start screen that was none, and they cost 177 of
    the 298 s lost.
- **`zero_volt_x` at 100% is not a menu:** the game runs, and brain 2 has no key to fire with. Brain 4's reading
  mends that (the entry on the owed check, below).
- **What it means for the work:** two kinds of mending. Reach needs no model: find where the game is in the
  window, and click what is drawn when the middle does nothing. Seeing needs one: telling a game over from play
  while things still move, and reading what a screen asks for. The second is the kind of thing that failed review
  three times today when a brain did it on a model's word (D38).
- **Not decided:** which comes first. That is Owen's choice, since the body is shared with brain 2.
- **What it cannot show:** how often each kind happens in the hidden games. Each of the four kinds rests on one
  game, and the pack rows on 1 to 5 runs of 4 minutes. The last column is a rough sign only: in a 2-minute run
  the final minute inflates it.

## 2026-12-28: The comparison on the reserved half is written and not run: Owen's choice

Owen chose this in the evening, with the entry below and its four reviews before him: push what is written, and
do not give the five and a half hours now.

- **Why not now:** with the briefs that were seen left out, the likely line is "no difference shown", and the batch
  cannot show whether the model's reading earns points in a game that is new to it. That needs games nobody here
  has seen, or Kaggle.
- **The entry below stays as it is,** and can be run as it stands in a later window. None of the five games has
  been played, and the fresh texts have not been put to the model.
- **Next:** getting out of menus and game overs, in the body that every brain shares. Owen's review of the saved
  runs had it second in order (D38).
- **Still owed:** 2 minutes on the four sample games with the model server, since what brain 4 writes into its
  record changed today. Its tests pass. No window was asked for that alone.

## 2026-12-28: Brain 4 against brain 2 on the pack's comparison half. Written, not run

**No result yet.** When the runs are done, the result goes above this text, and this text stays as it is.

**Written before the runs,** and before any of the five games has been played here. Owen asked for the prediction
and the rule to be written before a window is given, and after two reviews said "fix first" he chose a redesign over
more patches. The design and the rule are Claude's. No screen of the five games has been seen.

- **Three of the five briefs are not new to brain 4's second stage,** and the fault is Claude's. While the model's
  reading was built, real briefs from the pack went into its test texts, the comparison half among them:
  `canvas_cruiser` word for word into [tests/test_controls.py](../tests/test_controls.py), as the case for the
  rule that lets arrow keys read as starting keys become keys to steer with, and `space_huggers`, `klondike` and
  part of `canvas_cruiser` into [scripts/brief_test.py](../scripts/brief_test.py). The games were not played. The
  first stage, the rest of the mouse, was built before the pack came, so all five are new to it. `elematter` and
  `puttlab` are new to both. The split's own entry says of the briefs "nothing was tuned on that": true when it was
  written, and no longer true for the reading.
- **So there are two questions, and each gets its own test.**
  1. Does brain 4 as it is on main, both stages, reach higher values than brain 2 in games that are new to it?
  2. Does the model's reading hold on texts it was not built with? The five games cannot say: in the two where the
     reading is expected to add keys, the brief was seen.
- **The fresh texts, for the second question.** 40 controls texts in
  [experiments/briefs_fresh.json](briefs_fresh.json), each with the keys a player needs and the keys that are not
  for play. They were written and marked by a model that was shown no code, no test and no brief of ours beyond two
  examples of the form, and none of its markings was changed. `scripts/brief_test.py --texts` puts each text to the
  model as brain 4 does, and counts three things:
  - **Lacking:** the texts in which brain 2's own reading has not every key of play. That needs no model: 16 of 40.
  - **Mended:** of those, the texts in which brain 4 then has every key. A reader who gets every text right mends
    all 16 (checked with a made-up one).
  - **Worse:** the texts in which brain 4 plays a key that is not for play and that brain 2 leaves alone. Only 5 of
    the 40 can show that: in the others no such key is named, brain 2 presses it itself, or it is Escape, which
    brain 4 never adds. A reader who plays every key named is worse in all 5.
  - **The bar:** at least half of the lacking texts mended, so 8 of 16, and at most 1 text worse. (With fewer than
    4 lacking texts nothing would be shown; there are 16.) The set is fresh once: after this it has been seen.
  - **What the bar decides:** met, the reading stays as it is built. Not met, it goes back to building, and a
    version prepared for Kaggle carries the first stage alone. The table of the games does not depend on it.
  - **What it does not test:** the rule fitted to `canvas_cruiser`. One fresh text is of that kind, a snake game
    that names the arrow keys only for starting, and by its marking, left as its writer made it, it counts neither
    way.
- **The runs:** 10 minutes each, as in the contest. New seeds 31, 32 and 33 (salts `cmp-31` to `cmp-33`, agent
  seeds the same). The five games of the comparison half. Brain 2 (`skills`) and brain 4 (`watchers`, with
  `qwen3.5:27b` on the GPU). 30 runs, `cmp_pack`, one game at a time on 8 cores, the two brains one after the
  other, the order swapped on the even seed. About 5 hours 15 minutes, and 21 minutes for every pair played again.
  Brain 4 has not played 10 minutes here before: its longest game was 4.
- **Nothing is done by hand.** After the check that AGENTS.md asks for (2 minutes on the four sample games, about
  10 minutes), one command plays all of it, [scripts/compare_games.sh](../scripts/compare_games.sh):

      scripts/model_server.sh start
      scripts/compare_games.sh cmp_pack 10 "31 32 33" "canvas_cruiser elematter klondike puttlab space_huggers" \
          skills watchers "canvas_cruiser klondike space_huggers"
      scripts/model_server.sh stop

  It marks the fresh texts first and keeps what was printed. Before every pair it asks the model one word, so that
  the model is loaded, and stops everything if no answer comes. It plays again, once, exactly the pairs that the
  table says do not count. Then it prints the table and the rule's line.
- **It is meant to run in one go.** Started again, it plays the pairs that were never begun. A run that was stopped
  inside stays without a result, since the runner refuses a name it has seen, and its pair goes to the second
  playing like any other pair that does not count. A stop inside a second playing loses that seed. No folder is
  removed by hand to mend that, and it does not start while a game is still running.
- **A pair counts only when all of this is shown:** both runs are there and ended "ok", neither ran under 0.85 of
  full speed, and brain 4's record holds a reading of its model that could be used. A run that is missing, cannot
  be read, or holds an answer that could not be read does not count. The usual bar of 0.95 is not asked for: two
  building games ran at 0.91 and 0.92 here, alone on 8 cores. Nor must the two speeds be alike: the brains play one
  after the other on the same cores, so a difference comes from the play, and leaving such pairs out would leave
  out the pairs that differ. A second playing takes the place of the first only where the first did not count. If
  the second does not count either, that seed is left out for that game.
- **The measure:** raw values, game by game. They are never averaged over games, and the scores from 0 to 1 are
  not used: the pack's references are guesses (D37).
- **A run with no value** has not reached the scored part of its game: it is under any number, 0 included. Two
  runs with no value are a tie.
- **What a game says,** with all three seeds counted: "higher" if brain 4's value is above brain 2's on every seed,
  "lower" if it is below on every seed, and otherwise "the same". With fewer counted seeds it says nothing. Any
  margin counts, since the games have no common scale: the table gives the values beside the word.
- **The rule.** With fewer than four games saying anything, nothing is said. Otherwise the first line that applies:
  1. **Higher in at least two games that are new to it, and lower in none:** brain 4 is the next version prepared
     for Kaggle, with the reading or without it as the bar on the fresh texts says. Kaggle then decides
     ([how we compare](README.md)), a system review comes first, and a submission needs Owen's yes.
  2. **Lower in at least two games, and higher in none:** brain 4 is not submitted as it is. The games it lost are
     looked at first.
  3. **Otherwise:** no difference is shown, and brain 2 stays the base. A game in which brain 4 was lower on every
     seed is looked at before anything else is built on brain 4.
- **A game is not new to brain 4** if its brief is one of the three that were seen and brain 4's record says that
  the reading added a key there. "Higher" in such a game does not count towards line 1. It still stands against
  line 2, and "lower" counts wherever it is. Which keys a reading added is in the record of each run, and the table
  prints it.
- **A brain that fails is not put forward.** If any of brain 4's 15 runs is not shown to have ended "ok" after its
  second playing, line 1 is not taken, whatever the games say: it is line 3, and the fault comes first. A run lost
  to a stop is such a run.
- **How often luck passes line 1:** with two equal brains whose values never tie, at most about 1 time in 13
  (0.078: a game says "higher" 1 time in 8 and "lower" 1 time in 8). With two games not new, as predicted below,
  about 1 time in 35. If then one game that is new is truly higher, a second joins it by luck about 1 time in 6,
  with none lower: two games is a low bar, and the result says how many there were.
- **Reported with the result, whatever the line** (D9): the share of decisions made in play, for each brain and
  game, the keys each reading added, errors and speeds. A reviewer who did not write this recounts the table from
  the run files before the result is relied on.
- **The marking** is [scripts/compare_table.py](../scripts/compare_table.py) with `--games`, called by the command
  above. Mistakes planted one at a time, all caught: 62 of 62 in the table script, 24 of 24 in the marking of the
  fresh texts, 17 of 17 in the batch script, 3 of 3 in what brain 4 records. Getting there took nine test cases
  added for mistakes that first got through. The batch script was played from end to end by
  `tests/test_compare_games.py`, with a made-up player and a made-up model server.
- **Four reviews before any run,** each from the files alone, each "fix first".
  - **The first** (a fresh reviewer): a run of brain 4 with no reading counted as brain 4, a run with no value was a
    gap and not a result, a brain that failed could still have line 1.
  - **The second** (a fresh reviewer on a stronger model, asked for by Owen) found the seen briefs, and that pairs
    played again could replace pairs that had counted, with the grouping chosen after the numbers were seen. It
    found that nothing loaded the model before each seed though the entry said so, and that the table did not name
    the pairs that do not count.
  - **The third** (brought by Owen) found that a second playing with no result did not stop line 1, and that an
    answer of the model that could not be read was recorded as a reading.
  - **The fourth** (a fresh reviewer, after the redesign) found the marking to agree with the rule clause by
    clause, and the figures right. It found that a batch started again does not mend a run stopped inside, though
    the entry said so; that "at most 2 worse" allowed 2 of the only 5 texts that can show it; that the fresh texts
    do not test the rule fitted to `canvas_cruiser`, so that meeting the bar should not let that game count; that a
    gate on the difference in speed could leave out the very pairs in which the brains differ; and that a seed
    outside the three named ones would have been counted.
  - **What changed.** A pair now counts by what is shown, where before it counted unless a check caught it. The
    batch and its second playings are one script. A game whose brief was seen, and to which the reading adds a
    key, never counts towards line 1, and the bar on the fresh texts decides only what it tests. Taken out, not
    mended: a third arm, brain 4 without its model, which had no rule for its own runs; the gate on the difference
    in speed; and the promise that a stopped batch can be taken up without loss. A pair with no value on either
    side is a tie, where the first version left it out.
  - **Left as it is:** any margin counts, and two games carry line 1.
- **Prediction** (Claude, from the briefs and the model's earlier readings of them alone):
  - **The fresh texts:** the bar is met. Brain 4 has every key in 10 or more of the 16 lacking texts, and is worse
    in none.
  - **The games:** line 3. Brain 4 is higher in one game, `canvas_cruiser`, which does not count towards line 1.
  - `canvas_cruiser`: higher. Brain 2 reads the arrow keys there only as ways to start, so it has no key to drive
    with, and the model's reading gives it the arrows. Brain 2 at its lowest value on every seed. The doubt: both
    brains press Escape in play, which the brief says pauses. This is the brief the reading was fitted to.
  - `space_huggers`: the same. Brain 2 already shoots with the left button. Z, X and C add a roll and a grenade,
    and more keys mean more rounds before the library settles on its best.
  - `klondike` and `puttlab`: the same by the rule, with brain 4 above brain 2 on one or two seeds of each. Both
    ask for a drag, which only brain 4 makes, but its drags go from one drawn thing to another, so few will be a
    legal move or begin on the ball. Brain 2 at 0 or with no value on every seed of `puttlab`.
  - `elematter`: the same. Its brief names only clicks and the reading adds no key, so brain 4 plays it as brain 2
    does until a late tick parts the two games.
  - The reading adds a key in `canvas_cruiser` and `space_huggers`, and in no other game.
  - No pair has to be played again.
  - Line 1 would be a surprise now: it takes two of `klondike`, `puttlab` and `elematter` going brain 4's way on
    all three seeds.
- **What it cannot show:**
  - **Whether the reading earns points in a game that is new to it.** Both games where it is expected to add keys
    have briefs it was built with. The fresh texts can show that it reads well, not that reading well scores. That
    needs games nobody here has seen, or Kaggle.
  - **Anything sure about the hidden games.** These are five games picked by one participant, with briefs from the
    pack and not from the organisers, and the fresh texts are a model's idea of what developers write.
  - **Small differences.** Three seeds a game: a brain that is far ahead on two seeds of three counts as "the
    same", and one that is a hair ahead on all three as "higher".
  - The model here is not the one a submission would carry, and this machine is not Kaggle's. The public agent
    that D37 wants as a yardstick is not in it.
- **Not run yet:** the 2 minutes on the four sample games, owed since what brain 4 writes into its record changed
  today. The batch script's first real game and its first real question to the model come with the window: until
  then it has only met made-up ones.

## 2026-12-28: The owed check, on the code as it is: the four sample games play as before, and the reading arrives

**For building, not a comparison.** Owen gave about 15 minutes of the machine for this (18:37 to 18:51, the model
server started and stopped inside it). Brain 4 as committed, one run each, default seed, one game at a time on 8
cores, the 27B model on the GPU. Raw values.

| Game | Minutes | Raw | Speed | The reading arrived | Keys it added |
|---|---|---|---|---|---|
| Off Line | 2 | 53 | 1.00 | 11.6 s into play (decision 67, play from 9) | none |
| Blarglike | 2 | 2 | 0.96 | first decision of play | none |
| Asteroid Capitalist | 2 | 1,180 | 1.00 | first decision of play | none |
| Cavebots | 2 | no value | 0.94 | first decision of play | none (corrected, see below) |
| Zero Volt X (building half) | 4 | 1,105 | 0.99 | first decision of play | Z, W, Q, A, D, S |

- **The check AGENTS.md asks for is done for the code as it is.** No errors, no action refused, and `heard` is in
  every game's `steps.jsonl`. The four sample values are the ones every version of this stage gave today.
- **Zero Volt X gives 1,105 again,** the value of the run before the last small fixes, where brain 2 has 0. Still
  one run on one seed, on a game used for building: it says the stage does what it was built for, and ranks nothing.
- **In Off Line the reading came late.** It was the first game after the server started, so the model was probably
  still loading (not checked). Brain 4 played as brain 2 until then, which is what it is meant to do with no answer.
  On Kaggle the first game would meet the same wait unless the model is loaded before play.
- **Corrected the same evening:** the table first said the reading added Q, W, E and R in Cavebots. It added
  none: brain 2 reads those four keys from that brief itself. The mistake was Claude's, who listed the model's
  whole key list as what it added. It was found by a review Owen brought, which also counted the decisions (its count, not recounted here): in
  the four sample games all 2,396 are the ones brain 4's first stage makes. So the sample games show that the stage
  does no harm there, and nothing of what it adds.
- **Not run:** the other five building games with the final code, `scripts/brief_test.py` after the last fixes, and
  the comparison on the reserved half, which is still unplayed.

## 2026-12-28: Cut twice more: the rule for the mouse fails review too, and the keys alone remain

**For building, not a comparison.** Each review of the redesign (the entry below) was answered by taking out what it
showed to be unsafe, not by patching it. One run of 4 minutes a game, default seed, one at a time on 8 cores, the 27B
model on the GPU. Raw values. No errors.

| What the model's word does | Review, from the files alone | Where it is |
|---|---|---|
| Adds keys, puts the mouse down, makes the input a screen asks for | fix first | branch `brain4-stage2-draft`, commit `064abe4` |
| Adds keys, puts the mouse down | fix first | the same branch, commit `28c2195` |
| Adds keys | fix first, for two small faults in how keys are added; then, by another reviewer, ready to merge | main |

**The version with the mouse rule** (`pack_brief_watchers_20261228`, `samples_brief_watchers_20261228`):

| Building game | Brain 2, first look | With the mouse rule | From the record of the run |
|---|---|---|---|
| `zero_volt_x` | 0 | 695 | Six keys added. The mouse was put down at decision 125 of 1,199, after the reading of the brief and three answers about screens of play |
| `canvas_td` | 0 | 0 | Keys 1 to 4 added. No click on a map any more, so no game began, as for brain 2 |
| `black_hole_square` | 0 | 0 | Nothing added |
| `g2048` | 1,376 | 1,376 | Nothing added |
| `radius_raid` | 645 | 645 | Nothing added |
| `progress_knight` | 34 | 34 | Nothing added. Speed 0.91: not a measurement |

- **Sample games, 2 minutes each:** `asteroid_capitalist` 1,180, `off_line` 53, `blarglike` 2, `cavebots` no value
  (speed 0.95). The same four values as in the redesign's run. In none of them was the mouse in question, so the model
  was shown no screen.
- **In all ten games the reading of the brief came in at the first decision of play,** so the library never began
  afresh in the middle of a game.
- **Its review: "fix first".** That nothing of brain 2's is lost in the list of keys held again. What did not hold
  was the rule for the mouse:
  - When the mouse is put down the library begins afresh and at first only watches. The key and the button of its last
    move stay held meanwhile, for up to 3 s. (The finding Claude had wrongly set aside in the review before.)
  - With the mouse down, a page that needs a click and whose background moves can stop the rest of the game.
  - The two kinds of evidence are one model reading the same controls text twice.

**The keys alone** (`pack_keys_watchers_20261228`): `zero_volt_x` 1,105, with the mouse in hand all game.

- **So the mouse rule did not make that score.** Four single runs of four versions gave 1,090, 1,015, 695 and 1,105;
  what they share is the six keys that brain 2's reading does not find.
- **Its review: "fix first", for two faults in how keys are added,** both checked with the reviewer's own texts and real:
  - Direction keys ended up among the other keys: "Press W, A, S or D to move" gave WASD to move with and three of
    them again as other keys, and "WASD or arrow keys move", with WASD listed as other keys, added WASD beside the
    arrows, which is worse than brain 2.
  - A key's name inside a longer word named it: "spaceship", "center", "table", "100", "ship's".
  - Fixed: keys to move with are not other keys as well, WASD named as a set beside the arrows is left out wherever
    the model lists it, and a name counts only as a word of its own. 40,000 random texts and answers: no key lost,
    none added that the rules bar.
  - **Known and kept, and it rests on the model alone:** a key that the text names, that is not for play, and that
    the model lists as a key of play without also listing it to avoid, is played for the whole game. With
    "Arrow keys: move. Z: fire. R: restart." and a model that lists R as a key of play, brain 4 presses R all game and
    brain 2 never does. Measured on the 37 marked texts: brain 2's own reading plays a key that is not for play in 7,
    the model lists one in 1, and in none does brain 4 play one that brain 2 does not. That is 37 texts and one model.
  - Also from that review, not changed: the body tries keys on a still screen from brain 2's reading only, so it
    does not know the added ones. More keys mean more rounds before the library repeats its best one.
- **A second review of the keys alone, by a reviewer who had seen none of it: "ready to merge",** with findings it
  rated low. It showed that the limit above was worded too kindly (corrected here and in D38), and named mistakes
  that no test would catch. Changed after it: "left-click" names no arrow key; W, A, S, D spelled out beside the
  arrows is a second set too; a release is sent only when something is still held, since the body takes any input
  for a move; test cases added for each mistake it named.
- **A short third check, of those changes alone, found one of them wrong.** A rule that "left-click" names no arrow
  key lost the Right key in "Up, Down, Left and Right buttons to move": the fault of the word lists again, in a
  patch for a small thing. The rule was taken out, not mended. What it was for stays as it was: a model that answers
  "left" for the left mouse button adds one arrow key that does nothing. The other changes it found sound, and in
  300,000 random texts and answers of its own no key was lost and none added that the rules bar.
- **Tests:** `test_controls`, `test_watchers` (about 20 s) and `test_thinker` passed. 46 mistakes planted, one at a
  time, in the final code: 46 caught. Getting there took four checks added and two rules that no test could see
  taken out.
- **Not run again after the last fixes:** any game, and `scripts/brief_test.py` (28 of 37 texts right for brain 4's
  keys against 23 for brain 2, measured before them). The window was over. The 2 minutes on the four sample games
  were played with the version that had the mouse rule; there the two versions do the same. **The check that
  AGENTS.md asks for after a change to brain 4 is therefore owed for the code as it now is,** in the next window.
- **Not run at all:** the comparison on the reserved half, which is still unplayed.
- **The window Owen gave (until 18:00):** games from 16:24 to 17:47, the model server from 16:13 to 17:48, when it
  was stopped.

## 2026-12-28: The redesign, with the model reading the brief: the reading holds in review, acting on a screen does not

**For building, not a comparison.** Owen chose the redesign (D38). The same afternoon, the same way of playing: one
run of 4 minutes a game, default seed, one at a time on 8 cores, the 27B model on the GPU
(`pack_style3_watchers_20261228`, then 2 minutes on the four sample games, `samples_style3_watchers_20261228`).
The code is on the local branch `brain4-stage2-draft` (commit `064abe4`). Raw values. No errors.

| Building game | Brain 2, first look | First draft | Redesign | What the redesign did, from the record of the run |
|---|---|---|---|---|
| `zero_volt_x` | 0 | 1,090 | 1,015 | The model read the brief: arrows, six more keys, the mouse only for focus. After three answers of "keys" from play the mouse was put down. 4 keys pressed that the screen asked for in words |
| `canvas_td` | 0 | 268 | 62 | 15 clicks to start, on menus. Speed 0.91: not a measurement |
| `black_hole_square` | 0 | 0 | 0 | Nothing done on the model's word: it read "Swipe left to start" but the start was not made. Why (the screen moved, or two answers did not agree) was not looked into |
| `g2048` | 1,376 | 1,376 | 1,376 | Nothing done on the model's word |
| `radius_raid` | 645 | 645 | 795 | Nothing done on the model's word, and the reading added no key. The same actions as in the first draft's run for 797 of 1,199 decisions; then the game went another way (one reply came late). So a game that is not turn-based can differ by this much between two runs of the same play |
| `progress_knight` | 34 | 30 | 29 | Nothing done on the model's word. Speed 0.91: not a measurement |

- **Three single runs of `canvas_td` gave 43, 268 and 62.** One run a game does not tell versions apart.
- **Sample games, 2 minutes each:** `asteroid_capitalist` 1,180, `off_line` 53, `blarglike` 2 (speed 0.93), `cavebots`
  no value (speed 0.94). In `cavebots` 12 clicks were made in play on words that are a tooltip, not an instruction
  ("Order: move here").
- **Reading the brief, with the question the brain sends** (`scripts/brief_test.py`, 37 made-up texts, one answer each):

  | Keys alone | Right | A key of play missing | A key not for play played |
  |---|---|---|---|
  | Brain 2's reading | 23 | 10 | 7 |
  | Brain 4: brain 2's reading and what the model adds | 28 | 2 | 7, none that brain 2 does not also play |

  The model's own answer was wholly right, mouse included, in 33 of the 37. It called the mouse focus-only in two
  texts where it plays, so that answer alone must never put the mouse down. A first wording of the question made it
  give arrow keys for a text that names only WASD (32 of 37); the wording was changed and the brain now takes arrow
  keys only if the text names them.
- **Tests:** `test_controls`, `test_thinker`, `test_watchers` passed. 13 mistakes planted, one at a time: 12 caught, and
  a case was added that catches the thirteenth.
- **Review from the files alone, by a reviewer who had seen none of it: "fix first".**
  - **Holds:** brain 2 is unchanged. The reading of the brief takes nothing away and adds no key to avoid, in 40,000
    random texts. Old answers do not reach a new game or round.
  - **Does not hold: that nothing is done in a running game that restarts or pauses it.** A screen that the model
    keeps calling "over" is restarted every few seconds, because a game where little moves, or one that waits for
    the player, looks like a page that stands. A restart made on the model's word is written into the library's
    record of the round and played again in later rounds. A starting key is tapped twice. A pause or restart key that
    neither reading of the brief names is pressed if the model calls it a move of play.
  - **Smaller, each checked in the code and real:** a glyph such as an arrow sign, given back by the model, became
    a key the contest refuses. The mouse could be put down with only a mute key left. A question the server answers
    slowly was not counted as a failure once the round had ended.
  - **One finding Claude first took to be wrong, and it was right:** that a key and a button stay held when the
    library begins afresh in the middle of play and then only watches. The contest's input code keeps a finished
    program's last state until the next program, for some seconds, and a skip is no program. Claude had read half a
    line of that code. The next review found the same thing again.
- **This is the second design in which acting on the model's word about a screen broke the same promise,** so it was
  not patched again. It is the body that knows when a game has stopped, and the brain is only called while the body
  believes the game runs: an input that starts a game belongs there. That is a change to the body, and Owen's to choose.

## 2026-12-28: Brain 4's second stage on the building half: two zeros now score, and four reviews say "fix first"

**For building, not a comparison.** One run of 4 minutes a game, default seed, one at a time on 8 cores, with the
27B model on the GPU (`pack_style2_watchers_20261228`). The draft is on the local branch `brain4-stage2-draft` (D38),
at its state after the second review. Raw values. No errors.

| Building game | Brain 2, first look | Draft, with the model | What the draft did, from the record of the run |
|---|---|---|---|
| `zero_volt_x` | 0 | 1,090 | The reading of the brief put the mouse down and found the firing keys. All 62 pictures of play were answered "keys". 10 keys pressed that the screen asked for ("Press 3 to balance energy.") |
| `canvas_td` | 0 | 268 | 3 clicks on the model's word, all on the menu: it picked a map. Speed 0.87, under our bar of 0.95: a sign, not a measurement |
| `black_hole_square` | 0 | 0 | 8 swipes got it past the welcome page. 21 clicks on the model's word, 10 of them on a button the model read as an instruction: "Skip". Skipped puzzles do not count |
| `g2048` | 1,376 | 1,376 | Nothing done on the model's word. The same number |
| `radius_raid` | 645 | 645 | One click on the model's word. The same number |
| `progress_knight` | 34 | 30 | Nothing done on the model's word. Speed 0.91, and 0.92 for brain 2: neither is a measurement |

- **One run a game says little.** An earlier state of the draft scored 615 in `zero_volt_x` and 43 in `canvas_td` the
  same afternoon. Whether that is the change between the two states or the spread of a game is not known.
- **That earlier batch's files are gone.** Claude deleted the run's folder by mistake when the name was used again.
  Its three numbers (615, 0 for `black_hole_square`, 43) are from the table printed before.
- **The model kept up:** 73 to 79 answers a game in 240 s, one every 3 s as asked. On 48 saved pictures of ten games,
  asked alone, an answer took 1.3 to 2.3 s. It read the words on the screen right in every picture looked at
  ("Swipe left to start", "Press W multiple times to boost MACHINE GUNS!") and pointed at a map and at a "Play again"
  link in the three pictures where its click was checked by eye.
- **Reviews, from the files alone, before any of this was relied on.** Four, each "fix first". What they found is in
  D38. The fourth, by a reviewer who had seen none of the first three, held that brain 2 is unchanged and that a
  missing model costs nothing, and did not hold the two claims that matter: that the reading of the brief never plays
  worse than brain 2, and that the model's word is safe in a running game.
- **Reading the brief, word lists against the model** (`scripts/brief_test.py`, 37 made-up texts, one answer each):

  | Reader | Wholly right | A key of play missing | A key not for play played | The mouse wrong |
  |---|---|---|---|---|
  | The 27B model, text only | 33 | 2 | 1 | 1 |
  | Brain 2's reading | 22 | 10 | 7 | 3 |
  | The draft's word lists, after the third review | 19 | 5 | 12 | 3 |

  The texts are mostly the reviews' own, picked where word lists fail, so the lower rows are lower than they would be
  on real briefs. The model's four misses: Enter that "sends the next wave" kept out of play, Space lost where it both
  jumps and restarts, D that "deals a new hand" played, and a mouse called focus-only where a card is picked.
- **The 22 real briefs, read by the model** (not marked, read by Claude): right on `zero_volt_x` (the firing keys, the
  mouse only for focus) and on the arrows of one reserved game that brain 2's reading misses. Doubtful: a key that
  starts a game given as a key of play in one of our own games.
- **Tests of the draft, on its branch:** `test_controls`, `test_watchers` (about 20 s) and `test_thinker` passed. Ten
  planted mistakes, one at a time: nine caught, and a check was added that catches the tenth.
- **Not run:** the 2 minutes on the four sample games with the draft, and the comparison on the reserved half, which
  is still unplayed. Nothing here says the draft is better than brain 2 on games it was not built on.
- **Time used of the window Owen gave (until 18:00):** about 40 minutes of games, and the model for about an hour.

## 2026-12-28: A first look at the pack's building half: three of six games at 0, each for want of reading

**For building, not a comparison.** One run of 4 minutes a game, one at a time on 8 cores (`pack_look_skills_20261228`,
`pack_look_watchers_20261228`). The pack works in our runner: `scripts/add_pack_games.py` adds it, and its readers gave
values. No errors. Raw values, since the pack's references are guesses.

| Building game | Brain 2, raw | The pack's "good play" | What the brain spent its decisions on | What the last picture shows |
|---|---|---|---|---|
| `g2048` | 1,376 | 8,000 | explore 95% | not looked at |
| `progress_knight` | 34 | 400 | aim 96% | not looked at. Speed 0.92, under our bar of 0.95 |
| `radius_raid` | 645 | 40,000 | aim 95% | not looked at |
| `zero_volt_x` | 0 | 20,000 | aim 87% | the ship alive, and the game's own words on the screen: "Press W multiple times to boost MACHINE GUNS!" |
| `canvas_td` | 0 | 500 | aim 41%, random 34%, starting 22% | game over, no turret ever bought. The game fills a quarter of the window |
| `black_hole_square` | 0 | 12 | aim 94% | see below |

- **`black_hole_square` with brain 4: 0 as well,** with 137 drags in 1,199 decisions. The last picture is the welcome
  page: "Swipe left for first puzzle!". The drags go from one drawn thing to another or anywhere, so few are a swipe to
  the left, and a swipe to the right goes back.
- **`zero_volt_x` is played as a mouse game,** because its brief begins "Click the game to focus it". It is a keys game.
- **What the three zeros share:** the game says in words what to do next, on the screen or in the brief, and no brain
  reads either. Two of the three put it on the screen, not in the brief: so the model's first job (D37) should take a
  picture with the description, not the description alone. That is Claude's reading of three pictures, not a test.
- **The comparison half was not played.**
- **Time used of the hour Owen gave:** about 45 minutes of games, with the 2-minute check.

## 2026-12-28: Brain 4's 2 minutes on the four sample games: it runs, and in one game it now moves the Core

**A check that it runs, not a result.** One run a game (`check_watchers_20261228`), no errors, speed 0.97 to 1.00.

| Game | Raw | Score | What brain 4 did |
|---|---|---|---|
| Asteroid Capitalist | 1,180 | 0.2049 | no new move in 599 decisions, as its brief names none |
| Off Line | 53 | 0.0679 | the same |
| Blarglike | 2 | 0.0011 | the same |
| Cavebots | not scored | | 195 hovers with a key and 103 right clicks in 599 decisions, none refused |

- **In Cavebots the right clicks do what the brief says:** the last picture shows "Order: move here", and the Core out
  of its tunnel, on open ground with mutants around it. Whether it then lasts longer or shorter is not known: there is
  no reader for this game here. Leaving the tunnel at random may well be worse, which is the case for a model that
  reads what the game is about (D37).
- **Not compared with brain 2:** one run, and three of the four games are played the same by design.

## 2026-12-28: The practice pack is split in two, written before any of its games is played

The pack is `teddybrown414/gga-practice-pack`, version 2 (D37): 14 games with score readers, downloaded today into
`data/gga-practice-pack` (gitignored). Its 132 lines of Python and its reader definitions were read before anything ran:
they copy the harness, link the games and add the readers, and reach no network.

- **Left out of both halves:** `a_dark_room`, `bounce_back`, `pulsegrid`. A participant reports that they score 0 for
  every agent. Not checked here.
- **The rule for the split,** fixed before playing: the other 11 ids in alphabetical order, taken in turn.
  - **Building half** (1st, 3rd, ...): `black_hole_square`, `canvas_td`, `g2048`, `progress_knight`, `radius_raid`,
    `zero_volt_x`. Played as often as wanted, and never used to rank versions.
  - **Comparison half** (2nd, 4th, ...): `canvas_cruiser`, `elematter`, `klondike`, `puttlab`, `space_huggers`. Not played
    until a comparison whose prediction and rule are written here first.
- **Already seen of the comparison half:** the briefs of all 14 games, read when the pack was unpacked. Three of the
  five name a drag or the right button, so brain 4 will differ from brain 2 there. Nothing was tuned on that.
- **Raw values are compared, not scores from 0 to 1:** the pack's human references are rough guesses by its author.
- **The agent gets only the brief,** as for a hidden game: no id, title or genre.

## 2026-12-28: Brain 4's first stage is built: the rest of the mouse (made-up games only)

**A check that it works, not a result.** No real game was played: that needs a time window. The brain is
[watchers.py](../gga_agent/brains/watchers.py) (D36), and the check is [tests/test_watchers.py](../tests/test_watchers.py),
60 made-up seconds a game, one seed.

| Made-up game: a point only for | Brain 2 | Brain 4 |
|---|---|---|
| a right press on the square | 0 | 12 |
| a named key while the pointer rests on the square | 0 | 30 |
| a press on the square, let go well away from it | 0 | 6 |

- **Where the brief names nothing new, brain 4 is brain 2:** the same 300 decisions on each of three made-up games
  (keys only, keys with clicks, clicks only).
- **3,600 actions, all legal** by the contest's own check. No running drag was cut: 90 drags, 84 decisions while one ran.
- **Brain 2's reading of the brief is unchanged:** the old fields come out the same for the 8 briefs of the sample
  games and our own (a helper's count). Two of the 8 get new values: one sample game (right button, hover) and our
  Cargo Sort (right button, drag).
- **Two things found in review and put right** before this entry:
  - The first version made "hover", "dragging" or "the right button" alone count as a mouse game for brain 2 as well.
    Now only brain 4 reads them so.
  - **Aim went half blind.** It tells what moves from three looks within 0.7 s, and the new moves took those looks
    away. In 300 decisions it aimed at the moving speck 26 and 29 times (hover game, drag game). Looking at every
    decision: 84 and 77.
- **Planted mistakes, each caught:** a random number drawn before the shortcut to brain 2's play (the play differed
  from decision 14 and 17), the left button held during a hover (that game's points fell to 0), and Aim's looks left
  out (26 and 29, under the bar of 50). The first two were planted by the helper that wrote the code, on its version.
- **Also run:** `test_controls`, `test_skills` and `test_body`, all passing. Not run: the 2 minutes on the four sample
  games that AGENTS.md asks for after a change to a brain, for want of a time window.
- **Not known:** whether any of it scores more in a real game.

## 2026-12-28: The first submission is sent; no score yet

Brain 2 from commit `0dcb24a`, sent at about 12:55 (MST) as version 1 of a private Kaggle notebook. Kaggle shows it as
running. The score goes above this entry when it comes, in about 6 hours by the contest's own estimate.

- **The saved version ran on Kaggle in 30 s,** before it was submitted: Python 3.13.18, no accelerator, Internet off.
  The check cell passed there (slowest answer 0.01 s), the contest's server loaded the agent and wrote the placeholder.
- **The data is mounted at** `/kaggle/input/competitions/generalist-gaming-agent`. The notebook found it by searching.
- **Read on the contest's pages today,** and not known here before:
  - A failed run still uses up the day's one submission (a participant's report in the staff's topic on the limit).
  - The same notebook submitted again "typically moves by 0.001 to 0.01" where the agent's replies or timing vary
    (Data page). That is smaller than the 0.02 we took from another team's repeats.
  - CPU notebooks are allowed, up to 9 hours.
- **Not known:** whether the games in the scored run are drawn on the notebook's own machine. If they are, a machine
  with no accelerator may have too few cores for full speed: eight were needed here (D22). A low score would be checked for this first.

## 2026-12-28: What is expected of the first submission, written before it

Brain 2 from commit `0dcb24a`, no model (D35). Not submitted yet. The score goes above this entry, and this entry is
not edited afterwards.

- **Expected: about 0.10 on the public board, between 0.05 and 0.15.** Claude's guess, on thin ground:
  - Here it scored 0.24, 0.11 and 0.003 in the three sample games with a reader (average 0.12, six seeds, our own readers).
  - Cavebots is the fourth sample game and has no reader here. It is scored by seconds survived, so it may come out
    well above the others or near nothing.
  - The other 12 public games are unknown. Games that need the goal understood will be near 0, as Blarglike is.
- **Under 0.03 is taken as a fault, not as weak play:** doing nothing scores 0, and an error inside the agent is
  played as "skip". Then the version's log on Kaggle is read before anything is built on the number.
- **Above 0.15** would mean the unknown games suit the three skills better than the sample games do. It would not
  change the plan: the go/no-go asks later brains for 0.05 above this number, whatever it is.
- **Not a comparison:** one score, one run. Repeats of one notebook vary by about 0.02 ([how we compare](README.md)).

## 2026-12-28: The submission notebook plays through the contest's own gateway, on this machine

**A check that it runs, not a result.** Nothing was uploaded. The notebook that [scripts/make_notebook.py](../scripts/make_notebook.py)
writes (D31) was run in IPython as the scored run starts it, and the contest's gateway played games into it over its
real connection ([scripts/play_notebook.py](../scripts/play_notebook.py)).

- **Half a minute each:** brain 2 in Off Line (0.0679) and brain 3 in Asteroid Capitalist (0.0608). 149 replies each, none
  refused, none dropped, no error in the agent. In a first run both brains played Off Line, also clean.
- **Brain 3 had no model to ask here.** Its thread ran inside the contest's server and did no harm. Whether the contest's
  machine allows the same is still open (DECISIONS.md).
- **Not tested:** Kaggle's own packages and folders, a model served there, ten-minute games and many games in a row by
  this path.

## 2026-12-28: Telling the model what the game is about does not make it point at a goal

**Result.** By the rule written below it is line 3 for `qwen3.5:27b` with the description: a target is pointed at in one of the
two games that count (Cargo Sort, not Ice Burrow). No pointing is built on this model (D34). One run each, on 200 new
pictures (`point_test_4_20261228`), in two wordings. Answers: `runs/point_test_4_*.json` (`told` means with the
description, 0 means as saved).

Answers on the thing, of 40, in the point and the box wording. The bar is 32.

| Game | Question | One place for all | 27B told, 640 | 27B told, as saved | 27B, 640 | 27B, as saved | 4B told, 640 | 4B told, as saved |
|---|---|---|---|---|---|---|---|---|
| Rooftop Run | own thing | 48% | 40, 40 | 40, 40 | 40, 40 | 40, 40 | 7, 4 | 38, 33 |
| Ice Burrow | own thing | 10% | 38, 37 | 36, 37 | 34, 37 | 35, 36 | 8, 16 | 16, 24 |
| Ice Burrow | target | 8% | 13, 8 | 16, 10 | 11, 9 | 14, 13 | 1, 2 | 8, 9 |
| Cargo Sort | target | 52% | 39, 40 | 40, 40 | 39, 40 | 40, 40 | 4, 9 | 10, 9 |
| Gem Swap (does not count) | target | 68% | 12, 13 | 12, 10 | 12, 11 | 4, 9 | 9, 6 | 8, 4 |

- **The description changes little.** On the Ice Burrow target it moves the 27B model by 2, -1, 2 and -3 answers of 40.
- **It knows the mole and names it all the same.** Told that the game is about sliding the mole to every berry, it finds the
  mole in 36 to 38 of 40 when asked for its own thing. Asked for the target it still names the mole in 22 to 31 of 40.
- **So the question may be at fault, not only the model.** "One thing that the player should click on or move to next" can be
  read as "the thing to move", and in a game played with keys that is the player. A thought after the run, not tested.
  D30's figures for the 4B model carry the same doubt for Ice Burrow, but not for Cargo Sort.
- **Time and memory:** 855 to 928 ms at the median for the 27B model, with no game running. The card held at most 23.1 GB
  in all, against 3.6 GB at the least, so it takes about 19.5 GB.
- **The 4B model** is on line 3 with the description as well.
- **The prediction:** line 1, wrong. Cargo Sort 95% or more, right. The Ice Burrow target about 85%, wrong: 32 and 40%.
  Gem Swap about 20%, near: 30%. The mole 95% or more in both sizes, wrong for one: 95 and 90%. Rooftop Run, right. The 4B
  model under 40% on the Ice Burrow target and on line 3, right.
- **No third try tonight.** Two tests in a row failed the same bar. A new wording chosen after seeing these answers, tried
  until one passes, would show little. What to do about pointing is left for Owen (D34).
- **Not tested:** another wording, asking for the player first and the goal second, and any real game.

## 2026-12-28: The pointing test with the game's description added. Written, not run

**No result yet.** When the test has run, the result goes above this text, and this text stays as it is.

**Written before the pictures were recorded.** The 27B model aims exactly and mixes up the player and the goal (the entry
below). The contest gives every game a description, hidden games too (`gga_gateway.py`), and the test did not pass it on.
This is the same test with that one thing changed.

- **What changes:** `--describe` puts the game's description before its controls in the question. Nothing else: the same
  questions, wordings, margin and bar. Without the option the question is the old one, word for word (checked in the test).
- **It is a second try at the same bar,** made because the first one failed. So the pictures are new again (`point-4a` to
  `point-4f`, recorded in the same way), and the old question is asked about the same pictures for comparison.
- **Runs:** the 27B model with and without the description, and the 4B model with it, each at 640 and as saved.
- **The rule,** for the 27B model with the description. A game counts as before.
  1. **A target is pointed at in two games that count or more, at both sizes:** the next step for brain 3 may be to give the
     model's point to the Aim skill, tried on the sample games with new seeds, with the description passed on.
  2. **At one size only:** the test is repeated at that size, on new seeds, before anything is built.
  3. **Otherwise:** no pointing is built on this model.
  If fewer than two games count for the target question, nothing is said. The 4B model decides nothing here. If it
  reaches line 1 by itself, it takes the test once more on new seeds.
- **Prediction** (Claude): line 1, narrowly.
  - 27B, target, point wording, both sizes: Cargo Sort 95% or more, Ice Burrow about 85%, Gem Swap about 20%.
  - 27B, own thing: Ice Burrow 95% or more ("the mole" is named in its description), Rooftop Run 95% or more.
  - 4B: Ice Burrow target under 40%, and line 3.
- **What it cannot show:** that a description helps as much in a hidden game. Ours were written by the author of the test,
  and say plainly what to collect. The sample games' own descriptions do name what to go for and what to avoid, in
  the same length. And finding a thing to go for is not yet scoring.

## 2026-12-28: The larger model points exactly in three games of four, but not at the right thing in two: still no pointing

**Result.** By the rule written below it is line 3, for `qwen3.5:27b`: a target is pointed at in one game that counts (Cargo
Sort), and the rule asks for two. No pointing is built on it as it is (D33). One run per model and size on 200 new
pictures (`point_test_3_20261228`), each asked in two wordings. Answers: `runs/point_test_3_27b_640.json`,
`_27b_0.json`, `_4b_640.json`, `_4b_0.json` (0 means as saved).

Answers on the thing, of 40, in the point and the box wording:

| Game | Question | One place for all | 27B, 640 | 27B, as saved | 4B, 640 | 4B, as saved |
|---|---|---|---|---|---|---|
| Rooftop Run | own thing | 38% | 40, 40 | 40, 40 | 2, 1 | 38, 37 |
| Ice Burrow | own thing | 8% | 32, 32 | 32, 33 | 7, 13 | 20, 18 |
| Ice Burrow | target | 18% | 8, 7 | 17, 14 | 3, 0 | 5, 4 |
| Cargo Sort | target | 52% | 40, 40 | 40, 40 | 9, 11 | 8, 11 |
| Gem Swap | target | 60% | 8, 8 | 5, 4 | 5, 6 | 4, 4 |

- **The bar** is 32 of 40. By the script's own older rule the 27B model reaches line 2 at both sizes: its own thing is
  pointed at in both games. The 4B model is on line 3 again, as in D30, on new pictures.
- **Its aim is no longer the problem.** Looked at after the run, so a thing seen and not a thing tested. In Ice Burrow
  the 27B model's answer lies on the mole or on a berry in 155 of 160 at 640 and 157 of 160 as saved. Gem Swap says
  nothing about aim: its gems fill the board, so nearly any answer on the board lies on one.
- **In Ice Burrow it mixes up which thing is which.** Asked for the target in Ice Burrow, it names the mole in 29 and 31 of 40 at 640,
  and in 22 and 24 as saved. Asked for its own thing, it names a berry in 7 or 8 of 40. Nothing in the picture says which of two
  round spots is the player, and the question gives it only the controls. Gem Swap is another failing: it names a gem,
  but seldom one that makes a match.
- **Size of picture:** it matters for the 27B model in one row only, the Ice Burrow target (8 against 17). The loss at
  640 that the 4B model has in Rooftop Run (2 against 38) is there again, and the 27B model does not have it.
- **Time:** a median answer of 846 ms at 640 and 915 ms as saved, against 274 and 296 for the 4B model, with no game
  running. That is inside brain 3's 2 seconds between looks. The memory it needs was not measured.
- **The prediction:** the line, right. As saved, point wording: Cargo Sort 75% said, 100% found. Ice Burrow target 65%
  said, 42% found. Gem Swap 25% said, 12% found. Rooftop Run 90% said, 100% found. The mole 75% said, 80% found.
  "At 640 every row is lower or the same, and Rooftop Run falls the most": wrong, Gem Swap was higher and Rooftop Run
  did not fall. About 1 s at 640: 846 ms.
- **What follows (D33):** the question to try next is telling the model more about the game, not a larger model. The contest
  gives every game a description, and this test does not pass it on.
- **Recounted by a reviewer** with code of its own: every count holds. It asked for the Gem Swap and title wording above.
- **Not tested:** that idea, the sample games, a model asked while a game runs, and anything about Kaggle's machine.

## 2026-12-28: In ten-minute games brain 3 still plays as brain 2: no difference shown

**Result.** By the rule written below it is line 3, with free play under 5% in every counted game: brain 2 stays the base,
and the next work on brain 3 is something else for the model to do, not a fine-tuning of the slices. 42 runs
(`long_20261227`), all ended without errors, all six seeds whole, no run repeated.

| Game (average of six seeds) | Brain 2, raw | Brain 3, raw | Brain 2, score | Brain 3, score | Free play | Seeds played alike to the end |
|---|---|---|---|---|---|---|
| Asteroid Capitalist | 1,373 | 1,400 | 0.2384 | 0.2431 | 0% | 5 of 6 |
| Off Line | 87 | 87 | 0.1112 | 0.1112 | 0% | 6 of 6 |
| Blarglike | 3.5 | 3.8 | 0.0028 | 0.0031 | 0.9% | 5 of 6 |
| All three | | | 0.1175 | 0.1191 | | |

Brain 3 was higher on 2 of 6 seeds, lower on none, the same on 4.

- **Nearly all of the lead (0.0017 before rounding) is not brain 3's choice.** On seed 26 of Asteroid Capitalist (1,290 against 1,130) free
  play never had a turn. One decision of brain 2, at 6 minutes, reached the game one tick late, and the two games went apart
  from there. The delay was the runner's (a slow screenshot), not the brain's. Four decisions came late in the 42 runs, all
  in runs of brain 2. Free play came before a different score once, in Blarglike on seed 25: 4 against 2. It did not score
  those points itself: it played from 68 to 100 s, and the library reached 3 and 4 after 5 and 6 minutes, in a game that had
  gone another way.
- **Why free play hardly ever gets a turn in Blarglike,** the one counted game where the library earns almost nothing:
  - **The model reads the score wrongly there.** 67 of 223 numbers were right, against 1,585 of 1,610 in Off Line and
    1,611 of 1,678 in Asteroid Capitalist. Right means between the lowest and the highest score our reader logged from 5 s before
    the answer to 1 s after it. It keeps naming 49, 47 and 37. Going from 1 to 49 looks like earning.
  - **Most slices are not judged,** because fewer than three numbers were read in them: 25 to 45 numbers came in 10 minutes. The
    reviewer replayed the chooser: 33 of 112 slices were judged, and 17 of those saw a gain, mostly a false one.
- **Cavebots** (three seeds, no reader): free play had one slice on two of them, 5% of the play. The numbers read jump
  between two or more on the screen (17 and 49, 5 and 30). Nobody here can say whether it helped.
- **What ten minutes add to four:** in Asteroid Capitalist brain 2 had 77 to 100% of its final best after 4 minutes, and in
  Off Line 56 to 100%. Off Line spends about 11% of the time at game over.
- **Speed:** 0.98 or better in all counted runs. Cavebots ran at 0.95 to 0.96 alone, one run just under the bar.
- **The prediction:** line 3, right. The averages within 0.01, right. Free play in at least one Cavebots run, right.
  Off Line and Asteroid Capitalist with free play under 5% and averages within 10%, right. Blarglike with free play
  between 5 and 30%, wrong: 0.9%. Both under 0.02 there, right.
- **The marking script changed after the batch had started,** on a reviewer's findings and before any ten-minute result was
  seen: it counts the model's answers, applies the rule itself, and needs all three games for a seed. The rule did not
  change.
- **Recounted by a reviewer** with code of its own: the table, the rule and the counts hold (one reading more in Asteroid
  Capitalist). "Fix first" for the wording of two explanations, corrected here: what free play did on seed 25, and
  how much the rare readings explain.
- **What it does not show:** that a model cannot help. It read the score well in the two games where nothing hung on it, and
  badly in the one where something did. Unseen games were not tried.

## 2026-12-27: The pointing test for a larger model, qwen3.5:27b. Written, not run

**No result yet.** When the test has run, the result goes above this text, and this text stays as it is.

**Written before the model was fetched or the pictures were recorded.** D30 says that a larger model takes the same test,
on new seeds, as saved as well as at 640 pixels, before any pointing is built on it. This is that test.

- **The model:** `qwen3.5:27b` as Ollama ships it (17 GB). The same family as the 4B model that failed, so size is the main thing
  that differs. It is the largest one in that list that fits this card beside the desktop.
- **The test:** [scripts/point_test.py](../scripts/point_test.py), unchanged: the same two questions, two wordings, margin
  and bar of 80%.
- **Pictures:** recorded for this test as the last ones were, on new seeds: `point-3a` to `point-3c` for one minute per
  game, and `point-3a` to `point-3f` for half a minute of Gem Swap. Up to 40 per game and question. A game counts for a
  question by the same two conditions as before (20 pictures or more, and no single place right in more than 60%).
- **Four runs on the same pictures:** both models, each at 640 and as saved. The 4B model runs again so that the two
  are compared on the same pictures. It decides nothing: D30 stands for it.
- **The rule,** for the 27B model:
  1. **A target is pointed at in two games that count or more, at both sizes:** the next step for brain 3 may be to give
     the model's point to the Aim skill, tried on the sample games with new seeds.
  2. **The same at one size only:** the test is repeated at that size, on new seeds, before anything is built.
  3. **Otherwise:** no pointing is built on this model either. The script's own line for "own thing" is reported.
  If fewer than two games count for the target question, nothing is said.
- **Also reported, not part of the rule:** the time an answer takes and the memory it needs. A model that needs longer than
  brain 3's 2 seconds between looks would point at where things were.
- **Prediction** (Claude, no answer of this model seen): line 3, but clearly better than the 4B model.
  - Target, point wording, as saved: Cargo Sort about 75%, Ice Burrow about 65%, Gem Swap about 25%.
  - Own thing, point wording, as saved: Rooftop Run about 90%, Ice Burrow about 75%.
  - At 640 every row is lower or the same, and Rooftop Run falls the most.
  - Speed: a median answer of about 1 s at 640.
- **What it cannot show:** the same as for the last test (below): our own plain games only, one model, one run per size.

## 2026-12-27: Brain 3 against brain 2, ten minutes a game. Written, not run

**No result yet.** When the runs are done, the result goes above this text, and this text stays as it is.

**Written before the runs.** In 2 minutes brain 3 plays as brain 2 does, decision for decision (below). Contest games
last 10 minutes, and free play can only get a turn after a minute that earned nothing. So this asks two things: does
brain 3 ever play differently in 10 minutes, and does it then score more?

- **The runs:** 10 minutes each, new seeds 21 to 26 (salts `cmp-21` to `cmp-26`, agent seeds the same), with the model
  in WSL (D29). Off Line, Asteroid Capitalist and Blarglike on all six seeds. Cavebots on the first three only: it has
  no reader, so it can show free play and faults but never a score. 42 runs: `long_20261227`, played by
  [scripts/compare.sh](../scripts/compare.sh).
- **Two games at once, where the machine keeps up.** Owen allowed 16 cores for this night, two games at once. The
  two brains play the same game and seed side by side, on 8 cores each, and swap cores on even seeds. In a speed check
  before this was written (2 minutes, seeds 90 to 92, brain 3 with its model), Off Line and Asteroid Capitalist ran at
  1.00 side by side. Blarglike ran at 0.93 to 0.94 and Cavebots at 0.92, under the 0.95 bar, so those two are played one
  at a time, where Blarglike ran at 0.99. Cavebots was not timed alone tonight.
- **A slow run,** under 0.95: both brains play that game and seed again, once, after the batch. If one is slow again,
  the seed is left out. With fewer than four whole seeds nothing is said. Cavebots, never counted, is not repeated.
- **The measure:** the average score over the three games with a reader, for each seed.
- **The rule.** The first line that applies:
  1. **Brain 3 is higher on average, and on every seed but at most one:** it becomes the version to put on Kaggle
     after the no-model base.
  2. **Brain 3 is lower on average, and on every seed but at most one:** it is not submitted as it is.
  3. **Otherwise:** no difference is shown, and brain 2 stays the base. If free play also had less than 5% of the play
     in all three games, the score alone gives brain 3 too little to do in games like these, and the next work on it
     is something else for the model to do, not a fine-tuning of the slices.
- **How often luck passes line 1:** with two equal brains and six seeds, at most about 1 time in 9 (7 of 64).
- **Prediction** (Claude, after the speed check, in which free play took 27% of one 2-minute Blarglike run at reduced
  speed, for 2 points against 1): line 3.
  - Off Line and Asteroid Capitalist: free play under 5%, and the two brains within 10% of each other. The library
    earns there all the time.
  - Blarglike: free play between 5 and 30%, both brains under 0.02.
  - Cavebots: free play in at least one of the three runs.
  - The averages differ by less than 0.01.
- **What it cannot show:** anything about unseen games. All three games were used while building the skills, and the case
  brain 3 is made for, a game where the library's pick earns nothing, may not be among them.

## 2026-12-27: The Kaggle rules and overview pages are read: nothing blocks our approach, and submissions are 1 a day

Read in full in a browser (a plain fetch returns only the page title). The points are in the [plan](../PLAN.md).

- **One report we had relied on was wrong:** the limit is 1 submission a day, not 5. The licence, on which two
  reports disagreed, is MIT.
- **Confirmed:** the private board, 16 hidden games, alone decides the ranking. Outside data and pretrained models
  are allowed if free and public, so step 2 of the training plan is met.
- **What 1 a day means:** about 64 submissions are left before 2027-03-01. Each one should be a whole version.
- **Open:** whether a public GitHub repo counts as sharing "on the forums" (DECISIONS.md, open questions).
- **Not checked:** the Data tab, the discussion forum, and the GPU quota.

## 2026-12-27: The small model does not point well enough: it finds the player's own thing roughly, and not what to go for

**Result.** By the rule written below it is line 3, in both wordings and at both sizes: no pointing is built on
`qwen3.5:4b` as it is (D30). One run per size on the 200 pictures, each asked in two wordings. The as-saved run was
made twice and gave the same 400 answers. Answers: `runs/point_test_640.json` and `runs/point_test_full.json`.

Answers on the thing, of 40. In brackets: on it or within 30 pixels of it.

| Game | Question | One place for all | 640, point | 640, box | As saved, point | As saved, box |
|---|---|---|---|---|---|---|
| Rooftop Run | own thing | 40% | 3 (35) | 3 (11) | 33 (40) | 28 (39) |
| Ice Burrow | own thing | 8% | 13 (27) | 20 (28) | 16 (27) | 23 (30) |
| Ice Burrow | target | 10% | 4 (6) | 3 (8) | 7 (13) | 4 (12) |
| Cargo Sort | target | 52% | 10 (26) | 16 (25) | 13 (24) | 12 (25) |
| Gem Swap (does not count) | target | 65% | 5 (10) | 6 (14) | 4 (9) | 2 (6) |

One place given for every picture would be on the thing in 16, 3, 4, 21 and 26 of 40 (the column above), and on it
or within 30 pixels in 27, 10, 7, 33 and 40, in the order of the rows.

- **The rule:** 80% is 32 of 40. One cell reaches it: Rooftop Run as saved, in the point wording, with 33. No target
  row comes near: the best is 16 of 40. So no target is pointed at in any game (not line 1), and its own thing is not
  pointed at in both games (not line 2). Line 3, at 640 and as saved alike, so the clause about repeating the test at
  full size does not apply.
- **It always answered in its format:** of 800 answers none was not understood and none was outside the picture. It
  did not give one place for all: 20 to 40 different places in every cell.
- **Its own thing it finds roughly.** On or within 30 pixels of the mole in 27 to 30 of 40, where one place for all
  would get 10. Of the runner in 35 of 40 at 640 (point wording) and 40 of 40 as saved, where one place for all
  would get 27: the runner is always in the same column, so only the as-saved run shows much there.
- **A target it does not find.**
  - Ice Burrow: asked for a berry, it names the mole in about half of its answers. Its answer was on or within 30
    pixels of the mole in 24 and 22 of 40 at 640 (point, box) and in 20 and 23 as saved, and on the mole in 11, 10,
    10 and 14.
  - Cargo Sort: on a crate in 10 to 16 of 40, where one place for all would be on one in 21. On or near a crate in
    24 to 26, where one place for all would get 33. It does worse than an answer that never looks.
  - Gem Swap: 2 to 6 of 40. Pointing at any gem would get about 11 (a median of 17 of the 64 gems counted).
- **The shrink to 640 cost Rooftop Run nearly everything:** 3 of 40 at 640 against 33 as saved in the point wording,
  and 3 against 28 in the box wording. At 640 the point answers sit beside the runner: of the 36 within 60 pixels each way,
  the middle one is 30 pixels to the right (the middle half between 30 and 32) and 27 above. As saved they sit on
  it. Looked at after the run and not explained, so it is a thing seen, not a thing tested. In the other eight
  cells as saved is better in five and worse in three, by 1 to 4 pictures.
- **Time:** a median answer of 249 ms at 640 and 269 ms as saved.
- **The prediction:** the line was right, most of the numbers were not.
  - Line 3: right.
  - Own thing, point wording at 640: Rooftop Run about 60% said, 8% found. Ice Burrow about 50% said, 32% found.
  - Target, point wording at 640: Cargo Sort about 50% said, 25% found. Ice Burrow about 30% said, 10% found. Gem Swap
    about 30% said, 12% found.
  - "The box wording does worse in at least four of five rows": wrong at 640, the size it was said for. There it
    did better in three (Cargo Sort, Gem Swap, the mole), worse in one and the same in one. As saved it did worse
    in four of five.
  - "On or within 30 pixels in 80% or more": the prediction named no wording. In the point wording it is right for
    Rooftop Run (88%) and wrong for Cargo Sort (65%). In the box wording it is wrong for both (28% and 62%).
  - "As saved no row moves by more than 15 points": wrong. Rooftop Run went from 8% to 82%. The line stayed 3: right.
  - Speed: about 350 ms said, 249 ms found.
- **What follows (D30):** brain 3 keeps to the score. A larger model, or a trained one (D26), takes this same test
  before any pointing is built on it, as saved as well as at 640.
- **Not tested:**
  - The sample games. These are our own plain games, and they rank nothing (D11).
  - Whether a rough point would do, with a skill taking the nearest moving thing to it.
  - Why 640 moves the answers in Rooftop Run and not in Ice Burrow.
  - Any other model, any other wording of the two questions, or thinking switched on.
- **Recounted by a reviewer** from the saved answers, with no model asked: all 20 cells of the table, the line of
  the rule at both sizes, and the counts in the text match. "Fix first" for five sentences, corrected here: Cargo
  Sort's on-or-near count had been set against a stricter count for one place for all, which made the model look
  better than an answer that never looks; "names the mole in more than half" was exactly half in one cell; D30
  gave 640 figures without saying so; and two lines of the prediction's score did not say which wording or size.
  The two answer times were read off the screen and cannot be recounted.

## 2026-12-27: A pointing test for the small model, on our own games. Written, not run

**No result yet.** When the test has run, the result goes above this text, and this text stays as it is.

**Written before the run.** Brain 3's first version uses the model for one thing, the score (D28). "Where to point"
was left out of it, and the reading test could not say whether the model knows where anything is. Our own games can
say: their scripted players see the inner state, so every recorded picture comes with the true places.

- **The test:** [scripts/point_test.py](../scripts/point_test.py) shows `qwen3.5:4b` one picture and the game's
  controls text, and asks it to locate a thing. Two questions:
  - **Its own thing:** "the thing that the player controls". Rooftop Run: the runner. Ice Burrow: the mole.
  - **A target:** "one thing that the player should click on or move to next". Ice Burrow: any berry. Cargo Sort:
    any crate on the belt. Gem Swap: either gem of any swap that lines up three.
- **Two wordings,** each asked about every picture: for a point, and for a box, whose middle is taken. Both are the
  model's own trained way of answering: JSON, on a grid of 0 to 1000 across the picture and down it. Thinking off, at
  most 60 tokens. The picture is shrunk to 640 x 400, as brain 3 sends it.
- **Right** means on the drawn thing, or within 8 pixels of it on the 800 x 500 screen. The picture is a little older
  than the state saved with it, so a thing may be anywhere between where the row before had it and where this row has
  it: the box that counts covers both. A picture is left out when something moved more than 40 pixels between the two
  rows, or appeared or went. Within one recording, the same things in the same places are asked about once. A crate
  counts while 8 pixels or more of it show.
- **Pictures:** new seeds (`point-2a` to `point-2f`), not the ones used while building. Up to 40 per game and
  question, spread evenly over the seeds: 200 in all, each asked in both wordings. The run stops if the count is not
  200: `python scripts/point_test.py qwen3.5:4b runs/point_test_20261227/a ... /f --expect 200 --out ...`.

| Game | Question | Pictures | One place for all would be right in | Counts for the rule |
|---|---|---|---|---|
| Rooftop Run | own thing | 40 | 40% | yes |
| Ice Burrow | own thing | 40 | 8% | yes |
| Ice Burrow | target | 40 | 10% | yes |
| Cargo Sort | target | 40 | 52% | yes |
| Gem Swap | target | 40 | 65% | no: one gem is an end of a good swap in 65% of the pictures |

- **How they were recorded:** one minute per game and seed on three seeds, with the scripted players, one game at a
  time. The players act at every chance, so the two grid games never stand still for two pictures in a row. The
  recorder got `--rest N`: the player does nothing for N decisions after each move (Ice Burrow 3, Gem Swap 8). In
  Cargo Sort the player clears each crate as it enters, so crates would only ever be at the right edge: there nobody
  plays (`--rest 100000`) and the crates cross the whole belt. Gem Swap was recorded for half a minute on six seeds,
  to see more boards. It still does not count: a swap low on the board stays good for a whole round.
- **A game counts for a question** with 20 pictures or more, and only when no single place, given for every picture,
  would be right in more than 60% of them. So the bar below is always 20 points above an answer that never looks.
- **The rule,** at 640 pixels. A thing is pointed at in a game when 80% or more of the answers are right. Each wording
  is judged by itself, and the rule is read from the wording that reaches the lower line; a wording for which
  nothing can be said is passed over. The first line that applies:
  1. **A target is pointed at in two games that count or more:** the next step for brain 3 is to give the model's
     point to the Aim skill, tried on the sample games with new seeds. Our own games never rank versions (D11), so a
     pass here allows the trial and says nothing about its result.
  2. **Otherwise, its own thing is pointed at in both games:** the model finds what the player moves, not what
     matters. No pointing is built: what moves with a key is something `sight.py` already finds without a model.
  3. **Otherwise:** no pointing is built on this model as it is. Pointing waits for a trained model (D26), or for a
     larger one that takes this test first.
  If fewer than two games count for a question the rule needs, nothing is said and the test is recorded again.
- **A second run as saved (800 x 500)** is reported, not part of the rule. If it passes where 640 does not, the test
  is repeated on new seeds at that size before anything is built on it.
- **Also printed, not part of the rule:** the share on or within 30 pixels of a thing, how far a miss is off, how many
  different places the model named, and the time an answer takes.
- **Seen while building,** on the practice seeds (`point-1`, `point-1b`, `point-1c`), before this was written:
  - Two wordings of my own, asking for two bare numbers (in pixels, and on a grid of 0 to 1000): 30 answers, none on
    the thing, and in the grid wording the model often answered in words. They were dropped.
  - The two wordings used here, on 2 pictures per game and question: 6 of 20 answers on a thing (point 4 of 10, box
    2 of 10). Five of the 14 misses were less than 10 pixels outside the box that counts.
- **Prediction** (Claude, after seeing those 20 answers): line 3.
  - Own thing, point wording: Rooftop Run about 60%, Ice Burrow about 50%. Neither reaches 80%.
  - Target, point wording: Cargo Sort about 50%, Ice Burrow about 30%. Gem Swap about 30%, which is what pointing at
    any gem would get (a median of 18 of the 64 gems counted in the practice pictures).
  - The box wording does worse than the point wording in at least four of the five rows.
  - On or within 30 pixels: 80% or more in Rooftop Run and in Cargo Sort. The model knows roughly where, not exactly.
  - As saved: no row moves by more than 15 points, and the line stays 3.
  - Speed: a median answer of about 350 ms at 640.
- **What it cannot show:**
  - Whether the model points as well in a game it has not seen. Ours are flat shapes on a plain ground; the sample
    games have drawn art and clutter. A pass here is not a pass there, and a fail here is likely a fail there.
  - Whether a rough point is enough. A skill could take the nearest moving thing to the model's point; that is not
    tried here.
  - Whether it picks the right thing among several. In Cargo Sort and Ice Burrow any crate or berry counts, and in
    Gem Swap one end of a swap is asked for, not the pair.
  - Anything about a menu or a button: only pictures of play are asked about.
  - One model, one run per size, at temperature 0.
- **Reviewed before the run,** from the files alone, by a reviewer that asked no model: "Fix first". Fixed before
  anything was asked:
  - All 40 Cargo Sort pictures came from one seed. With nobody playing, its crates are in the same places on every
    seed, and pictures with the same places were asked about once. Now that holds within one recording only.
  - "The wording that does better" could be read two ways. It is the lower line, and the script prints it.
  - A crate showing only in part was drawn but did not count, so a right answer could be marked wrong.
  - The best single place was searched on a grid of 10 pixels, which could miss it. It is now found exactly.
  - This entry said three practice misses were under 10 pixels. There were five.
  - The reviewer checked the true places of all four games against their drawing code and against the pictures.
- **Planted mistakes:** 44 in the script, one at a time. [tests/test_point_test.py](../tests/test_point_test.py)
  fails on every one: 39 by a failed check, 5 by a crash that follows from the mistake.

## 2026-12-27: Brain 3 plays the four sample games: it runs, and in 2 minutes it is brain 2, decision for decision

**A check that it runs, not a comparison.** No prediction was written, the seeds are the default ones and there is one
run per game. The scores are not results. 2 minutes each, one game at a time on 8 cores, with the model in WSL (D29):
`thinker_first_20261227`.

| Game | Raw | Speed | Numbers read | Within our reader's range | Same decisions as the skill library |
|---|---|---|---|---|---|
| Asteroid Capitalist | 1,180 | 1.00 | 56, one per 2.1 s | 49 of 56 | 599 of 599 |
| Blarglike | 2 | 0.88 | 11, one per 9.8 s | 4 of 11 | 599 of 599 |
| Cavebots | no reader | 0.91 | 19, one per 6.2 s | nothing to set them against | 599 of 599 |
| Off Line | 53 | 1.00 | 47, one per 2.2 s | 46 of 47 | 599 of 599 |

- **It ran:** no errors, no refused actions, in any game.
- **It played as brain 2 does.** Every decision is the one the skill library made in its last run on this body
  (`hold_restart_20261227`), in all four games. Free play never got a turn: two games were earning all the time, and
  in the other two see below. So this shows that brain 3 does no harm in 2 minutes, and nothing about whether it helps.
- **The thread beside the play held nothing up.** The agent answered in 1 to 9 ms at the median and 103 ms at the
  longest, against about 130 ms to make the next decision point.
- **What the model read:**
  - **Off Line and Asteroid Capitalist: as in the reading test.** In Asteroid Capitalist six of the seven misses are
    "50" at a score of 0 (the "$"), and one is 634 for 630.
  - **Blarglike: no use.** A number came once in 10 s, and 7 of 11 were not the score: 44, 23, 17, 49 and 50 are other
    numbers on its top line, or misreadings. Read as they came, they look like a score that rises, so the library
    would never be found dry there. That is the case "a number that is not the score" in D28: nothing is dropped.
  - **Cavebots:** it read 21, 2, 3, 11, 16, 18, then 19 to 21 for the last 40 s. Whether that is a score nobody here
    can say: there is no reader, and no frame was looked at.
- **Speed, not explained, and not the model's doing:** Blarglike at 0.88 and Cavebots at 0.91 are under the 0.95 bar.
  Three more runs of Blarglike in the same hour: 0.83 with the model server kept to other cores, 0.85 with brain 3 and
  no server to answer, and 0.84 with the plain skill library. Earlier today the library ran it at 0.97 and 0.99. So
  the machine was slower in this hour, with or without a model. WSL had restarted minutes before, and other programs
  held 9 to 15 GB of the card. **Nothing from this hour should be used where speed matters.**
- **The model in WSL gives the answers it gave in Windows:** on the 95 frames of the reading test, at 640, not one
  differs (`runs/read_test_640_wsl.json`). Median 232 ms a look, against 126 ms in Windows.
- **Not shown:** free play in a real game, a 10-minute game, and whether brain 3 ever scores differently from brain 2.
  For that, a comparison with a prediction, on new seeds.
- **Not tested:** the download step of [scripts/model_server.sh](../scripts/model_server.sh) as it stands in the repo
  (it was run from an earlier draft). Its start, stop and "already installed" paths were run.

## 2026-12-27: Brain 3, a first version: built and tested on made-up games. It has not played a real game

**Not a result.** No score, no comparison, no prediction. This records what was built (D28) and what was checked.

- **What it is:** the skill library, plus a small vision model that is asked for the score every 2 s, beside the play.
  When the library's own pick earns nothing for a minute of play, plain free play gets 30 s, keeps the game while it
  earns, and gives the library a slice every two minutes to show whether it now earns as much
  ([gga_agent/brains/thinker.py](../gga_agent/brains/thinker.py)).
- **Why it has not played a real game:** the games run in WSL and the model server in Windows. From WSL, 127.0.0.1
  refuses and the Windows address times out. Where the model should run is Owen's call (open, in DECISIONS.md).
  *Added later the same day: settled by D29, and it then played. See the entry above.*

**Checks,** all in [tests/test_thinker.py](../tests/test_thinker.py): about 100 s on one core, no browser, no GPU.

- **Without a model, and with a score that keeps climbing:** the same decisions as the skill library, one for one, in
  three made-up games (turn-based, mouse with a menu, short rounds with keys), 150 s each.
- **A score that never moves:** free play gets 20 to 21% of the first 5 minutes in each of the three, and 15% of 10
  minutes by the chooser alone. Each fruitless turn makes the next one come later.
- **Free play that earns where the library earns nothing** keeps at least three quarters of the rest, in turns of four
  slices, with one for the library between them. **A library that then earns more** takes the game back at its first
  slice and keeps it.
- **What must not count as earning:** one misreading; a number that comes and goes; a rise from just before a change
  of way; ten minutes of menu between two decisions.
- **One agent, game after game:** a second game is played exactly as a first game would be, after a game in which
  free play had failed.
- **The model's side, against a made-up server:** the question is the wording that was measured, the picture is
  shrunk to 640, asking returns in under 0.1 s, one question is out at a time, an answer or a failure that arrives
  after its game is dropped, a broken answer does not block the next question, and after three failures none is asked
  for a while. With no server at all nothing is answered and nothing crashes.
- **Planted mistakes, 23 in the final code, all caught.** 22 at once. One was not: a fall in the score counted as a
  loss. It turned out to change the outcome only when a new round passes the old round's score within one look, and
  a check for that case was added.
- **Earlier, before the review:** of 14 planted mistakes two were not caught: readings carried into the next game, and
  the library's view not reset after free play. Both tests were too weak and were replaced.

**The list in AGENTS.md:**

- **Look at the run:** not possible yet. No real game was played.
- **Every threshold, tripped:** in D28, each with its cost.
- **An unfamiliar game:** turn-based and mouse games are among the made-up ones. Free play there is the Experimenter
  or random controls, as in brain 2. A menu that moves is the body's matter: the brain is not asked during it. **Not
  tested:** a game played with the mouse alone, and a game where the score is shown only now and then.
- **Many games in a row:** see above. The model class keeps nothing but its count of games.
- **A review the author did not do:** one automated reviewer, from the files alone. It ran nothing. **Fix first.**
  - **Free play could keep a game for good** on a trickle of points, with the library never asked again. Now the
    library gets every fifth slice.
  - **Misreadings that alternate counted as gains.** Now a rise counts only once it has held.
  - **A broken answer from the server would have left a question out for ever,** silencing the model for every later
    game. Now any failure ends the question.
  - **A failure arriving after its game** could have silenced the next game. Now dropped.
  - **A point scored just before a change of way was credited to the other way.** Now the numbers start afresh.
  - **The Experimenter's running trial was left open** across free play and would have been scored as minutes
    survived. Now dropped at the change.
  - **Free play under which nothing could be read came back too often** (up to a third of a game). Now it backs off.
  - **Not changed:** a pick that earns a little is never dropped, however much more free play would earn.
  - **Not reviewed:** the code after these changes.

**Not done:** a real game, with or without a model. The real model in the loop, and its speed while a game runs.
Whether the contest's runner lets a brain start a thread (open, in DECISIONS.md).

## 2026-12-27: The small model reads the score at 640 pixels, but in Off Line it takes play for a menu

**Result: by the rule written before the run, brain 3 is built on `qwen3.5:4b` with pictures of 640 pixels** (line 1 of
the rule). One run per size, 95 frames each, on the 5090 machine with no game running. The prediction and the rule are
the next entry, as they were committed before the run.

| | Asteroid Capitalist | Off Line | Blarglike (not counted) |
|---|---|---|---|
| Score in range, at 640 | 36 of 40 | 22 of 25 | 0 of 4 |
| Score in range, as saved | 37 of 40 | 22 of 25 | 2 of 4 |
| What one number for every frame would get | 4 of 40 | 12 of 25 | 3 of 4 |
| Exactly the reading, at 640 and as saved | 25 and 27 of 40 | 5 of 25 | 0 and 1 of 4 |
| Playing named, at 640 and as saved | 38 and 40 of 40 | 10 of 27 | 0 and 2 of 4 |
| Waiting named, both sizes | 20 of 20 | 4 of 4 | no such frames |

- **Speed:** median answer 126 ms at 640 and 266 ms as saved. At most 505 and 1,655 tokens were read per frame, so
  the full-size picture reached the model at full size.
- **Off Line's pictures are 640 x 640 either way,** and its answers were the same in both runs, word for word.

**Against the predictions:**

- **Score at 640: wrong.** Asteroid Capitalist was predicted to fail and passed, with 90%. Off Line passed as
  predicted.
- **Score as saved: right,** both pass. But line 1 of the rule applies, not line 2.
- **Playing or waiting: right as far as it went** (Asteroid Capitalist, and Off Line's four waiting frames). Not
  foreseen: Off Line's play was named in only 10 of 27 frames.
- **Blarglike: not shown either way.** At 640 it gave no number at all: WAITING NONE, four times. As saved it said 0
  and 1 in two frames and never one of the larger numbers. Several numbers on that line are 0 or 1, so nobody can say
  whether it found the right one.
- **Speed: right.**

**The answers, not only the shares:**

- **Off Line's 88% alone would say little,** since one number for every frame gets 48% there: the range that counts is
  wide. But 20 of the 22 numbers it gave are the reading or one below it, and the other two are two below. In the one
  frame checked by eye (step 106) the picture says 23, and so did the model. So the low exact share is the picture
  being older than the reading, not misreading. Its three misses gave no number.
- **It took Off Line's play for a waiting screen** in 17 of 27 frames, and still gave the score in 14 of those: 13
  could be marked and are all in range, and the 14th, next to an ending, shows 15 as answered. In Asteroid Capitalist
  it named play in 38 of 40 frames, so this is one game's look and not a general failing. Off Line's 4 of 4 waiting
  frames mean little, since it said WAITING there most of the time anyway.
- **Asteroid Capitalist, the misses:** at 640, "50" twice where the score is 0, and WAITING NONE twice during play. As
  saved, "50" twice again and "580" for 80. The "$" in front of the score is read as a 5: the frames show "$ 0" and
  "$ 80", and the sign is drawn like a barred 5 (seen by the reviewer). Both frames with a score of 0 were read as 50
  at 640, so brain 3 will see a false 50 at the start of a round there, and then a drop.

**What follows:**

- **From the rule:** brain 3 is built on this model, with 640-pixel pictures (D25).
- **From the answers, not from the rule:** brain 3 does not ask the model whether the game is on. The body decides
  that (D14). An answer without a number means "no reading", never a score of 0. Small text may need the full-size
  picture, but that rests on 4 Blarglike frames.

**Not shown, and not done:**

- Everything under "What it cannot show" in the entry below. Above all: nothing here says the model would pick the
  right skill.
- One model, one wording of the question, one run per size, two games that count.
- The answers are in `runs/read_test_640.json` and `runs/read_test_full.json`.

**Review, after the result.** One automated reviewer, from the files and the saved answers. It ran no test and no
model, and looked at 5 frames. **Fix first, in the wording only: the decision holds.**

- **Recounted by its own means:** every number in the table, the 20 of 22, the misses, and that line 1 of the rule
  applies. All match. The commit with the result only adds lines above the prediction and the rule.
- **Off Line, on the pictures:** the two answers that were two below the reading (steps 11 and 161) are exactly what
  the picture shows. So all 22 numbers may well be right, which is more than this entry claimed.
- **Changed after it:** the heading, which said the model does not tell play from a menu (true of Off Line only);
  "14 of those", now 13 marked and one seen; the "$" guess, now confirmed; Blarglike, from "wrong" to "not shown".
- **In the script, nothing that changed these results.** Two weak points stay: of an answer like "7/50" the first
  number is taken, and of two identical pictures with different readings the first reading is kept (this happens in
  Blarglike, which is not counted).
- **It could not check** the speeds and the token counts: they are printed, not saved.

## 2026-12-27: A reading test for the small model, before brain 3 is built. Written, not run

**No result yet.** The test waits for a time window on the 5090 machine. When it has run, the result goes above this
text, and this text stays as it is.

**Written before the run.** Brain 3 is to be a thinker over the skill library (D25): a small vision model that looks
every few seconds and says which skill to use and what the score is. The timing run of 2026-12-26 judged no answers.
So first: can `qwen3.5:4b` read a game screen at all?

- **The test:** [scripts/read_test.py](../scripts/read_test.py) shows the model one saved frame and asks for two words:
  PLAYING or WAITING (a title, menu or game-over screen that waits to be started), and the score as a number. Each
  answer is marked against what our reader logged at that step. Thinking off, at most 12 tokens.
- **Frames:** from `probe_look_20261226`, `probe1`, `probe2` and `probe3`, the same ones every time: per game up to 20
  waiting frames and up to 40 playing ones, at most 2 per score. A picture that occurs twice is asked about once
  (`probe1` to `probe3` played Off Line alike, move for move). That gives 95 frames.

| Game | Waiting | Playing | Different scores | Counts for the rule |
|---|---|---|---|---|
| Asteroid Capitalist | 20 | 40 | 34 | yes |
| Off Line | 4 | 27 | 16 | yes |
| Blarglike | 0 | 4 | 2 | no: its score is 0 or 1 in these runs |
| Cavebots | | | | no reader, so nothing to mark against |

- **Two picture sizes,** one run each: the longer side shrunk to 640 pixels, and as saved (1600 x 1000; Off Line is
  640 x 640 either way).
- **The frame is a little older than its reading.** In Off Line at step 106 the picture says 23, the reading 24 and
  the reading before 18. So any number from the reading before to the reading after counts as the score, and next to
  a start or an ending the score is not marked. Right after a loss the picture still shows play while the reading
  already says menu (`probe1`, Off Line, step 41: the picture shows a score of 46). So a reading is used only when the
  one before it says the same, playing or waiting. The exact share is printed too, and what one number for every
  frame would get.
- **The rule is about the score only.** The model reads well enough at a size if, in both games that count, the score
  is in range in 80% or more of the marked frames. The first line that applies:
  1. **Passes at 640:** brain 3 is built on this model with pictures of that size.
  2. **Passes as saved:** brain 3 is built with full-size pictures. Its thought runs beside the play, so 300 ms a look
     is affordable.
  3. **Passes at neither:** brain 3 is not built on this model. The next larger one that fits the card takes the same
     test first.
- **Playing or waiting is reported, not part of the rule.** These frames hold too little to judge it: every waiting
  frame of Asteroid Capitalist is its one title screen, and Off Line has four. The script's own bar for it (90%, in
  two games with five frames of each kind) cannot be met here, and it will print "too few games". The body decides
  this by its own rules today (D14), and brain 3 does not change that.
- **Prediction, score at 640:** Off Line passes: large digits, and its pictures are not shrunk. Asteroid Capitalist
  fails: shrunk to 640 x 400 its "$ 240" is about 7 pixels high, in an odd font. So the model fails at 640.
- **Prediction, score as saved:** both pass, so line 2 applies and brain 3 gets full-size pictures.
- **Prediction, playing or waiting:** 90% or more of each kind in Asteroid Capitalist at both sizes, and 4 of 4
  waiting frames in Off Line. The title screens carry large words.
- **Prediction, Blarglike:** its top line holds five numbers (battery, nutrients, floor, score, high score). In at
  least one of the 4 frames the model gives one of the others.
- **Prediction, speed:** median answer under 200 ms at 640 and about 300 ms as saved, as in the timing run.
- **What it cannot show:**
  - Whether the model would pick the right skill or point at the right thing. Nothing here says where the player is.
  - Whether it tells progress from one look to the next. In Off Line the range that counts is up to 12 wide.
  - Whether it makes up a score where none is shown, or gives the last round's score on a title screen as the
    current one. Scores are marked on playing frames only.
  - Menus and endings in general: see above. Cavebots. Any hidden game: this is two games.
  - Speed while a game runs on the same machine. The script prints the tokens read per frame, which shows whether the
    full-size picture reached the model at full size (1648 tokens in the timing run).
- **A fault left in the marking:** a loss and restart inside one second, missed by the reader, would give a wide
  range, which favours the model. None was looked for.
- **The frames have not been shown to the model with this question.** The question was written without it. Seven
  frames were looked at by the author, to check that the score is on the screen and what the reader's states mean.

**To run it,** on the 5090 machine, in Windows, with Ollama up and nothing else running. Each line stops before asking
anything if it does not find exactly the 95 frames, or if its result file is already there:

```
python scripts/read_test.py qwen3.5:4b runs/probe_look_20261226 runs/probe1 runs/probe2 runs/probe3 --expect 95 --side 640 --out runs/read_test_640.json
python scripts/read_test.py qwen3.5:4b runs/probe_look_20261226 runs/probe1 runs/probe2 runs/probe3 --expect 95 --out runs/read_test_full.json
```

**Checks:**

- **The marking,** on made-up answers ([tests/test_read_test.py](../tests/test_read_test.py)): right answers pass;
  the same answer for every frame, the two words swapped, every score wrong and no answer all fail; with one game
  left to mark, the rule says nothing.
- **Planted mistakes, seven, each caught:** a frame used right after a change of state; a score marked next to an
  ending; every score counted as read; any answer counted as "waiting named"; the rule answering with too few games;
  the same picture counted twice; a missing run folder passed over.
- **Not done:** a run against a model, so the call to Ollama in this script is untested (it is the one
  `time_model.py` uses).

**Review, before the run.** One automated reviewer, from the files alone, on the first draft of this entry, the
script, D25, D26 and the plan. It ran the marking test and nothing else. **Fix first.** All of it was changed before
this entry was first committed, so nothing above was edited after a run.

- **Wrong labels, the main finding:** the first draft used every reading. Right after a loss the picture still shows
  play, so by the reviewer's count about 8 of Off Line's 20 waiting frames were labelled wrongly, and a model that read
  perfectly would have failed. One such frame was checked by the author (named above), then it was fixed as described. That left Off Line with four waiting frames,
  which is why playing or waiting left the rule.
- **The sample could shrink unseen:** a missing run folder was skipped. Now it stops the run, and so does a count
  other than 95.
- **Two lines of the rule covered one outcome.** The rule is now three lines, in order.
- **The result file:** an earlier one would have been overwritten, and a missing folder would have lost the run at
  the end. Both are now checked before the first question. If Ollama stops answering midway, nothing is saved and the
  run is done again.
- **Missing from "what it cannot show":** made-up scores, progress between looks, speed beside a game. Added.
- **D26 and the plan:** the last step had no stop, "picks poor actions" had no measure, and the sample games were
  both the sign to stop training and the final check. All three changed.
- **Not reviewed:** this entry and the code as they stand after those changes.

## 2026-12-27: The body holds back a key that only restarts, so a still scene no longer costs the game

**Result: the change passes its rule (D27), but covers less than it set out to.** In the made-up game a still scene of
up to 6 s that looks like play no longer costs the game. A card that fills the screen still does (review, below). In
the sample games the change costs Blarglike 3.2 s once, and changes nothing else. Whether it stays is Owen's choice.
Owen chose the same day to keep it as it is, with the review's findings left open as known limits (D27).

**Sample games** (`hold_restart_20261227` against `merged_body_20261227`), 599 decisions each:

- **Asteroid Capitalist, Cavebots, Off Line: prediction right.** The same in every action, picture, body event and
  skill. Raw 1,180 and 53 again; Cavebots at 0.93 speed again.
- **Blarglike: prediction right.** The same up to the first game over. Then R came at 48.0 s in place of 44.8 s, with
  Escape and three clicks in between, none of which changed the screen. The second game over was handled as before:
  R at once, and back in play 0.8 s later. Raw 2 against 3, within what this game gives from run to run (2 to 4).
- **One run each.** The first game over fell at the same moment in both, so the 3.2 s is a clean reading. What the
  shift did to the rest of the run is one sample.

**Made-up games.** Seeds 0 to 3, 4 cores, one test at a time.

| Still scene in a running game (90 s) | Before | Now |
|---|---|---|
| up to 2.4 s | no game lost | no game lost |
| 3.0 s | one Tryout seed lost 3 | no game lost |
| 4.0 to 6.0 s | lost at 5 or 6 scenes of 6 or 7 (4.0 and 6.0 s were measured) | no game lost, under any of four brains |
| 8.0 and 10.0 s | lost at 6 of 6 or 7 (10.0 s was measured) | lost at 6 of 6 |
| a brain that only skips, any length | no game lost | no game lost |

| A game over on a still screen that only R ends (120 s) | First restart | Later restarts, longest |
|---|---|---|
| Tryout, Experimenter, skill library | 6.0 to 7.0 s | 2.2 to 2.6 s |
| For scale: the same game where Enter both starts and restarts | 2.4 to 3.0 s | |

- **Every other made-up game printed the same numbers as before,** in the body tests and the skill tests.
- **A first version failed, and the made-up game showed it.** With R held back, the body pressed Escape, the scene went
  on by itself, and the body took that for a side page left behind. It went on looking for a start in the running
  game and pressed R when the 6 s were up: 1 to 3 games lost per run at 4.0 to 5.6 s. Now, while a key is held back,
  any change sends the body back to play.
- **Planted mistakes, all four caught:** no wait at all; the body never learning that a game needs the key; the
  side-page rule back as it was; and in controls.py, every start key counted as one that only restarts.
- **Not tested:** a still scene in a real game, since no sample game has one. What Escape and the clicks do during
  one. Other seeds. The Experimenter and Tryout in the sample games on this body.

**Review after the commit: Fix first.** One automated reviewer, from the files alone. It ran nothing. I checked each
finding before recording it.

- **Reproduced, a card that fills the screen:** the made-up game again, but the still scene is the same full-screen
  card each time. Tryout and the skill library, 2 seeds, 90 s.

  | Card | Games lost before the change | Now |
  |---|---|---|
  | 3.0 s | 2 at 7 cards | 2 at 7 cards |
  | 5.0 s | 4 at 6 cards | 1 at 6 cards |

  The way in is older than this change and untouched by it. When a card ends by itself, the body credits the last
  thing it tried and remembers the card as a start screen. It knows the next card after 0.8 s, and tries the start
  keys it has not tried yet, the restart key among them.
- **Reproduced, wording:** "Press Enter to start, R to restart." in one sentence leaves R unlisted, so it is pressed
  as before. So does "Press R to start over." And "Press Space to play. Press Space to retry." lists Space, the
  only start key, which then comes 6 s late once.
- **Confirmed by reading, not run:** one scene longer than 6 s gets the key pressed, and that also tells the body the
  game needs the key, so later scenes are unprotected (already in D27). And where a brief names a restart key and a
  wrong click opens a still help page, Escape leaves the page but the body takes the menu for the game. It recovers
  at the next still stop, or not at all if the menu moves. No test covers that.
- **Not a fault:** a card with a blinking line. The body acts on flicker only after 8 s, which is past the 6 s anyway.
- **A weak check:** at the long scene, the test allows a restart at every scene. It records the limit, it does not guard it.

**No further patch for now.** The promise was: the body never presses a key that throws away progress while the game
is running. It has now broken in two ways, once in the first version and once in review. The common cause: the body
cannot see whether a game has ended. It guesses in three places (a still screen, a flickering one, a screen like a
start screen), answers each guess by pressing start keys, and takes from the brief's wording which keys are costly.
This change guards the first place only.

**Written before the sample-game runs.** The change (D27): after a screen that stood quite still, the body does not
press a key the brief names only for starting again (restart, again, retry) until the screen has stood still for 6 s.
It tries the other ways meanwhile, and any change sends it back to play. Once such a key has got a game going after
the full wait, the body stops holding it back in that game. The four sample games once more on this body
(`hold_restart_20261227`): the skill library, 2 minutes each, default seeds, one at a time on 8 cores of the 5090
machine, set against `merged_body_20261227` decision by decision.

- **Prediction, Asteroid Capitalist, Cavebots and Off Line:** no difference at all. Their briefs name no key that
  only restarts, so the change cannot apply.
- **Prediction, Blarglike:** it differs from the first game over on. Its brief names R only for restarting, and its
  game over is a still screen: the video of the earlier run shows "Mission failed, press R to restart" at 44 s and at
  95 s, with the battery at 0. The body pressed R 1.6 s after noticing the first, and at once at the second. Now the
  first R comes 3 to 4 s later, with Space, Escape and clicks tried in between. The second is not held back. The
  rest of the run shifts by those seconds, and raw stays between 2 and 4.
- **Not known:** what Escape and the clicks do on that game-over screen.
- **Rule:** the change stays if the three games are the same, and in Blarglike the first restart comes no more than
  5 s later than before, no later restart takes over 1 s longer than before, and the body is back in play after
  each. Otherwise the choice goes to Owen.

## 2026-12-27: Two versions of brain 2 had been built apart; one stays, and the quicker frozen-game check joins it

**Result: the skill library that won the comparison stays as brain 2 (D24, Owen).** The other version leaves the code.
The body change (D23), the 8 cores (D22) and the vision model timing from its session are kept.

- **What happened:** on 2026-12-26 two sessions each built a brain 2 from the same starting point. One was pushed, with
  the comparison. The other stayed on one machine. The clash was found the next day, before anything else was pushed.
- **In this log:** the first three entries below are the pushed session's, the four after them the other's. In those
  four, three decision numbers changed (D20 to D22, D22 to D23, D21 to D24), also in the text written before the runs
  of the frozen-game entry. Nothing else in them changed, apart from two dated notes.
- **Two automated reviewers, one per version, from the files alone. They ran nothing. Both: Fix first.**
  - **Kept version:** all eight findings of the review of 2026-12-26 are still open. New ones: Explore leaves only when
    the screen is restless, so a real-time game that stands still for a moment keeps it. A late reply leaves a gap in a
    recorded round, and Repeat stops replaying there. A check by the body can be credited to Explore's own last key.
    The check that one game leaves nothing behind for the next compared only the body's events.
  - **Dropped version:** the probe's failure is the design (D24). A player position that had been rejected came back
    after the next loss, and the probe then refused to look again.
- **Fixed here:** only the last check of the kept version, which now also compares what the brain chose.

**The body change on the kept brain, in made-up games.** 4 cores, one test at a time.

| | Old rule | New rule (D23) |
|---|---|---|
| Runner, longest wait for a restart, seeds 0 to 7: Tryout | 2.4 to 7.4 s | 2.4 to 3.0 s |
| The same: Experimenter, and the skill library (the same numbers as the Experimenter) | 2.8 to 4.4 s | 2.4 to 2.8 s |
| Body tests, every other printed number, all three brains | | the same |
| Skill tests (maze, ice, page, targets, course), every printed number | | the same |
| Grid, a brain that sends empty programs, 60 s | never checked for life | checked 6 times, 8 moves made for it |

**A new made-up game: a scene that stands still while the game runs.** A block crosses the screen; after every 10 s of
play everything stands still and no key answers, then it goes on by itself. R starts again from nothing. 90 s, seeds 0
to 3. Counted: how often the body pressed R in the running game.

| Brain | 2.0 and 2.4 s still | 3.0 s | 4.0 s | 6.0 and 10.0 s |
|---|---|---|---|---|
| Only skips | 0 | 0 | 0 | 0 |
| Sends empty programs | 0 | 0 | 5 of 6 scenes (old rule: 0) | 6 of 6 (old rule: 0) |
| Tryout | 0 | 0, 0, 3, 0 (the same under the old rule) | 6 of 7 (the same) | 6 of 7 (the same) |
| Experimenter | 0 | 0 | 6 of 7 (old rule: 5) | 6 of 7 (old rule: 6) |
| Skill library | 0 | 0 | 6 of 7 (old rule: 5) | 6 of 7 (old rule: 6) |

- **What it means:** the body takes a still scene of 4 s or more for a game over, and where the brief names a restart
  key, it presses it. That is older than D23 for every brain that presses keys. D23 adds the brains that send empty
  programs, and makes the others stop a little sooner (at 3.0 s the body now looks for a start under the Experimenter
  and the skill library, without losing the game).
- **Not fixed.** A level card or a cutscene of 4 s in a hidden game would cost that game its progress each time.
- **Planted mistakes, both caught:** with the old rule back, four of the new checks fail (the empty programs in the grid,
  and the runner wait for each of three brains). With the body calling a screen still after 0.4 s in place of 1.6 s,
  the still-scene check fails for all three brains. With a flag of the skill library left over from the game before,
  the check that one game leaves nothing behind fails. The old form of that check caught this one too, so the plant
  does not show that the stronger form is needed.
- **Not tested:** a still scene in a game that names no restart key, where the body would press Escape and click
  instead.

**The four sample games on this body, run after the commit** (`merged_body_20261227`). The skill library, 2 minutes each,
default seeds, one at a time on 8 cores of the 5090 machine. A check that it runs, not a comparison.

| Game | Raw | Speed | Decisions spent starting | Skills while playing |
|---|---|---|---|---|
| Asteroid Capitalist | 1,180 | 1.00 | 3% | aim 99% |
| Blarglike | 3 | 0.99 | 7% | explore 95% |
| Cavebots | no reader | 0.94 | 1% | aim 98% |
| Off Line | 53 | 1.00 | 15% | experiment 52%, repeat 35%, vary 10% |

- **All four ran without errors.** No reply took over 0.08 s, against 26 to 27% in Blarglike on the Linux desktop.
- **Blarglike:** the body was looking for a start in 9 of 120 score readings while the game was running. Twice it
  found the screen still and no key answering, and three times it took the screen for a start screen and then called
  a false alarm.
- **Off Line:** in 17 of 120 readings the game was over and the body had not noticed yet. 16 rounds in 2 minutes.
- **Cavebots ran at 0.94,** just under the 0.95 bar. Tryout reached 0.98 there yesterday.
- **What it does not show:** whether the body change (D23) alters a single decision of this brain. That needs the
  same runs on the old body on this machine, which were not made. Tryout played the same with and without it, decision
  for decision (2026-12-26, below). The Experimenter has not played the sample games on this body.

**Result of the old-body runs: the body change (D23) alters no decision of the skill library in the sample games.**
It stays, by the rule below.

| Game | Old body against new body, 599 decisions each |
|---|---|
| Asteroid Capitalist, Cavebots, Off Line | the same: every action, every picture, every body event, every skill |
| Blarglike, first new-body run (598 decisions) | differs from decision 393 on: 93 pictures, 76 actions |
| Blarglike, second new-body run (`merged_body_blarglike2_20261227`) | the same as the old body in everything |

- **Asteroid Capitalist, Cavebots: prediction right.** **Off Line:** it could have differed and did not. Raw 53 on both.
- **Blarglike: prediction wrong for the first run, and the reason is not the change.** Up to decision 392 both runs
  sent the same actions and saw the same pictures. At 393 one picture arrived a decision later in one run than in the
  other. The new body then played it once more, as written below, and that run matches the old body exactly. So two
  runs of the same code differed from each other, and the old and the new body did not.
- **This brain does not always repeat on one seed in Blarglike.** One run of three went its own way. Raw 3 in all three.
- **The body's false stops in Blarglike are older than D23:** on the old body too it twice found the screen still with
  no key answering, and three times took the screen for a start screen.
- **Cavebots ran at 0.93 and 0.94,** under the 0.95 bar both times, and still played out the same.
- **Not tested:** other seeds, longer runs, the Experimenter by itself, and our own four games.

**Written before the old-body runs.** The same four runs once more, with the body as it was before D23 and nothing
else changed (`old_body_20261227`): the skill library, 2 minutes each, default seeds, one at a time on 8 cores of the
5090 machine. Set against `merged_body_20261227` decision by decision: the action, the picture, the body's events.

- **Prediction, Asteroid Capitalist, Cavebots and Blarglike:** no difference at all. Aim holds a button in every
  program and Explore a key, so the new rule never applies.
- **Prediction, Off Line:** it may differ. There the brain plays as the Experimenter half the time, which sends waits
  that hold nothing, and only the new rule counts those. If it differs, the old body spends more decisions with the
  game over and unnoticed, not fewer.
- **What one run cannot tell:** whether this brain repeats exactly on one seed. Tryout does (E0). If a game differs
  against the prediction, the new body plays it once more before anything is concluded.
- **Rule:** D23 stays if no game differs, or differs only as predicted, or only as much as two runs of the same code
  do. If the new body spends over 3 points more of its decisions outside play in a game, and a repeat confirms it,
  the choice goes to Owen.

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

## 2026-12-26: Why brain 2's probe fails in the sample games: mostly the view moves, not the player

*Added 2026-12-27: brain 2 in this entry is the version built around finding the player, since dropped (D24). The body change is D23; it was numbered D22 when this was written.*

**Result: the guess in the entry below, a grid too coarse, was wrong.** Brain 2 played one minute of each sample game
with the frames saved (`probe_look_20261226`). Each probe now writes what it measured into the run record, and I drew
the cells that answered over the frames for three games. 11 probes:

| Game | Probes | What the numbers and frames show |
|---|---|---|
| Off Line | 3 lost | Steering shifts the track; the player stays where it is on the screen. On the plain background only 32 to 48 cells answer, 3 to 5% of the screen, strung along the track line. The probe refused because the line also moves a little by itself (3 to 6 cells kept changing at rest). |
| Asteroid Capitalist | 3 lost | Rocks and ships drift all the time: 20 to 113 cells kept changing at rest, which is what a player looks like to the probe, so it refused as built. The ship itself answered with a cell or two. |
| Blarglike | 1 lost, 1 found | The first probe ran during the opening animation (22% of the screen moving at rest). The second found the player, with 4 and 12 cells answering. |
| Cavebots | 2 lost, 1 found wrongly | The arrow keys scroll the view. 86 to 163 cells answered: more than the 100 allowed for one player, fewer than the 250 that mean the whole view moved. Once 63 answered and were taken for a player. |

- **What it means:** the probe expects a small player moving over a still scene. That fits one sample game of four,
  and the made-up games it was built on. In two the view follows the player or scrolls, and where the background is
  plain that moves few cells, so "a quarter of the screen changes" is the wrong sign of it.
- **Nothing was fixed.** The probe's numbers stay in the run record (`probe` in a decision's notes) for the next try.
- **Not tested:** any fix, and our own four games.

**Review before the commit.** One automated reviewer, from the files alone, on the body change (D23), brain 2 and
their tests. It ran nothing.

- **One fault in brain 2, fixed:** a skill that worked and then ran out of things to do sat out twice as long each
  time, although the doubling is meant for a skill that finds nothing several times in a row. A new check holds it.
- **Three weak checks, tightened:** "the probe lost the player" could not fail once the player was gone; the
  carry-over check compared only the body's events, and now also what the brain chose; one message named dodging
  where the check compares whole brains.
- **Two limits of the body change, recorded in D23:** a mouse-only game still needs 20 real clicks before the body
  checks, and a body grown patient waits longer than 3 s.
- **The body change itself:** no fault found by reading.
- **After the fixes:** the body tests pass, and brain 2 played 2 minutes of each sample game again
  (`skills_reviewed_20261226`): the same raw scores and the same shares of decisions per skill as its first run.

## 2026-12-26: The body's quicker check for a frozen game changes nothing in the sample games, and little in Rooftop Run

**Result: the change stays (D23),** by the rule below. Its gain is shown on the made-up runner game only.

- **Sample games, prediction right:** all four runs are the same as the old body's, decision for decision: every
  action, every picture and every body event, 599 decisions each. Raw 56, 730 and 1 again.
- **Rooftop Run, prediction right:** outside play for 31% of 120 readings with the new rule and 33% with the old one.
  That is one run each, so no difference worth the name. The new rule started the game 18 times in 18 s of starting,
  the old one 24 times in 24 s. Raw 7 and 2, which is not a result (D11).
- **So in real games the long waits have not been seen.** They came from the made-up game, where a frozen scene looks
  nothing like the start screen. In Rooftop Run the body already knows a game over by sight (D14).
- **Not tested:** other seeds, the other three practice games, and the Experimenter or brain 2 on the new body in real
  games.

**Written before the runs.** The change (D23): a still screen counts as soon as the brain has sent anything but skip,
also a program that holds nothing. Before, it counted only after a real key or button. In the made-up runner game the
longest wait after a short round fell from as much as 7.4 s to 3.0 s or less, on 8 seeds for each of three brains.

- **Runs:** Tryout, 2 minutes, one at a time on 8 cores of the 5090 machine. The four sample games with the default
  seeds (`body_fix_samples`), to set against today's Tryout runs with the old body (`speed_5090_20261226` for Off Line
  and Asteroid Capitalist, `speed_5090_8core_20261226` for Blarglike and Cavebots). Rooftop Run with salt `fix-1`, once
  with the new body (`body_fix_roof_new`) and once with the old rule put back by a wrapper kept outside the repo
  (`body_fix_roof_old`).
- **Prediction, sample games:** no change at all. Same raw score (56, 730 and 1) and the same share of decisions spent
  starting (23%, 4%, 9%, 1%). Tryout holds a direction key in every program there, so the new rule never applies, and
  runs on one seed have repeated exactly before (E0).
- **Prediction, Rooftop Run:** the game spends the same time or less outside play. It is the kind of game the change
  is for, with no direction keys. I expect a small gain at most: its restarts already took about 2 s in the last log.
- **Rule:** the change stays if no sample game differs, or differs only in a way traced to something else, and
  Rooftop Run spends no more than 3 points more of its time outside play. Otherwise it comes out again.

## 2026-12-26: A small vision model answers in 130 ms here; brain 2 runs, but rarely finds the player in real games

*Added 2026-12-27: brain 2 in this entry is the version built around finding the player, since dropped (D24).*

**Model timing.** `qwen3.5:4b` (4.2B, 4-bit, 3.3 GB) in Ollama 0.40.26 on the 5090 machine, with
[scripts/time_model.py](../scripts/time_model.py): one saved frame and the controls text in, at most 16 tokens out,
thinking off. 20 timed answers per row, after one that loads the model.

| Frames from | Picture | Tokens in | Whole answer, median | Slowest but one |
|---|---|---|---|---|
| Off Line | 640 x 640 | 498 | 131 ms | 137 ms |
| Asteroid Capitalist | 1600 x 1000 | 1648 | 304 ms | 321 ms |
| Asteroid Capitalist, shrunk | 640 x 400 | 338 | 138 ms | 155 ms |
| Blarglike | 1600 x 1000 | 1635 | 120 ms | 304 ms |

- **Blarglike is fast only because its frames hardly differ:** the server reuses what it has already read (24 ms of
  reading against 217 ms). A moving game gets the Asteroid Capitalist figure.
- **This is speed only.** The answers were not judged. On Off Line it said NONE for every frame shown; on the Asteroid
  Capitalist menu it clicked near the Play button.
- **Not measured:** recent frames kept as memory, memory used on the card, calls from inside WSL, a second model loaded.
- **A trap:** asking `localhost` on Windows added 2 seconds to every answer. The script asks `127.0.0.1`.

**Brain 2, first version (D24).** Not a comparison: no prediction was written, the seeds are the ones used while
building, and there is one run per game. The scores below are not results.

On made-up games ([tests/test_body.py](../tests/test_body.py)): in a dodging game built for it, a life lasts 4.5 s
against 3.4 s for Tryout (240 s each, 41 and 51 lives), and the probe finds the player. Where the direction keys do
nothing it gives up, at a cost of 10 s in 120.

On the sample games, 2 minutes each, one at a time on 8 cores (`skills_first_20261226`), share of decisions:

| Game | Raw | Starting | Random play | Probe | Other skills | The probe ended |
|---|---|---|---|---|---|---|
| Off Line | 42 | 22% | 70% | 8% | none | lost 4 times |
| Asteroid Capitalist | 580 | 5% | 74% | 9% | aim 7%, click 7% | lost 4 times |
| Blarglike | 2 | 9% | 81% | 4% | go to 3%, dodge 1% | lost once, found once |
| Cavebots | none | 1% | 76% | 6% | click 11%, aim 4%, dodge 1% | lost twice, found once |

- **It breaks nothing:** all four ran to the end at 0.97 speed or better, and the time spent starting matches Tryout's
  run from the same day (23%, 4%, 9%, 1%).
- **It is not yet more than Tryout in these games.** The probe fails in most of them, so 4 to 9% of decisions go to
  probing and nearly all the rest to random play. Why it fails was not looked at. A guess, untested: the 40 x 25 grid
  is too coarse for a small player.
- **Faults found and fixed while building,** each by a made-up game: slow things drifting past were taken for the
  player; a death during the probe was taken for the view following the player; skills that stopped early looked
  better than skills that kept going; the dodge dithered between two equally safe ways.

**Checks:**

- **Planted mistake:** with the sitting-out time set to 0, the test fails with "kept asking skills that had nothing to
  do". Without it the test passes.
- **One check fails for this brain, and by chance:** "slow to restart after a short round" allows 5 s. The longest wait
  over seeds 0 to 7 was 4.4, 3.4, 5.4, 7.4, 2.6, 3.2, 6.4, 3.8 s for Tryout, 3.4, 4.4, 4.4, 4.4, 3.4, 2.8, 4.4, 2.8 for
  the Experimenter and 5.4, 4.4, 6.8, 7.0, 3.6, 2.8, 5.6, 3.2 for this brain (its first draft). The test runs seed 0
  only, so Tryout passes and this brain does not. The check is unchanged. The body's wait of up to 7.4 s is the fault.
- **One existing check changed:** in the menu game, any one restart may be the slow look for another start button, not
  only the first. This brain clicked Play by itself before the body had looked.
- **Not done:** a turn-based, a mouse-only and a moving-menu game beyond the made-up ones, 32 games in a row beyond the
  existing carry-over check (which passes), and a review by someone other than the author.

## 2026-12-26: The sample games reach full speed on the 5090 machine, with 8 cores

**Result:** all four sample games ran at 0.98 of real time or better, so Blarglike can be used on this machine for work
that depends on speed. On the Linux desktop it cannot (0.59 to 0.68). A game here needs 8 cores, not 4 (D22).

| Game | 4 cores | 8 cores | Linux desktop, earlier |
|---|---|---|---|
| Off Line | 1.00 | not run | 0.94 to 1.00 |
| Asteroid Capitalist | 0.99 | not run | 0.96 or better |
| Blarglike | 0.90 | 0.98 | 0.59 to 0.68 |
| Cavebots | 0.92 | 0.98 | 1.00 alone |

- **How:** Tryout, 2 minutes, one game at a time, in WSL Ubuntu with the drawing done on the CPU. One run per cell
  (`speed_5090_20261226`, `speed_5090_8core_20261226`). All six runs ended `ok` with 599 steps.
- **No prediction was written first.** This checked the machine and compared no versions. The scores are not results.
- **Not tested:** 10-minute runs, two games at once, our own games, and a model loaded at the same time, which would
  compete for the same cores.

**Read the same day, nothing adopted:**

- **Models that might fit this card.** A survey on paper only. Apart from one authors' figure for Lumine 2, every size
  and speed found was an estimate or someone's text-only report, so none is recorded here. The first real number will
  be one decision timed on this card from a game screenshot.
- **Spectator+** in [Nimbus Adaptive Controller](https://github.com/owenpkent/Nimbus-Adaptive-Controller) (ours, MIT).
  Candidates for the skill library: every skill is bounded and ends with a reason (settled, timeout, lost); what finds
  a target is separate from what steers to it; a control is probed at several strengths before it is used; a screen is
  judged moved, still or unclear against thresholds learned while idle. It has no screen detector and nothing that
  picks between skills, and its calibration is per game, so those parts do not carry over.
- **The first Lumine paper,** now in [references](../references/README.md).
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
