# Behavior-based robotics: what it gives an agent that already has its shape

Searched 2026-12-28, after Owen asked for a deep dive, by the method of his zeta-function research program.

> **Status.** Four surveyors, one theme each, on a question and seven clauses fixed before the search
> ([the question and the method](../research_notes/Behavior-based%20robotics/00_question_and_method.md)). Every source is
> marked by how it was seen. A separate helper then attacked the first draft: 11 attacks landed, 11 glanced, and the
> rest missed. This is the corrected version, and section 12 lists what changed.
> **Good for:** knowing which ideas of the field to leave alone, and which few faults to look for in our own records.
> **Not good for:** any claim that a change would raise the score. Nothing here was tested on a game.

## 1. The question and the answer

**Question.** What does behaviour-based robotics, and the work that grew out of it, offer this agent that it does
not already have: a tool, a measured result or a known failure, and not only a name for what is there?

**Answer.**

- **In architecture, nothing shown.** In the one broad comparison, in one family of simulated worlds, neither a tuned
  plan of priorities nor a hierarchy of votes won overall. No comparison on games was found. No result credits
  layering against the same parts in one flat program.
- **In known faults, a short list, and less of it is new to us than the first draft said.** The field's builders
  report a behaviour that fails without saying so, one that is chosen again for ever, and a recovery state that
  outlives its cause. One of these is open in our agent, and our own review had already found it: skills are not
  dropped for lack of effect ([log](../../experiments/log.md), 2026-12-26; D24). The search adds the builders' cures
  and two smaller readings of our code (section 6). Whether any of it costs score is unmeasured.
- **In measurement, one warning and one gap.** The warning: in two settings with a small budget, random play matched
  or beat named methods on games. The gap: a reactive skill library against random play, on unseen games, from the
  screen, in real time, was not found measured anywhere.
- **The step that stays missing** is a sign, without the score, that a skill is working. Relatives of the obvious sign
  have been tested by others and go with the score only loosely (section 8).

## 2. The field in ten lines

Background from general knowledge, not fetched for this section.

- **The idea (Brooks, 1986).** Build a robot from small behaviours, each wired from sensing to acting, with no shared
  model of the world. Higher behaviours can suppress lower ones (the subsumption architecture).
- **The variants.** Blend the behaviours' outputs as forces (Arkin). Let them vote on actions (Rosenblatt). Let
  activation spread between them (Maes). Order them as an animal's drives are ordered (Tyrrell, Blumberg).
- **The retreat to three layers (Gat, Firby, Bonasso, 1990s).** Fast behaviours at the bottom, a sequencer that turns
  them on and off in the middle, a slow planner on top that advises.
- **In games.** Pengi (1987) and Sonja (1990) played arcade-style games with no plans, by rules over a few things
  named by their role, such as the-bee-that-is-chasing-me. Game studios later settled on behaviour trees.
- **Now.** A large model on top of fast skills or reflexes, in robots and in game agents.

## 3. Our agent in the field's terms

From [skills.py](../../gga_agent/brains/skills.py), read by me, and from `thinker.py`, `watchers.py` and `body.py`,
read by the attacker. Read, not run.

| The field's term | What the agent has | What the field would ask |
|---|---|---|
| Behaviours | Explore, Aim, Repeat, and a fallback that tries keys | |
| Arbitration | The branch (watch, Explore, Aim or Repeat) is chosen rarely, by the controls text and by whether the screen waits. Within it the fallback takes single decisions or rounds | See the counts below. Brain 4's mouse skill draws aim, hover or drag at random on every decision |
| A behaviour that knows it is failing | Explore gives way when the screen will not rest. Repeat is dropped when the same moves stop giving the same screens. Aim hands over only when it finds nothing to aim at | No skill is dropped because its actions have no effect. Known since 2026-12-26 |
| Giving a turn away and back | Brain 3 has it: a pick that earns nothing loses its turn, gets it back later, with a longer wait each time and a different bar to return | Brain 2 has none at the level of skills |
| A supervising layer | The body: start, notice the end, start again (D14). It also bounds a still screen | `ended()` resets Explore, Repeat and the fallback, not Aim. Aim's target ages out in under a second; its measure of variety lasts the game |
| A slow layer that advises | Brain 3: the model reads the score. Brain 4: the model reads the controls text once a game (D38) | Brain 4's answer is about a text and cannot go stale. Brain 3's reads carry no time and are not cleared on a restart: a small point |
| Held keys | Aim's step ends with key and button held. A wait that follows leaves them down. One case is handled, in brain 4 | Not covered in general |
| Seeing without a model | [sight.py](../../gga_agent/sight.py): small pictures, differences, blobs, what moved with a key | |

