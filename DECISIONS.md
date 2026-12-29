# Decisions

Newest first, cited elsewhere by number (D1, D2, ...). Numbers never change. Each entry says what was decided, by whom, why, and what was turned down. A decision that changes
gets a new entry, and the old one is marked replaced. Results are in [experiments/log.md](experiments/log.md),
the current plan is in [PLAN.md](PLAN.md).

**Who:** "Owen" means he chose it. "Default" means a working choice he was told about or can see here, and can
overturn.

## Open

| Question | Needed by |
|---|---|
| When can the 5090 machine be used? Owen names the time windows | January 24 |
| May a brain run its model beside the play, in a thread of its own, inside the contest's runner? Brain 3 does so in the local runner (D28); the contest's own is not tried. Its files, read 2026-12-27, do not forbid it (D31) | brain 3's first submission |
| How is a model served inside a Kaggle submission, with no internet? Here we timed it through Ollama. Its files allow a server on localhost (D31); none is tried there | January 31 |

## 2026-12-28

### D38. Brain 4's second stage: a model reads the brief and may only add keys. Nothing else is done on its word

- **Owen chose the stage** (2026-12-28): the play style, on the 27B model, tried on the building games. His review
  of the saved runs set the order: the reading of the controls first, getting out of a game over second, the model
  third, a comparison on the reserved games fourth. He asked for an independent review, and when it said "fix first"
  he chose a redesign in which the model reads the controls text. **What the stage became after the reviews is a
  default,** Claude's. It is on main after a review from the files that said "ready to merge"; the 2 minutes on
  the sample games were played with that code the same evening, with the same four values as before and the
  reading in every game (the [log](experiments/log.md) has every review and run).
- **What it is.** At the start of a game a local model is sent the controls text, with no picture, and asked for the
  keys that move, the other keys of play, the keys to keep away from, and what the mouse is for. Brain 4 adds keys
  from that answer to brain 2's reading (`controls.learned`):
  - **Nothing brain 2 plays with is taken away,** whatever the model says. A wrong answer can only add.
  - **A key is not added** if the model also says to avoid it, if brain 2 read it as a key that starts the game
    (direction keys excepted, unless they only start it again), if it is Escape, if the text does not name it as a
    word of its own, or if it is not plain ASCII.
  - **Direction keys** become the keys to move with only where brain 2 found none, and only as a set of four. A
    second set for the same thing is left out.
  - **What still rests on the model alone:** a key that the text names, that is not for play, and that the model
    lists as a key of play without also listing it to avoid, is played all game. Where brain 2's reading did not see
    that key ("R: restart"), brain 2 does not press it. On the 37 marked texts this did not happen once.
  - **With no model,** a late one or an answer that is not in the form asked for, the game is played as by the first
    stage (D36). The answer is used once a game. If it adds keys after play has begun, the library begins afresh and
    lets go of what the play before still held.
- **Why the model and not word lists.** A first draft read the brief with wider word lists. Four reviews from the
  files alone each said "fix first": every rule held for the wordings it was written for and failed on the next
  ordinary one ("Press Z to shoot and P to pause" lost Z, "R to play again" made R a key of play). On 37 made-up
  controls texts, most of them the reviews' own, the 27B model read 33 wholly right at about 1 s each. Brain 2's
  reading gets the keys right in 23, brain 4 with the model in 28, and in none does brain 4 play a key that is not
  for play and that brain 2 does not also play ([scripts/brief_test.py](scripts/brief_test.py)).
- **Why nothing else.** Three more things were built on the model's word the same day, and each was taken out when a
  review showed it could make a game worse than brain 2 plays it. They are kept on the local branch
  `brain4-stage2-draft`:
  - **Making the input a screen asks for** ("Swipe left to start", a click on a map). A screen that the model keeps
    calling "over" is restarted every few seconds, and nothing in the picture tells a game that waits from a page
    that stands. The body is what knows that a game has stopped, and the brain is only asked while the body believes
    the game runs. An input that starts a game belongs in the body.
  - **Pressing a key that the screen names in play.** It rests on the model calling a pause or restart key by its name.
  - **Putting the mouse down** when the brief and the screens both say keys alone. A key and a button stay held
    while the library begins afresh, a page that needs a click can stop the game, and both kinds of evidence are the
    same model reading the same text.
- **What that costs.** In one building game a click on the model's word chose a map that the body's own ways of
  starting do not reach; without it that game stays at 0. Single runs of that game gave 43, 268 and 62, so how much
  is lost is not known.
- **What is left open, for Owen:**
  - **Getting out of a menu or a game over with the model's help,** through the body (his second point). That
    changes the body, which brain 2 shares, so it needs its own decision and its own tests. Owen chose it as the
    next work on 2026-12-28, ahead of running the comparison below. How it is built is not decided yet. The saved
    runs were read for it first ([log](experiments/log.md)): where the body knows it is not playing it loses 1 to 9%
    of its decisions in nine of twelve rows (12, 15 and 22% in the others), and the larger loss is play that is none. One game has its button out of reach of clicks down
    the middle, one asks for a swipe, one game over is noticed late, one has false alarms. Reach needs no model,
    seeing does. **A default, Claude's, not built yet:** whatever changes in the body goes behind a switch that
    brain 2 leaves off, with a test that brain 2's decisions stay the same, so that what was submitted stays the
    thing later brains are compared with. That costs two paths through the body to keep tested.
  - **Whether to trust the model's list of keys to avoid enough to take keys away.** Brain 2 presses Escape in play
    in three of the 22 briefs here, and the model names it as a key to avoid in each. Taking a key away on the
    model's word would undo the rule above, so it is not done.
  - **Larger models on Kaggle** (D37) and the Kaggle notebook's model server are not built.
