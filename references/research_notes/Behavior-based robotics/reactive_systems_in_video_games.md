# Reactive and behaviour-based systems that played video games (surveyor 2 of 4, clause C2)

Searched 2026-12-28. Question, scoring list (R1 to R6), control and source tags are in
`00_question_and_method.md`. FITS = F, FITS IN PART = P, OFF TARGET = O.

Tags: [TEXT] = I read the source's own words (usually `pdftotext` on the fetched PDF, or archive.org OCR
text). [SUMMARY] = only a fetch tool's summary. [SECONDHAND] = another work or a search result.
[MEMORY] = recollection, not fetched.

## Short answer (C2)

| Case | Answer | Strongest source |
|---|---|---|
| Known games | **MEASURED** | NetHack Challenge 2021: rule-based bots beat deep RL about threefold on median score [TEXT]. Mario 2009: rule-based beat learned entries, lost badly to A* [TEXT] |
| Unseen games, hand-written explorer, turn-based | **MEASURED** | ARC-AGI-3 preview: a training-free graph explorer and a state-graph entry on 3 held-back games [TEXT] |
| Unseen games, reactive or behaviour-based player in real time | **NOT FOUND** | GVGAI learning track had no rule-based reactive entry; what it did measure is that learners barely matched or lost to random [TEXT] |
| From the screen | **MEASURED**, known game only | Ms Pac-Man screen-capture: rule-based controllers led until 2011 [TEXT, secondary account of the results]. Pengi and Sonja did not see the screen: their vision was simulated [TEXT] |
| From written instructions | **DEMO** | Sonja (Chapman 1990): typed advice during play, no experiments [TEXT] |

In one paragraph:

- On games the designer knows, hand-written reactive or rule-based players have been measured often. They
  beat learners when experience or compute was short, and lost to search with a good simulator.
- On games the designer does not know, I found no measured real-time reactive player at all. The nearest
  measured things are a hand-written systematic explorer on turn-based puzzle games, and the finding that
  five minutes of learning gave almost nothing over random on GVGAI.
- The two classic "reactive systems play video games" works, Pengi and Sonja, are demonstrations on one
  game each, built by people who wrote or re-implemented that game, with vision read from game internals.

## The approaches

### 1. Pengi (Agre and Chapman, AAAI-87; Agre thesis, MIT 1988). Grade: demo

- **Idea.** No plans, no world model. A network of gates registers "indexical-functional aspects" through
  visual routines, and actions are proposed and arbitrated.
- **Tried.** A game of Pengo re-implemented on a Lisp machine.
- **What it read.** Game internals, not the screen. [TEXT, Agre thesis]: "the visual system simulates its
  early vision by reaching into the game's internals and figuring out what the outcomes of various visual
  operators would be." The 1987 paper: "There are no real vision or manipulation problems; it's a
  simulation inside the computer." [TEXT]
- **Learned.** How well it played, in the authors' two accounts:
  - 1987: "It plays Pengo badly, in near real time." [TEXT]
  - 1988: "Pengi plays a pretty decent game of Pengo. In its present state it is a little better than I am,
    which is to say that it wins from time to time and usually puts up a good fight." [TEXT]
  - No scores, game counts or baseline in either.
- **Why it stopped or failed.** Hand wiring. "We are wiring Pengi's central system by hand." [TEXT]. Thesis:
  "The hardest part of building the central system, particularly in this domain, concerns contention for
  visual operators." [TEXT]. He also suspects some operator-sharing schemes are "more complex than we can
  comfortably wire up by hand" [TEXT].
- **Open.** Whether the operators transfer. Agre: "the operator set is very incomplete" and "contains some
  Pengi-specific operators" [TEXT]. Designer knowledge is explicit: "a designer who understands the game's
  common patterns of interaction (its "dynamics") can use action arbitration to produce action sequencing"
  [TEXT].
- **Scores.** R1 O, R2 O (internals, not pictures), R3 F, R4 F, R5 P, R6 O.

### 2. Sonja (Chapman, "Vision, Instruction, and Action", MIT AI-TR-1204, 1990). Grade: demo

- **Idea.** Pengi extended with a more detailed visual system and advice from a human, where an instruction
  is not a subroutine call: it redirects attention and tips arbitration.
- **Tried.** Amazon, a Gauntlet-like dungeon game that Chapman wrote himself (dungeon, ghosts, demons,
  amulets, knives, shuriken). [TEXT]
- **Instructions.** Typed, one phrase at a time, with the game suspended: "When it seems that an instruction
  would be useful, you hit the suspend key, which stops the action" [TEXT]. No parser ("The system does
  not incorporate a parser"), a fixed table of a few dozen phrases, and "the natural language input window
  could be replaced with a mouse menu." [TEXT]
- **Instruction table** (Figure 5.2) [TEXT]: Get the monster/ghost/demon; Don't bother with that guy; Head
  down those stairs; Don't go down yet; Get the bones; Ignore the bones for now; Get the goody; Don't pick up
  the goody; Head direction; Don't go direction; Go around to the left/right; Go around the top/bottom; Go on
  in; OK, head out now; Go on in and down the stairs; Go on in and get the bones; Go in and get the goody;
  Get the potion and set it off; Scroll's ready; On your left! and similar; On the left! and similar; Use a
  knife; Hit it with a knife when it goes light; Use a potion; No, the other one.
- **How they were used.** Each sets an "instruction buffer"; buffers support or object to proposals already
  in the network, and reorient visual search. A verb in the text does not create a new ability.