How often the label of the acting skill changes, in four 10-minute games of brain 2 already on disk (seed 21, my count):

| Game | Decisions by skill | Changes of label |
|---|---|---|
| Asteroid Capitalist | aim 2,929, random 6 | 10 |
| Blarglike | explore 2,713, watch 15, experiment 6 | 2 |
| Cavebots | aim 2,805, random 98 | 162 |
| Off Line | repeat 2,132, vary 369, experiment 263, watch 15 | 76 |

One skill holds 77% to 99% of the decisions in every game. The changes are hand-overs to the fallback and back, not a
contest between rivals. The first draft said the choice was made once and could not dither; that was wrong for two
games of four.

## 4. The seven clauses

Answers were fixed in advance: measured (a comparison with numbers), demo (shown working, no comparison), argued
(prose only), not found.

| # | Clause | Answer | Strongest source |
|---|---|---|---|
| C1 | A better way to choose between behaviours than fixed priority rules | **Measured,** in simulated animals and small robots. No scheme won overall. On games: not found, and one kind (utility scores) was not searched | Tyrrell 1993 [1], Bryson 2000 [2] |
| C2 | Reactive systems playing video games | **Measured** on games the builder knew. On unseen games: measured for turn-based entries only. From the screen, in real time, on unseen games: **not found** | NetHack 2021 [9], GVGAI [8], ARC-AGI-3 [11] |
| C3 | Adding behaviours without breaking old ones | **Demo.** No study measures old behaviours getting worse as new ones are added | Brooks [5], Gat 1998 [4] |
| C4 | What goes wrong where a slow layer joins fast ones | **Measured, thinly.** One comparison with and without the slow layer in simulation, and our own | Blythe and Reilly 1993 [15], D32 |
| C5 | Learning which behaviour to use in a short run | **Measured** on robots with a feedback signal the designer made. With no reward, in one short unseen real-time episode: **not found** | Mataric 1994 [17], Maes and Brooks 1990 [16] |
| C6 | Seeing without a world model | **Demo.** No comparison against frame differencing | Horswill's Polly 1993 [18] |
| C7 | Since 2022: does a fast layer under a large model earn its place by ablation | **Measured** where the model writes the fast layer. For a hand-written one on unseen games: **not found** | AutoPILOT 2026 [22], ViCoR 2026 [23] |

### C1. Choosing between behaviours

- **The one broad comparison** put six schemes in one simulated animal world. Mean fitness: a hierarchy in which
  behaviours add votes over actions 8.31, flat winner-take-all 6.23, strict hierarchy 6.11, a hydraulic drive model
  2.71, spreading activation 0.25 [1].
- **The reply:** a much smaller prioritised plan with habituation won three of that author's four worlds, the voting
  hierarchy won the fourth (13.38 against 11.23), and overall the margin was not significant [2]. The plan's six
  thresholds were tuned over thousands of trials, which is the designer's hand again.
- **Smaller comparisons.** Built-in persistence gave longer bouts and less switching on a robot [3]. Blending two
  targets' pulls lost 4% against simply picking the better target, in 50,000 simulated cases, and even the best
  possible compromise gained about 1% [26].
- **Reading.** The large gaps are between a scheme with a design fault and one without. Among sound schemes the gaps
  are small. Persistence itself was shown to matter in two small studies [3][24], and was not taken out and put back
  in the main one.

### C2. Reactive systems in video games