- **Not measured:** whether this stage scores better than brain 2. The building half was played once a game per
  version, which says what a version does, not which is better. The comparison half is unplayed. The
  comparison for it is written down, prediction and rule, in the [log](experiments/log.md) (2026-12-28), and waits
  for a window: about five and a quarter hours, one game at a time. Owen chose a redesign of it after two reviews
  said "fix first"; the design itself is a default, Claude's. With the redesign before him he chose not to run it
  yet (2026-12-28): it would most likely show no difference, and cannot show what the reading earns.
- **Three of the five reserved briefs were used as test texts while this stage was built,** a mistake of Claude's
  that a review found. The games are unplayed, but for the reading those briefs are no longer new. So whether the
  reading holds on texts it was not built with is asked apart, on 40 fresh texts written by a model that saw none
  of this code ([experiments/briefs_fresh.json](experiments/briefs_fresh.json)), against a bar written beforehand.
  And a game whose brief was seen, and to which the reading adds a key, cannot count in brain 4's favour. Whether
  the reading earns points in a game that is new to it can then not be shown here at all: that needs games nobody
  here has seen, or Kaggle.
- **The record of a run now says what the reading did:** the keys it added to brain 2's, and whether the model's
  answer could be read at all. Play is unchanged by that.
- **Brain 2 and the body are not touched.** `parse` gives the same reading as before for every text.

### D37. Brain 4's next stage: a model picks the play style, on the 27B model, tested on games others have shared

**Owen, 2026-12-28,** in four answers to design questions. The notes under each are Claude's.

- **The model's first job is to pick the play style.** It reads the game's description and says how to play: by turns
  or in real time, what to collect, avoid or shoot, which keys matter. Text only, so it does not rest on pointing, which
  failed twice (D33, D34). Naming things on the screen, writing small programs and coaching after a failure come later.
- **Built on the 27B model here, with a larger one for submissions.** Known risk: the larger model may not behave as
  the one we tested. How a model is served on Kaggle is still open (above).
- **Other teams' public notebooks are read for ideas, and what fits is written again as our own,** with the ideas
  credited. One strong public agent is also run here as a yardstick, on the same games and seeds, and never submitted.
  The rules ask for a submission to be the entrant's own work.
- **A practice pack shared on the forum is tried as test games:** `teddybrown414/gga-practice-pack` on Kaggle, version
  2, 12.89 MB, 383 files. 14 browser games with score readers in the harness's own format, and by default only the
  brief reaches the agent, as for a hidden game. Its own code is MIT, and each game keeps its licence (MIT, Apache-2.0,
  GPL, MPL-2.0, Unlicense). **Not downloaded yet:** that needs Owen's yes, and its code is read before it runs.
  - Read on the forum, other people's figures, not checked: three of the 14 score 0 for every agent. For two public
    notebooks the pack ranked them as the public board did, and read about 0.13 higher than their score on the hidden
    games was reckoned to be.
  - The pack's human references are rough, so raw values are compared, not the scores from 0 to 1.
  - It never goes into this repo: `data/` is gitignored, and some of its games are GPL.
- **Default, Claude's: the usable games are split in two before any is played,** one half for building and one for
  comparisons, so that the comparison half is not worn out by tuning (D11 says the same of our own games).
- **Also read on the forum today,** a participant's reckoning: the public notebooks at 0.36 to 0.40 carry solvers
  written for the four sample games. If those score about 1, their mean on the hidden public games is 0.10 to 0.15.
  Only hidden games decide the ranking, so the distance to them may be far smaller than the board suggests. Not checked.

### D36. Brain 4 starts without a model: the rest of the mouse, only when the brief names it

- **Owen chose where to start** (2026-12-28): wider controls first, code and light tests only. He brought a review of the
  saved runs that found one sample game played with left clicks alone, though its brief asks for a right-click and for a
  key pressed over a thing (its count, 8,579 left clicks and no right one in three runs, is not recounted here). **The
  design is a default,** Claude's.
- **What:** a new brain, [gga_agent/brains/watchers.py](gga_agent/brains/watchers.py): the skill library, whose Aim can
  also use the right button, press a key while the pointer rests on something drawn, and drag. Each only when the
  controls text names it ([controls.py](gga_agent/controls.py): `buttons`, `hover`, `drag`).
- **A brief that names none of them is played exactly as by brain 2,** action for action (tested on three made-up games).
- **No shares to tune:** every kind of mouse use the brief names gets an equal share of the decisions, and every button
  it names an equal share of the clicks. A share would have been tuned on the sample games, which do not count.
- **Brain 2 is not touched.** It is submitted, and it is what later brains are compared with. `skills.py` is unchanged,
  and `pointer` is read as before: a brief that names the mouse only by a hover, a drag or "the right button" is a mouse
  game for brain 4 alone.
- **The two limits:** after a hover the brain waits 0.3 s, so the key is not cut off. After a drag it waits until the
  button is up, at most 4 s (corner to corner of a 1600 pixel screen). Tripped wrongly, the first costs one
  decision after each hover, and the second lets a reply end a drag early, where the pointer then is.
