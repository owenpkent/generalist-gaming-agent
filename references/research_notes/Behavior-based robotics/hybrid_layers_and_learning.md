# Surveyor 3: a slow chooser over fast behaviours, and learning which behaviour to use

Written 2026-12-28. Covers C4 (the join between layers) and C5 (learning behaviour selection in a short run).
Method and clauses: [00_question_and_method.md](00_question_and_method.md).

Tags: [TEXT] I saw the paper's own pages. [SUMMARY] seen only through the fetch tool's summary, including its short
quotes. [SECONDHAND] another paper's account or a search result. [MEMORY] none is used in these notes.
"My reading" marks my own inference.

## Short answer

**C4, what goes wrong at the join: MEASURED, but thinly.**

- One with/without comparison of the slow layer was found: a simulated household robot, 10 runs per cell. The hybrid
  was worse at the time-pressed task and better at two others, and its authors did not credit the architecture for
  the gains (Blythe and Reilly 1993) [TEXT].
- Gat says the deliberator can be removed and the robot still controlled, but gives no numbers in that paper
  (ATLANTIS 1992) [TEXT]. ARGUED.
- No count of join failures by kind was found. What exists is single incidents and builders' design rules.
- The kinds that recur: a slow layer acting on a stale picture; a fast layer that fails without saying so; the same
  choice retried for ever; a recovery or escalated state that outlives its cause; a skill held too long.
- The answer the builders converged on: the slow layer advises or selects, it does not sit in the fast loop; a skill
  is designed to notice its own failure; every wait has a timeout.

**C5, learning which behaviour to use within minutes: MEASURED for robots with a designer-made feedback signal.
NOT FOUND for reward-free choice among pre-built skills in one short unseen episode.**

- Strongest: Mataric's foraging robots, 15 minutes, averaged over 20 trials, three feedback designs compared [TEXT].
  Even the best learned only about two thirds of a 16-row policy.
- Fastest: Maes and Brooks, Genghis learned when to move each leg in about 1 min 45 s with a hand-ordered search,
  about 10 minutes without [TEXT].
- In every case the designer chose the behaviours, the conditions and the feedback sensor. None shows that a signal
  like "the screen answered" leads to a higher game score.

## Approaches, C4

Scores: F = FITS, P = FITS IN PART, O = OFF TARGET. R1 unseen task, R2 real time from pictures, R3 no reward,
R4 minutes or none, R5 one developer in days, R6 measured.

### 1. ATLANTIS and "On three-layer architectures" (Gat 1992, 1998)

- **Idea.** Three parts: a controller (stateless fast loops), a sequencer (remembers the past, picks which loop runs),
  a deliberator (slow, predicts the future). "Which ones are active at any given time is determined by an external
  input to the controller." The sequencer's job is "to select which primitive Behavior [...] the controller should use
  at a given time, and to supply parameters for the Behavior." [TEXT]
- **Tried.** The JPL Robbie rover and a simulator; over twenty hours of simulated runtime, longest run eight hours
  (1992). Alfred, AAAI 1993 robot contest: second in one event, only finisher of the other [TEXT].
- **Learned.** Use planner output "to guide the robot's actions but not to control them directly." On Alfred the
  deliberator "was trivial and uninteresting" and the sequencer did the work [TEXT].
- **Why it stopped or failed.** Not a failure account. Gat says the design rules come from "empirical observations",
  not theory, and that learning and world modelling are left out [TEXT].
- **Open.** No numbers with and without any layer.
- **Scores.** R1 O, R2 P, R3 F, R4 F, R5 P, R6 O. **Grade: demo** (rover), single (contest placing).
- **Control.** "All the contest-specific code for the robot was written in three days by one person." [TEXT] The
  result is a hand-tuned program for a known contest. It says nothing about unseen tasks.
