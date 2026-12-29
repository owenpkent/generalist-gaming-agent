# Classic architectures, how they arbitrate, and how far they grew

Surveyor 1 of 4. Written 2026-12-28. Owns clauses C1 (arbitration) and C3 (growth). The method, tags and grades are in
[00_question_and_method.md](00_question_and_method.md).

Quotations are copied from text extracted from the papers. Line-break hyphens are joined and lost "fi" ligatures are
restored; nothing else is changed. "ASM" in Tyrrell means action selection mechanism.

## Short answer

**C1, is there a better way than fixed priority rules? MEASURED, but not in the form we need.**

- Comparisons with numbers exist (table a). Almost all are simulated animals or robots with several needs, run for
  survival. None is a game played from pixels.
- Clear losers: Maes's spreading activation, Lorenz's hydraulic model, and summing forces toward targets.
- Clear winner inside one study: Tyrrell's extended free-flow hierarchy (behaviours add up votes over actions) [TEXT].
- But Bryson then matched or beat that winner with a much smaller prioritised plan with habituation [TEXT]. Her overall
  margin was not significant across Tyrrell's four worlds.
- So: **no scheme was found to beat well-made prioritised rules with persistence.** What the measurements support is
  adding persistence and fatigue to the rules, not replacing them.
- Strongest source for: Tyrrell 1993 thesis. Strongest source against: Bryson 2000 (SAB).
- Subsumption itself was in none of these comparisons. Bryson reports that "Tyrrell rejects the subsumption
  architecture of Brooks (1986) as being too ill-defined to be considered a true architecture for action selection."

**C3, can behaviours be added without breaking the old ones, and how far? DEMO.**

- Physical robots, 1987: three layers. Simulation: six. Eight levels were proposed in 1986 [TEXT].
- Genghis: 57 small state machines added in eight steps, "strictly additive" [TEXT]. A single task, walking.
- Herbert: "over 40" behaviours [SUMMARY], and was judged the ceiling and unreliable by Gat [TEXT].
- Cog: many sub-behaviours, no coherent whole, per its own builders [TEXT].
- No study was found that measured how old behaviours degrade as new ones are added.
- Strongest sources: Brooks 1987/1991 for the counts, Gat 1998 for the ceiling.

## The approaches

Scores: F = fits, P = fits in part, O = off target. R1 unseen task, R2 real time from pictures, R3 no reward, R4
minutes of experience or none, R5 days for one developer, R6 measured.

| Approach | R1 | R2 | R3 | R4 | R5 | R6 | Grade |
|---|---|---|---|---|---|---|---|
| Subsumption | O | P | F | F | P | O | demo |
| Motor schemas, potential fields | O | P | F | F | F | O | demo (failures: analysed) |
| Voting and command fusion (DAMN) | O | P | F | F | F | O | demo |
| Spreading activation (Maes) | O | O | F | F | F | P | compared (it lost) |
| Free-flow hierarchy (Rosenblatt and Payton, extended by Tyrrell) | P | O | F | F | P | F | compared |
| Prioritised reactive plans (Bryson, POSH) | P | O | F | F | F | F | compared |
| Ethology arbitration (Blumberg: inhibition, fatigue) | O | P | F | F | F | P | demo with ablations |
| Persistence by feedback (basal ganglia models) | O | P | F | F | F | F | compared |
| Learned arbitration (Humphrys, W-learning) | O | O | O | O | P | F | compared |
| Basis behaviours, Braitenberg | O | P | F | F | F | O | not established |

R1 "P" means only that the method was run in altered versions of the same simulated world.

### 1. Subsumption (Brooks, Connell)

- **Idea.** Layers of small finite state machines, each wired from sensing to action. A higher layer takes over by
  suppressing an input or inhibiting an output for a set time. Lower layers are never edited. The 1986 memo: "We never
  alter that system." [TEXT]
- **Tried.** Allen (sonar, three layers), Tom and Jerry (three layers on one gate array), Genghis (walking), Squirt,
  Toto (maps), Herbert (soda cans, 24 processors), Seymour (vision, under construction in 1990). Connell's "colony"
  variant dropped all internal state and messages between behaviours [TEXT, Elephants and Brooks 1991 IJCAI].
  - 1986 memo: at writing, only simulation; layers 0, 1 and part of 2 [TEXT].
- **Learned.** Fast, robust low-level reaction with no world model. Lower layers keep working if upper ones fail.
  - A timer was needed. Bryson on Herbert: "Herbert's arm blocked its camera, making it impossible for the robot to see
    the can. This would allow the robot's "search" behavior to dominate its "pick up can" behavior" [TEXT, secondhand
    about Connell].
- **Why it stopped.**
  - Hartley and Pipitone, who built one, quoted by Gat [SECONDHAND for Hartley, TEXT for Gat]: "The most important
    problem we found with the Subsumption architecture is that is it not sufficiently modular. [...] Because upper
    layers interfere with the internal functions of lower-level behaviors they cannot be designed independently and
    become increasingly complex." (The "is it" is in the original.)
  - Also from that quotation: "behaviors would "communicate through the world." Except in a few cases ... we did not find
    this approach useful."
  - Gat: "Herbert was very unreliable (there is no record of it ever having performed a complete can-retrieval task
    flawlessly), and no Subsumption-based robot has ever matched its capabilities since." [TEXT]
  - Brooks's own open problem, 1990: "how to combine many (e.g. more than a dozen) behavior generating modules in a way
    which lets them be productive and cooperative" [TEXT].