- **What was measured.** Nothing. "The thesis describes no experiments." [TEXT]. On advice: "so far I am the
  only person who has acted as the system's advisor, and I understand its operation too well." [TEXT]. His
  impression is that it needs advice about as often as a human novice and that the instruction set is
  "indeed annoyingly limited" [TEXT].
- **What was simulated.** Sonja and Amazon share one Lisp machine and talk through Lisp data structures.
  Object finding and segmentation come free: "it is taken care of by the simulated segmentation machinery,
  which cheats." [TEXT]. It is not real time: "it is not in fact real time." [TEXT]
- **Game changed to fit.** He had to "restrict the allowable configurations of walls" because getting about
  was too hard for Sonja. [TEXT]
- **Play.** "Sonja plays a competent beginner's game of Amazon autonomously." [TEXT]. Better than the author
  in close combat with many monsters, by his account. [TEXT]
- **What it could not do** [TEXT]: does not know to fetch knives or keys when needed; wanders into walls;
  "Sonja never runs away."; "Sonja doesn't know to dodge fireballs."; does not register threats from behind.
  Sometimes "it does something that makes no sense" or "signals a run-time error and dies".
- **Size and effort.** 1618 primitive machines (about 7000 gates), 138 proposers, 108 operators, over
  12,000 lines including the game. "Half the central system code and well over half the time I spent
  implementing Sonja went into navigation." Extra routines took "half an hour to a few hours each". [TEXT]
- **Why it stopped.** Offered as an approach, not a technology. Extending by hand was judged not very
  informative ("It would be fun to do this, but not much would be learned."). Chapman and Kaelbling then
  tried to learn the network with the G algorithm on a small Amazon subproblem, which "turned out to be
  unexpectedly difficult" [TEXT, IJCAI-91].
- **Open.** The closest precedent to a controls text, but the text here is live advice, not a description of
  keys. Nobody measured what advice adds.
- **Scores.** R1 O, R2 O, R3 F, R4 F, R5 O, R6 O.

### 3. GVGAI competitions (2014 to about 2020). Grade: compared

- **Idea.** One agent, many games described in VGDL, with test games or levels not released.
- **Tried.** Planning tracks (forward model given, not our case) and a single-player learning track run
  twice. [TEXT]
- **Learning track 2017, rules** [TEXT, GVGAI book ch. 5]:
  - 10 games, 3 levels to learn on, 2 private levels to test on, 10 plays each.
  - 5 minutes of learning per game; 1 s start-up, 40 ms per tick, disqualification over 50 ms.
  - Observation: a JSON state or a PNG screenshot, the agent's choice each tick. Score given. No rules.
  - No submitted agent used screen capture.
  - The 10 games were "training set 1 of the 2017 GVGAI Single-Player Planning Competition" [TEXT]. Public
    game sets ship with the framework [TEXT, survey], so the GAMES were very likely known to entrants; only
    the two test levels were unseen. This last step is my inference.
- **Result 2017** (Table 3, championship points on the test levels) [TEXT]:

  | Agent | What it is | Training pts (rank) | Test pts (rank) |
  |---|---|---|---|
  | kkunan | naive Q-learning | 125 (6) | 184 (1) |
  | sampleRandom | uniform random (sample) | 154 (2) | **178 (2)** |
  | DontUnderestimateUchiha | bandit, about 40% random | 149 (3) | 158 (3) |
  | sampleLearner | Sarsa (sample) | 149 (4) | 152 (4) |
  | ercumentilhan | Sarsa, first-person view | 179 (1) | 134 (5) |
  | YOLOBOT | greedy toward chosen object, own collision model | 132 (5) | 112 (6) |

  - Organisers: "no entry performed reasonably in the competition. Therefore, the competition rules were
    changed for 2018." [TEXT]
  - Best learner per game against best planner (Table 4) [TEXT]: random was the best or joint-named
    "learner" on G2 (31.5 vs planner 109) and G9 (0.05 vs 1.00); on most games learners were near zero.
  - YOLOBOT, the one heuristic entry (go greedily to a chosen object), came last. Its authors blamed their
    collision model. [TEXT]
- **Learning track 2018** [TEXT]: 3 games, unlimited private training on 2 public levels each, 3 secret
  levels, 100 ms per tick, screenshot and score. Only 2 entries (Sarsa and Q-learning, 48 hours of training);
  Table 5 ranks both above Random (ranks 1, 2, 3), with scores near random on games 2 and 3 and lower on
  game 1. Baseline DQN scored 61.5 on one level "very similar" to a training level.
- **After.** Dockhorn and Apeldoorn's learned rule base "beats the best entry" of 2017 "but still performed
  far worse than the best planning agents" [TEXT, survey; the paper itself returned 404]. Torrado et al.:
  "DQNs and A2C perform badly when no game score is given" [TEXT, survey].
- **Organisers' conclusion** [TEXT]: "The best performance of learning agents on tested games is far worse
  than what the planning agents can achieve."
- **Why it stopped.** Few entries (4 in 2017, 2 in 2018). The competition ran no further; reason not
  established.
- **Open.** Nobody, in what I found, entered a hand-written reactive controller. That experiment is missing.
- **Scores (the track as a testbed).** R1 P (unseen levels, known games), R2 F, R3 O (score given), R4 P,
  R5 F, R6 F.

### 4. Mario AI competition (2009 to 2012). Grade: compared