| Setting | Result | The builder knew the game? |
|---|---|---|
| NetHack Challenge 2021 [9] | The best symbolic bot's median score nearly three times the best neural one's | Yes, in thousands of lines |
| Mario AI 2009 [10] | Best rule-based entry cleared 11 of 40 levels. Search with the game's physics 40. Learned entries 8 and 3 | The game yes, the levels no |
| Ms Pac-Man read from the screen, 2009 to 2011 [12] | Rule-based controllers led until 2011, far below good human players | Yes |
| GVGAI learning track 2017, 5 minutes of practice a game [8] | Winner 184 ranking points, random play 178, the other entries below random | Yes: the ten games were public, two test levels were not. Agents got the game's state and score, not the screen |
| ARC-AGI-3 preview 2025, held-back games [11] | First place: an entry that learns which actions change the screen. Third: a hand-written explorer, 10 levels at 4,000 actions against random 6 | No. The 10 is a re-run after a bug was fixed, and 7 of the 10 are in one game |
| Pengi 1987, Sonja 1990 [6][7] | "plays Pengo badly"; "The thesis describes no experiments" | Yes, their authors wrote the games |

- **What worked in the hand-written explorer was its memory, not its rule.** Its own ablation: random 6 levels,
  favouring untried actions 6, keeping a graph of the states seen with a way back to an untried one 10. Its authors
  say this "assumes deterministic, fully observable environments" [11].
- **Pengi and Sonja never read the screen.** Their vision reached into the game's own state [6][19]. Sonja's advice
  was typed with the game stopped, from a fixed table of phrases [7].
- **Reactive libraries grow costly.** Half of Sonja's central code went into finding a way around things [7].

### C3. How far these systems grew

- **Counts reached:** three layers on Brooks's robots by 1987 and six in simulation; 57 small machines on the
  six-legged Genghis, added in eight steps, "strictly additive" [5]; over 40 behaviours on the can-collecting Herbert.
- **Where it stopped:** Herbert "appeared to represent the limits of what could be achieved with Subsumption" [4].
  The builders of the humanoid Cog expected that running all its subsystems at once would give "incoherence and
  interference among the subsystems"; they had not yet shown one coherent whole [27].
- **For us:** three skills is far below any limit seen. Growth is not our risk.

### C4. Where the slow layer joins the fast ones

Faults named by builders. "Observed" means it happened to their system; "argued" means it is their reasoning.

| Fault | Where | Kind | Their fix |
|---|---|---|---|
| A failed method that changes nothing is chosen again: "such a loop could continue indefinitely" | Firby's RAPs [13] | Observed in design work | A loop detector: demote, retry later, then fail |
| A false obstacle was "deleted after approximately 2 s, but the adjustments [...] persisted", and the car was "left [...] in an escalated state of blockage recovery" | Two robot cars colliding, DARPA Urban Challenge [14] | Observed, once | Timers and limits on recovery states |
| A behaviour runs on after it has stopped working | Gat [4] | Argued | Behaviours must "fail cognizantly": notice it and say so |
| The plan is out of date before it arrives: "the world may change during the planning process" | Gat [4] | Argued | A plan is advice, not a program |

- **Ablation in the field:** a simulated household robot with and without its planner, 10 runs each. With the planner
  it did worse under time pressure. It did better on two side tasks, which its authors say is "not attributable to
  our architecture" [15].
- **Ablation here:** brain 3 against brain 2, the same play with and without the slow layer, 42 games, no difference
  in score (D32).
- **What the builders converged on:** the slow layer advises or selects and stays out of the fast loop; each skill is
  built to notice its own failure; every wait has a time limit.

### C5. Learning which behaviour to use

- **Fastest:** the robot Genghis learned when each leg behaviour may run in about 10 minutes, or 1 minute 45 seconds
  with the search ordered by hand. Its signal: a wheel behind it turned (good), its belly touched the floor (bad) [16].
- **Best measured:** foraging robots, 15 minutes, 20 trials, three kinds of feedback. Reward for the goal alone: at
  most a third of a 16-row policy learned. Rewards for sub-goals: at least half. Sub-goals and hand-made "progress
  estimators": at least two thirds [17]. One robot type also held a behaviour "unnecessarily long" until progress
  estimators ended it.