- **Remains open.** Brooks's lineage claim, 2018: behaviour-based work "through technical innovations by others morphed
  into behavior trees" and runs in robot vacuum cleaners [TEXT]. On arbitration he writes that "the conflict resolution
  mechanism is necessarily heuristic in nature." [TEXT]

**Cog.** Brooks and others, chapter on the Cog project [TEXT]: "To date, the major missing piece of our endeavor is
demonstrating coherent global behavior from the existing subsystems and sub-behaviors. If all of these systems were
active at once, competition for actuators and unintended couplings through the world would result in incoherence and
interference among the subsystems." And: "This simple example is multiplied with the square of the number of basic
behaviors available to Cog, and so the problem grows rapidly." Development had ceased by 2003 [SECONDHAND,
Wikipedia]. Why it ended was not established.

### 2. Motor schemas and potential fields (Arkin, AuRA)

- **Idea.** Every behaviour outputs a vector. The vectors are added. No behaviour is switched off.
- **Tried.** Arkin 1989 on the HARV robot: avoid obstacles, stay on path, move to goal, noise, follow leader [TEXT].
- **Learned.** Arkin: "the summing of the individual vector outputs of the SIs, works quite well" [TEXT]. Simple to add
  one more.
- **Failures.**
  - Arkin himself adds a noise behaviour to escape "undesirable equilibrium points that arise when the active motor SIs
    counterbalance each other", and suggests deadlines for box canyons [TEXT].
  - Koren and Borenstein 1991, on their own robot, list four inherent problems: "Trap situations due to local minima
    (cyclic behavior)", "No passage between closely spaced obstacles", "Oscillations in the presence of obstacles",
    "Oscillations in narrow passages" [TEXT]. They moved to a global planner for traps.
  - Rosenblatt: "arbitration via vector addition can result in a command which is not satisfactory to any of the
    contributing behaviors." [TEXT]
- **Remains open.** Blending helps only where two actions have a meaningful average (a heading, a pointer position). It
  has none for discrete keys.

### 3. Voting and command fusion (DAMN; Pirjanian's taxonomy)

- **Idea.** Each behaviour scores every candidate command from -1 to +1. An arbiter takes a weighted sum and picks the
  highest. Nothing is averaged. A speed arbiter takes the minimum of the proposed maxima [TEXT].
- **Tried.** DAMN on road and cross-country vehicles. The paper shows one two-behaviour run (weights 0.8 and 0.2, a new
  command every 100 ms) [TEXT].
- **Learned.** Weights were forgiving in that example: 0.75/0.25 and 0.9/0.1 both reached goals. Extra small voters
  damp jitter: "the Maintain Turn behavior, which votes against turning in directions opposite to the currently
  commanded turn, and which helps to avoid unnecessary oscillations in steering" [TEXT].
- **Why it stopped.** Not established. No comparison of DAMN with a priority arbiter was found.
- **Remains open.** A veto plus preference vote is cheap. It needs behaviours that share one action space.
- **Taxonomy.** Pirjanian's 1999 report was not obtained. The JPL CAMPOUT paper (Huntsberger et al.), which cites it,
  gives [TEXT for CAMPOUT, SECONDHAND for Pirjanian]:
  - arbitration (one behaviour takes control until the next cycle): priority-based; state-based (discrete event
    system);
  - command fusion (all contribute): voting; fuzzy fusion; multiple objective decision making.
  - Other papers citing Pirjanian also put activation networks under arbitration and superposition (potential fields)
    under fusion [SECONDHAND, search summary].

### 4. Spreading activation (Maes)

- **Idea.** A network of competence modules with preconditions and effects. Activation flows from goals and from what
  is true now; the most active executable module over a threshold acts. Global parameters tune persistence against
  reactivity [TEXT].
- **Tried.** Toy planning problems (a robot sanding and painting) [TEXT]; then Tyrrell's world.
- **Learned, own account.** "A problem with the current algorithm is that loops in the action selection may emerge. They
  only occur very rarely and spring from the fact that the system does not maintain a history of what it did before."
  Her suggested fixes are randomness, a monitoring network, or habituation. Also "It is not yet clear how, given a
  specific application, one can select values for the global parameters" [TEXT].
- **Why it failed.** Tyrrell: "The ASM that fared worst at this particular test of action selection was Maes' spreading
  activation network." Average fitness 0.25 against 8.31. Causes he gives: motivation is passed to approach actions by
  way of the final actions; no persistence "because the activation of the winning node is reset to zero"; binary
  sensors; no combining of preferences [TEXT].
- **Remains open.** Nothing for us.

### 5. Tyrrell: comparing mechanisms in one world (the key source for C1)

- **Idea.** A simulated small animal with food, water, temperature, predators, sleep, mating and more, noisy
  perception, four variants of the world. Fitness is the number of matings [TEXT].
- **Tried.** Drive model, Lorenz, Maes, Rosenblatt and Payton (naive and extended), and a strict "hierarchical decision
  structure" [TEXT]. About 1600 to 1700 runs per mechanism per world.