- **Idea.** Controllers for Infinite Mario Bros on levels from seeds drawn after the deadline. [TEXT]
- **Read.** 22x22 arrays of terrain and creatures plus positions, not the screen. [TEXT]
- **Result, CIG 2009** (Table II, levels cleared of 40) [TEXT]:

  | Entrant | Approach | Progress | Levels |
  |---|---|---|---|
  | Baumgarten / Lawford / Sloane | A* with own physics simulator | 46564.8 / 46564.8 / 44735.5 | 40 / 40 / 38 |
  | Ellingsen / Lopez / Schumann | rule-based | 20599.2 / 18240.3 / 17010.5 | 11 / 11 / 8 |
  | Erickson / Hawkins | genetic programming | 12676.3 / 12407.0 | 7 / 8 |
  | Polikarpov | neural net | 12203.3 | 3 |
  | Perez | state machine, layered | 12060.2 | 4 |
  | Paler | neural net plus A* | 7358.9 | 3 |
  | Tulacek | state machine | 6571.8 | 3 |
  | Oliveira / Hartmann | rule-based | 6314.2 / 1060.0 | 1 / 0 |

- **First phase** (Table I) [TEXT]: a trivial supplied heuristic, ForwardJumpingAgent (9361), and an evolved
  net (7805). "none of the agents that were not based on A* outperformed the heuristic controller." (In
  that table Sergio Lopez at 12439 is listed above it, so the sentence does not match the table: see
  disagreements.)
- **Learned.** "The best controller that was not based on A*, that of Trond Ellingsen, scored less than half
  of the A* agents." [TEXT]. Caveat by the authors: "All the levels could be cleared by constantly running
  right and jumping at the right moments" and there were no dead ends. [TEXT]
- **REALM** (evolved rule-based agent) won 2010 [SECONDHAND, organisers' retrospective via search; the PDF
  returned 404]. Its scores against A*: not established.
- **Why it stopped.** Not established.
- **Control.** One game, fully known; A* needs a hand-built simulator of that game.
- **Scores.** R1 O, R2 O, R3 F (at play time), R4 F, R5 F (rules), R6 F.

### 5. Ms Pac-Man screen-capture competition (from CEC 2007). Grade: compared (weakly, as found)

- **Idea.** The original game in an emulator; the agent gets screen captures, extracts objects by connected
  components, sends keys in real time. [TEXT, Brauers BSc thesis; Pepels and Winands CIG 2012]
- **Result.** "In 2011 the first MCTS agent won the Ms Pac-Man screencapture competition [1]. Until then
  rule-based agents lead the competitions." That agent, NOZOMU, beat "the leading rule-based agent ICE
  PAMBUSH [11] with a high score of 36,280." [TEXT, Pepels and Winands]
- ICE Pambush 3, rule-based plus A*: high 30,010 at CIG 2009, claimed average about 16,000 [TEXT, student
  thesis]. Humans: experts reach "several 100,000's" [TEXT, same thesis].
- **Learned.** Fragile real-time timing matters: the agent may have moved between capture and command. [TEXT]
- **Why it stopped.** Competition on "indefinite hiatus" [SECONDHAND, Cornell news via search].
- **Open.** The full results tables by year were not retrieved (Essex host no longer resolves).
- **Control.** One maze game everyone knew; rules were about ambushing ghosts with power pills.
- **Scores.** R1 O, R2 F, R3 F, R4 F, R5 P, R6 P.

### 6. VizDoom competitions (2016, 2017). Grade: compared, but no reactive entry to compare

- Raw screen only at contest time. [TEXT]
- Leading bots were deep RL, several with hand-coded pieces [TEXT]: F1 had hard-coded behaviours (faster
  movement when not firing); IntelAct hard-coded weapon choice; Arnold2/4 ran straight when still for about
  1 second; YanShi used "a set of hardcoded rules" for turning, dodging and unsticking; TUHO used a Haar
  detector that turned and fired when an enemy was seen.
- No purely rule-based entry found in the paper's text. No ablation of the hand-coded parts.
- **Lesson for us.** Learned entries still needed a few stuck-breaking and aiming reflexes.
- **Scores.** R1 P (new maps, same game), R2 F, R3 O, R4 O, R5 O, R6 F.

### 7. Hand-written players on Atari. Grade: not found

- Two searches found no published hand-written per-game or general controller with a comparison table. They
  found linear-feature baselines and LLM-refined program policies (not fetched).
- NOT FOUND in what was searched; this is not evidence that none exists.

### 8. StarCraft bots. Grade: argued (not fetched)

- Survey: Ontanon et al. 2013. The PDF returned 404 and the HAL copy refused automated access. Only a search
  snippet: best bots ranked D to D+, average amateurs C+ to B [SECONDHAND].
- The "scripted macro over reactive micro, in layers" lesson is [MEMORY] and carries no conclusion here.
- **Scores.** R1 O, R2 O, R3 F, R4 F, R5 O, R6 P.

### 9. Commercial game AI: state machines, behaviour trees, utility, GOAP

- **Halo 2** (Isla, GDC 2005) [SUMMARY]: a behaviour DAG with about 50 behaviours; placement in the tree is
  as much of the decision as the relevancy test; costs were relevancy checking time, per-actor memory, and
  persistent memory not fitting the tree. No comparison.
- **F.E.A.R.** (Orkin, GDC 2006) [TEXT]: a state machine of three states (effectively two) plus A* planning
  over actions, "because": "it is the complexity of the combination and interaction of all of the behaviors
  that becomes unmanageable." In the previous system's goal-embedded state machines, "these state machines
  become overly complex, bloated, unmanageable". No measurement.
- **Behaviour trees generalise subsumption** (Colledanchise and Ogren) [TEXT]: "There is a straightforward
  mapping from a Subsumption Architecture design to a BT using a fallback node." Each controller becomes an
  action returning running or failure. The same book lists as disadvantages of subsumption that "Designing
  complex action selection through a distributed system of inhibition and suppression can be hard."