- **Without any reward:** the entry that won the ARC-AGI-3 preview learned, during play, which actions change the
  screen. Turn-based, and seen here through a summary only.
- **In every robot case the designer chose the signal,** and the signal was much of the answer.
- **For us:** 10 minutes holds 20 to 30 trials of a skill. That is enough to drop a dead skill and not enough to tune
  a policy.

### C6. Seeing without a model

- **The nearest thing to our sight:** the robot Polly steered through its building on 64 by 48 pictures at 15 frames a
  second, treating anything with an edge as not floor. Its author lists what broke that: shadows, the border between
  two carpets, a moved chair [18].
- **Its habit worth taking:** state the assumption a cheap test rests on, and check that it holds before using the test.
- **Markers:** a few pointers bound to things by their role. On real pictures they sat on colour blobs [19]. The known
  fault: an agent that sees only what it points at takes different situations for the same one [20].
- **Flow tricks** (things that grow are coming closer) worked on a robot that chased and fled: 70% of chases and 40%
  of escapes ended rightly [21]. They suit a first-person view, which most browser games do not have.

### C7. A fast layer under a large model

| System | With the fast layer | Without | Tested on games it was built on? |
|---|---|---|---|
| AutoPILOT, 120 browser games its authors gathered [22] | 68.6% success | 64.7% without controllers, 67.5% without macros, 45.8% without both | Not stated |
| ViCoR, 20 hard games [23] | 45.6 progress | 40.9 with the small model taken out of the reflex (detectors kept). Another team's agent: 40.1 | Yes: reflexes refined over 5 runs of the same game |
| A contest entrant's own six games [25] | 0.873 | 0.787 without its checked controllers | Yes: the author built the games. An anecdote |

- **Who writes the fast layer:** the model, as code, in the first two. The entrant mixes hand-written reflexes with
  code the model writes.
- **Is it only speed?** Partly tested. A fast model asked on a timer scored 42.3 against 58.8 for reflexes set off by
  what they see, on four games [23]. AutoPILOT beats its baseline with the clock stopped as well (73.1% against
  56.1%), and credits the rest to carrying out a whole plan from one call [22].
- Both main papers were read from their PDFs by the attacker, and the rows above match.

## 5. The control: what it killed and what survived

The control asks of every success: would the builder's knowledge of that one task explain it as well as the
architecture? And were the same parts ever tried without the architecture?

**Killed:**

- Every claim that an architecture, as such, makes an agent work on tasks its builder did not see. No result tests it.
- Pengi and Sonja as evidence for playing from the screen, or for unseen games.
- NetHack as "rules beat learning" for us: it shows rules carry across levels of a game known in depth.
- "Learning each behaviour apart beats one learner": the modular learner also had three tailored rewards against one.
- The robot vision results as evidence for unseen worlds: each ran where its builder expected.
- "Try what you have not tried" as a method by itself: it did no better than random in its own ablation.

**Survived, as observed:** endless retry of a method that changes nothing; a recovery state left on after its cause
had gone; a behaviour held too long; switching back and forth without persistence.

**Survived, as argued only:** stale advice from a slow layer; interference between parts that share state.

**The control turned on this report.** Its readings of our own code are readings. The first draft made six of them
wrongly (section 12). The faults in section 6 are candidates until a run shows them.

## 6. What it gives, mechanism by mechanism

None needs a score. None is tested on games. The costs (a day or less each) are my guess.