- **Not tested: any real game.** That needs a time window on this machine. And the one sample game that asks for these
  moves has no score reader here, so a comparison on this machine cannot show a gain there: only a submission can, as
  one average.
- **Weak points, known:** where the right button is named, half of the clicks are right clicks. The random play that
  takes over when Aim sees nothing still only left-clicks. Nothing else is pressed while a drag runs. The body's count of
  clicks that changed nothing leaves drags out. The mouse wheel is not built.
- **Next stage:** the game's description, which no brain reads yet (D35). That one needs a model (D37).
- **Turned down:** changing brain 2 in place (it would no longer be what was submitted), and building all five points
  of the review at once (each stage is to be tested by itself).

### D35. The first submission is brain 2 as it is, before brain 4 is built

- **Owen, 2026-12-28,** on Claude's advice.
- **What:** the notebook made from commit `0dcb24a` (D31) is submitted once, with no model. Brain 4 is started while that
  run plays. The steps are in [experiments/submitting.md](experiments/submitting.md), and what is expected of the score is
  in the [log](experiments/log.md), written before it.
- **Why now:**
  - Our 0.12 is three sample games through our own readers. Kaggle plays 16 public games through the official ones.
  - The notebook has never run on Kaggle, and an agent that breaks there only shows as a low score. Better found with
    a brain that has no model.
  - One submission a day, and repeats of one notebook vary by about 0.02, so a later brain needs this number first.
  - Brain 4 needs a model too large for our card, so Kaggle has to be learned in any case.
- **What it costs:** a low score on the public board under Owen's name (about 0.1 expected), and the forum question
  that stood under Open had to be settled first.
- **The score: 0.041** (public board, read 2026-12-28 in the evening, one run). Under the 0.05 to 0.15 that was
  expected, above the 0.03 under which it was to be read as a fault ([log](experiments/log.md)). The go/no-go
  therefore asks later versions for 0.091.