- **The one comparison with numbers** (Iovino et al. 2024, a robot, not a game) [TEXT]: "although the robot's
  behavior during task solving is independent on the policy representation, maintaining a BT rather than an
  FSM becomes easier as the task increases in complexity." The numbers are design metrics (edit distance,
  element counts), not task success.
- **Utility AI:** no source fetched. NOT established.
- **Why the industry moved from state machines.** The stated reason in what I read is authoring and
  maintenance cost as behaviours multiply, not better play.
- **Scores.** R1 O, R2 F, R3 F, R4 F, R5 F, R6 O (for play quality).

### 10. RoboCup. Grade: argued

- One search found architecture descriptions and claims, no controlled comparison of behaviour-based against
  other designs. NOT FOUND in what was searched.

### 11. Hand-written agents in unseen or general benchmarks, 2020 to 2026

**NetHack Challenge 2021** (Hambro et al.) [TEXT]. Grade: compared.

- Procedurally generated levels of ONE known game; bots written by people with deep knowledge of it.
- "Symbolic bots outperformed other approaches by a significant margin: the best symbolic bot's median score
  was nearly threefold that of the neural bot's. This lead extends fivefold when looking at the top-scoring
  episode from each track."
- The top three overall places all went to the symbolic track. The winning median was 5,300, "only just
  above a Beginner" score. No entry came close to winning the game.
- The best "neural" agent, RAPH, was itself mostly rules: a "rule-based algorithmic decision system, that
  executes a lower-level skill on a first-fit basis", with only fighting learned.
- Why symbolic won: easy to write 'strategy' subroutines holding domain knowledge. Symbolic entries ran to
  "many thousands of lines of code".
- **Scores.** R1 O, R2 O, R3 F, R4 F, R5 O, R6 F.

**ARC-AGI-3** (2025 preview, 2026 competition). Grade: compared.

- Turn-based grid games, 64x64 frames of 16 colours, no instructions, only level completion as signal. [TEXT]
- Preview: 3 public games, 3 held back. StochasticGoose (CNN with RL to predict which actions change the
  frame) 12.58%, first, 18 levels; Blind Squirrel (state graph from frames) 6.71%, second. "Both winning
  approaches used an informed search approach, exploring as much of the action space of the environment as
  possible in the hope of encountering a winning combination by chance." [TEXT, ARC paper]
- Graph explorer (Rudakov et al., preprint) [TEXT]: segments the frame into components, tries salient ones
  first, keeps a graph of states and tested actions, goes to the nearest untested one. No learning.
  - At 4,000 actions per game, private games: random 6 levels, GPT-4.1 with a DSL 5, full method 10
    (1 + 2 + 7). Public games: random 3, full method 9 (2 + 2 + 5). Medians of 5 runs.
  - Full 8-hour runs: median 16 private and 14 public levels. Official entry: 12 private levels (a bug),
    third place by levels.
  - Ablation: frame segmentation added one private level over random and much more on two public games;
    favouring untested actions without the state graph was slightly worse on one private game.
  - Limits by the authors: fails as the state space grows, "assumes deterministic, fully observable
    environments".
- 2026 final [SUMMARY of arcprize.org]: winners ran Python or world-model-building agents on large models
  (first 72.56%). The pages fetched report no heuristic-only scores for the final.
- Sarbloh (preprint, 2026) [TEXT, self-reported]: code computes object identity and geometry, a model is
  told the facts and tests the guesses. "State what can be measured as fact; state what must be inferred as a
  guess that carries a one-action test." Roles such as "YOU" are guesses with a test. Single-frame role
  guesses were right only 6% to 50% of the time on 23 held-out games.
- **Control.** The explorer was written after 3 public games; the 3 private ones were unseen. This is the
  cleanest unseen-game result I found. But the games pause, are deterministic, and reward new states.
- **Scores (graph explorer).** R1 F, R2 O (turn-based; needs a repeatable state), R3 F, R4 F, R5 F, R6 F.

**Animal-AI** (Voudouris et al. 2023) [TEXT]. Grade: compared.

- A 3D benchmark of cognitive tasks with a held-out testbed in the 2019 Olympics.
- A heuristic agent (go toward goals seen by 45 raycasts; when stuck, turn and push) would have placed 27th of
  64, a random agent 60th, PPO 61st, Dreamer-v3 25th (PPO and Dreamer-v3 trained on a foraging or button
  task, not the testbed).
- **Control.** Written by the environment's own team, after the testbed was known to them; it reads raycasts,
  not pixels.
- **Scores.** R1 P, R2 P, R3 F, R4 F, R5 F, R6 F.

**Kaggle Generalist Gaming Agent:** no published heuristic entrant, baseline or leaderboard score found (two
searches). **Procgen:** no hand-written entrant found (one search).

**EMPA** (Tsividis et al. 2021), a contrast, not reactive [TEXT]: learns symbolic game rules and plans; on 90
VGDL games it is within 10x of human learning efficiency on 79; DDQN is more than 100x less efficient than
humans on 67. Input is "a symbolic description of its environment", not pixels, and planning was allowed to
run "as long as needed in real time". Its ablations say deliberate exploration matters: epsilon-greedy
exploration led to failure rates near DDQN's.

## (a) Reactive, rule-based or behaviour-based players measured against other players

Sorted by what the designer knew (the control). "Known" = game and rules known to the designer.