| # | Mechanism | Cures | From | In our agent |
|---|---|---|---|---|
| 1 | Each skill states the effect it expects and a deadline, and reports "failed" | Silent failure | Gat [4] | **Open, and already known:** Aim and Repeat are never dropped for lack of effect (log 2026-12-26, findings 4 and 6; D24 lists "skills that end with a reason" as worth taking later). The search gives it a name and a cure, not a discovery |
| 2 | A skill that holds control with no effect loses it for a while, then may try again | Holding on for ever; endless retry | Blumberg [24], Bryson [2], Firby [13] | Brain 3 has it. Brain 2 has it for single keys in Explore, not for skills |
| 3 | On a switch or a restart, release held keys and clear every state | A state that outlives its cause | Fletcher et al. [14] | **A reading to confirm:** Aim is not reset by `ended()`, and keys held by one skill stay down through a wait that follows |
| 4 | Stay with a choice for a while once made | Switching back and forth | Blumberg [24], Girard [3] | **A reading to confirm:** brain 4's mouse skill draws aim, hover or drag afresh on every decision |
| 5 | The model's advice carries the moment it was read, and expires | Stale advice | Gat [4] | **Little to cure.** Brain 4's advice is about a text. Expiring it would throw away keys. Brain 3's score reads are not stamped: small |
| 6 | Count, for each skill, how often the screen answered while it ran and while it did not | A skill credited for a screen that moves by itself | Maes and Brooks [16] | Weak, by section 8. D19 turned down a whole-screen form of it on our records |
| 7 | A few things named by role, each on a cheap test whose assumption is checked first | Tests used where they do not hold | Horswill [18][19], Agre and Chapman [6] | Aim prefers colourful things, on a stated guess (D20). The check is not there |
| 8 | Keep a graph of the screens seen, with a way back to one that has an untried move | Wandering | ARC-AGI-3 explorer [11] | Explore keeps places, in games that wait. Whether it can find its way back to an untried one was not checked |

To look at first: 1, because it is already on our own list; then 3 and 4, because each is one reading away from a
yes or no.

## 7. Left alone, and what would reopen each

| Idea | Why not | Reopen if |
|---|---|---|
| Blending the outputs of two skills | Two keys have no average. Lost to picking one, where measured [26] | A game with a continuous control and two aims at once |
| Spreading activation between behaviours | Lost badly in the one comparison [1] | Never, on this evidence |
| A full vote over actions each tick | Our skills mostly drive different controls. It won one world of four [2] | Skills that share one control |
| Learning the choice of skill during the game | Every robot result needed a reward or a hand-made progress signal [16][17] | A sign that goes with the score (section 8) |
| A library of visual routines after Sonja | Half its code went into one of them, for a game its author wrote [7] | A reader that points well (D30, D34) |
| Tricks from optic flow | First-person views only [21] | A first-person game among the 32 |
| More layers | No measured benefit against the same parts in one program | Skills grow past what one file of rules can hold |
| Expiring the model's advice | Nothing found for it to cure (mechanism 5) | The model starts to advise on what it sees |

## 8. The step that stays missing

Mechanisms 1, 2 and 6 need a sign that a skill is working. The agent is not given the score. The nearest sign it has
is "the screen answered my action". The first draft said nobody had tested whether such a sign goes with the score.
That was wrong. Its relatives have been tested:

- **Influence over what one sees ("empowerment"):** across three Atari games and Minecraft it went with the task's
  reward at R = 0.41. In one game the link was between 0.00 and 0.19. And "In Breakout, where almost all actions move
  the paddle and thus influence the input, the random agent achieves the highest empowerment" [28].
- **Curiosity with no reward at all:** in many games it lines up with the score, and "sometimes a curious agent can
  even do worse than random agent", where the score has little to do with seeing new things [29].
- **Our own records:** D19 turned down a whole-screen test, "does the screen change more after my input than without
  it?", because the recorded runs showed no difference.

So the sign is a loose guide at best, and fails in exactly the way feared: a game can answer every key while the
agent loses. The share of one skill's actions that the screen answered, as a reason to drop that skill, is untested
by anyone. Mechanism 1 asks less: not "is this skill winning" but "did the thing this skill expects happen at all".

## 9. What our records can and cannot show

- **Done here:** time in each skill and the changes of label, for four games (section 3). My prediction in the first
  draft, that changes would be few because the choice is made once, was wrong for Cavebots and Off Line.
- **Not in `steps.jsonl`:** whether the screen changed after an action. The file holds picture hashes only. It needs
  the recorded videos decoded (about 70 MB a game), or a new run that saves frames. Lines with no skill are the body's.
- **The link between "the screen answered" and the score** cannot be judged from what is on disk: Cavebots has no
  score, Blarglike's score takes three to five values a game, and runs of brain 2 and brain 3 on one seed are often
  the same play. That leaves about five runs on each of two games.