- **Results** (mean fitness over four worlds) [TEXT]:

| Mechanism | Std | V1 | V2 | V3 | Mean |
|---|---|---|---|---|---|
| Extended Rosenblatt and Payton | 8.09 | 3.61 | 8.16 | 13.38 | 8.31 |
| Drives (flat, winner takes all) | 6.44 | 3.29 | 6.41 | 8.78 | 6.23 |
| Strict hierarchy (winner at every level) | 6.69 | 3.48 | 6.48 | 7.79 | 6.11 |
| Lorenz | 2.39 | 1.40 | 2.48 | 4.58 | 2.71 |
| Maes | 0.16 | 0.22 | 0.18 | 0.43 | 0.25 |
| Naive Rosenblatt and Payton | 0 | 0 | 0 | 0 | 0 |

- **Learned.**
  - First versions failed in ways that fixes removed. Drives: no opportunism and dithering until outside stimuli were
    added to drive strength. Lorenz: "there was no persistence, in fact there was active dithering" [TEXT].
  - The naive free-flow hierarchy scored zero for lack of any preference for finishing an action over approaching one
    [TEXT]. **The winning design depended on that fix and a new combination rule, not on its shape alone.**
  - Criteria he draws up include persistence, preferring consummatory to appetitive actions, contiguous action
    sequences, interrupts when necessary, opportunism, combining preferences and compromise [TEXT].
  - He admits the winner has "slight question marks only over the lack of tendency in the mechanism to promote
    persistence and contiguous action sequences." [TEXT]
  - He cautions that a small difference between two mechanisms "is a rather indefinite indicator that one is better
    than the other." [TEXT]
- **Against strict hierarchies.** They have "a winner-take-all operation at every level", so information is lost before
  the action is chosen; free-flow hierarchies allow compromise [TEXT].
- **Against flat mechanisms.** "Non-hierarchical mechanisms do not allow combination of preferences from higher-level
  layers to lower-level ones." [TEXT]
- **Limit.** Drives (flat) and the strict hierarchy came out about level (6.23 and 6.11), so hierarchy alone bought
  nothing.

### 6. Bryson: hierarchy and sequence against full parallelism

- **Idea.** POSH plans: a few drives checked in parallel, each a priority list of trigger and action, with fixed
  sequences and habituation ("after being triggered once" an element can be blocked for N cycles). Behavior Oriented
  Design is the method for writing them.
- **Tried.** Her agent (Edmund) against Tyrrell's extended Rosenblatt and Payton (ERP), using Tyrrell's own code. About
  six days of programming. 6600 final runs [TEXT].
- **Results** [TEXT]: Edmund 9.12, 4.02, 9.67, 11.23; ERP 8.09, 3.61, 8.16, 13.38. Better in three worlds, worse in one.
  Across worlds "Edmund's mouse performed better (that is, mated more), but not significantly so (critical ratio (F) =
  1.36)". In extra sparse-food worlds Edmund was also ahead except variant 3.
- **Size.** Edmund: 20 action primitives, 22 sensing primitives, 26 thresholds. ERP: 61 sensing nodes, 278 others, 264
  weights. "approximately an order of magnitude more simple from a design standpoint" [TEXT].
- **Learned.** A plan that ignores much of the world most of the time can do as well or better. She removed the one
  "compromise candidate" her own solution had.
- **Care.** Before threshold search: six thresholds were set at random, the best of 4400 trials retested, and "The best
  set improved the animal's mean performance by 25 percent." No matching search was run for ERP [TEXT for what was
  done; the absence for ERP is from reading the paper].
- **Remains open.** Which of habituation, sequences or priority carried the result was not ablated.

### 7. Ethology to mechanism (Tinbergen, Baerends, Lorenz, Ludlow, Blumberg)

- **Usable mechanisms.** Tinbergen and Baerends: a hierarchy with mutual inhibition between siblings. Lorenz: an
  internal urge that builds and empties (lost in Tyrrell). Ludlow, used by Blumberg: mutual inhibition plus fatigue.
- **Blumberg 1994** [TEXT]:
  - Persistence by inhibitory gain: "if eating is active, and it inhibits drinking with a gain of 2.0, the value of
    eating must fall to half the value of drinking before drinking will become active."
  - Fatigue lets low-priority activities run and stops "the mindless pursuit of an unattainable goal".
  - Losers post recommendations for or against motor commands; the winner may use them. Ablation: without them "the
    Hamster quickly becomes stuck oscillating between the two activities". Without the predator behaviour's
    recommendations it died within 1600 steps, against surviving 6400. Single runs, as reported: demo grade.
  - Hand tuned; he calls scaling "an open question".
- **Dithering.** Tyrrell describes it: with equal food and water needs the animal shuttles between them and does
  neither. Blumberg's thesis: "Too little persistence and the creature will dither between behaviors which address
  competing goals." [TEXT] **Who named it: NOT FOUND.** Search summaries credit "persistence" to McFarland and
  "hysteresis" to Snaith and Holland 1990 [SECONDHAND].
- **Free-flow hierarchy.** Rosenblatt and Payton 1989 is the source; Tyrrell named it [TEXT, Bryson]. The original paper
  was not obtained.

### 8. Persistence by positive feedback (basal ganglia models)