| Competition / study, year | Reactive entry | Against | Result | Designer knew the game? |
|---|---|---|---|---|
| ARC-AGI-3 preview, 2025 [TEXT] | training-free graph explorer; Blind Squirrel state graph | random, LLM+DSL, CNN+RL | 2nd and 3rd places; explorer far above random and LLM+DSL; below CNN+RL | **No** for the 3 private games (3 public used in development) |
| Animal-AI, 2023 [TEXT] | raycast heuristic | 60+ Olympics entries, random, PPO, Dreamer-v3 | would place 27th of 64 | Partly: built by the benchmark's team, testbed known to them |
| GVGAI learning, 2017 [TEXT] | YOLOBOT greedy heuristic | learners, random | last of 6; random 2nd | Games likely public, test levels private |
| Mario AI, CIG 2009 [TEXT] | 6 rule or state-machine controllers | A*, GP, NN | best rules 11 of 40 levels; A* 40; GP 8; NN 3 | Game yes, levels no |
| NetHack Challenge, 2021 [TEXT] | symbolic bots | deep RL, hybrid | symbolic median about 3x neural | Game yes, levels and role no |
| Ms Pac-Man screen capture, 2009 to 2011 [TEXT, secondary account] | ICE Pambush (rules plus A*) | MCTS (NOZOMU), others, humans | rules led until 2011; far below human experts | Yes |
| VizDoom, 2016 to 2017 [TEXT] | none pure; hand-coded pieces inside RL bots | RL bots | not measured separately | Yes, maps partly unseen |
| Pengi, 1987 to 1988 [TEXT] | gates and visual routines | the author by hand, informally | "badly", later "a little better than I am" | Yes, re-implemented |
| Sonja, 1990 [TEXT] | same, plus advice | the author by hand, informally | "competent beginner" | Yes, he wrote the game |
| GVGAI, Camel Race [TEXT, survey] | rule-learning symbolic/sub-symbolic agent | Q-learning | won over half within 100 ticks, Q-learning never | Yes, one game |

## (b) Unseen games: what worked in the first minutes, by measurement

- **GVGAI 2017, 5 minutes per game:** essentially nothing. Q-learning 184 points, random 178, three other
  learners below random. [TEXT] Games probably public, so this overstates what an unseen game would give.
- **GVGAI, one game:** a rule-learning agent won over half of Camel Race games within 100 ticks. [TEXT, survey]
- **ARC-AGI-3, unseen, turn-based:** systematic "try what you have not tried" beat random on the held-back
  games (10 levels against 6 at 4,000 actions). The state graph and the frame segmentation both mattered,
  by different amounts on different games. [TEXT] The authors say it did best where what looks salient is
  what can be used.
- **EMPA, VGDL, minutes of play:** model learning with goal-directed exploration, on symbolic state. [TEXT]
  Not real time and not from pixels.
- **Random is a serious baseline.** In GVGAI 2017 and on ARC private games, random beat named methods.
- **Score-hungry learners starve.** DQN and A2C "perform badly when no game score is given". [TEXT]
- **Not found:** any measured first-minutes result for a reactive skill library on unseen real-time games.

## (c) Pengi and Sonja: deictic entities, visual routines, limits

### Pengi

- Entities named in the 1987 paper [TEXT]: the-block-I'm-pushing; the-corridor-I'm-running-along;
  the-bee-on-the-other-side-of-this-block-next-to-me; the-block-that-the-block-I-just-kicked-will-collide-with;
  the-bee-that-is-heading-along-the-wall-that-I'm-on-the-other-side-of; the-bee-that-is-chasing-me;
  the-obstacle-to-my-flight; the-edge-I'll-run-into-if-I-keep-going-this-way; the-bee-that-I'm-chasing;
  the-block-I-will-kick-at-the-bee; the-bee's-escape-route. Also "the-block-to-kick-at-the-bee".
- Aspects (examples) [TEXT]: there-is-no-block-suited-for-kicking-at-the-bee; I've-run-into-the-edge-of-the-screen;
  I'm-adjacent-to-my-chosen-projectile.
- Visual operators (thesis, chapter C4) [TEXT]: index-thing!, index-thing-near!, index-moving-thing-near!,
  warp-marker!, warp-freespace!, unassign-marker!, marker-assigned?, marks-bee?/penguin?/cube?,
  marker-moving?, towards?, near?, nearer?, direction-from, aligned?, adjacent?, wholly-beside?,
  freespace-between?. Six markers; a marker on a moving object tracks it.
- Routines in words [TEXT, 1987]: ray trace from a kicked block to the first solid thing and drop a marker;
  extend a ray along a bee's path and intersect it with a wall.
- Arbitration [TEXT]: actions proposed on local evidence, overruled, overruling overruled. Some priorities
  fixed, more often decided by another aspect (who reaches the block first). No state in the central system.
- Authors' limits: plays badly (1987); central system hand wired; operator set incomplete and partly
  Pengo-specific; some advanced dynamics perhaps out of reach (1988). [TEXT]

### Sonja

- Entities [TEXT]: the-amazon; the-monster-closest-to-the-amazon; the-thing-I-would-hit-if-I-shot-now;
  the-direction-to-the-goal; the-nearest-key; the-gap-in-the-wall; the-doorway-of-the-room; the inner and
  outer ends of a doorway; the-amazon-is-under-attack / is-stuck / is-in-a-room; the-monster-is-dangerous;
  the-monster-to-attack.
- Visual operators [TEXT]: visual search (find-one-near!, find-delineated!, find-enrayed!); markers
  (warp-marker!, walk-marker!), lines and rays (delineate!, draw-ray!); track!, untrack!,
  marker-disappeared?; enumerate-gaps!, find-edges!; region "colouring" (color-connected-region-of-type! and
  variants); mark-centroid!, expand-to-convex-hull!, transect-color!; touching?, distance and angle tests;
  return inhibition (inhibit and uninhibit a marker); random-direction.