- **What it is made of** ([log](experiments/log.md), from Kaggle's pages and saved runs, after a review): the four
  sample games are 4 of the 16 public games, and what they pay brain 2 here, Cavebots included, comes to about
  0.049. So the twelve hidden games paid it little or nothing, and the private board, which has no sample games,
  would pay it close to nothing. Not shown: Kaggle gives one number.
- **The machine:** it was sent with no accelerator, where by one participant's timing three sample games run at
  about half speed. The body counts game time, and our records put the cost at about 0.002. **Claude's default,
  not yet put to Owen:** later versions go from the GPU RTX Pro 6000 machine
  ([steps](experiments/submitting.md)), and brain 2 is not sent again. Sending it again is Owen's to decide.
- **The forum question is settled** (2026-12-28): the rules page says "It's okay to share code if made available to all
  Participants on the forums", so the repo was posted there before the submission
  ([topic 773819](https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/773819)). Owen asked Claude to
  do the posting and the submitting in his browser.
- **Done:** submitted on 2026-12-28 ([log](experiments/log.md)).
- **Where the gain is then looked for:** nothing in `gga_agent/` reads a game's description, which the contest hands
  over for every game. A model that reads it and says what to go for is the untried step, and it is brain 4's job. Not
  tested: this is a direction, not a result.
- **Turned down:** brain 4 first and the submission later (reasons above), and tuning brain 2 on the sample games
  (they do not count in the final ranking).

### D34. The game's description does not fix it: pointing at a goal is not built, and not tuned further by itself

- **Decided by a rule written before the test** ([log](experiments/log.md)). The rule and the choice of test are Claude's,
  made during a night Owen had allowed.
- **What:** told what the game is about, `qwen3.5:27b` finds the player's own thing (36 to 40 of 40) and one goal of two
  (Cargo Sort 39 or 40 of 40, Ice Burrow 8 to 16). The bar was both. So no pointing is built on it.
- **Why stop here:** it is the second miss at the same bar. The likeliest cause left is the wording of the question, and
  a wording found by trying until one passes proves little.
- **What is now known to work with this model:** finding the player's own thing, in both games where that was asked. `sight.py`
  finds what moves with a key without a model, so this is only worth something where that fails.
- **Open for Owen:** one more test with the question put another way, or leaving pointing alone and turning to the first
  submission and brain 4.

### D33. The 27B model does not point either, as the question stands: it aims well, often at the wrong thing

- **Decided by a rule written before the test** ([log](experiments/log.md)), which is D30's bar for a larger model. Owen
  allowed the download, and the rule is Claude's.
- **What:** no pointing is built on `qwen3.5:27b` with the question as it is. It found a target in one of the three games that
  counted (40 of 40 in Cargo Sort, 8 and 17 in Ice Burrow, 8 and 5 in Gem Swap, point wording, at 640 and as saved).
- **What is different from D30:** the small model misses the thing. The large one hits a thing nearly every time, and in Ice
  Burrow mixes up the player and the goal. In Gem Swap it does not see which gem to move. So a still larger model is not the next step, but telling it what the game is about (tried in D34: it did not help).
- **`point_test.py` got `--describe` for that:** it adds the game's description, which the contest sends for every game.

### D32. Brain 2 stays the base, and brain 3's slices are not tuned further

- **Decided by a rule written before the runs** ([log](experiments/log.md)): 42 games of 10 minutes, six seeds. The rule is
  Claude's, and Owen allowed the machine for the night.
- **What:** brain 3 as D28 has it shows no difference in score from brain 2 in the sample games. It is nearly the same player: free
  play had 0%, 0% and 0.9% of the play. So the time-slices are left as they are, and the next work on brain 3 is another
  thing for the model to do.
- **Why the score alone is too little:** where the score is read well (Off Line, Asteroid Capitalist) the library is already
  earning. Where the library earns nothing (Blarglike) the model reads the score wrongly in 7 of 10 answers, and
  most slices have too few answers to be judged.
- **Not decided here:** what the other thing is. Pointing waits for a model that can do it (D30).

## 2026-12-27

### D31. A submission is one notebook that carries our code, made from the repo by a script

**Default.** [scripts/make_notebook.py](scripts/make_notebook.py) writes a notebook with every file of ours in it, unchanged:
`agents/skills.py` becomes `agent.py`, with `gga_agent/` beside it. Only the contest's own data has to be attached.
Nothing has been uploaded or submitted.
- **Why:** there is no second thing to upload that could be a version behind, and the notebook names the commit it came from.
- **It checks itself first:** 600 made-up decisions, before a version is saved. The contest's server turns an error in the
  agent into "skip", so without this a broken agent would only show as a bad score, at one submission a day. The scored
  run leaves this check out.
- **Checked here** ([tests/test_notebook.py](tests/test_notebook.py)): the cells run in order in IPython, the contest's own
  server class loads the agent and gets 200 moves from it, and the placeholder file that Kaggle asks for is written. A
  missing file and a failing brain, both planted, stop it. Brain 3 loads and plays the same way with no model to ask.
- **Played through the contest's own gateway,** over its real connection and all on this machine
  ([scripts/play_notebook.py](scripts/play_notebook.py), 2026-12-28): half a minute of Off Line with brain 2, and of
  Asteroid Capitalist with brain 3. 149 replies each, none refused or dropped. Brain 3 had no model to ask, so its thread ran but got no answer.
- **Not checked:** anything on Kaggle itself, including the packages there and the folder the data is mounted in, and a
  whole run of 32 games.
- **Turned down:** a private dataset holding our code (a second upload to keep in step).
- **For a brain with a model** the notebook is not enough: the model has to be attached and served (open, above). From
  reading the contest's files on 2026-12-27: no ban on threads, subprocesses or a server on localhost was found, its
  server's text names a local model server as allowed, and an agent has 15 minutes to load. Ollama would need no
  change to brain 3, and has not been tried there.

### D30. Brain 3 does not point: the small model finds the player's own thing roughly, and not what to go for

- **Decided by a rule written before the test** ([log](experiments/log.md)). The test was Owen's choice, the rule
  Claude's.
- **What:** "where to point", which D25 gives the thinker and D28 left out, is not built on `qwen3.5:4b` as it is.
  Brain 3 stays as D28 has it: the model reads the score, the skill library does the rest.
- **Why:** on 200 pictures of our own games, where the scripted players know the true places, the model named a
  thing to click or go to in 10 of 40 pictures at best in the point wording and 16 of 40 in the box wording, at 640
  pixels (Cargo Sort, where one place given for every picture would be right in 21). As saved the best is 13. The
  bar was 32 of 40 in two games. Asked for a berry in Ice Burrow, about half of its answers are on or within 30
  pixels of the mole. The player's own thing it finds roughly:
  in the point wording on or within 30 pixels of the runner in 35 of 40 and of the mole in 27, and on them in 3 and
  in 13, at the size brain 3 sends.
- **What would change it:** a larger model, or a trained one (D26), that passes the same test
  ([scripts/point_test.py](scripts/point_test.py)) on new seeds, as saved as well as at 640 pixels: shrunk to 640 the
  answers in one game sat 30 pixels beside the thing, and as saved they sat on it.
- **Not decided here:** whether the model's choice of skill, in words, is worth building. Nothing has tested it.
- **Our own games rank no version (D11).** This was a test of what the model can see, not of a brain.

### D29. For local games the model runs inside WSL, beside the games
**Owen** (option A of a proposal). Ollama 0.40.26 in `~/ollama`, in the home folder and without sudo, serving on
127.0.0.1:11435. [scripts/model_server.sh](scripts/model_server.sh) installs, starts and stops it. Brain 3 is pointed
at it with `GGA_MODEL_HOST`.
- **Why:** the games run in WSL, and from there the Ollama in Windows cannot be reached. This changes nothing in
  Windows, and a Linux server beside the games is the nearest thing here to a contest machine.
- **Same model, same answers:** the same version and the same model digest as in Windows, and on the 95 frames of the
  reading test not one answer differs. It is slower: 232 ms a look against 126 ms (one run each).
- **Turned down:** letting the Windows server listen beyond its own machine, with a firewall rule (no download, but
  it opens a port and changes a Windows setting).
- **Not answered by this:** how a model is served inside a Kaggle submission (open, above).

### D28. Brain 3 starts with the score alone: the model reads it, and a pick that earns nothing gives way
**Default,** after Owen chose to start building (option B of a proposal). Built and tested on made-up games
([gga_agent/brains/thinker.py](gga_agent/brains/thinker.py)).
- **In the sample games, 2026-12-27:** 2 minutes each, it ran without errors and made the skill library's
  decisions, one for one: free play never got a turn ([log](experiments/log.md)). Whether it ever scores
  differently from brain 2 is not shown.
- **In 10 minutes, 2026-12-28:** nearly the same (D32).
- **What the first version does:** every 2 s the model is asked for the score, in a thread beside the play, so no
  decision waits for it. When the library's own pick has earned nothing over two slices of 30 s of play, the plain play
  underneath it (the Experimenter, or random controls with a mouse) gets one slice. If that earns, it keeps the game,
  and after every four such slices the library gets one: it takes the game back if it earns three quarters of what
  free play averaged. If free play earns nothing either, the library gets the game back at once, and the next turn of
  free play comes later: after 4, then 8, then 16 dry slices.
- **What counts as earning:** the score believed is the middle one of the last three numbers read. A rise counts once
  the score has stayed above where it rose from. A fall is a new round and takes nothing back. After every change of
  way the numbers start afresh, so each way is judged on what was read under it.
- **Why only the score:** it is the one thing the model has been shown to read ([log](experiments/log.md)). Whether it
  can pick a skill or point at something is untested, and in one game it takes play for a menu. One new thing at a
  time, so that what it does to the score can be seen.
- **Left out of D25 for now:** the model's own choice of skill, where to point, and the note to itself. Where to
  point has since been tested and stays out (D30).
- **With no model, no score on the screen or no answer,** it is the skill library, decision for decision.
- **Each limit, when it fires wrongly:**
  - **A score that never moves, a number that is not the score, or nothing readable under free play:** free play gets
    15% of a 10-minute game at most.
  - **One misreading, or a number that comes and goes:** nothing happens.
  - **A misreading that lasts and looks like a rise:** under the library's pick, nothing is dropped, which is brain 2.
    Under free play, free play keeps the game, but every fifth slice the library can take it back. If only free play
    is misread, it can hold four fifths of a game, at the Experimenter's or Tryout's level.
  - **A pick that earns a little, where free play would earn much more,** is never dropped.
  - **Free play that truly is the better player** gives every fifth slice to the library: up to a fifth of its lead.
  - **The three quarters:** the library's one slice starts blind for about 6 s, until three numbers are read, so it is
    asked for less than the full average. Set by reasoning, not by a run.
  - **No answer from the model's server:** three questions, then none until 60 s after the last one. A new game
    starts counting afresh.
- **Known from the reading test:** in Asteroid Capitalist "$ 0" is read as 50. After a round that ended below 50 this
  is a false rise at the next start. It can make a dry slice look like an earning one, not the reverse.
- **Turned down:** a turn of free play in every game whatever the score does (it costs every game where the library
  is the better player, and the library won the comparison, D21). And letting the model choose the skill at once.
- **What the rules ask of it:** the question names no game. The score comes from the picture alone. What was read in
  one game is cleared for the next, and an answer or a failure still on its way is thrown away.

### D27. A key that only restarts waits until the screen has stood still for 6 s
**Default,** after Owen chose to fix the restart found the same day (D23).
- **What:** controls.py lists the keys a brief names only for starting again (restart, again, retry), not those it
  also names for the first start. After a quite still screen the body tries its other ways first and holds those keys
  back until the stillness has lasted 6 s. While it holds, any change sends it back to play.
- **Why:** a running game that stood still for 4 s or more was restarted at nearly every such scene. Now none is, up
  to 6.0 s, under any of four brains in the made-up game, where the still scene looks like play
  ([log](experiments/log.md)).
- **Cost when it fires wrongly:** a real game over on a still screen that needs such a key is restarted late, once.
  After the key has worked at the end of a full wait, the body no longer holds it back in that game. Blarglike is
  such a game: 3.2 s lost once, in 2 minutes. In the made-up game the first restart took 6.0 to 7.0 s, later ones
  2.6 s or less.
- **What it does not cover:** a scene that stands still for 8 s or more still costs the game. And once a game has
  shown a real still game over, or lost one long scene, its later scenes are unprotected.
- **Found in review, open:** a card that fills the screen is remembered as a start screen, and the next one gets the
  restart key within a second (2 games lost at 7 cards of 3 s, before and after this change). A brief that names start
  and restart in one sentence gets no protection, and one that says "play" and "retry" for the same key has that
  key held back once. A still help page in a game with a restart key is left more slowly.
- **It stays as it is (Owen, 2026-12-27).** It passed the rule written before its runs, and the review says Fix
  first. The open findings above are kept as known limits, not patched: the next effort goes to the rules page and
  a first submission.
- **The 6 s is a judgement.** No sample game has a still scene to measure.
- **Turned down:** holding back every time (3 s at each game over in a game like Blarglike), holding back Escape as
  well (it is needed to leave a still help page, and neither way is tested on a real game), and remembering what an
  end screen looks like (one more threshold to get wrong).

### D26. If a model is trained, it is a small Lumine. A plan only: D8 still holds
**Owen** asked for the plan (option B of a proposal). The details are **Default.** Nothing is built.
- **When:** D8's condition, now with a measure: the thinker (D25) passes the reading test and still scores no higher
  than the skill library on Kaggle. And the rules must allow outside training data (open, above).
- **Before any training:** try the open models that were already trained to press keys, as they are. Lumine 2 and
  NitroGen have open weights by their abstracts ([references](references/README.md)); neither paper has been read here,
  and both learned from other kinds of game than ours.
- **What would be trained:** small added weights (LoRA) on the same small vision model, so that it writes the action
  itself, as Lumine does: one line of text per decision, where the pointer goes and then the keys held in each slice of
  the next 200 ms. That line turns into the `sequence` action as it stands. The thought of D25 stays in front of it.
- **Where the examples come from:** the scripted players, with `--record`. They act through the agent's own tools every
  200 ms (D10), and that was done so their play could be copied. Only the picture and the action go into the examples,
  never the game's inner state. Lumine drops 95% of the moments where nothing is pressed; so would we.
- **The risk is D8's reason:** four games by one author teach those four games. Three answers, none tested: more of our
  own games with a look that changes every round (colours, sizes, layout); one of our games, held back, says when to
  stop training, not the training loss, and decides nothing else (D11); and the sample games are never trained on, so
  they stay a fair check before Kaggle.
  In the paper a 2B model got worse with more data while its loss kept falling (read off a chart, page 18).
- **How much data and time:** not known. From the paper: 15 hours were enough for the thinking stage (64 GPU-hours on
  H100 cards, for a 7B model with 20 frames a look), and 200 hours without the long first stage gave 79 to 90% on its
  simple tasks, in the one game it was trained on. An hour of our play is 18,000 decisions before the idle ones go.
- **Turned down:** recording human play, the paper's main source (70 paid players; nobody here plays for a baseline,
  D18). Its first stage (19,008 GPU-hours). Training on the sample games, or on the agent's best rounds in them (D8).