- Sources: [Gat 1998](https://u.cs.biu.ac.il/~galk/teach/current/intsys/readings/on-three-layer-arch-tla-1998.pdf),
  [Gat 1992](https://cdn.aaai.org/AAAI/1992/AAAI92-125.pdf).

### 2. 3T (Bonasso, Firby, Gat, Kortenkamp, Miller, Slack 1997)

- **Idea.** Skills, a RAPs sequencer that switches sets of skills, a planner. The skill/sequencer interface is
  "primarily of commands to enable and disable skills and signals that certain skill-based events have occurred."
  Cycle times: skills milliseconds, sequencer tenths of seconds, planner "seconds to tens of seconds"; in the
  described applications skills ran "from 1/2hz to 10hz" [TEXT].
- **Tried.** People finding, trash collection (Chip "picked up hundreds of pieces of trash and run for several hours
  without difficulty"), office navigation, simulated and real space station arms. Two of these used no planner [TEXT].
- **Learned.** The sequencer "will terminate the actions, or replace them with new actions when the monitoring events
  are triggered, when a timeout occurs, or when a new message is received from the deliberative tier" [TEXT].
- **Why it stopped or failed.** Stated gap: a requested skill frequency cannot be enforced "as there is no
  interruption of skills" [TEXT].
- **Open.** No ablation, no failure counts.
- **Scores.** R1 O, R2 P, R3 F, R4 F, R5 O, R6 O. **Grade: demo.**
- **Control.** Every application had skills and RAPs written for it (about 20 RAPs for people finding).
- Source: [3T, JETAI version](https://traclabs.com/wp-content/uploads/2024/05/jetai.pdf).

### 3. RAPs (Firby 1987)

- **Idea.** Each goal has a success check and a set of hand-written methods; choose a method from the current state,
  check, choose again. A later planner would "put constraints on RAP behavior before execution" [TEXT].
- **Tried.** A planner that manages a robot; the paper reports no experiment in the pages [TEXT].
- **Learned, and why it fails.** The clearest named failure for our agent: a method "might fail without changing the
  world enough to cause the RAP that spawned it to select a different one [...] such a loop could continue
  indefinitely." Fix: "an execution-time loop detector that flags any RAP that selects the same task net repeatedly
  without success. Once flagged as a repeat offender, a RAP is given low priority on the execution queue for a while
  in hope that the world will change. If that doesn't happen, the RAP is eventually made to fail" [TEXT].
- Second fix: a "validity check" so a later step is dropped if the state it relied on is no longer true [TEXT].
- **Open.** The author calls the best solution to the loop "not obvious" and "still an area of active
  investigation" [TEXT].
- **Scores.** R1 O, R2 P, R3 F, R4 F, R5 F (the loop detector), R6 O. **Grade: argued.**
- Source: [Firby 1987](https://cdn.aaai.org/AAAI/1987/AAAI87-036.pdf). His 1989 thesis was not fetched.

### 4. AuRA (Arkin), SSS (Connell), internalized plans (Payton), plans as advice (Agre and Chapman)

- **AuRA.** Motor schemas summed as vectors, with a second tier that enables combinations; 3T's authors say that
  tier lacks the RAPs' reordering by context [SECONDHAND, 3T section 5]. A search result says the planner is
  called again when the reactive level cannot reach the goal [SECONDHAND]. **Scores.** R6 O. **Grade: not seen.**
- **SSS.** Servo loops at the bottom, subsumption in the middle, symbols on top. Gat: "the symbolic layer of SSS is
  actually in the control loop", which "can adversely affect the real-time response of the system, requiring a special
  mechanism in SSS (the contingency table) to help circumvent the symbolic layer when speed is critical." 3T: shown
  only on navigation, "with impressive speed" [SECONDHAND]. Connell's paper was not fetched.
  **Scores.** R1 O, R2 P, R6 O. **Grade: demo.**
- **Internalized plans.** Higher layers give input or advice to lower ones instead of replacing their output
  [SECONDHAND, Gat 1998 citing Payton 1990]. The paper itself was not obtained. **Grade: argued.**
- **Plans as advice.** "Plan-as-communication": using a plan is like following instructions in natural language, not
  running a program (AIM-1050A abstract) [SUMMARY]. Gat 1992 says ATLANTIS implements it [TEXT].
  **Scores.** R3 F, R5 F (as a design rule), R6 O. **Grade: argued.**

### 5. Cognizant failure (Firby, Gat; Noreils)

- **Idea.** Do not try to never fail; try never to miss a failure. Fast algorithms "should be designed to detect (as
  opposed to avoid) any failure to perform the function for which they were designed" [TEXT, Gat 1998].
  "algorithms with high failure rates can be combined into an algorithm whose overall failure rate is quite low
  provided that the failures are cognizant failures" [TEXT, Gat 1992].
- **How built.** Monitored output channels (ATLANTIS), event skills (3T), timeouts (3T), success checks and a loop
  detector (RAPs), a failure tree from an error knowledge base and monitors (Noreils 1990 [SUMMARY]).
- **Silent failures reported.** Alfred's side sonar: the wall "is suddenly very far away" and the robot turns into
  it; fixed by an estimator that rejected implausible readings and stopped after two metres without a valid one
  [TEXT]. Also the Remote Agent deadlock and the RAPs loop below. Nilsson: residual bugs "might not have undesirable
  effects until the programs are used in higher level programs" [TEXT].
- **Why it stops.** The detector is hand-made per skill and per task. 3T's authors say that requiring failure to be
  told from non-failure "can become burdensome" as tasks grow [TEXT].
- **Open.** No figure found for the share of failures such detectors miss.
- **Scores.** R1 P, R2 F, R3 F, R4 F, R5 F, R6 O. **Grade: argued** (the principle), demo (the systems).

### 6. Timing: late advice and stale pictures

- **Argued.** "because planning is time-consuming, the world may change during the planning process in a way that
  invalidates the resulting plan" [TEXT, Gat 1998]. Rules: deliberate only about "predictable aspects of the
  environment" [TEXT, Gat 1992]; internal state "should expire after some constant-bounded time" [TEXT, Gat 1998].
- **Measured.** A time-bounded anytime planner solved 0.13 of 8 goals at 0.25 s and all of them at 2 s (Blythe and
  Reilly, Table 1) [TEXT]. This measures planning under a deadline, not staleness.
- **Remote Agent, DS1, May 1999** [TEXT, [Nayak et al.](https://superintelligence.jpl.nasa.gov/public/documents/papers/rax-results-isairas99.pdf)]:
  a race between two executive threads deadlocked the run; "Although plan execution appeared to be blocked, telemetry
  indicated that RAX was otherwise healthy." The race "had not occurred even once in thousands of previous races on
  the various ground platforms." In the second run, supporting software "failed to confirm" a thruster state change
  and the agent's state became "inconsistent with spacecraft state." Before flight the planner was often unable "to
  find a plan within the allocated time limit since its search was 'thrashing'".
- **DARPA Urban Challenge 2007** [TEXT, [Fletcher et al. 2008](https://people.csail.mit.edu/teller/pubs/FletcherEtAlJFR2008.pdf)]:
  in Cornell's car a phantom obstacle "was deleted after approximately 2 s, but the adjustments to the operational
  layer's constraints persisted long enough for the operational layer to declare the path infeasible". The lower
  layer recommended reversing, the upper layer accepted. The car "remained in its blockage recovery state", later
  escalated to dropping lane constraints. It was one of the chain of causes of a collision. Blockage recovery ran 10
  times in 6 hours.
- **RoboCup.** No measured account found.
- **Scores.** R2 P, R3 F, R5 P, R6 P. **Grade: single.**

### 7. Teleo-reactive programs (Nilsson 1994)

- **Idea.** An ordered list of condition and action rules, re-evaluated continuously; "all conditions at all levels of
  the hierarchy are continuously being evaluated", so a higher level takes control back without interrupts [TEXT].
- **Tried.** Simulated Botworld and a Nomad robot (wall and corridor following) [TEXT]. No numbers.
- **Learned.** Conditions need hysteresis "so that hunting behavior is dampened" [TEXT].
- **Why it stops.** It assumes computing the conditions takes negligible time "compared to the pace of events in the
  world" [TEXT]. A model call that takes seconds breaks that assumption, so it can only sit outside the rules.
- **Open.** Debugging: robust programs can hide bugs [TEXT].
- **Scores.** R1 O, R2 P, R3 F, R4 F, R5 F, R6 O. **Grade: demo.**
- Source: [arXiv cs/9401101](https://arxiv.org/pdf/cs/9401101).

### 8. Universal plans (Schoppers 1987) and Ginsberg's critique (1989)

- **Idea.** Precompute an action for every situation.
- **The argument.** Ginsberg: the size of such a table grows exponentially with the number of sensors. Chapman
  replied that this does not extend to Pengi-like systems; Schoppers that structure can be exploited and the plan is
  a cache [SECONDHAND, search results; AI Magazine refused automated fetching, so no quotation].
- **What Gat adds** [TEXT]: a robot often cannot know its current state, and the approach "disregards the robot's
  execution history, which often contains useful information."
- **For us** (my reading): three skills and a few screen conditions is a tiny table. Size is not our problem; knowing
  the state is.
- **Scores.** R1 O, R6 O. **Grade: argued.**

### 9. Ablation: with and without the deliberative layer

- [Blythe and Reilly 1993](https://cdn.aaai.org/Symposia/Fall/1993/FS-93-03/FS93-03-001.pdf) [TEXT]: simulated
  household robot, hybrid (Hap plus the Prodigy planner, 3 s bound) against a reactive agent hand-coded for the
  domain. The reactive agent kept up with new trash at 5% and 8% rates, the hybrid only at 3%. Phone answered 78%
  (hybrid) against 61% (reactive). Battery 100% both. The authors: the hybrid's wins are "either a matter of a
  limited data set (10 runs for each robot-environment pair) or a product of the logistics of this domain and not
  attributable to our architecture."
- **Scores.** R1 O, R6 F. **Grade: compared.**
- **Control.** The reactive side had hand-made interleaved plans and the hybrid serialized its plans, so it compares
  two designers' effort as much as two architectures.

## Approaches, C5

### 10. Maes and Brooks, "Learning to coordinate behaviors" (AAAI 1990)

[PDF](https://cdn.aaai.org/AAAI/1990/AAAI90-119.pdf), all [TEXT].

- **Idea.** Each behaviour learns its own preconditions from two global binary signals, positive and negative.
- **Statistics per behaviour.** A 2x2 count of feedback yes/no against behaviour active/not active, for each signal,
  initialised at N (for example 10) and decayed by N/(N+1) at each update. Relevance = corr(P, active) minus
  corr(N, active). Reliability = how close the chance of each feedback, when active, is to 0 or 1. An unreliable
  behaviour monitors one extra condition at a time with its own counts and adopts it if the correlation is near 1 or
  -1. Selection is probabilistic by relevance, then reliability, then how rarely the situation was seen.
- **Tried.** Genghis, six legs: positive = a trailing wheel registers forward motion, negative = a belly touch
  sensor. 12 swing behaviours, 6 binary conditions (leg up). The on-robot run used the six forward swings plus
  balance; the backward swings were added only in simulation.
- **Learned.** A tripod gait. "this takes in the order of 10 minutes" with fixed-order search; "approximately 1
  minute and 45 seconds" when each behaviour looked at nearby legs first.
- **Limits stated.** Feedback must be immediate and involve no action sequences; only conjunctions can be learned;
  parameters "have to be tuned to the particular circumstances of task and robot at hand."
- **Open.** Delayed feedback, sequences. No repeated trials or baseline reported.
- **Scores.** R1 O, R2 P, R3 P (no score, but a purpose-built progress sensor), R4 F, R5 F, R6 P.
  **Grade: single** (one robot, times reported, no baseline).
- **Control.** Large. The behaviours were leg swings written for this robot; "positive feedback didn't play much of a
  role" in the real run; the six-fold speed-up came from the designer telling each leg where to look.

### 11. Mahadevan and Connell (AAAI 1991 version read; journal version 1992)

[PDF](https://srl.mcgill.ca/~jer/courses/ai/readings/Mahadevan_Automatic.pdf), all [TEXT].

- **Idea.** Learn each behaviour by Q-learning with its own reward; the designer gives when each applies and the
  priority. This learns what a behaviour does, not which to choose.
- **Tried.** OBELIX robot, sonar; find, push, unwedge; 2000-step learning runs.
- **Learned.** End performance (finder, pusher, unwedger): hand-coded 31/57/73%, clustering 29/60/72%, Hamming
  15/55/74%, random 8/30/68%. Box-pushing steps over a run: monolithic 35 and 27, modular 72 and 65.
- **Limits stated.** Box-pushing steps "admittedly low"; comparison only against "a simple monolithic approach".
- **Open.** Learning priorities and actions together.
- **Scores.** R1 O, R2 P, R3 O, R4 P, R5 P, R6 F. **Grade: compared.**
- **Control.** The monolithic learner got one reward (1 when a box was pushed); the modular one got three tailored
  rewards plus designer-given applicability and priority. The factor of two cannot be credited to decomposition
  alone (my reading). Random thrashing scored 68% at unwedging, near the hand code's 73%.

### 12. Mataric, reward functions for accelerated learning (thesis 1994; ICML 1994 and Autonomous Robots 1997)

[Thesis, AITR-1495](https://ftp.mirrorservice.org/sites/www.bitsavers.org/pdf/mit/ai/aim/AITR-1495.pdf), chapters 7
and 8 in part, [TEXT]. The two papers were not fetched.

- **Idea.** Learn which of four basic behaviours to run under four yes/no conditions (64 entries). Reward on events,
  plus "progress estimators" that reward or punish while a behaviour runs and end it: "after a fixed time period of
  no progress, the current behavior is terminated." Selection: "choose an untried behavior if one is available,
  otherwise choose the best behavior."
- **Tried.** Groups of mobile robots foraging for pucks; percent of correct policy "in 15 minutes, averaged over
  twenty trials". Grasp, drop and avoid were built in.
- **Learned.** Table 8.3: goal reward only, "at most 1/3 of the policy"; several event rewards, "at least 1/2";
  events plus progress estimators, "at least 2/3". Without progress signals behaviours were "active unnecessarily
  long".
- **Why it stopped short.** Delayed reward, rare condition combinations, rows with no progress measure oscillated,
  and more robots slowed convergence.
- **Open.** The third of the policy not learned.
- **Scores.** R1 O, R2 P, R3 P, R4 F, R5 F (the termination and selection rules), R6 F. **Grade: compared.**
- **Control.** Very large. The progress estimators are the answer written as a sensor (distance to home while
  carrying). The Q-learning baseline got only the single goal reward.

### 13. Humphrys, W-learning (1995 to 1997)

- **Idea.** Several selfish Q-learners each with its own goal; the one that stands to lose most if ignored wins the
  state, learned as a W value [SUMMARY, [UCAM-CL-TR-362](https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR-362.html)].
- **Tried.** A simulated house robot and artificial worlds [SECONDHAND].
- **Why it does not fit** (my reading): each agent needs its own reward, and it has no score-free single-episode form.
- **Scores.** R1 O, R3 O, R4 O, R5 P, R6 not established. **Grade: not seen** (PDF not obtained).

### 14. Dorigo and Colombetti, robot shaping; Kaelbling, learning in embedded systems

- **Dorigo and Colombetti.** A classifier system trained by shaping, including learned coordination of learned
  responses; best results when the architecture matched the structure of the target behaviour [SECONDHAND]. Training
  times not obtained (the technical report server timed out). **Grade: not seen.**
- **Kaelbling.** A robot learning to approach a light with a 4-bit state [SECONDHAND, Mahadevan and Connell's related
  work]. Thesis not fetched. **Grade: not seen.**

### 15. Choosing among controllers in general video game playing (GVGAI)

- **Bontrager, Khalifa, Mendes, Togelius 2016** ([PDF](https://cdn.aaai.org/ojs/12884/12884-52-16401-1-2-20201228.pdf))
  [TEXT]: 23 controllers, 49 games, 25 plays each. A two-question decision tree (can the avatar "use", can it die)
  picks the controller. Wins: selector 695 against best single 637; with simple controllers only, 326 against 300.
  Chosen offline from data on those games; I saw no held-out split. The GVGAI agents have a forward model and a
  score, which we do not.
- **Mendes, Togelius, Nealen 2016**, hyper-heuristic player: chooses a sub-agent from game features [SUMMARY];
  numbers not obtained.
- **Scores.** R1 P, R2 O, R3 O, R4 F (at play time), R5 P, R6 F. **Grade: compared** (Bontrager).
- **Control.** The gain is about 9% on the same games the tree was built from. A held-out test would be needed.
- **For us** (my reading): the controls text is our cheap "can use / can die" feature, which the agent already uses.

### 16. Recent: learning which actions change the screen (ARC-AGI-3 preview, 2025)

- First place (StochasticGoose) learns online to predict "if actions will change the current frame", trained on
  frame-changed labels, reset at each new level [SUMMARY, [README](https://github.com/DriesSmit/ARC3-solution)];
  12.58%, 18 levels, 255,964 actions ([ARC Prize blog](https://arcprize.org/blog/arc-agi-3-preview-30-day-learnings))
  [SUMMARY]. A training-free state-graph explorer placed third
  ([arXiv 2512.24156](https://arxiv.org/abs/2512.24156)) [SUMMARY].
- Turn-based, budgeted in actions, not real time, and it chooses actions, not skills.
- **Scores.** R1 F, R2 P, R3 P (level completion still marks progress), R4 P, R5 P, R6 P. **Grade: single**, not to
  carry a conclusion.

### 17. Bandits on intrinsic signals (learning progress, empowerment, options)

- "Learning progress" drives bandit selection among activities in tutoring and in models of human choice
  [SECONDHAND]. Lopes and Oudeyer's "strategic student" paper was not retrieved.
- **NOT FOUND**: any measured comparison of reward-free online choice among a few fixed controllers in one short
  episode. Searched as listed in the log. This covers only those searches; "empowerment" and "options" were not
  searched as separate queries.

## Table (a): failure kinds at the join

| Failure | Reported on | Words | Builders' fix | Tag |
|---|---|---|---|---|
| Plan outdated before it arrives | Sense-plan-act, general (Gat) | "the world may change during the planning process" | Plan is advice; plan only about predictable things | TEXT, argued |
| Robot keeps following a wrong step | Sense-plan-act (Gat) | "having to chase the robot to push the emergency stop button after it makes a wrong turn" | Check state at each step | TEXT, argued |
| Stale constraint outlives the false percept | Cornell Skynet | phantom "deleted after approximately 2 s, but the adjustments [...] persisted" | Paper proposes better tracking and planning | TEXT |
| Escalated recovery state stays on | Cornell Skynet | "left it in an escalated state of blockage recovery" | A ban on a second reverse and a timer, too late here | TEXT |
| Executive blocked, everything else looks healthy | Remote Agent, DS1 | "appeared to be blocked [...] otherwise healthy" | Stopped run; patch written, not uplinked; contingency procedure | TEXT |
| Action not confirmed, inner state wrong | Remote Agent, second run | "failed to confirm an IPS state transition" | Stopped commanding that sequence, ran the rest | TEXT |
| Slow layer misses its time limit | Remote Agent planner, before flight | "unable to find a plan within the allocated time limit" | More tests, scenario redesign, contingency procedures | TEXT |
| Same method chosen for ever | RAPs | "such a loop could continue indefinitely" | Loop detector: demote, then fail | TEXT |
| Failure known only on trying | 3T space station sim | "doesn't discover it until it tries to attach" | Sequencer tries an alternative; planner adjusts | TEXT |
| Behaviour held too long | Mataric's robots | "certain behaviors are active unnecessarily long" | Progress estimators end it | TEXT |
| Slow layer in the loop slows reactions | SSS (as told by Gat) | "can adversely affect the real-time response" | Contingency table around the slow layer | SECONDHAND |
| Higher layer reaches into lower ones | Subsumption (Hartley, quoted by Gat) | "upper layers interfere with the internal functions of lower-level behaviors" | Layers that supply input, not suppression | SECONDHAND |
| Flapping between two actions | Teleo-reactive | "hunting behavior is dampened" by hysteresis | Hysteresis on conditions | TEXT, argued |
| Lower bug hidden by robustness | Teleo-reactive | "might not have undesirable effects until [...] higher level programs" | None offered | TEXT, argued |

## Table (b): interfaces between layers, least to most intrusive

The order is my judgement.

| # | What the upper layer may do | Who | What was reported |
|---|---|---|---|
| 1 | Leave information or advice the lower layer may use | Payton; Agre and Chapman; ATLANTIS deliberator | Lower layer keeps working without it (Gat: "decapitated architecture is still quite capable") |
| 2 | Answer a question when asked | ATLANTIS deliberator called by the sequencer | Slow work never blocks reaction |
| 3 | Set parameters of a running behaviour | Gat's sequencer; Gat 1992 planner output as parameters | New planner plugged in with no change to existing code |
| 4 | Order tasks, constrain which method is chosen | Firby's proposed strategic planner; 3T planner installs steps on the RAP agenda | 3T: planner adjusts schedule after sequencer recoveries |
| 5 | Enable and disable behaviours; change preconditions | 3T sequencer; Maes and Brooks (learned) | 3T: easy to spread across machines; narrow interface |
| 6 | End a behaviour on no progress or timeout | 3T; Mataric | Removes thrashing (Mataric) |
| 7 | Suppress or replace a lower behaviour's output | Subsumption; Mahadevan and Connell priority net | Works for a small fixed set; Hartley reports poor modularity (secondhand) |
| 8 | Sit in the control loop and command actions | SSS symbolic layer; sense-plan-act | Needs a bypass for urgent cases |

## Table (c): learning results

| Who, year | Learned | Signal | Time or steps | On | Grade |
|---|---|---|---|---|---|
| Maes and Brooks 1990 | When each leg behaviour may run | Wheel moved (+), belly touched (-) | About 10 min; 1 min 45 s with ordered search | Real 6-leg robot | single |
| Mahadevan and Connell 1991 | Actions inside 3 behaviours | Tailored reward per behaviour | 2000 steps | Real box pusher | compared |
| Mataric 1994 | Which of 4 behaviours per condition | Events plus progress estimators | 15 min, 20 trials; at least 2/3 of policy | Real robot group | compared |
| Mataric 1994, baseline | Same | Q-learning, goal reward only | 15 min; at most 1/3 | Same | compared |
| Bontrager et al. 2016 | Which controller per game (offline) | Wins over 25 plays | Offline, 23 x 49 x 25 plays | GVGAI | compared |
| StochasticGoose 2025 | Which actions change the frame | Frame changed yes/no | 255,964 actions in all | ARC-AGI-3 preview | single (SUMMARY) |
| Humphrys 1995 | Arbitration weights | Each goal's own reward | Not obtained | Simulation | not seen |
| Dorigo and Colombetti 1994 | Coordination by shaping | Trainer reinforcement | Not obtained | Small robots and simulation | not seen |

## (d) What this agent could adopt in days

All are my proposals from the sources. None is tested on games. Thresholds are to be chosen and tested, and the
literature gives no numbers that transfer.

1. **Every skill reports its own failure** (cognizant failure). Write one expected effect and a deadline per skill, in
   game-independent terms. Explore: the followed piece moved, or reached somewhere new, within k moves. Aim: the
   target changed or vanished after k clicks. Repeat: the round lasted about as long as the best one. On failure,
   return "failed" to the chooser; do not just carry on.
2. **A loop detector** (Firby). If the same skill, or the same key in the same screen, is chosen repeatedly with no
   effect: lower its priority for a while, try another, later allow it again, and only then drop it.
3. **Per-skill "did the screen answer" counts** (Maes and Brooks, Mataric). Count answered/unanswered while the skill
   runs AND while it does not, decayed by N/(N+1). The "not running" cells are the control for screens that move by
   themselves; a short do-nothing rest now and then supplies a baseline. Relevance is the difference, not the raw rate.
4. **A plain selection rule with a dwell time.** Try each untried skill once, then the best; end a choice after a fixed
   time without progress; switch on a higher bar than staying (hysteresis). Keep the table tiny, with no conditions or
   one: Mataric needed 15 minutes for 16 rows and got two thirds. My arithmetic: 10 minutes holds 20 to 30 trials of
   20 to 30 s, which is enough to drop a dead skill, not to tune a policy.
5. **The model advises, with an expiry** (Gat). It sets a parameter or a bias, never a key press on the 200 ms path.
   Stamp each answer with the frame it read; discard it after a restart or a large screen change, and after a fixed
   age. Ask it only about things that stay still, such as the controls text or the layout.
6. **Clean up and reset** (Gat, Skynet). On a skill switch release held keys and buttons. On restart or recovery, clear
   escalated states explicitly, so a fallback does not stay on after its cause has gone.

The main risk in 3 and 4: "the screen answered" is not the score. A game can answer every key while the agent loses.
No source tests that link. Compare against fixed rules on new seeds before believing it.

## (e) The control: how much did the designer do?

| Result | Designer supplied | Verdict |
|---|---|---|
| Maes and Brooks | Leg behaviours, the conditions, both sensors, the search order | Learning was real but in a very small, prepared space; ordering alone gave about 6x |
| Mahadevan and Connell | Applicability, priority, three rewards, box-shaped sensor filter | "Modular beats monolithic" is confounded with "three rewards beat one". Killed as evidence for architecture |
| Mataric | Behaviours, 4 condition predicates, reflexes, progress estimators | The progress signal is most of the solution; the comparison of reward designs stands |
| Bontrager | Controller set, features; same games for fitting and scoring | Gain unproven for unseen games |
| StochasticGoose | The frame-change target | Signal is game-independent; closest to passing, but seen only in summary |
| Alfred, 3T applications | All skills and task code for the known task | Says nothing about unseen tasks. Killed |
| Blythe and Reilly | Both agents hand-built for one domain | Compares effort as much as architecture |
| The same parts in one flat program | Not tried anywhere above | No result credits layering against the same parts in one flat program, except Mahadevan's, confounded |

## Where sources disagree

- **Where the planner sits.** SSS puts symbols in the loop; ATLANTIS has the sequencer call the planner for advice;
  3T has the planner install tasks top-down. 3T's authors say ATLANTIS "leaves much more control at the sequencing
  tier".
- **Failure or just an outcome.** Noreils and ESL mark failures apart; RAPs and 3T treat all outcomes alike and call
  the distinction "burdensome".
- **Universal plans.** Ginsberg (too big) against Schoppers and Chapman (not so, with structure). Seen only secondhand.
- **Removing the top.** Gat says the deliberator can be removed; 3T's space station case uses it for replanning after
  drastic failures. Not a contradiction on the same task, and neither is measured.
- **Decomposition helps learning.** Mahadevan and Connell say yes; their comparison does not isolate it.
- **Dates.** Mahadevan and Connell exists as AAAI 1991 (read here) and a 1992 journal paper (not read).

## Search log

Searches (web search tool), with outcome:

1. Gat "On Three-Layer Architectures": found PDF.
2. Bonasso et al. "Experiences with an architecture...": found two traclabs PDFs.
3. Mahadevan and Connell: found McGill PDF.
4. Agre and Chapman "What are plans for?": found DSpace and DTIC records.
5. Payton "plan guided reaction", "internalized plans": records only, no PDF.
6. Ginsberg "Universal planning": records and abstracts.
7. Nilsson teleo-reactive: found arXiv.
8. Humphrys W-learning: tech report pages.
9. Mataric reward functions: found AITR-1495 mirror.
10. Mendes, Togelius, Nealen hyper-heuristic: record only.
11. Hartley and Pipitone 1991: record only, no authors or failure account.
12. Remote Agent deadlock: found flight results paper.
13. Noreils and Chatila architecture: abstract level only.
14. RoboCup layered control, delay, ablation: nothing measured.
15. DARPA Urban Challenge layered lessons: general team papers.
16. MIT-Cornell collision: found PDF.
17. GVGAI hyper-heuristic results: no numbers from Mendes; found Bontrager.
18. Reward-free online selection of skills 2024 to 2025: no match.
19. ARC-AGI-3 frame change heuristics: found blog, repo, paper.
20. Dorigo and Colombetti times: not in results.
21. Deliberative layer ablation: found Blythe and Reilly.
22. Schoppers and Ginsberg size argument: fragments only.
23. Connell SSS: abstract record only.
24. Arkin AuRA schema manager, gains, deadlock: background only.
25. Lopes and Oudeyer strategic student: related work only.
26. Noreils 1990 error recovery: abstract only.

Fetches:

- Read as pages [TEXT]: Maes and Brooks 1990; Gat 1998; Gat 1992; 3T JETAI (pages 1 to 20); Firby 1987; Mahadevan and
  Connell 1991; Nilsson 1994 (pages 1 to 11); Nayak et al. 1999; Fletcher et al. (pages 1, 2, 18 to 27); Mataric thesis
  (abstract, pages of chapters 6 to 8); Blythe and Reilly 1993; Bontrager et al. 2016 (pages 3 to 7).
- Summary only: DSpace record 1721.1/6487; OpenAlex record for Mendes; UCAM-CL-TR-362 abstract page; ARC Prize blog;
  arXiv 2512.24156; ARC3-solution README.
- Failed: ojs.aaai.org Ginsberg PDF (bot protection, tried twice by two addresses, then stopped); aaai.org redirect to
  the same; apps.dtic.mil ADA200726 (403); DSpace PDF download for AIM-1050A (405); ida.liu.se "On the Size of Reactive
  Plans" (404); cl.cam.ac.uk TR-362 PDF (404); ICSI TR-92-040 (timeout); computing.dcu.ie Humphrys thesis (timeout).

## Not established

- Any count of join failures by kind in a layered robot.
- Any measured cost of stale advice as a function of its age.
- Any measured rate of silent failures, or of failures a detector missed.
- Ginsberg's, Payton's, Agre and Chapman's, Connell's and Arkin's own words; Firby's thesis.
- Humphrys', Dorigo and Colombetti's and Kaelbling's training times.
- Numbers from Mendes et al.; the Mataric 1994 and 1997 papers (only the thesis was read).
- Reward-free selection among fixed skills within one short episode: not found in the searches above.
- Whether "the screen answered" predicts score in any game.
- RoboCup timing accounts, and DARPA stacks other than the one collision study.