- Routines: navigation to a marked goal around obstacles, rooms and doorways, wandering, shooting including
  opportunistic shots, advice-directed search.
- Authors' limits: listed in approach 2. Also: the operator set is "too top-down" and too low level; no
  memory or map; advice limited to immediate, simple phrases; object recognition cheated. [TEXT]

## (d) The control: did the designer know the game?

- **Knew everything:** Pengi, Sonja (wrote or rebuilt the game), Mario A* (built its physics), Pac-Man rules,
  VizDoom, StarCraft, Halo, F.E.A.R. A plain hand-tuned program for that game explains every success here.
- **Knew the game, not the level:** Mario, NetHack. These say rules generalise across LEVELS of a game you
  know well. NetHack needed thousands of lines of that knowledge. Neither says anything about new games.
- **Partly knew:** Animal-AI heuristic, GVGAI 2017.
- **Did not know:** ARC-AGI-3 private games only. What survived: a generic exploration loop over generic
  perception. It still depends on a designer's assumptions (deterministic, fully visible, salient targets).
- **Killed by the control:** every "reactive architecture plays video games well" claim from Pengi and Sonja,
  as evidence about unseen games. Also "NetHack shows rules beat learning" as an argument for our agent.
- **Same parts without the architecture:** I found no case where a game result credits layering or
  arbitration AND tried the same parts in a flat program. So no game result here proves an architecture.

## Where sources disagree

1. **How well Pengi played.** AAAI-87: "plays Pengo badly". Agre 1988: "a pretty decent game". Likely
   progress between them; neither gives numbers.
2. **What Pengi saw.** The 1987 paper says it "looks at the screen"; the thesis says the visual system
   reaches into game internals. The thesis wins. Chapman stresses the same confusion in 1990.
3. **Mario 2009, phase 1.** The text says no non-A* agent beat ForwardJumpingAgent (9361); Table I shows
   Sergio Lopez at 12439.
4. **Mario 2009 table title.** Table II is captioned "ICE-GIC phase" but holds the CIG phase.
5. **ARC graph explorer's counts.** "19 levels" at 4,000 actions is the sum over ALL six games, printed
   beside private-only counts (random 6, LLM+DSL 5); the private figure is 10. The median of 30 of 52 is from
   8-hour runs, and the official entry solved 12 private levels, short of the median 16, because of a bug.
6. **Who won Ms Pac-Man 2011.** A search summary attributed 36,280 to Foderaro et al. Pepels and Winands give
   it to NOZOMU; Cornell's own page says the competition record was 36,280 and the Ferrari lab's own score
   was 43,720. The search summary was wrong.
7. **GVGAI 2017 winner.** The survey says it "won" "Despite it's simplicity"; the book's table shows it
   barely above random. Both true; the second is the point.

## Search log

WebSearch (W), WebFetch (F), shell download (D). "Raw PDF" means the fetch tool could not read it but saved
the file, which I then ran through `pdftotext` in the session scratchpad. Nothing was saved in the repo.