- **Steps and stops:** in [PLAN.md](PLAN.md).

### D25. Brain 3 is a thinker over the skill library, not a model that presses the keys
**Owen** chose to record it (option B of a proposal). The details are **Default.** A first version is built (D28). The shape is Lumine's
([paper](https://arxiv.org/abs/2511.08892)), cut down to the part that needs no training.
- **What it is:** the skill library keeps playing every 200 ms. Every few seconds a small vision model looks at one
  picture and the controls text and writes one short line: which skill to use, where to point, the score it reads, and
  a note to itself. The note is all it remembers, and a new game clears it.
- **What it adds to brain 2:** something better than fixed rules to pick a skill (D20 left that for later), and a sign
  of progress, the score as a player reads it. With that, a skill that earns nothing can be dropped (D24, "worth taking
  later").
- **Why this cut,** in the paper's own numbers: thinking was its cheap part (15 hours of examples) and took a long
  mission from 6.6% to 53.4% without any memory of frames. An untrained model pressing the keys was its weak case:
  32.3% for the best one, with the game paused, against 87.0% trained.
- **If the model says nothing,** or something that cannot be read, the library's own rules pick, as now.
- **Speed:** the thought runs beside the play, so it need not fit in 200 ms and may use a full-size picture. Whether
  the contest's runner lets a brain do that is open (above). If not, a thought costs a decision or two, with the keys
  still held, which the paper accepts too (234 ms with a thought, 114 without).
- **Rules that must hold:** nothing in the question names a game. The score comes from the picture alone, never from a
  reader. A brain that waits for its model in a turn-based game only skips, so the body leaves the game alone (D23).
- **Turned down:** the model pressing the keys itself every 200 ms, which was brain 3 until today. It comes back only
  with training (D26). And 20 frames of memory: the paper did best with 10, a model trained with none scored 69.6%
  against 71.7% on short tasks, and here every extra frame costs reading time.
- **First, before it is built:** does the small model read a screen at all? Its timing run judged no answers, and it
  said NONE on every Off Line frame shown. The test and its rule are in the [log](experiments/log.md). Run since: see the last point.
- **Not decided:** how often it thinks (in the paper, about every 3 to 6 s), which model, and how it is served.
  Settled since for local runs: every 2 s, `qwen3.5:4b` (D28), served by Ollama inside WSL (D29). How it is served
  on Kaggle is open (above).
- **How it is ranked:** with the 4B model it runs fully here, so local runs can filter it first (D4). Kaggle decides.
- **After the reading test, 2026-12-27:** by the rule written before the run, brain 3 is built on `qwen3.5:4b` with
  pictures of 640 pixels. The score was in range in 36 of 40 frames of Asteroid Capitalist and 22 of 25 of Off Line
  (one run, [log](experiments/log.md)). It took most of Off Line's play for a waiting screen, so brain 3 uses only
  the number in its answer: the body decides whether the game is on (D14). The question still asks for both words,
  because that is the wording the test measured.

### D24. One brain 2: the version built around finding the player is dropped
**Owen,** after a review of both. Two versions of brain 2 were built on 2026-12-26 in separate sessions, neither aware
of the other. The one in D20 and D21 stays. The other leaves the code.
- **What the dropped one was:** Owen chose its shape, that of
  [Spectator+](https://github.com/owenpkent/Nimbus-Adaptive-Controller) (ours, MIT): what finds things on the screen kept
  apart from what steers, and skills that are bounded, say why they stopped (settled, lost, still, timeout) and leave
  nothing held. A probe wiggled the direction keys to find the player. The picker counted, per second of use, whether
  the game kept going and showed something new.
- **Why dropped:** the probe expects a small player on a still scene. That fits one sample game of four, and the review
  found it to be the design and not a setting: the probe never checks which way anything moved, so a view that follows
  the player defeats it. The brain was never compared with another; the kept one won a comparison (D21).
- **Kept from that session:** the body change (D23), the 8 cores (D22), the timing of a vision model and what the probe
  measured in each sample game ([log](experiments/log.md)).
- **Worth taking later:** skills that end with a reason. In the kept brain, Aim and Repeat are never dropped for lack
  of progress (review, [log](experiments/log.md)).
- **Numbers:** in that session's copy, which was never pushed, D22, D23 and this entry were D20, D22 and D21.

## 2026-12-26

### D23. A still screen counts once the brain sends anything but skip
**Default,** after Owen chose to fix the slow restart. Before, stillness counted only after a real key or button
(D19). Now a program that holds nothing counts too.
- **Why:** in a game with no direction keys, most of Tryout's programs hold nothing. A frozen game-over scene then went
  unnoticed until the brain happened to press: up to 7.4 s in the made-up runner game, now 3.0 s or less (longest wait,
  seeds 0 to 7, each of three brains: Tryout, the Experimenter and the brain since dropped, D24).
- **Kept:** a brain that only skips is waiting on purpose, such as a slow model thinking in a turn-based game. The body
  leaves that game alone.
- **Cost when it fires wrongly:** a brain that sends empty programs in a turn-based game has its keys tapped for it. In
  the made-up grid game that was 6 checks and 8 moves in 60 s, and each check comes later than the one before.
- **Turned down:** counting any stillness (the body would play a turn-based game for a brain that is thinking), and
  making Tryout press more (it changes the floor every comparison uses, and leaves the body open to the next quiet brain).
- **Not touched:** a frozen scene with a blinking prompt, which still takes 6.6 s in its first three rounds. And a
  mouse-only game with no listed keys, which still needs 20 real clicks before the body checks (found in review).
- **Kept after the runs, 2026-12-26:** the four sample games played out exactly as before, decision for decision. Rooftop
  Run was outside play 31% of the time against 33%, one run each. The gain is real only in the made-up game so far.
- **With the kept brain 2, 2026-12-27:** in the runner game its longest wait fell from as much as 4.4 s to 2.8 s, like
  the Experimenter's (seeds 0 to 7). Every other made-up game played out with the same numbers as before the change.
  The skill library then played the four sample games on this body and on the old one, 2 minutes each: the same,
  decision for decision, in all four ([log](experiments/log.md)). The comparison behind D21 was run without this
  change, on other seeds and for 4 minutes. That it would come out the same is likely, and was not run.
- **A limit found on 2026-12-27, fixed for scenes of up to 6 s by D27:** a running game that stands quite still, with no key answering, is taken
  for a game over. Up to 2.4 s costs nothing. From 4 s on the body presses the restart key the brief names, and a
  made-up game lost its progress at 6 such scenes of 6 or 7, under every brain that sends anything. This is older than
  this change for brains that press keys (5 or 6 scenes under the old rule); the change adds brains that send empty
  programs (none before, 6 of 6 now). A brain that only skips is never restarted.

### D22. On the 5090 machine, a game gets 8 cores
**Default.** `LP_NUM_THREADS=8 taskset -c 0-7`, still one game at a time. WSL shows 16 of that machine's 32 threads, so
8 is half of what a run can see and a quarter of the machine. The Linux desktop keeps 4.
- **Why:** on 4 cores Blarglike ran at 0.90 and Cavebots at 0.92, under the 0.95 bar. On 8 both ran at 0.98. One
  2-minute run each ([log](experiments/log.md)).
- **Not tested:** 10-minute runs, two games at once, a model loaded at the same time, and how the desktop feels during
  a long batch.

### D21. The skill library becomes the base
**Default,** by the rule written before the runs: 0.097 to the Experimenter's 0.069 and Tryout's 0.063, ahead on all three
seeds (27 runs of 4 minutes, [log](experiments/log.md)).
- **Tryout stays** as the yardstick. The Experimenter stays in use inside the library, for key games no skill fits.
- **What it rests on:** 87% of the lead over the Experimenter is Aim in Asteroid Capitalist, a game used while building it. It is not shown
  to play unseen games better.
- **Turned down:** waiting for more seeds. They would repeat the same three games, and cannot answer that.

### D20. The skill library starts with three skills, picked by how the game behaves
**Default.** Explore for games that wait for a key, Aim for mouse games where things move by themselves, Repeat for short
rounds with keys. Everything else falls back to the Experimenter (keys) or random controls (mouse).
- **Why these:** each one uses something seen in the run records. Random play wastes moves on walls, clicks where
  nothing is, and starts from nothing after every loss.
- **How it picks:** simple rules on what the screen does and which controls the brief names, not a model. The plan said
  "small model"; that waits until there are enough skills for the choice to be hard.
- **Aim prefers colourful things** over grey ones. That is a guess about how games are drawn, and it was made while
  looking at Asteroid Capitalist, so it may not carry over.
- **Turned down for now:** steering by sight, timing jumps, matching puzzles and dragging. Each needs more work, and
  these three can be judged first.
- **Body change:** the wait after a start is now always the same number of decisions. Rounding made it vary by one,
  which broke Repeat.

### D19. Restart with what worked last, and simpler checks for life
**Default,** after Owen chose to fix before pushing. The start that worked last goes first, then the keys the brief
names, then Escape, then the rest. Any tap or click counts when judging a still screen.
- **Why:** the old order pushed a key that had just worked behind up to 11 other tries, in short rounds and
  turn-based games.
- **Cost:** a game whose picture hardly changes gets one extra look for another start button, about 6 seconds, once.
- **Turned down:** one general test, "does the screen change more after my input than without it?". The recorded runs
  show no difference between the two.
- **Kept after the rerun, 2026-12-26:** restarts take about half as long in Ice Burrow, and a little to a lot less in
  Rooftop Run. Off Line pays the 6 seconds once per run. No sample game scored clearly worse.

### D18. Our games' reference scores come from the scripted players, over 4 minutes
**Default.** 117, 4,100, 201 and 128 (salt `ours-1`). So 1.0 in our games means "as good as a player who sees inside the game", not the
human level the contest uses. The two scales must not be averaged together (D11).
- **Turned down:** a human score. Nobody has played them for a baseline yet.

## 2026-12-25

### D17. The Experimenter becomes the base, on a near tie (replaced by D21)
**Default.** The rule written before the first comparison was "higher average becomes the base". On the rerun it has
0.071 to Tryout's 0.069, which is within the noise. It is adopted because the rule says so and because later brains can
reuse its trials, not because it is shown to play better.
- **Tryout stays** as the yardstick: a new brain has to beat both.
- **Known weakness:** it earns less than Tryout in Asteroid Capitalist in all three comparisons. Not explained yet.
- **After the rerun of 2026-12-26:** 0.074 to Tryout's 0.075, still a tie. It stays the base because its trials can be
  reused, not because it scores higher.

### D16. Working rules live in AGENTS.md
**Owen** asked for the approach of another of his projects to be learned from. Taken over: numbered decisions cited from the code,
rules that must not break, and a checklist for what tests miss. [CLAUDE.md](CLAUDE.md) only points to
[AGENTS.md](AGENTS.md), so every tool reads the same rules.
- **Turned down:** a log of AI use. That project's brief asked for one, and nothing here does.

### D15. Keep this file
**Owen.** Decisions were spread over the plan, the run log and conversation.

### D14. Game over means "looks like a screen we started from"
**Default.** The body remembers each start screen and treats a return to something similar as a game over. A wrong
guess costs about 1.6 seconds and that screen is then forgotten. Before calling a still screen a game over, it taps
every listed key once.
- **Why:** measured on recorded frames. In Asteroid Capitalist the game-over screen differs from the start screen in
  about 22% of cells, and live play in 35% or more.
- **Turned down:** watching only for stillness (missed menus with moving backgrounds, and took walls for a game over).
- **Known gap:** a game-over screen that looks nothing like the start, in front of a moving background.
- **Correction, 2026-12-26:** in a scrolling game a wrong guess can seem confirmed, because the picture changes anyway.
  Then the screen is not forgotten, and the mistake can repeat.

### D13. Build the four games before the first Kaggle submission
**Owen** (option A). The review advised the opposite order. The games test exactly what was broken, and a first
submission with that fault would have told us little.

### D12. Four of our own games, not twelve
**Owen,** after an independent review. Rooftop Run, Gem Swap, Ice Burrow and Cargo Sort. At most one week.
- **Why:** the agent was failing at starting and restarting, so varied menus and endings matter more than many
  genres. The first list was all real-time and missed turn-based play, dragging and right-clicking.
- **Turned down:** twelve games in three batches. The other ideas are kept in [experiments/games.md](experiments/games.md).

### D11. Our games are for building, never for ranking
**Default.** Games by one author feel alike, so a good score on them may not carry over.

### D10. The scripted players use the agent's own controls and timing
**Default,** from the review. They can see a game's inner state, but act every 200 ms through the same tools. Otherwise
their play could not be copied by an agent that only sees the screen.

### D9. The Experimenter is not adopted yet (replaced by D17)
**Default.** It won the first comparison 0.068 to 0.053, but the review found a loop that wasted 79% of its decisions
in Blarglike, and one of the three wins was by 0.0006. Fix, rerun on new seeds, then decide.

### D8. No training of our own models for now
**Default.** Use open models as they are. Revisit once the fast model plays: training is worth trying if it reads the
screen well but picks poor actions.
- **Why:** 28 of the 32 games are hidden, so a model trained on the four samples would mostly learn those four.
- **Turned down:** training a vision model from scratch (far beyond one GPU).
- **2026-12-27:** this entry still holds. What comes before training, and what it would look like, is in D26.

### D7. Order of the brains: Experimenter, skill library, fast model, watchers
**Default.** Least hardware first. The first needs no GPU, and later ones can reuse earlier parts.

### D6. One shared body, swappable brains
**Default.** All four ideas need the same starting and restarting, and sharing it means a comparison differs only in
the brain. The body is never told which game it is playing.

### D5. Build our own agent and try all four ideas
**Owen.** The goal is something to show: a clear, documented agent with good replays. Score comes second. Reusing
models, ideas and code is fine.
- **Turned down:** reproducing the best public agent first, as a review recommended.

### D4. Kaggle ranks the versions that need a model; local runs rank only what runs fully here
**Default,** from a review. The large model does not fit our GPU, and one participant's local scores did not track their
Kaggle scores (correlation -0.22 over nine versions). Brains without a model run here in full, so we do compare those
locally, as an early filter.
- **Replaces:** six comparison games by other people, each with a score reader and a human reference.

### D3. Between close versions, submit the higher average
**Default,** from a review. Keeping the simpler version unless the other is proven better gives away score.

### D2. Go/no-go on January 31: 0.05 above the no-model base
**Owen** approved 0.05. **Default** to keep it there after a later review called it too easy and 0.10 was proposed,
because this is a project to show. Still his to change.
- **Replaces:** "public score under 0.30", since scripts for the four sample games may reach 0.196 alone.

### D1. A score of 1 means human level
**Correction.** Kaggle's data page defines 0 as doing nothing and 1 as the human baseline. The organisers' benchmark
site uses another scale (1 is optimal), so the two are not compared directly.