- **Idea.** The winner feeds back into its own salience; an inhibiting loop keeps it from locking in.
- **Tried.** Girard, Cuzin, Guillot, Gurney and Prescott 2003: that model (GPR) against plain winner-takes-all (WTA) on
  one real robot with the same saliences, apart from the persistence signal [TEXT].
- **Results.** Both survived over one hour in every run (9 and 10 runs). GPR bouts were longer; it held potential energy
  above 95% of maximum for 25% of the time against under 13% (experiment 1) and over 45% of the time in experiment 3.
  Median energy in experiment 1 was similar. With a competing grooming act, "the WTA robot necessarily oscillates".
- **Learned.** "Though it is possible to add persistence to the WTA architecture via a simple feedback loop [...] a
  control mechanism [...] is then mandatory to avoid overload." The persistence weights "are still tuned `by hand'".
- **Care.** The credit is for persistence, which the authors say a plain WTA could be given. WTA was not given it.

### 9. Learned arbitration (Humphrys 1997, house robot)

- **Scores** (points per 100 steps, one simulated house) [TEXT, thesis table]:

| Method | Best score |
|---|---|
| Monolithic Q-learning | 6.285 |
| Hand-coded program (strict hierarchy) | 8.612 |
| W-learning, subspaces | 13.446 |
| Hierarchical Q-learning | 13.641 |
| W-learning, full space | 14.871 |
| "Maximize the best happiness" (highest Q wins) | 15.313 |
| Negotiated W-learning | 18.212 |

- **Care.** The learned methods had 300,000 steps of training and most had a genetic search (60 by 30) over their
  parameters. The hand-coded program was designed by hand. This says nothing about minutes of play without reward.
  It does show that in that world no strict priority order of goals was optimal.

### 10. Mataric's basis behaviours; Braitenberg vehicles

- Mataric: a few basic behaviours for robot groups, combined by summing outputs (flocking) or switching between them
  (foraging) [SECONDHAND, search summary of a third-party page]. The papers were not read.
- Braitenberg: sensors wired to motors with fixed signs and crossings give behaviour that looks purposeful [MEMORY].
  Not searched with any result. No conclusion rests on it.

### 11. Critiques

- **Kirsh 1991** [TEXT, abstract]: "A startling amount of intelligent activity can be controlled without reasoning or
  thought. [...] There is a limit, however, to how far a creature without concepts can go."
- **Gat 1998** [TEXT]: "Subsumption provides only one mechanism for composing these basic building blocks", overriding a
  wire; it "provides no architectural mechanism to enforce (or even support)" its own layering method. "One possible
  cause of Subsumption's apparent "capability ceiling" is that the architecture lacks mechanisms for managing
  complexity." The designs that worked better let higher layers give "input or advice to the lower-level layers"
  instead of overwriting them. Tooth and Rocky III "were extremely reliable", but on easier tasks, as Gat notes.
  - He also asks that internal state "should expire after some constant-bounded time", and that routines "fail
    cognizantly", that is detect their own failure.
- **Brooks 2001**, "The relationship between matter and life" (Nature 409): not obtained. Not quoted.
- **Arkin's textbook (1998)**: not fetched.

### 12. Recent work, 2020 to 2026

- Iovino and others 2024, behaviour trees against finite state machines on a mobile manipulation task [TEXT]: "We find
  that although the robot's behavior during task solving is independent on the policy representation, maintaining a BT
  rather than an FSM becomes easier as the task increases in complexity."
- Behaviour-tree writing names our dithering as "chattering" and fixes it with a remembered flag or an outer layer
  (arXiv 2008.11906) [TEXT]. It warns the flag is hidden memory.
- **No 2020 to 2026 study was found that measured two arbitration schemes on the same behaviours for performance.**
  Searched: the general comparison query, a utility versus tree versus state machine query, a game-agent query and a
  behaviour-tree chattering query (see log). Game venues (AIIDE, CoG) were not searched directly. Surveyor 2 covers
  video games.

## Table (a): arbitration schemes compared on the same task

| Who, year | Compared | Task | Result | Grade |
|---|---|---|---|---|
| Tyrrell 1993 | drives, Lorenz, Maes, free-flow (naive, extended), strict hierarchy | simulated animal, 4 worlds | extended free-flow 8.31; drives 6.23; strict 6.11; Lorenz 2.71; Maes 0.25; naive free-flow 0 | compared [TEXT] |
| Bryson 2000 | prioritised plans with habituation vs extended free-flow | Tyrrell's world | 3 worlds better, 1 worse; overall not significant | compared [TEXT] |
| Girard and others 2003 | winner-takes-all with and without built-in persistence (GPR) | one robot, energy survival | both survive; GPR longer bouts, less oscillation, higher reserve | compared, small n [TEXT] |
| Humphrys 1997 | hand-coded hierarchy, Q, hierarchical Q, W-learning variants | simulated house robot | 6.3 to 18.2; hand-coded 8.6 | compared, unequal effort [TEXT] |
| Crabbe (chapter, c. 2004) | force summing and other compromise rules vs pick the best single target | simulated two-target choice, 50,000 cases | forces -4.07% against pick-best; even optimal compromise only +1.12% | compared [TEXT] |
| Crabbe, same paper | optimal vs "active goal" vs "skirt" near a danger zone | simulated | optimal +29.6% over active goal; skirt (mostly no compromise) +29.1% | compared [TEXT] |
| Blumberg 1994 | with and without losers' recommendations | simulated hamster | without: oscillation; early death | demo ablation [TEXT] |
| Avila-García and Cañamero 2002-2003 | winner-takes-all vs voting | robots, two resources | depends on the environment; each shows its own behaviour patterns | compared, seen only by summary [SECONDHAND] |
| Iovino and others 2024 | behaviour tree vs state machine | mobile manipulation | same behaviour; differ in upkeep | compared [TEXT] |

Reading it: the large gaps are between a mechanism with a design fault and one without. Among sound mechanisms the gaps
are small. Crabbe supposes compromise pays more when votes are over high-level choices than over motor commands; that
is his hypothesis, not a result [TEXT].

## Table (b): how far real systems grew

| System | Count reached | What stopped growth, or was said about it | Source |
|---|---|---|---|
| Brooks's robots, mid-1987 | 3 layers physical, 6 in simulation; about 14 planned | "The technique of completely debugging the robot on all existing activity producing layers before designing and adding a new one seems to have been practical till now at least." | Brooks, Intelligence without representation [TEXT] |
| 1986 design | 8 levels of competence listed; 2 and part of a third built, in simulation | not built | AI Memo 864 [TEXT] |
| Allen | 3 layers | no limit stated | Elephants [TEXT] |
| Tom and Jerry | 3 layers, one 256-gate chip | built to show how little is needed | Elephants [TEXT] |
| Genghis | 57 state machines, 8 increments | none stated: "All additions are strictly additive with no need to change any existing structure." | AI Memo 1091 [TEXT] |
| Herbert | over 40 behaviours; arm alone 15 | "it also appeared to represent the limits of what could be achieved with Subsumption" (Gat). No state over three seconds and no messages between behaviours, by design | DSpace abstract [SUMMARY]; Elephants, Brooks 1991 IJCAI, Gat [TEXT] |
| Toto | layered navigation, landmarks, map as behaviours | Brooks: the techniques "should scale well" (a claim) | Elephants [TEXT] |
| Hartley and Pipitone's robot | count not established | "not sufficiently modular [...] even small changes to low-level behaviors or to the vehicle itself cannot be made without redesigning the whole controller." | via Gat [SECONDHAND] |
| Cog | many sub-behaviours, count not given | "incoherence and interference among the subsystems" | Cog chapter [TEXT] |
| Blumberg's hamster | 55 activities, 57 releasing mechanisms, 8 internal variables | hand tuning; "it is an open question as to how well the approach will scale" | Blumberg 1994 [TEXT] |
| Tyrrell's free-flow network | 61 sensing and 278 other nodes, 264 weights | weights set by hand | Bryson [TEXT] |
| Bryson's plan | 7 competences, 23 action sequences, 42 primitives | simpler to extend (her claim) | Bryson [TEXT] |

Our agent has three skills, far below any limit seen here. Growth is not our risk yet. Interference between skills that
share state is the thing to watch.

## (c) Mechanisms a three-skill agent could adopt in days

Not checked against the code in `gga_agent/brains/`. None needs a score or reward. The "progress" signal would have to
be what we already see: did the screen change in the way the skill expects.

| Mechanism | What to do | Cures | Source | Days |
|---|---|---|---|---|
| 1. Separate enter and leave conditions (hysteresis) | a skill starts on a strong trigger and is dropped only after its trigger has been absent for N decisions | dithering when a trigger flickers (a mouse target lost for a frame) | Blumberg inhibitory gain; Girard; BT chattering fix | under 1 |
| 2. Fatigue with a progress test | the active skill's value falls while nothing it expects happens; it recovers while idle | pursuing an unattainable goal; a skill that never gives way | Blumberg; Bryson habituation; Tyrrell's "no persistence" versus too much; Maes on loops | 1 |
| 3. Bounded commitment (timer lock) | a skill may hold control through a short blind stretch, then must release | being interrupted by its own side effects (Herbert's arm hid the can) | Connell's timer as told by Bryson; Gat on state expiring | under 1 |
| 4. Retry cap | after K failures of one move or skill, block it for M cycles | endless retry | Bryson: the grasp is tried 3 times | under 1 |
| 5. Skills report failure | each skill says "I cannot do this here" instead of running on | silent failure | Gat, "fail cognizantly" | 1 to 2 |
| 6. Losers give vetoes or advice to the winner | for example Explore's blocked-move memory vetoes keys Repeat proposes | the winner ignoring what another skill knows | Blumberg recommendations; DAMN negative votes; Gat on advice over override | 1 to 3 |
| 7. A little randomness on a detected loop | if the same screen and action recur, perturb | loops with no history | Maes; Arkin noise schema | under 1 |

Do not adopt: vector blending (no average of two keys; local minima), spreading activation (lost badly), a full vote
over actions (our skills mostly drive different controls, and Crabbe found little value in low-level compromise).

The three I would take first: 1, 2 and 5 (or 3 if a skill is found to be interrupted mid-action). First count
switches per minute in existing runs; if the agent does not dither, mechanism 1 buys nothing.

## (d) The control applied

| Headline success | Would designer knowledge explain it? | Same parts without the architecture? |
|---|---|---|
| Herbert, Genghis, Allen | Yes. Behaviours were written for that office, that body. | never tried |
| Tyrrell's free-flow win | Largely possible. One author wrote the world and all mechanisms. The winner got a third version with his own added penalties and combination rule; the Maes version was not changed beyond a point ("would entail a radical change") | partly: the strict hierarchy reused the same nodes and weights and scored 6.11 against 8.31, but took its system-level values from the drives model |
| Bryson over ERP | Yes, in part. Threshold search (+25%) on her side only, against a published score she knew | no ablation of habituation or sequences |
| Girard: GPR over WTA | Persistence explains it, not the brain model | a WTA with a persistence loop was not tried |
| Humphrys: learned over hand-coded | the learned side had far more search than the hand-coded side | hand-coded effort not reported as matched |
| DAMN, motor schemas | Yes. Weights and gains set for the vehicle and site | never tried |
| Blumberg's ablations | the ablation shows the part matters inside his design; not that the design beats a flat program | not tried |

What the control kills: **every claim that an architecture, as such, makes an agent work on tasks its builder did not
see.** None of these results tests that. Tyrrell's variant worlds change parameters, not the game.

What survives: the failures. Dithering, loops, local minima, self-interruption and cross-layer interference are
observed problems that do not depend on who tuned what.

## Where sources disagree

- **Hierarchy.** Maes: hierarchy is a bottleneck (as reported by Bryson [TEXT]). Tyrrell: free-flow hierarchy is best,
  strict hierarchy loses information. Bryson: a mostly strict, attention-limiting plan does as well or better.
- **Compromise actions.** Tyrrell lists them as a requirement. Bryson and Crabbe found them of little value at the level
  of motor actions. Blumberg keeps a limited form and reports it mattered.
- **Bryson against herself.** The abstract says her system "outperforms fully parallel systems"; the body says the
  overall margin over ERP in Tyrrell's worlds was not significant.
- **Herbert.** Brooks 1991 IJCAI: found cans over tens of trials, picked up over 100 times, navigated for hours, "and in
  one finale doing all the tasks together" [TEXT]. Gat: no record of one flawless complete retrieval. Both can be true.
- **Modularity.** Brooks: layers are added without altering lower ones (Genghis bears this out). Hartley and Pipitone:
  upper layers interfere with the insides of lower ones.
- **Communicating through the world.** Brooks presents it as a strength; Hartley and Pipitone mostly did not find it
  useful.
- **Summing vectors.** Arkin: works quite well. Koren and Borenstein, Rosenblatt: inherent failures.

## Search log

Web searches (all returned something unless said):

1. Tyrrell thesis and comparison results: found the Edinburgh record.
2. Bryson 2000 paper: found the author's pages.
3. Pirjanian report: USC listing only.
4. Hartley and Pipitone 1991: abstract-level summary; full text not found.
5. Comparisons of arbitration 2020 to 2023: nothing recent.
6. Gat: copy found.
7. Connell thesis: DSpace records.
8. DAMN: abstracts.
9. Koren and Borenstein: Michigan copy.
10. Maes paper: DSpace and MIT Media Lab copy.
11. Brooks 2001 Nature: a UCD copy listed.
12. Kirsh: first query returned only insects; second found the UCSD copy.
13. Pirjanian full text: not found.
14. Arkin 1989: Bochum copy.
15. Brooks essays 2018: found.
16. Who named dithering: not found.
17. 2022 to 2024 arbitration comparisons: behaviour tree versus state machine only.
18. Herbert reliability and layer limits: no Brooks admission found.
19. Rosenblatt and Payton 1989: no free copy.
20. DAMN thesis comparisons: not found.
21. Behaviour-tree chattering and hysteresis: found.
22. Cog retrospective: nothing primary; second query found the Cog chapter.
23. Mataric basis behaviours: fragments only.
24. Arbitration comparisons 2024 to 2025: none.
25. Humphrys comparison: abstracts.
26. Avila-García and Cañamero: two queries, abstracts only.
27. Braitenberg, Tinbergen, Baerends, McFarland: only the Houston model came back.
28. Utility AI versus behaviour tree versus state machine: coursework and opinion; nothing usable.

Fetches that worked and were read as text (downloaded to the session scratchpad, not the repo): Tyrrell thesis (ERA);
Bryson SAB00, MPhil and PhD (conjugateprior.org); Gat (biu.ac.il); Blumberg SAB94 and PhD (media.mit.edu); Brooks AI
Memos 864 and 1091 (read as page images), Intelligence without representation, Elephants, How to build, AIM-1293, Cog
chapter (people.csail.mit.edu); Brooks essays I and IV (rodneybrooks.com); Maes, web version (agents.media.mit.edu);
Arkin 1989 (ini.rub.de); Koren and Borenstein (umich.edu); Rosenblatt's DAMN paper (ri.cmu.edu); Kirsh (ucsd.edu);
Girard and others, Prescott 2006, a 1996 layered control paper (whiterose); Crabbe (usna.edu); CAMPOUT (jpl.nasa.gov);
Andronache and Scheutz (tufts.edu, no comparison in it); Humphrys thesis (Cambridge PostScript, and chapters 4, 14, 16
at humphryscomputing.com); behaviour-tree paper arXiv 2008.11906; Iovino arXiv 2405.16137.

Fetches that failed:

- ERA PDF by the fetch tool: over its size limit (curl then worked).
- cs.uml.edu (Gat): timed out.
- robotics.usc.edu (Pirjanian, Mataric): expired certificate. One request to the publication page was made with the
  certificate check off; it gave no link and nothing was taken from it.
- dspace.mit.edu (Herbert thesis, Maes memo): HTTP 405 on PDF downloads; only the record page was read, by summary.
- cogsci.ucd.ie (Brooks 2001): could not connect, twice by two tools.
- people.csail.mit.edu how-to-do, from-earwigs-to-humans, looking: 404.
- apps.dtic.mil (Maes): 403. media.mit.edu PDF of Maes, gatech Arkin PDF, cs.cmu.edu Koren, CMU thesis URL, IJCAI-89
  path (fetched, not Maes, unused): 404 or unused.
- KTH unified behaviour tree PDF: 404.
- cl.cam.ac.uk TR PDF: 404 (PostScript worked). cogprints: 403. Springer chapter (Avila-García): 503.
- IJCAI-87 paper fetched as "Connell 87" was a different paper; unused.

## Not established

- Any arbitration comparison on real-time games from pixels, or on tasks unseen by the designer.
- Any measurement of old behaviours degrading as new ones are added.
- Who first named dithering.
- Full text of: Pirjanian 1999, Hartley and Pipitone 1991, Connell's thesis, Rosenblatt and Payton 1989, Rosenblatt's
  thesis, Mataric, Avila-García and Cañamero, Brooks 2001, Arkin's 1998 book, Tinbergen, Baerends, Lorenz, Ludlow,
  Braitenberg.
- Why Cog ended.
- Girard's and Crabbe's exact publication details beyond what the files state.
- Tyrrell's thesis was read in the passages searched for, not cover to cover.

## Sources with links

URLs are copied from this surveyor's search and fetch history. "Found, not read" means a link came up but the text was
not obtained.

| Short name | Full title | URL | How seen |
|---|---|---|---|
| Tyrrell 1993 | Computational Mechanisms for Action Selection (PhD, Edinburgh) | https://era.ed.ac.uk/bitstreams/a3a0f465-74df-438a-9a9d-5ed62a43d0da/download | [TEXT] |
| Bryson 2000 | Hierarchy and Sequence vs. Full Parallelism in Action Selection | https://jjb.conjugateprior.org/ftp/sab00-tyr.pdf | [TEXT] |
| Bryson MPhil 2000 | The Study of Sequential and Hierarchical Organisation of Behaviour via Artificial Mechanisms of Action Selection | https://jjb.conjugateprior.org/ftp/mphil.pdf | [TEXT] |
| Bryson PhD 2001 | Intelligence by Design | https://jjb.conjugateprior.org/ftp/phd-tr.pdf | [TEXT] |
| Gat 1998 | On Three-Layer Architectures | https://u.cs.biu.ac.il/~galk/teach/current/intsys/readings/on-three-layer-arch-tla-1998.pdf | [TEXT] |
| Hartley and Pipitone 1991 | Experiments with the subsumption architecture (title as used in the search query) | URL not kept | [SECONDHAND], via Gat |
| Blumberg 1994 | Action-Selection in Hamsterdam: Lessons from Ethology | https://characters.media.mit.edu/Papers/sab94.pdf | [TEXT] |
| Blumberg 1997 | Old Tricks, New Dogs: Ethology and Interactive Creatures (PhD) | https://characters.media.mit.edu/Theses/blumberg_phd.pdf | [TEXT] |
| Girard 2003 | A basal ganglia inspired model of action selection evaluated in a robotic survival task | https://eprints.whiterose.ac.uk/id/eprint/107036/1/Girard_et_al.pdf | [TEXT] |
| Prescott 2006 | A robot model of the basal ganglia: Behavior and intrinsic processing | https://eprints.whiterose.ac.uk/id/eprint/107037/1/Prescott%20Neural%20Networks%202006%20Preprint1.pdf | [TEXT] |
| Prescott 1996 | Layered control architectures in natural and artificial systems | https://eprints.whiterose.ac.uk/114167/1/Prescott%201996%20AISB%20Layered%20Architectures.pdf | [TEXT] |
| Marshall 2015 (the "Houston model") | Cross inhibition improves activity selection when switching incurs time costs | https://eprints.whiterose.ac.uk/id/eprint/85508/1/%7B22D20159-BEE8-499D-B4F6-E1B1865AB556%7D.pdf | [TEXT], passages only |
| Crabbe | Compromise Strategies for Action Selection | https://www.usna.edu/Users/cs/crabbe/papers/ptrs-paper.pdf | [TEXT] |
| Humphrys 1997 | Action Selection methods using Reinforcement Learning (PhD, Cambridge TR-426) | https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR-426.ps.gz (also chapters at https://humphryscomputing.com/PhD/index.html) | [TEXT] |
| Iovino 2024 | Comparison between Behavior Trees and Finite State Machines | https://arxiv.org/pdf/2405.16137 | [TEXT] |
| Behaviour-tree chattering paper | A principled analysis of Behavior Trees and their generalisations (Biggar, Zamani, Shames) | https://arxiv.org/pdf/2008.11906 | [TEXT] |
| AI Memo 864 | A Robust Layered Control System for a Mobile Robot | https://people.csail.mit.edu/brooks/papers/AIM-864.pdf | [TEXT] |
| AI Memo 1091 | A Robot that Walks (Genghis) | https://people.csail.mit.edu/brooks/papers/AIM-1091.pdf | [TEXT] |
| Intelligence without representation | Intelligence without representation | https://people.csail.mit.edu/brooks/papers/representation.pdf | [TEXT] |
| Elephants | Elephants Don't Play Chess | https://people.csail.mit.edu/brooks/papers/elephants.pdf | [TEXT] |
| Brooks 1991 IJCAI | Intelligence Without Reason (AI Memo 1293) | https://people.csail.mit.edu/brooks/papers/AIM-1293.pdf | [TEXT] |
| How to build | How to Build Complete Creatures Rather than Isolated Cognitive Simulators | https://people.csail.mit.edu/brooks/papers/how-to-build.pdf | [TEXT] |
| Brooks 2018, essay I | Steps Toward Super Intelligence I, How We Got Here | https://rodneybrooks.com/forai-steps-toward-super-intelligence-i-how-we-got-here/ | [TEXT] |
| Brooks 2018, essay IV | Steps Toward Super Intelligence IV, Things to Work on Now | https://rodneybrooks.com/forai-steps-toward-super-intelligence-iv-things-to-work-on-now/ | [TEXT] |
| Brooks 2001 | The relationship between matter and life (Nature 409) | https://cogsci.ucd.ie/oldfiles/introtocogsci/docs/brooks_life.pdf | Found, not read |
| Cog chapter | The Cog Project: Building a Humanoid Robot | https://people.csail.mit.edu/brooks/papers/CMAA-group.pdf | [TEXT] |
| Cog, Wikipedia | Cog (project) | https://en.wikipedia.org/wiki/Cog_(project) | [SECONDHAND] |
| Herbert record | DSpace record 1721.1/6982, A Colony Architecture for an Artificial Creature (Connell) | https://dspace.mit.edu/entities/publication/9f200cff-6daa-4d8b-a58f-b53a5db9eeda | [SUMMARY], opening sentence only as text |
| Maes | How to Do the Right Thing (web version) | https://agents.media.mit.edu/publications/Pattie/consci/node1.html (following nodes to node22) | [TEXT] |
| Arkin 1989 | Motor Schema Based Mobile Robot Navigation | https://www.ini.rub.de/upload/file/1527093387_3a981e55d1876c5e1a88/Arkin89.pdf | [TEXT] |
| Arkin 1998 | Behavior-Based Robotics (textbook) | URL not kept | Not obtained |
| Koren and Borenstein | Potential Field Methods and Their Inherent Limitations for Mobile Robot Navigation | https://ykoren.engin.umich.edu/wp-content/uploads/sites/122/2014/05/4-Potential-Field-Methods-and-Their-Inherent-Limitations-for-Mobile-Robot-Navigation.19853.pdf | [TEXT] |
| Rosenblatt, DAMN | DAMN: A Distributed Architecture for Mobile Navigation | https://ri.cmu.edu/pub_files/pub2/rosenblatt_julio_1997_1/rosenblatt_julio_1997_1.pdf | [TEXT] |
| Rosenblatt and Payton 1989 | Original free-flow hierarchy paper (title not kept) | URL not kept | [SECONDHAND] |
| Pirjanian 1999 | Behavior Coordination Mechanisms: State-of-the-art (IRIS-99-375) | https://robotics.usc.edu/publications/319 | Found, not read |
| CAMPOUT | CAMPOUT: A Control Architecture for Tightly Coupled Coordination of Multirobot Systems for Planetary Surface Exploration | https://www-robotics.jpl.nasa.gov/media/documents/CAMPOUT_SMC.pdf | [TEXT] |
| Kirsh | Today the earwig, tomorrow man? | https://adrenaline.ucsd.edu/kirsh/Articles/Earwig/earwig.pdf | [TEXT] |
| Andronache and Scheutz 2002 | Contention Scheduling: A Viable Action-Selection Mechanism for Robotics? | https://hrilab.tufts.edu/publications/andronachescheutz02maics.pdf | [TEXT] |
| Avila-García and Cañamero 2002 | Comparing a Voting-Based Policy with Winner-Takes-All to Perform Action Selection in Motivational Agents | https://link.springer.com/chapter/10.1007/3-540-36131-6_87 | [SECONDHAND] |
| Avila-García and Cañamero 2003 | Analyzing the Performance of "Winner-Take-All" and "Voting-Based" Action Selection Policies within the Two-Resource Problem | https://link.springer.com/chapter/10.1007/978-3-540-39432-7_79 | [SECONDHAND] |
| Mataric | Third-party summary of Mataric 1997 (basis behaviours) | https://www.jimdavies.org/summaries/Matric1997.html | [SECONDHAND] |
| McFarland; Snaith and Holland 1990 | Credited for "persistence" and "hysteresis" (titles not kept) | URL not kept | [SECONDHAND] |
| Braitenberg | Vehicles | URL not kept | [MEMORY] |