| # | Query or URL | Outcome |
|---|---|---|
| 1 | W Pengi AAAI 1987 PDF | pointers only |
| 2 | W Sonja thesis AITR-1204 | MIT DSpace and DTIC links |
| 3 | W GVGAI learning track results | survey link |
| 4 | F arxiv 1802.10363 | raw PDF, extracted, read |
| 5 | F apps.dtic.mil ADA228626.pdf | 403 |
| 6 | F ojs.aaai.org AI Magazine 965 (Penguins Can Make Cake) | blocked by BotStopper |
| 7 | W Dockhorn and Apeldoorn results | link to paper |
| 8 | F GVGAI book ch05 | raw PDF, extracted, read (key tables) |
| 9 | W GVGAI 2017 ranking table | nothing new |
| 10 | F adockhorn.github.io Dockhorn paper | 404 |
| 11 | W Dockhorn sampleRandom (extended) | nothing |
| 12 | F cdn.aaai.org AAAI87-048.pdf | raw PDF, extracted, full text read |
| 13 | F dspace.mit.edu handle 6819 | abstract and download paths [SUMMARY] |
| 14 | W Sonja Amazon instructions | meaningness.com page |
| 15 | F dspace bitstream AITR-1204.pdf | 405 |
| 16 | F meaningness.com (redirect), F metarationality.com/instructed-activity | little on Sonja |
| 17 | D dspace bitstream (other path), D DTIC ADA228626 again | 405, 403 (both refused; DTIC should not have been re-requested) |
| 18 | W Chapman "Intermediate vision" 1992 | record only |
| 19 | W Sonja visual routines phrases | nothing |
| 20 | W "Penguins Can Make Cake" | not found |
| 21 | F ijcai.org 91-2/018 | raw PDF, extracted (Chapman and Kaelbling) |
| 22 | W Amazon G algorithm | confirms Amazon used by Sonja |
| 23 | F archive.org advanced search | found DTIC_ADA228626 |
| 24 | D archive.org djvu text ADA228626 | full Sonja thesis, read in parts |
| 25 | W GVGAI technical manual | manual not found |
| 26 | W EMPA | arXiv 2107.12544 |
| 27 | W Mario 2009 results | no table |
| 28 | F um.edu.mt Mario championship PDF | 404 |
| 29 | F arxiv 2107.12544 | raw PDF, extracted |
| 30 | W Mario table, REALM | no table |
| 31 | F julian.togelius.com/mariocompetition2009/ | rules, no scores |
| 32 | W Togelius CEC 2010 pdf | record only |
| 33 | F core.ac.uk 157728126 | 403 |
| 34 | W Mario rule-based names | nothing |
| 35 | F julian.togelius.com/Togelius2010The.pdf | raw PDF, extracted (result tables) |
| 36 | F mariocompetition2009/CIG2009Competition.pdf | slides, extracted |
| 37 | W Ms Pac-Man screen capture | ICE Pambush, Cornell |
| 38 | F um.edu.mt handle page | PDF link (already 404) |
| 39 | W REALM | secondhand only |
| 40 | W NetHack Challenge | report link |
| 41 | W VizDoom competitions | paper link |
| 42 | F arxiv 1809.03470; F arxiv 2203.11889 | raw PDFs, extracted |
| 43 | F lisc.mae.cornell.edu Pac-Man PDF | timeout |
| 44 | F dke.maastrichtuniversity.nl CIG2012 paper 106 | raw PDF, extracted |
| 45 | W ARC-AGI-3 graph explorer | arXiv 2512.24156, 2603.24621 |
| 46 | W Kaggle Generalist Gaming Agent heuristic | nothing on baselines |
| 47 | W Procgen and Atari heuristics | nothing |
| 48 | F arxiv 2512.24156; F arxiv 2603.24621 | raw PDFs, extracted |
| 49 | W ARC-AGI-3 final results (extended) | arcprize pages |
| 50 | W Atari hand-coded baseline | nothing matching |
| 51 | F arcprize results analysis; F tufalabs.ai | [SUMMARY]; no heuristic scores |
| 52 | F arxiv 1709.00084 | too large |
| 53 | W Isla Halo 2; W BT vs FSM; W Orkin F.E.A.R. | links |
| 54 | F arxiv 2405.16137; F gamedeveloper.com Isla; F wisc.edu Orkin | two raw PDFs extracted; Isla [SUMMARY] |
| 55 | F put.poznan.pl 2018 VizDoom PDF | raw, not used (same work as 42) |
| 56 | W Colledanchise subsumption; F arxiv 1709.00084v2 | raw PDF, extracted |
| 57 | W StarCraft survey; F cs.mun.ca PDF; F hal.science | snippet; 404; blocked by Anubis |
| 58 | W RoboCup comparison | no comparison |
| 59 | W hand-written Atari 2025 2026 | nothing matching |
| 60 | F cswww.essex.ac.uk CIG2009 results | host does not resolve |
| 61 | W Lucas 2007 Pac-Man; W Ms Pac-Man 2007/2008 | nothing on tables |
| 62 | W Procgen / Obstacle Tower / Animal-AI | Animal-AI paper |
| 63 | F qmro.qmul.ac.uk Pac-Man PDF | no content |
| 64 | F Brauers thesis; F arxiv 2312.11414 | raw PDFs, extracted |
| 65 | F news.cornell.edu/node/287043 | quotes [SUMMARY] |
| 66 | W Kaggle heuristic discussion | two 2026 preprints |
| 67 | F arxiv 2610.12341; F arxiv 2611.06793 | raw PDFs, extracted; first is about adversarial programming games, not used |
| 68 | D archive.org djvu text ADA205677 | Agre thesis, read in parts |

## Not established

- Any measured result for a reactive or behaviour-based skill library on unseen REAL-TIME games.
- Whether GVGAI 2017 entrants knew which games would be used (inferred: likely).
- The 2017 GVGAI per-game results for each agent; only points and best-per-game.
- Dockhorn and Apeldoorn's numbers (404).
- Year-by-year Ms Pac-Man screen-capture tables and the 2007 baselines.
- REALM's scores, and Mario 2010 to 2012 results.
- Any hand-written Atari controller comparison.
- StarCraft architecture details from the survey's own text.
- Any utility-AI source, and any measured comparison of game AI designs on quality of play.
- A RoboCup comparison of behaviour-based against other designs.
- Heuristic-only scores on the ARC-AGI-3 final or on the Kaggle Generalist Gaming Agent.
- Whether any game study tried the same parts without the architecture.

## Sources with links

URLs are the ones fetched or returned by a search in this pass. A tag shows how the content was seen; a
source with a link but no readable content says so.