- **And the four sample games were used while building.** A fault that does not show there may still be in the
  hidden games, so a clean result would not clear mechanism 1.

If this is taken further, the next step is the smallest one: decode the videos of the two Aim games, and count the
longest stretch in which Aim's clicks changed nothing. The statistic and the rule for "this is a fault" are to be
written before looking.

## 10. Open questions, by how hard they are

**Hours, from what is on disk:**

- The count just described.
- Confirming readings 3 and 4 of section 6 in a made-up game of `tests/made_up.py`.

**Days, with a comparison:**

- Does a failure report in Aim raise the score? Prediction and rule in the log first, new seeds.
- Brain 2 against random play (Tryout) on games not built on. This is the measurement the search could not find
  anywhere. It would spend the reserved half of the practice pack, which the log keeps for the comparison of brain 4
  with brain 2. One way to have both: play Tryout as a third player in that same comparison, on the same seeds. That
  is Owen's call.

**Open in the field:**

- A hand-written reflex layer under a model, with and without, on unseen games.
- Any way of choosing between skills that is shown to help on tasks its builder did not see.
- A sign, without reward, that goes with the score closely enough to steer by.

## 11. Where the sources disagree

| Point | The disagreement |
|---|---|
| Hierarchy | Maes: a bottleneck. Tyrrell: a loose hierarchy is best. Bryson: a mostly strict one does as well |
| Compromise between behaviours | Tyrrell lists it as a need. Bryson and Crabbe found little value in it |
| Bryson against herself | Her abstract says her system "outperforms". Her text says the margin was not significant |
| How well Pengi played | "plays Pengo badly" (1987) against "a pretty decent game" (1988). No numbers either way |
| What Pengi saw | The 1987 paper says it "looks at the screen". The thesis says its vision reached into the game |
| Herbert | Brooks: over 100 pick-ups and hours of running. Gat: no record of one flawless full retrieval |
| Adding layers | Brooks: without touching lower ones. Hartley and Pipitone, as told by Gat: upper layers interfere |
| GVGAI 2017 | Its survey says the winner "won". Its table shows it six ranking points above random, and sixth of six on the practice levels |

## 12. The attack

A separate helper was told to find what is wrong with the first draft: to fetch quotations and numbers again by
another route, to try to break each "not found", and to check the draft's reading of our own code against the code.
Its report is [adversary_report.md](../research_notes/Behavior-based%20robotics/adversary_report.md). I checked the
findings about our own files before acting on them: the log and D24 entries are there, `ended()` does not touch Aim,
and the counts of label changes in section 3 are my own.

| # | The draft said | Verdict | Now |
|---|---|---|---|
| L1 | No source tests whether "the screen answered" goes with the score | Landed | Section 8 rewritten around three tests of its relatives |
| L2 | "Try what you have not tried" is the one method measured on unseen games | Landed | Its own ablation shows the gain is the graph of states. A learning entry placed first. Sections 4, 5, 6 |
| L3 | Advice that expires is one of the three mechanisms to look at first | Landed | Checked in the code: little to cure. Moved to "left alone" |
| L4 | The skill is chosen once and cannot dither | Landed | Counted: 2 to 162 changes of label a game. Sections 3 and 9 |
| L5 | Cog's builders "report" interference | Landed | They expected it. The fragment had lost its "if" |
| L6 | At least two faults are open in our agent | Landed | One, and our own review had found it. Section 1 |
| L7 | `ended()` clears all three skills | Landed | Not Aim. Section 3 |
| L8 | No study compared a faster model alone | Landed | One did. Section 4, C7 |
| L9 | Section 9's measurements can be made from `steps.jsonl` | Landed | Only the label counts can. Section 9 |
| L10 | The planner did better on two side tasks | Landed | Its authors say that is not owed to the architecture |
| L11 | A quotation from the Polly paper | Landed | The words were a surveyor's summary. Quotation marks removed |
| G1 to G11 | Eleven points of wording, labels and omissions | Glanced | Taken in: the voting hierarchy's one win, GVGAI's public games, the ARC re-run, the labels in C7, Mataric's middle arm, the cost of the Tryout comparison, held keys, our own D32 result, NetHack's "best against best" |
| M1 to M5 | Three "not found" claims; the numbers from Tyrrell, Bryson, NetHack, Mario, GVGAI, ARC, AutoPILOT and ViCoR; the other quotations; that Aim has no test of effect | Missed | Survived this attack |