| Short name | Full title | URL | How seen |
|---|---|---|---|
| Pengi AAAI-87 | Agre and Chapman, "Pengi: An Implementation of a Theory of Activity" | https://cdn.aaai.org/AAAI/1987/AAAI87-048.pdf | [TEXT] |
| Agre 1988 thesis | Agre, "The Dynamic Structure of Everyday Life" (MIT PhD thesis, DTIC ADA205677) | https://archive.org/download/DTIC_ADA205677/DTIC_ADA205677_djvu.txt | [TEXT] (OCR, parts) |
| Sonja AI-TR-1204 | Chapman, "Vision, Instruction, and Action" (DTIC ADA228626) | https://archive.org/download/DTIC_ADA228626/DTIC_ADA228626_djvu.txt | [TEXT] (OCR, parts) |
| Sonja record at MIT | DSpace record for AITR-1204 | https://dspace.mit.edu/handle/1721.1/6819 | [SUMMARY] |
| Chapman and Kaelbling, IJCAI-91 | "Input Generalization in Delayed Reinforcement Learning: An Algorithm and Performance Comparisons" | https://www.ijcai.org/Proceedings/91-2/Papers/018.pdf | [TEXT] |
| Chapman on instructed activity (in search log only) | Web page "instructed activity" | https://metarationality.com/instructed-activity | [SUMMARY] |
| GVGAI survey | Perez-Liebana et al., "General Video Game AI: a Multi-Track Framework for Evaluating Agents, Games and Content Generation Algorithms" | https://arxiv.org/pdf/1802.10363 | [TEXT] |
| GVGAI book ch05 | Liu, "Learning in GVGAI" (chapter 5) | https://gaigresearch.github.io/gvgaibook/PDF/chapters/ch05.pdf?raw=true | [TEXT] |
| Dockhorn and Apeldoorn | "Forward Model Approximation for General Video Game Learning" (CIG 2018); not read, the fetch returned 404 | https://adockhorn.github.io/files/papers/Dockhorn,%20Apeldoorn%20-%202018%20-%20Forward%20Model%20Approximation%20for%20General%20Video%20Game%20Learning.pdf | [SECONDHAND] (GVGAI survey) |
| Torrado et al. | "Deep Reinforcement Learning for General Video Game AI"; not fetched | https://arxiv.org/pdf/1806.02448 | [SECONDHAND] (GVGAI survey and book) |
| EMPA | Tsividis et al., "Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning" | https://arxiv.org/pdf/2107.12544 | [TEXT] |
| Mario AI 2009 | Togelius, Karakovskiy and Baumgarten, "The 2009 Mario AI Competition" | http://julian.togelius.com/Togelius2010The.pdf | [TEXT] |
| Mario AI CIG 2009 slides | Karakovskiy and Togelius, "Mario AI Competition @ CIG 2009" | http://julian.togelius.com/mariocompetition2009/CIG2009Competition.pdf | [TEXT] |
| Mario retrospective (REALM) | "The Mario AI Championship 2009-2012"; not read, the fetch returned 404 | https://www.um.edu.mt/library/oar/bitstream/123456789/29888/1/The_Mario_AI_championship_2009-2012_2013.pdf | [SECONDHAND] (search result) |
| Pepels and Winands | "Enhancements for Monte-Carlo Tree Search in Ms Pac-Man" (CIG 2012) | https://dke.maastrichtuniversity.nl/m.winands/documents/CIG2012_paper_106.pdf | [TEXT] |
| Brauers thesis | Brauers, BSc thesis on Monte-Carlo evaluation in Ms. Pac-Man | https://project.dke.maastrichtuniversity.nl/games/files/bsc/Brauers_BSc-paper.pdf | [TEXT] |
| Cornell news | "Engineers eat away at Ms. Pac-Man score with artificial player" | https://news.cornell.edu/node/287043 | [SUMMARY] |
| Foderaro et al. | Ms. Pac-Man paper; the fetch timed out | https://lisc.mae.cornell.edu/LISCpapers/IEEE_Foderaro_Pacman_11.pdf | [SECONDHAND] (search result) |
| VizDoom competitions | Wydmuch, Kempka and Jaskowski, "ViZDoom Competitions: Playing Doom from Pixels" | https://arxiv.org/pdf/1809.03470 | [TEXT] |
| StarCraft survey (Ontanon et al. 2013) | "A Survey of Real-Time Strategy Game AI Research and Competition in StarCraft"; not read (404, then refused) | https://www.cs.mun.ca/~dchurchill/publications/pdf/starcraft_survey.pdf | [SECONDHAND] (search snippet) |
| Halo 2 | Isla, "Handling Complexity in the Halo 2 AI" (GDC 2005) | https://gamedeveloper.com/programming/gdc-2005-proceeding-handling-complexity-in-the-i-halo-2-i-ai | [SUMMARY] |
| F.E.A.R. | Orkin, "Three States and a Plan: The A.I. of F.E.A.R." (GDC 2006) | https://pages.cs.wisc.edu/~dyer/cs540/handouts/gdc2006_orkin_jeff_fear.pdf | [TEXT] |
| Colledanchise and Ogren | "Behavior Trees in Robotics and AI: An Introduction" | https://arxiv.org/pdf/1709.00084v2 | [TEXT] |
| Iovino et al. 2024 | "Comparison between Behavior Trees and Finite State Machines" | https://arxiv.org/pdf/2405.16137 | [TEXT] |
| RoboCup search | No single source; architecture descriptions only | URL not kept | [SECONDHAND] |
| Hambro et al. NetHack 2021 | "Insights From the NeurIPS 2021 NetHack Challenge" | https://arxiv.org/pdf/2203.11889 | [TEXT] |
| ARC-AGI-3 graph explorer | Rudakov, Shock and Cowley, "Graph-Based Exploration for ARC-AGI-3 Interactive Reasoning Tasks" | https://arxiv.org/pdf/2512.24156v1 | [TEXT] |
| ARC-AGI-3 preview results (ARC paper) | ARC Prize Foundation, "ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence" | https://arxiv.org/pdf/2603.24621 | [TEXT] |
| ARC Prize 2026 results | "ARC Prize 2026 Results and Analysis" | https://arcprize.org/blog/arc-prize-2026-results-analysis | [SUMMARY] |
| Tufa Labs page | "Tufa Labs Wins ARC-AGI-3 and Places Second in ARC-AGI-2" | https://tufalabs.ai/news/arc-prize-2026-results/ | [SUMMARY] |
| Sarbloh | Banwait, "Transforming Integer Grids to Spatial Intuition: Perception, Not Planning, Governs ARC-AGI-3" | https://arxiv.org/pdf/2611.06793 | [TEXT] |
| AAArena (not used) | "Can AI Agents Learn Their Way to the Top? Evaluating Heuristic Learning in a Long-Running Game Agent Competition" | https://arxiv.org/pdf/2610.12341 | [TEXT] (abstract) |
| Animal-AI 2023 | Voudouris et al., "The Animal-AI Environment: A Virtual Laboratory For Comparative Cognition and Artificial Intelligence Research" | https://arxiv.org/pdf/2312.11414 | [TEXT] |
| Kaggle Generalist Gaming Agent | Aggregator post on the competition; no heuristic entrant found | https://digg.com/ai/wrbyjvha | [SECONDHAND] |