Six of the eleven that landed were about our own code and records, which the surveyors had not read and I had read
in one file.

## 13. Limits

- **Not found means not found in what was searched.** The search logs, with their failures, are in the notes.
- **Not searched:** utility scores as a way of choosing; the Obstacle Tower; the Kaggle forum, which would not open.
- **Not read in the original:** Pirjanian's survey of coordination schemes, Hartley and Pipitone, Connell's thesis,
  Rosenblatt's voting architecture, Arkin's textbook, Kirsh's critique, Ullman on visual routines. What is said of
  them here comes from others' accounts.
- **Fetched again only from the same copy:** Tyrrell's thesis, and several others marked in the attack's table.
- **The answer to C7 rests on papers from 2026.** Their headline rows were read from the PDFs in the attack.
- **Our own code was read, not run.** No run yet shows a skill holding on with no effect.

## 14. Sources

Each notes file ends with a table of every source and its link.

1. Tyrrell, "Computational Mechanisms for Action Selection", PhD thesis, Edinburgh, 1993. [PDF](https://era.ed.ac.uk/bitstreams/a3a0f465-74df-438a-9a9d-5ed62a43d0da/download)
2. Bryson, "Hierarchy and Sequence vs. Full Parallelism in Action Selection", 2000. [PDF](https://jjb.conjugateprior.org/ftp/sab00-tyr.pdf)
3. Girard and others, "A basal ganglia inspired model of action selection evaluated in a robotic survival task", 2003. [PDF](https://eprints.whiterose.ac.uk/id/eprint/107036/1/Girard_et_al.pdf)
4. Gat, "On Three-Layer Architectures", 1998. [PDF](https://u.cs.biu.ac.il/~galk/teach/current/intsys/readings/on-three-layer-arch-tla-1998.pdf)
5. Brooks, "Intelligence without representation" ([PDF](https://people.csail.mit.edu/brooks/papers/representation.pdf)); "A Robot that Walks", AI Memo 1091, on Genghis ([PDF](https://people.csail.mit.edu/brooks/papers/AIM-1091.pdf)); "Elephants Don't Play Chess", 1990 ([PDF](https://people.csail.mit.edu/brooks/papers/elephants.pdf))
6. Agre and Chapman, "Pengi: An Implementation of a Theory of Activity", AAAI 1987. [PDF](https://cdn.aaai.org/AAAI/1987/AAAI87-048.pdf). Agre's thesis, 1988: [text](https://archive.org/download/DTIC_ADA205677/DTIC_ADA205677_djvu.txt)
7. Chapman, "Vision, Instruction, and Action" (Sonja), MIT AI-TR-1204, 1990. [text](https://archive.org/download/DTIC_ADA228626/DTIC_ADA228626_djvu.txt)
8. Perez-Liebana and others, "General Video Game AI: a Multi-Track Framework", [arXiv 1802.10363](https://arxiv.org/pdf/1802.10363); the GVGAI book, [chapter 5](https://gaigresearch.github.io/gvgaibook/PDF/chapters/ch05.pdf?raw=true)
9. Hambro and others, "Insights From the NeurIPS 2021 NetHack Challenge". [arXiv 2203.11889](https://arxiv.org/pdf/2203.11889)
10. Togelius, Karakovskiy, Baumgarten, "The 2009 Mario AI Competition". [PDF](http://julian.togelius.com/Togelius2010The.pdf)
11. Rudakov, Shock, Cowley, "Graph-Based Exploration for ARC-AGI-3 Interactive Reasoning Tasks". [arXiv 2512.24156](https://arxiv.org/pdf/2512.24156v1)
12. Pepels and Winands, "Enhancements for Monte-Carlo Tree Search in Ms Pac-Man", 2012. [PDF](https://dke.maastrichtuniversity.nl/m.winands/documents/CIG2012_paper_106.pdf)
13. Firby, "An Investigation into Reactive Planning in Complex Domains", AAAI 1987. [PDF](https://cdn.aaai.org/AAAI/1987/AAAI87-036.pdf)
14. Fletcher and others, the collision of two robot cars in the DARPA Urban Challenge, 2008. [PDF](https://people.csail.mit.edu/teller/pubs/FletcherEtAlJFR2008.pdf)
15. Blythe and Reilly, a hybrid and a reactive agent compared, 1993. [PDF](https://cdn.aaai.org/Symposia/Fall/1993/FS-93-03/FS93-03-001.pdf)
16. Maes and Brooks, "Learning to Coordinate Behaviors", AAAI 1990. [PDF](https://cdn.aaai.org/AAAI/1990/AAAI90-119.pdf)
17. Mataric, "Interaction and Intelligent Behavior", MIT AI-TR-1495, 1994. [PDF](https://ftp.mirrorservice.org/sites/www.bitsavers.org/pdf/mit/ai/aim/AITR-1495.pdf)
18. Horswill, "Polly: A Vision-Based Artificial Agent", AAAI 1993. [PDF](https://cdn.aaai.org/AAAI/1993/AAAI93-123.pdf)
19. Horswill, "Visual routines and visual search", IJCAI 1995. [PDF](https://ijcai.org/Proceedings/95-1/Papers/008.pdf)
20. Ballard and others, "Deictic codes for the embodiment of cognition", 1997. [PDF](https://homes.cs.washington.edu/~rao/deictic.pdf)
21. Duchon and others, "Ecological Robotics: Controlling Behavior with Optical Flow", 1995. [PDF](https://escholarship.org/content/qt5d64q7c0/qt5d64q7c0.pdf)
22. "AutoPILOT: A Visual Agent Harness for Real-Time Gameplay", 2026. [arXiv 2611.28202](https://arxiv.org/pdf/2611.28202)
23. "Acting by Intent, Reacting by Sight" (ViCoR), 2026. [arXiv 2611.18723](https://arxiv.org/pdf/2611.18723)
24. Blumberg, "Action-Selection in Hamsterdam: Lessons from Ethology", 1994. [PDF](https://characters.media.mit.edu/Papers/sab94.pdf)
25. A contest entrant's repository. [GitHub](https://github.com/LeowBrandon/Generalist-Gaming-Agent)
26. Crabbe, "Compromise Strategies for Action Selection". [PDF](https://www.usna.edu/Users/cs/crabbe/papers/ptrs-paper.pdf)
27. Brooks and others, "The Cog Project: Building a Humanoid Robot". [PDF](https://people.csail.mit.edu/brooks/papers/CMAA-group.pdf)
28. Matusch, Ba, Hafner, "Evaluating Agents without Rewards", 2020. [arXiv 2012.11538](https://arxiv.org/pdf/2012.11538)
29. Burda and others, "Large-Scale Study of Curiosity-Driven Learning", 2018. [arXiv 1808.04355](https://arxiv.org/pdf/1808.04355)

## 15. The notes behind this

In [research_notes/Behavior-based robotics/](../research_notes/Behavior-based%20robotics/):

- [00_question_and_method.md](../research_notes/Behavior-based%20robotics/00_question_and_method.md): the question,
  the clauses, the control and the rules, written before the search.
- [classic_architectures_and_arbitration.md](../research_notes/Behavior-based%20robotics/classic_architectures_and_arbitration.md): C1 and C3.
- [reactive_systems_in_video_games.md](../research_notes/Behavior-based%20robotics/reactive_systems_in_video_games.md): C2.
- [hybrid_layers_and_learning.md](../research_notes/Behavior-based%20robotics/hybrid_layers_and_learning.md): C4 and C5.
- [perception_and_modern_descendants.md](../research_notes/Behavior-based%20robotics/perception_and_modern_descendants.md): C6 and C7.
- [adversary_report.md](../research_notes/Behavior-based%20robotics/adversary_report.md): the attack, with each
  quotation fetched again and each reading of our code checked.
