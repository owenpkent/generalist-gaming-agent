# Seeing without a world model, and what grew out of the field since 2022 (C6, C7)

Surveyor 4 of 4. Written 2026-12-28. The method and tags are in [00_question_and_method.md](00_question_and_method.md).

How to read the tags: [TEXT] means I saw the paper's own page (read as page images). [SUMMARY] means I saw it only
through the fetch tool's summary, even where the tool put words in quotation marks. [SECONDHAND] is another
account or a search result. [MEMORY] is my recollection. Almost all 2026 papers below are [SUMMARY]: the fetch
tool would not return whole passages, so **their table rows need a second route before the report relies on them.**

## Short answer

**C6 (perception): DEMO, with a few single-system numbers. No comparison against frame differencing: NOT FOUND.**

- Real systems were built on cheap, targeted visual tests with no world model. Polly (64 x 48 pictures, 15 Hz) is the
  nearest to our sight [TEXT]. Duchon's robot chased and fled using optic flow alone at 4 frames a second [TEXT].
- Each of them works because of an assumption about its world that the builder knew. Polly's authors say so.
- "Markers" (a few pointers bound by role) are a real method, but in Pengi and Sonja the simulator supplied what the
  markers saw [TEXT, Horswill 1995 and STAR-RT say this]. On real pixels the markers sat on a colour segmentation
  [TEXT].
- The one general failure to carry over: an agent that sees only what it points at confuses different states
  (perceptual aliasing) [TEXT, Ballard 1997].

**C7 (reflex layer under a large model): MEASURED, but only for fast layers that a model writes, and weakly for
"unseen".**

- AutoPILOT (2026), same model, real time, 120 browser games, 3 seeds: without controllers 64.7% success against
  68.6% with them (hostile real-time games 50.8% against 62.5%). Without macros 67.5%. Without both 45.8% (22.5%
  hostile) [SUMMARY].
- ViCoR (2026), 20 hostile games, 3 seeds: the deliberative baseline 40.1 progress, the full agent with reflexes 45.6;
  taking only the small model out of the reflex (detector runs the action itself) 40.9 [SUMMARY].
- No ablation found of a **hand-written** reflex layer under a model on games its author had not seen. NOT FOUND.
- No robot dual-system model among Helix, GR00T N1 reported an ablation of a layer [SUMMARY].

## Part 1: C6, seeing without a world model

Scores are R1 to R6 as FITS / PART / OFF. R1 unseen task, R2 real time from pictures, R3 no reward, R4 minutes or
none, R5 one developer in days, R6 measured.

### 1.1 Brooks: "the world is its own best model"

- **Idea.** "the world is its own best model. It is always exactly up to date. It always contains every detail there
  is to be known. The trick is to sense it appropriately and often enough." [TEXT, *Elephants Don't Play Chess*, 1990]
- **Tried.** What the robots sensed [TEXT, same paper]: Allen, sonar and odometry. Tom and Jerry, "three one-bit
  infrared proximity sensors" on the front and one at the rear. Herbert, 30 infrared sensors and a laser striper
  giving a 256 x 32 depth image each second. Genghis, force, pyroelectric, tilt and whiskers. Squirt, a light sensor
  and two microphones. Toto, 12 sonars and a compass. Seymour (being built), 9 low-resolution cameras at about 10
  frames a second.
- Vision behaviour: two "simple and unreliable" routines (a blob tracker and a motion finder) follow a moving object
  "by switching back, and forth between the visual routines as either one fails" [TEXT, same paper, describing
  Horswill and Brooks 1988].
- **Learned.** Two weak detectors that cover each other can make one reliable behaviour. Sense often rather than
  remember.
- **Why it stopped.** The paper's own open items: how to combine many behaviour modules, how to fuse several sources
  of perception, how to automate building them [TEXT].
- **Open for us.** The pair-of-weak-detectors trick (motion, then appearance, hand over to each other) is cheap.
- **160 px, 5 Hz, no training:** yes for the blob and motion pair.
- **Scores.** R1 OFF, R2 PART, R3 FITS, R4 FITS, R5 FITS, R6 OFF. Grade: demo and argued.

### 1.2 Horswill's Polly: habitat constraints

All [TEXT], Horswill, AAAI-93 (read from page images).

- **Idea.** A specialised system is a general one "compiled" with stated assumptions about the habitat. Name each
  assumption and what computation it removes.
- **Tried.** "The visual system processes a 64 x 48 image every 66ms". All on a TI C30 signal processor, under a
  thousand lines of Scheme.
- The assumptions (figure 4): flat floor (height in the picture is distance), textureless carpet (anything with an
  edge is an obstacle), long strong corridor edges and fixed camera tilt (vanishing point becomes a mean of edge
  intercepts).
- The tests: gradient threshold edges; for each column the lowest non-floor pixel (a fake sonar ring); three numbers,
  left, centre, right distance; steer to balance left and right; keep the vanishing point centred; places recognised
  by 16 x 12 grey templates or qualitative features; an "unwedger" that forces a turn after 2 seconds stuck.
- **Learned.** Several strategies in parallel cover each other; speed lets it recover from errors, which "relaxes the
  need for perfect perception".
- **Why it failed where it did.** "All locomotion problems were obstacle detection problems." It braked for shadows
  and floor reflections, took carpet colour borders for obstacles, had no memory so could not brake for what left the
  view. Template places broke when a chair or water bottles moved (kitchen recognised 8 of 10 going west, 10 of 10
  going east). The stuck-unwedger and the navigator "fight each other" when place recognition is wrong.
- **Open.** "it does not show how far we can extend the approach." It suggests several figure/ground methods and
  switching between them by environment.
- **160 px, 5 Hz, no training:** the cost, easily. The assumptions, no: they are about one building. The transferable
  part is the form: test cheaply whether an assumption holds in this game (is the background uniform?) and switch the
  detector on it.
- **Scores.** R1 OFF, R2 FITS, R3 FITS, R4 FITS, R5 PART, R6 PART. Grade: single.

### 1.3 Visual routines (Ullman; Sonja, Jeeves, STAR-RT)

- **Idea.** A small fixed set of serial operations composed per question: shift the processing focus, index an
  odd-one-out, bounded activation (colouring), boundary tracing, marking [SUMMARY of MIT AIM-723 abstract page and
  SECONDHAND Wikipedia; I did not read Ullman's text].
- **In Sonja.** Chapman's system had four kinds of state: "markers, which held image locations; lines and rays;
  activation planes ... and a return inhibition map" [TEXT, Horswill 1995 describing Chapman 1990]. Example routine:
  find a blue block, inhibit return, set marker 0 on it, project a ray down, set marker 1 on the first object along
  the ray [TEXT].
- **What Sonja and Pengi did not do.** Earlier systems ran "off of hand-drawn bitmaps" or were "directly interfaced
  to the world model of a world simulator, thus bypassing low-level vision entirely" [TEXT, Horswill 1995].
  "Pengi and Sonja obtain data from the game engine, omitting the low-level vision." [TEXT, Kotseruba and Tsotsos
  2017]. Chapman's intermediate vision "effectively assum[ed] that objects were single points" [TEXT, Horswill 1995].
  I did not get Chapman's thesis itself (see the log), so the full list of Sonja's operators is not established.
- **On real pixels: Jeeves** [TEXT, Horswill 1995]. 64 x 29 pictures, about 10 Hz, colour and edge maps, a colour
  connected-components segmentation, a weighted saliency map, 10 markers holding centroid and bounding box, a return
  inhibition map, rays as a distance-weighted term. Markers and lines built; activation planes not. "the system
  assumes any uniformly colored region is a block."
- **On a browser game: STAR-RT** [TEXT]. Plays Canabalt and Robot Unicorn Attack from screenshots at about 84 frames a
  second. Mean Canabalt score over 1000 games above 3000 m, top 25,254 m, against a site average of about 2500 m.
  In Robot Unicorn Attack it stayed far below the authors' estimate for experts.
- **The catch in STAR-RT** [TEXT]: a decision tree hand-written per game, informed by eye tracking of 3 human players;
  a convolutional net retrained for each game's objects; jump trajectories learned from "several thousands" of past
  runs; the task specification is "a string specifying the name of the game".
- **Learned.** The operators are reusable; the routine that strings them together is where the game knowledge sits.
  Chaining them was never solved: learning a sequence of routines "is a hard problem even in simple cases" [TEXT,
  STAR-RT].
- **Why it stopped.** No general way to assemble routines was found [TEXT for STAR-RT's statement; that this is why
  the line stopped is my reading].
- **Open.** A model that writes the routine at run time, from operators we supply. ViCoR and AutoPILOT do something
  close to this (Part 2) without using the name.
- **160 px, 5 Hz, no training:** yes for markers, rays, colouring, component labelling and tracing. No for knowing
  which routine to run.
- **Scores.** R1 OFF, R2 FITS, R3 FITS, R4 PART (Jeeves none, STAR-RT needed training), R5 PART, R6 PART. Grade:
  single.

### 1.4 Deictic representation and markers (Agre and Chapman; Ballard)

- **Idea.** Do not name objects; keep a few pointers bound by role to the agent, such as "the-bee-chasing-me". Move
  the pointer and every rule that reads it now applies to the new referent. "Changing just one memory location's
  contents accomplishes the change of reference." [TEXT, Ballard et al., BBS 1997]
- **Tried.** Simulated block tasks with two pointers (fixation, attention) learned by reinforcement; tower copying
  with three pointers "regardless of the tower height" [TEXT, same]. Human eye movements in block copying: people
  look back at the model rather than remember (up to 18 looks) [TEXT, same].
- **Learned.** A small, fixed number of bindings keeps the state small as the scene grows. Ask for a property only
  when it is needed. Cost of search over routines scales as (MV)^s with M pointers, V routines, s steps [TEXT].
- **Why it stopped.** Bindings had to be designed per task, and aliasing (1.5) [TEXT for aliasing; "designed per
  task" is my reading].
- **Open for us.** Name our own few markers by role and have the skills read them: the-thing-I-control,
  the-nearest-thing-closing-on-it, the-thing-that-vanished-when-I-touched-it, the-place-where-I-last-was-stopped.
  Ballard and Pengi argue for this; no measurement of it against plain blob lists was found.
- **160 px, 5 Hz, no training:** yes, given a way to choose the referent (nearest, fastest, moves with my key).
- **Scores.** R1 PART, R2 FITS, R3 FITS (the binding, not the RL used to learn it), R4 FITS, R5 FITS, R6 OFF. Grade:
  argued and demo.

### 1.5 Perceptual aliasing (Whitehead and Ballard 1990, 1991): a failure to remember

- Green-block task: seeing only what is fixated, "when fixating a blue block, it is not clear what to do". On top of a
  stack the right act is PickUp, on the table it is to look for green. A second pointer (attention) fixed it [TEXT,
  Ballard 1997]. The full representation was 4 global and 12 pointed features (figure's table 3).
- The same agent's internal state "often confounds external world states" and this destabilises reinforcement
  learning [SECONDHAND, abstract in search results; the Springer PDF returned 503].
- McCallum's remedy is to add recent history where the percept is ambiguous [TEXT, Ballard 1997].
- **For us:** any rule keyed on a marker's surroundings alone will do the same thing in two different situations. The
  cheap guard is a few global flags (is there anything of kind X anywhere) plus a short history.

### 1.6 Active and purposive vision (Bajcsy; Aloimonos; Ballard 1991)

- **Idea.** Compute only what the current purpose needs; move the sensor to make the problem easy.
- **Seen.** Only search snippets for Aloimonos and Bajcsy [SECONDHAND]. No new trick established beyond 1.3 to 1.5 and
  "detect independent motion" (Sharma and Aloimonos 1991, title only).
- **Usable form for us:** act to learn what is what (press a key, see what moved), which the agent already does.
- **Scores.** Not scored: too little was read.

### 1.7 Gibson, optic flow, tau, looming

- **Idea.** The picture already specifies what to do: balance flow left and right; time to contact is the angle over
  its rate of change (tau, Lee 1976); the sign of expansion says approach or retreat; affordances are what a surface
  offers for the current "action mode". No model of the scene [TEXT, Duchon, Warren and Kaelbling, CogSci 1995].
- **Tried** [TEXT, same]. One camera, 60 degrees, optic flow at 4 frames a second, robot at 4 cm/s. Balance strategy
  against avoid-the-lowest-tau. Reflexes: stop and turn 90 degrees when too dark, or when tau < 1 s. A game of tag with
  modes watching, shadowing, docking, escaping, chosen by expansion rate.
- **Learned.** Balance was steadier than turning from the nearest point because it uses the whole field. "the robot
  successfully chased down the target 70% of the time"; "only 40% of the escapes stopped soon after the target stopped
  approaching". No trial counts are given. Adding segmentation "did not" raise chase success.
- **Failed on.** "Dark regions under the tables and textureless chair backs".
- **A heavier form.** Byrne and Taylor's expansion segmentation [TEXT, ICRA 2009]: 320 x 240, needs inertial data,
  about 5 seconds a frame, "preliminary ... on a limited dataset", no flight numbers. Off target.
- **Open.** A 2D game is mostly not seen from the player's eye. Balance and tau apply to first-person and racing views.
  In top-down and side views the analogue is geometry between two markers (1.9).
- **160 px, 5 Hz, no training:** blob area growth, yes, but noisy: a blob 6 px wide growing 1 px is a 17% step. Dense
  flow balance, probably, only with textured walls (my judgement, not tested).
- **Scores.** R1 PART, R2 FITS, R3 FITS, R4 FITS, R5 PART, R6 PART. Grade: single.

### 1.8 Insect reflexes (Franceschini; Srinivasan)

- Bees were said to centre by balancing image speed on both sides, and Santos-Victor and Sandini built a two-camera
  robot on it (1993, 1995) [SECONDHAND]. A later study found bees following one wall when the other was removed, and
  proposed holding one side's flow constant instead [SECONDHAND].
- Franceschini's fly-eye robot avoided obstacles from motion detectors with "hardly any memory" [SECONDHAND].
- **For us:** only for first-person corridor or tunnel views. Same failure as 1.7: no texture, no flow.
- **Scores.** R1 PART, R2 FITS, R3 FITS, R4 FITS, R5 FITS, R6 not established. Grade: demo (secondhand).

### 1.9 "What moved with my key", and collision geometry in 2D

- Contingency awareness: parts of the picture that depend on the last action; Bellemare, Veness and Bowling (2012)
  report it helps on Atari [SECONDHAND]. The agent already has a hand-made form of this.
- Constant bearing means collision course. Human interception fits a constant-bearing model better than other rules
  [SECONDHAND]. No camera or game implementation was found in what I searched.
- **My own adaptation, ARGUED only:** for marker A (mine) and marker B, if the direction from A to B stays about the
  same over 3 frames while the distance falls, B is on a collision course. It fails when either turns, bounces or
  jumps between decisions, when the camera scrolls with A, and when B is tiny or merges with the background.

## Part 2: C7, what grew out of the field since 2022

### 2.1 A language model choosing over a skill library (SayCan, Code as Policies, Voyager, Inner Monologue, trees)

- **Idea.** The model picks or writes; fixed or learned skills do.
- **Tried.** SayCan: 551 learned skills (imitation and RL, about 68,000 demonstrations), the model scores each skill
  and multiplies by a value function; no skill rate stated on the part read [SUMMARY]. Code as Policies: the model
  writes programs over perception and control calls; rates not given [SUMMARY]. Voyager: a growing library of
  JavaScript skills over the Mineflayer API, not pixels [SUMMARY]. Inner Monologue: feedback text to the model
  [SUMMARY]. Model-written behaviour trees: several papers [SECONDHAND].
- **Learned.** The ablations test the chooser, not the fast layer. SayCan: PaLM-SayCan 84% plan and 74% execute in a
  mock kitchen; without the value function 67% plan; without the language model 0% and 9% execute; "65% of the errors
  were LLM failures and 35% were affordance failures" [SUMMARY].
- **Why it stopped or failed.** Skills are fixed by their makers; SayCan's choice is only as good as its value
  functions. Not real time in a game sense.
- **Open.** Reflex ablation: NOT FOUND in the four read. Voyager's skill-library ablation: not obtained.
- **Scores.** R1 PART, R2 OFF, R3 FITS, R4 PART, R5 PART, R6 FITS. Grade: compared (for the chooser).

### 2.2 Dual-system robot models

- **Idea.** A slow vision-language network conditions a fast action network.
- **Tried.** Helix: system 2 at 7 to 9 Hz, system 1 at 200 Hz [SUMMARY, Figure's blog]. GR00T N1: 10 Hz and 120 Hz
  [SUMMARY]. Hi Robot: high level re-run each second or on new speech, low level about 10 Hz per inference [SUMMARY].
- **Ablations.** Helix and GR00T N1: none of a layer [SUMMARY]. Hi Robot: hierarchy against a flat policy on the same
  data, instruction accuracy 76 against 36 averaged (chart values from the project page, [SECONDHAND]); that tests the
  **slow** layer. OpenHelix on CALVIN: "Only Policy" 3.27 against 3.30 with the high-level model and 3.45 with its
  extra task and asynchrony (average chain length of 5); on enriched instructions 1.42, 1.72, 2.26 [SUMMARY]. So the
  high-level model adds little where the instructions are plain.
- **Why it matters.** Frequency gaps cause "outdated context" drift [SECONDHAND, UniFS snippet]. A 2026 preprint on
  when to ask the slow module found its language-rewrite channel did not turn queries into success [SUMMARY,
  2610.21160].
- **Open / for us.** Trained networks, not one developer's days.
- **Scores.** R1 PART, R2 FITS, R3 FITS (at run), R4 FITS (at run), R5 OFF, R6 PART. Grade: single and compared.

### 2.3 Real-time game agents with a fast layer under a slow model

Details in table (c). The shared idea: the clock does not stop, so the model prepares in advance (a macro, a detector,
a program) and something cheap runs it.

- **AutoPILOT** (arXiv 2611.28202, Nov 2026). The fast layer is "a short Python program that the model writes at run
  time", acting about every 0.4 s with no model call; model calls take a median 6.1 s [SUMMARY].
- **ViCoR** (2611.18723). The planner writes Python detectors (template match, colour regions, centroid motion) and
  text guides; when one fires, a minimal-effort pass of the model picks the action. About 1.0 s from trigger to
  action. Frames at 12 Hz [SUMMARY].
- **JoyTwin** (2612.07498). Planner about 0.2 Hz (5.98 s median), executor about 2.6 Hz (243.5 ms) from a hosted small
  decision model [SUMMARY].
- **SIGame** (2611.24590). The model writes and revises a whole program between attempts; no model in play. 47.80% mean
  progress against 30.90% for a trained 2B controller over 170 GameWorld tasks, up to eight 60-second runs on the same
  task [SUMMARY].
- **The Latent Bridge** (2606.24470). The other direction: a slow model added over a fast one (15 Hz and about 1 Hz).
  "the bridge helps if and only if slow reasoning already beats fast reaction" [SUMMARY]; the predictor is text bridge
  against fast only, on 7 Atari games, and MetaDrive as a negative control.
- **TORSI** (2610.20665). No reflex layer: a slow teacher writes reusable text for a fast player. Live, the fast model
  scored 13.51 and the large one 1.51; with the text the fast one reached 24.19 on held-out tasks [SUMMARY].
- **Code to Control** (2609.38733). A model writes controllers, numbers tuned by search; reads object state (OCAtari),
  not pixels [SUMMARY]. As a program alone on pixels in ViCoR's comparison it scored 37.1 progress against 58.4
  [SUMMARY].
- **Cradle** (2403.03186, 2024). Skill curation for large games; no statement on pause or a reflex ablation obtained
  [SECONDHAND]. GameSense's tables list "Cradle w/o stop" at 0% on its three tasks [SUMMARY].
- **Learned.** Delegating anything to run while the model thinks is where the gain is. In AutoPILOT macros and
  controllers largely stand in for each other: either alone costs little, both together cost much.
- **Why it fails.** AutoPILOT: "In hostile real-time environments most of its wins come after a restart" and models
  "rarely let a controller keep playing after a handoff" [SUMMARY]. ViCoR: the small-model check hurts some games
  (Tetris 13.7 with it, 35.5 without) and helps others a great deal (Doodle Jump 79.3 with, 24.0 without) [SUMMARY].
- **Open.** Whether a local model on one GPU writes working controllers inside a 10-minute game. Not measured in
  anything read.
- **Scores (AutoPILOT and ViCoR).** R1 PART, R2 FITS, R3 PART (they use game-over and restart signals seen on screen;
  no score fed in was established either way), R4 FITS, R5 PART, R6 FITS. Grade: compared.

### 2.4 Explicit revivals of subsumption or behaviour-based control with large models

- MDPI *Algorithms* 18(12):773, "From Subsumption to Semantic Mediation" [SUMMARY]: a language model replaces the
  fixed-priority arbiter in a driving simulation; 94% against 76% "constraint satisfaction", 67 ms reflex lane against
  340 ms deliberative. The scoring is the authors' own, over 10,000 scenarios they generated, and the baseline is
  named two ways. Grade: single; not evidence for us.
- ViCoR and AutoPILOT do not present themselves as revivals in what I read.
- Another 2025 to 2026 measured revival: NOT FOUND (two searches).
- **Scores.** R1 OFF, R2 PART, R3 FITS, R4 FITS, R5 FITS, R6 PART.

### 2.5 Critiques of reflex plus planner since 2022

- **Stale plans.** RRARA (2506.07223) adds a staleness score and drops old plans; no ablation of it [SUMMARY]. JoyTwin
  discards 1.89% of executor decisions as made under an old plan version [SUMMARY]. ViCoR uses an epoch counter to
  discard late replies; added delay of 1,000 ms lowers progress from 54.4 to 47.9 [SUMMARY]. LOLPlay reports actions
  running after the scene changed [SECONDHAND].
- **A helper that hurts.** QuickGameBench (2612.40075): a background planner lowered an untrained actor (0.174 to
  0.157) and raised one trained alongside it (0.227 to 0.297), one trial a game [SUMMARY]. Latent Bridge: combining
  text and latent channels "hurts badly" in RoadRunner; in some games the trained bridge scores below random input
  [SUMMARY].
- **A slow layer overriding a reflex that was right:** no measurement found. NOT FOUND.

### 2.6 Contest entrants (public repositories, self-reported, all [SUMMARY])

| Repository | Reflex layer | Ablation with and without it |
|---|---|---|
| LeowBrandon/Generalist-Gaming-Agent | 5 Hz CPU layer, model-made controllers checked against recent frames, actor and coach models | Yes: 0.8726 with, 0.7866 without, 6 games the author built. Public board score not reported |
| AshishGautamX/generalist-gaming-agent | Coach-written pixel controller under 180 ms, fast actor, slow coach | None. Board 0.366, 0.379, 0.381 by version, no breakdown |
| RRYagan/gga | Latent-dynamics fast layer, model planner | None |
| Pavogani/klaus-gamer | Model-free vision layers, optional coach off by default | None; own stand-in games, mean 0.261 |
| priyanshuanubis/Generalist-Gaming-Agent | Fast actor, coach, 0.2 s controllers, scripted solvers for the 4 samples | None; zero-model baseline 0.02 on the board |
| BKAmos/GeneralistGamingAgent | Holds advice at most 4 s | None with numbers |
| Junaid2-7777/Generalist-Gaming-Agent | None built | Quotes another notebook: 0.3515 falling to 0.169 without sample specialists (not a reflex ablation) |

- Kenjaro70's repository returned 404. Kaggle discussion 766900 returned only a title; a search snippet says it reports
  paired multi-game ablations with scores 0.392 to 0.406 [SECONDHAND]. **Not opened; worth a look in a browser.**

## Table (a): cheap visual tests with no training

"160/5" asks: could it run on a 160 px wide picture of an unknown browser game, 5 times a second, with no training.

| Test | Who | Picture, rate | Stated failure | 160/5 | Tag |
|---|---|---|---|---|---|
| Anything with an edge is not floor; lowest such pixel per column is distance | Polly | 64x48, 15 Hz | shadows, reflections, two carpet colours, weak borders | Only on uniform backgrounds and a floor view | TEXT |
| Steer to equal left and right free distance | Polly | 64x48 | only one wall seen (switches to wall following) | As above | TEXT |
| Vanishing point as mean of edge intercepts | Polly | 64x48 | needs corridor edges to dominate, fixed tilt | Rarely (first-person games) | TEXT |
| 16x12 grey template to recognise a place; used here also for a screen seen before | Polly | 16x12 | anything moved breaks it | Yes; we use this form in the body | TEXT |
| Stuck for 2 s forces a turn | Polly | n/a | fights the goal-seeking layer when lost | Yes | TEXT |
| Blob tracker and motion finder, hand over to whichever still works | Horswill and Brooks | not stated | each unreliable alone; noisy when self moves | Yes | TEXT |
| Colour connected components with size limits | Jeeves | 64x29, about 10 Hz | takes any uniform region for an object | Yes; textured art breaks it | TEXT |
| Weighted saliency of colour, edge, change, plus return inhibition | Jeeves | 64x29 | conjunctions need serial checks; one inhibition map limits queries | Yes | TEXT |
| Ray from a marker; first object along it (what is under or ahead of me) | Chapman, Jeeves | 64x29 | objects as points in Chapman's case | Yes | TEXT |
| Threshold, components, contour, trace the top edge of the ground | STAR-RT (second game) | 64x64 | threshold and game tuned by hand | Partly: assumes dark ground, light sky | TEXT |
| Balance optic flow left and right | Duchon; Santos-Victor | not stated, 4 fps | dark, textureless surfaces | First-person only | TEXT; SECONDHAND |
| Time to contact from expansion; stop or turn under 1 s | Duchon | not stated, 4 fps | same; needs flow | Noisy at 160 px | TEXT |
| Sign of expansion picks chase or flee | Duchon | 4 fps | escape ended correctly 40% of the time; chase 70% | Partly | TEXT |
| Expansion segmentation for collision regions | Byrne and Taylor | 320x240, 5 s a frame | needs inertial data; preliminary | No | TEXT |
| Constant bearing and closing means collision | human and model work | none | (mine) turns, bounces, scrolling camera | Yes, between two markers; untested | ARGUED |
| What changes with my action | Bellemare 2012 | Atari | not read | Yes; we have it | SECONDHAND |
| Boundary tracing: is there an unbroken path between me and the target | Ullman (proposed) | none | no game implementation found | Yes as a flood fill on a colour mask; untested | MEMORY for the use, NOT FOUND for a system |

## Table (b): markers and role names used

| Marker | Where | Tag |
|---|---|---|
| the-bee-chasing-me (defined as the closest bee) | Ballard 1997, table 2, an illustration after Pengi | TEXT |
| fixation point, attention point (and "Top-of-where-I'm-fixating") | Whitehead and Ballard blocks task, in Ballard 1997 tables 3 and 4 | TEXT |
| the point in the tower being copied; the point in the copy; the block in hand | Chapman's tower example, Ballard 1997 | TEXT |
| marker 0 = the blue block; marker 1 = the first thing under it | Horswill 1995 | TEXT |
| the character; the obstacle on my platform; the far end of my platform | STAR-RT | TEXT |
| the target being fixated (approaching or withdrawing) | Duchon tag game | TEXT |
| person-ahead?, person-direction, open-left?, blocked?, farthest-direction (percepts, not markers) | Polly figure 3 | TEXT |
| the thing I control | no source read names it as a marker; contingent regions is the nearest | SECONDHAND |
| Sonja's own entity names (amulet, monster, obstacle) | not obtained | NOT FOUND |

## Table (c): fast layer under slow model

| System, year | Slow layer | Fast layer | Fast layer made by | Rates (slow / fast) | Ablation, with numbers | Grade, tag |
|---|---|---|---|---|---|---|
| AutoPILOT 2026 | GPT-6.1 Sol or Claude Opus 5.5 | macros and background controllers | model, at run time | 6.1 s a call / 0.4 s | success 68.6; no controller 64.7; no macro 67.5; neither 45.8. Hostile 62.5, 50.8, 62.5, 22.5. Baseline harness 38.3 (16.7) | compared, SUMMARY |
| ViCoR 2026 | VLM planner (Qwen3.8 or GPT-6.2) | code detector plus low-effort model pick | model | about 3 to 9 s / about 1 s | 20 games x 3 seeds progress: baseline 40.1, no reflex model 40.9, full 45.6; success 13.0, 20.0, 22.3. 34 games one seed live: 53.4 baseline, 58.4 full; paused 76.5 against 75.3 | compared, SUMMARY |
| JoyTwin 2026 | GPT-6.2 Astra | hosted small decision model | given service | 0.2 Hz / 2.6 Hz | no executor ablation; against another harness on the same model, 21 to 7 match points; one shared seed | compared, SUMMARY |
| SIGame 2026 | model writes between runs | the program | model, offline | offline / not stated | 47.8 against 30.9 (trained 2B model as player) | compared, SUMMARY |
| LeowBrandon entry 2026 | actor and coach models | checked controllers, menu handling | model and author | 2.49 Hz off / 4.98 Hz on | 0.873 on, 0.787 off, 6 own games | compared but fails the control, SUMMARY |
| HLA 2024 (Overcooked) | two language models | script executor | hand | macro 1.07 s / atomic 0.08 s | without executor: atomic delay 0.71 s and failed basic tasks (min score -20); no full score table | compared (partial), SUMMARY |
| RRARA 2025 | GPT-3.5 reflector | rule policy | hand | not stated / 0 s | value rate: rules 0.19, rules plus reflector 0.37 (tests the slow layer) | compared, SUMMARY |
| DPT-Agent 2025 | model with theory of mind | state machine | hand | not obtained | "all agents perform worse than the FSM agent" in one comparison; rows not obtained | SUMMARY |
| AgileThinker 2025 | reasoning model | fast non-reasoning model | given | token budgets | wall-clock table: reactive 0.24, 0.37, 0.57; planning 0.12, 0.04, 0.00; both 0.88, 0.45, 0.89 (Freeway, Snake, Overcooked) | compared, SUMMARY |
| GameSense 2025 | VLM | rule or RL modules | model, per game | not obtained | boss fight: no module 0%, rule module 15% (text says 10%), RL module 60% | compared, test games developed on, SUMMARY |
| Latent Bridge 2026 | reasoning VLM | reactive VLM | given | about 1 Hz / 15 Hz | slow layer ablated: MsPacman 273 to 628, RoadRunner 0 to 608, five games tie | compared, SUMMARY |
| Hi Robot 2025 | VLM | robot policy | learned | 1 s / about 10 Hz | slow layer ablated: 76 against 36 | compared, SECONDHAND |
| OpenHelix 2025 | multimodal LLM | policy | learned | not obtained | 3.27 without, 3.30 to 3.45 with | compared, SUMMARY |
| Helix 2025 | 7B VLM | 80M network | learned | 7 to 9 Hz / 200 Hz | none | demo, SUMMARY |
| GR00T N1 2025 | VLM | diffusion transformer | learned | 10 Hz / 120 Hz | none | single, SUMMARY |
| SayCan 2022 | PaLM | 551 skills | learned | not stated | chooser ablated, not skills | compared, SUMMARY |

## (d) The control applied

**Would a faster single model explain the gain?**

- Not ruled out by any reflex ablation read. None compares against a smaller, faster model of the same family playing
  alone with the same harness.
- Speed alone is large: TORSI's fast model scored 13.51 live against 1.51 for the large one [SUMMARY].
- Partial answer: AutoPILOT simulated faster decoding. The baseline harness reached only 38.8 at 200 tokens/s, while
  AutoPILOT went from 55.0 at 10 tokens/s to 63.8 at 200 [SUMMARY]. Simulated speed, not a real fast model.
- ViCoR's "periodic fast-model poll" keeps the harness and removes the detector: 42.3 progress against 49.1 for its
  deliberative row on 4 games, which shows polling alone does not do it [SUMMARY].

**Would a hand-tuned program for those games explain it?**

- Yes for STAR-RT (tree, classifier and jump data per game) and, as far as can be told, for the LeowBrandon numbers
  (author's own six games, two at 1.000 with proportional steering).
- Yes for every C6 robot: Polly, Duchon, Santos-Victor each ran in the world its builder built the tests for.
- Not directly for AutoPILOT and ViCoR, whose code is written during the run by the model. But there the thing that
  writes is a large model, so the "designer's knowledge" moves into the model.

**Were the test games seen while the reflexes were written?**

| System | Seen? |
|---|---|
| AutoPILOT | Controllers written inside each run. Whether the harness was tuned on AFK-Bench is not stated; tasks "frozen before any run reported here"; none of GameWorld's 34 is in AFK-Bench. The authors assembled AFK-Bench [SUMMARY] |
| ViCoR | Yes: refined over 5 episodes of the same game, then scored; transfer is to new seeds of the same games [SUMMARY] |
| SIGame | Yes: up to 8 runs of the same task [SUMMARY] |
| GameSense | Yes [SUMMARY] |
| LeowBrandon | Yes: the author built the games [SUMMARY] |
| TORSI | No for test tasks, but the game types are the same [SUMMARY] |

- ViCoR's learning across episodes of one game is allowed in our contest only within the 10 minutes of that game.

**Same parts without the architecture.**

- AutoPILOT is the best test here: same model, tools removed. It credits non-blocking execution, not layering as such.
- ViCoR's "no reflex model" row is itself a flat program (detector runs the action) and gets much of the success rate
  (20.0 against 22.3), though not the progress (40.9 against 45.6).

**What the control kills.**

- "Polly, tau and flow robots show these tests work on unseen worlds": dead.
- "Pengi and Sonja show markers work from the screen": dead, the screen was never read.
- "STAR-RT shows visual routines play browser games": only with per-game code and training.
- "An ablation shows a hand-written reflex layer pays under a model on unseen games": no such ablation found.

## Where sources disagree

- ViCoR: the one-seed table over 34 games and the text's three-seed figures differ (58.4 and 188.4 s against 57.7 and
  214 s). The fetch tool also gave two inconsistent readings of its appendix table B.1; I used table 6(a).
- ViCoR: the reflex model helps on the whole and hurts on 5 of 20 games.
- JoyTwin: executor rate 2.56 Hz in the text, 2.20 Hz in table 5.
- GameSense: rule module 15% in the table, 10% in the text.
- Latent Bridge: "helps if and only if" in the abstract; its appendix shows cases where the bridge hurts or depends on
  the decoder. Fast-only MsPacman is 273 in the main table and 256 under greedy in the appendix.
- Bees: balance flow (Srinivasan) against hold one side's flow (Serres and others) [SECONDHAND].
- Horswill 1995 page range 56 to 62 or 63.
- Polly is 64 x 48; Jeeves, a later system by the same author, is 64 x 29. Do not merge them.

## Search log

W = web search, F = fetch, R = page images read from a PDF the fetch saved. "PDF dump" means the tool could not
decode it.

C6:

- W Horswill Polly 1993: found. F cdn.aaai.org AAAI93-123: PDF dump. R all 6 pages: full text.
- W Ullman visual routines: abstract-level and Wikipedia only. F dspace 1721.1/5656: abstract excerpts.
  F Wikipedia "Visual routine": used.
- W Chapman Sonja thesis: record only. F dspace 1721.1/6819: opening sentence. F dspace thesis PDF twice: 405.
  F apps.dtic.mil ADA228626: 403. Not retried by another route. **Sonja thesis not read.**
- W Sonja markers and operators; W Chapman operators list; W Chapman 1992 intermediate vision; W Penguins Can Make
  Cake: snippets only (Blockhead has four marker operators). F ojs.aaai.org article 965: access denied.
- W Whitehead and Ballard 1991: abstract. F link.springer.com PDF: 503. W Lion algorithm: nothing more.
- W Pengi indexical-functional: bibliography only. F apps.dtic.mil ADA205677: 403.
- F homes.cs.washington.edu deictic.pdf: PDF dump. R pages 1 to 20: Ballard et al. 1997, main source for 1.4 and 1.5.
  F cs.utexas.edu bbs.pdf: PDF dump, not read further.
- W Horswill 1995 IJCAI; F ijcai.org 008.pdf: PDF dump. R pages 1 to 7: full text.
- W visual routines game agent: led to STAR-RT. F arxiv 1711.09464: PDF dump. R pages 1 to 9 and 12 to 18.
- W Franceschini 1992: citation only. W bees and robee robot: citations. W Santos-Victor limitations: none. W bee
  centring failure: snippets. F core.ac.uk 85213574: 403.
- W looming and tau robot: no rates. W Lee 1976: citation and use. W constant bearing: background.
  F people.csail.mit.edu fajen-warren-temizer: PDF dump; R pages 9 to 14: a steering model on given positions, not used.
- W Mori and Scherer looming: method, no rates. W Byrne and Taylor: found. F cis.upenn.edu ByrneICRA09: PDF dump.
  R pages 5 to 7.
- W contingency awareness: abstract. F webdocs.cs.ualberta.ca: redirect; F redirect target: 404.
- W Aloimonos and Bajcsy: snippets only.
- F people.csail.mit.edu elephants.pdf: PDF dump. R pages 1 to 12: full text.
- W Horswill and Brooks 1988: citation only.
- W LGMD looming robot: no success rate (Blanchard, Rind, Verschure; speeds only).
- W Duchon ecological robotics: abstract. F escholarship qt5d64q7c0: PDF dump. R pages 1 to 7: full text.
- Gibson's affordances were searched only through Duchon. No separate affordance-robot search.

C7:

- F arxiv abs 2611.18723, 2606.24470, 2611.24590, 2609.38733, 2610.20665, 2612.07498: all opened.
- F arxiv html 2611.18723v3 (three times at offset 0, twice at 100000); 2606.24470 (0 and 100000); 2611.24590 (0 and
  100000); 2612.07498 (twice); 2610.20665; 2609.38733; 2611.28202v1 (0 twice, 100000); 2610.02200v1 (VISTA: no reflex
  layer, only an ARC ablation); 2612.40075.
- F arxiv html 2204.01691, 2305.16291 (0 and 100000; skill-library ablation not obtained), 2503.14734, 2502.19417v2,
  2209.07753, 2312.15224, 2511.04898, 2502.11882v5 (rows not obtained), 2506.07223v2, 2503.21263, 2505.03912v1.
- F arxiv abs 2207.05608, 2610.21160. F figure.ai/news/helix. F mdpi.com/1999-4893/18/12/773.
- W real-time reflex ablation; W subsumption with LLM; W behavior-based with LLM (nothing on motor schemas); W Hi
  Robot; W dual-system critique; W slow-module ablation; W VISTA GameWorld; W Cradle; W LLM behavior trees; W
  reflex layer critique stale plan; W Overcooked fast and slow; W LOLPlay, LiveCraft, Wizard (nothing on Wizard);
  W code controllers GameWorld ablation; W contest entrants; W reflex-off leaderboard.
- F github.com: LeowBrandon (page and raw README), RRYagan/gga, Pavogani/klaus-gamer, AshishGautamX, priyanshuanubis,
  BKAmos, Junaid2-7777: opened. Kenjaro70: 404. F kaggle.com discussion 766900: title only.
- Two fetched arXiv pages came back with a note that the page text contained instructions to the reader (the fetch
  tool said this of Voyager's prompts). Nothing was acted on.

## Not established

- Sonja's full operator list and its entity names (thesis refused: 405 and 403).
- Ullman's own text.
- Trial counts for Duchon's 70% and 40%.
- Any comparison of marker-based or routine-based perception with frame differencing on one task.
- Any game implementation of constant bearing, or of boundary tracing between agent and target.
- Voyager's skill-library ablation, and whether its server pauses (I recall that it does [MEMORY]; not used).
- Whether AutoPILOT's harness was developed on its test games.
- Any reflex ablation against a faster single model of the same family.
- Any ablation of a hand-written reflex layer under a model on unseen games.
- The contest's Kaggle discussion and writeups.
- Every 2026 number here rests on the fetch tool's summary. The skeptic should re-fetch AutoPILOT table 4 and ViCoR
  table 6 by another route before the report uses them.

## Sources with links

"Title not kept" means the full title did not appear in my search or fetch history.

| Short name | Full title | URL | How seen |
|---|---|---|---|
| Elephants (Brooks 1990) | Elephants Don't Play Chess | https://people.csail.mit.edu/brooks/papers/elephants.pdf | [TEXT] |
| Horswill and Brooks 1988 | Situated Vision in a Dynamic World: Chasing Objects | https://mlanthology.org/aaai/1988/horswill1988aaai-situated | [SECONDHAND] |
| Polly AAAI-93 | Polly: A Vision-Based Artificial Agent | https://cdn.aaai.org/AAAI/1993/AAAI93-123.pdf | [TEXT] |
| Horswill 1995 | Visual routines and visual search: a real-time implementation and an automata-theoretic analysis | https://ijcai.org/Proceedings/95-1/Papers/008.pdf | [TEXT] |
| Jeeves | the system described in Horswill 1995 (row above) | https://ijcai.org/Proceedings/95-1/Papers/008.pdf | [TEXT] |
| Ullman 1984 (MIT AIM-723) | Visual routines | https://dspace.mit.edu/handle/1721.1/5656 | [SUMMARY] |
| Wikipedia, visual routine | Visual routine | https://en.wikipedia.org/wiki/Visual_routine | [SECONDHAND] |
| Chapman thesis (Sonja) | Vision, Instruction, and Action (record page only) | https://dspace.mit.edu/handle/1721.1/6819 | [SUMMARY] |
| Penguins Can Make Cake (Blockhead) | Penguins Can Make Cake | https://ojs.aaai.org/aimagazine/index.php/aimagazine/article/view/965/883 | [SECONDHAND] |
| Chapman 1992 | Intermediate Vision: Architecture, Implementation, and Use | https://dc2.philarchive.org/rec/CHAIVA | [SECONDHAND] |
| STAR-RT | STAR-RT: Visual attention for real-time video game playing | https://arxiv.org/pdf/1711.09464 | [TEXT] |
| Ballard 1997 | Deictic codes for the embodiment of cognition | https://homes.cs.washington.edu/~rao/deictic.pdf | [TEXT] |
| Whitehead and Ballard 1991 | Learning to perceive and act by trial and error | https://link.springer.com/content/pdf/10.1007/BF00058926.pdf | [SECONDHAND] |
| Aloimonos 1990 | Purposive and qualitative active vision | https://umiacs.umd.edu/node/11960 | [SECONDHAND] |
| Bajcsy 1988 | title not kept | URL not kept | [SECONDHAND] |
| Sharma and Aloimonos 1991 | Robust detection of independent motion: an active and purposive solution | URL not kept | [SECONDHAND] |
| Duchon 1995 | Ecological Robotics: Controlling Behavior with Optical Flow | https://escholarship.org/content/qt5d64q7c0/qt5d64q7c0.pdf | [TEXT] |
| Lee 1976 | A theory of visual control of braking based on information about time-to-collision | URL not kept | [SECONDHAND] |
| Byrne and Taylor 2009 | Expansion Segmentation for Visual Collision Detection and Estimation | https://www.cis.upenn.edu/~cjtaylor/PUBLICATIONS/pdfs/ByrneICRA09.pdf | [TEXT] |
| Fajen and Warren robot paper | title not kept (in the search log, not used) | https://people.csail.mit.edu/lpk/papers/fajen-warren-temizer-lpk.pdf | [TEXT] |
| Constant bearing, human interception study | title not kept | URL not kept | [SECONDHAND] |
| Santos-Victor and Sandini | Divergent stereo in autonomous navigation: From bees to robots | https://doi.org/10.1007/bf01418981 | [SECONDHAND] |
| Bee wall-following study | A bee in the corridor: centring or wall-following? | https://hal-amu.archives-ouvertes.fr/hal-01445551v1 | [SECONDHAND] |
| Franceschini 1992 | From insect vision to robot vision | https://scilit.com/publications/63e5de946e72a4db8ef10a9779b05c07 | [SECONDHAND] |
| Bellemare 2012 | Investigating Contingency Awareness Using Atari 2600 Games | https://mlanthology.org/aaai/2012/bellemare2012aaai-investigating | [SECONDHAND] |
| SayCan | title not kept | https://arxiv.org/html/2204.01691 | [SUMMARY] |
| Code as Policies | title not kept | https://arxiv.org/html/2209.07753 | [SUMMARY] |
| Voyager | title not kept | https://arxiv.org/html/2305.16291 | [SUMMARY] |
| Inner Monologue | title not kept | https://arxiv.org/abs/2207.05608 | [SUMMARY] |
| Model-written behaviour trees | LLM-as-BT-Planner: Leveraging LLMs for Behavior Tree Generation in Robot Task Planning (one of several) | https://arxiv.org/html/2409.10444v2 | [SECONDHAND] |
| Helix | title not kept (Figure's page) | https://www.figure.ai/news/helix | [SUMMARY] |
| GR00T N1 | title not kept | https://arxiv.org/html/2503.14734 | [SUMMARY] |
| Hi Robot | Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models | https://arxiv.org/html/2502.19417v2 | [SUMMARY] |
| Hi Robot project page (chart values) | title not kept | https://pi.website/research/hirobot | [SECONDHAND] |
| OpenHelix | OpenHelix: A Short Survey, Empirical Analysis, and Open-Source Dual-System VLA Model for Robotic Manipulation | https://arxiv.org/html/2505.03912v1 | [SUMMARY] |
| UniFS | UniFS: Unified Fast-to-Slow Hierarchical Architecture for Vision-Language-Action Models | https://arxiv.org/pdf/2606.22794 | [SECONDHAND] |
| When to ask (2610.21160) | When to Ask for Help: A Decision-Theoretic Account and Measurement Standard for Slow-Module Scheduling in Dual-System Vision-Language-Action Models | https://arxiv.org/abs/2610.21160 | [SUMMARY] |
| AutoPILOT | AutoPILOT: A Visual Agent Harness for Real-Time Gameplay | https://arxiv.org/html/2611.28202v1 | [SUMMARY] |
| VISTA | VISTA: A Visual Harness for Reasoning in an Interactive World | https://arxiv.org/html/2610.02200v1 | [SUMMARY] |
| ViCoR | Acting by Intent, Reacting by Sight: Visual Conditioned Reflexes for Real-Time VLM Agents | https://arxiv.org/html/2611.18723v3 | [SUMMARY] |
| JoyTwin | JoyTwin: Acting While Thinking in Real-Time 3D Games | https://arxiv.org/html/2612.07498 | [SUMMARY] |
| SIGame | Think Offline, Act in Real Time: Self-Improving Visual Game Agents through Code | https://arxiv.org/html/2611.24590 | [SUMMARY] |
| Latent Bridge | The Latent Bridge: A Continuous Slow-Fast Channel for Real-Time Game Agents | https://arxiv.org/html/2606.24470 | [SUMMARY] |
| TORSI | The World Won't Wait: Evaluating and Teaching Agents Under a Live Clock | https://arxiv.org/html/2610.20665 | [SUMMARY] |
| Code to Control | Code to Control: Synthesizing Parameterized Reactive Controllers | https://arxiv.org/html/2609.38733 | [SUMMARY] |
| Cradle | Cradle: Empowering Foundation Agents Towards General Computer Control | https://arxiv.org/abs/2403.03186v3 | [SECONDHAND] |
| GameSense | Cultivating Game Sense for Yourself: Making VLMs Gaming Experts | https://arxiv.org/html/2503.21263 | [SUMMARY] |
| HLA 2024 | LLM-Powered Hierarchical Language Agent for Real-time Human-AI Coordination | https://arxiv.org/html/2312.15224 | [SUMMARY] |
| RRARA | Reflex First, Reflect Later: Latency-Aware Embodied LLM Agents for Dynamic Response | https://arxiv.org/html/2506.07223v2 | [SUMMARY] |
| DPT-Agent | Leveraging Dual Process Theory in Language Agent Framework (title as cut off in the search result) | https://arxiv.org/html/2502.11882v5 | [SUMMARY] |
| AgileThinker | Real-Time Reasoning Agents in Evolving Environments | https://arxiv.org/html/2511.04898 | [SUMMARY] |
| QuickGameBench | QuickGameBench: Benchmarking AI Systems That See, Think, and Act in Realtime | https://arxiv.org/html/2612.40075 | [SUMMARY] |
| LOLPlay | LOLPlay: Benchmarking Real-Time Visual Agents in League of Legends | https://arxiv.org/pdf/2611.03685 | [SECONDHAND] |
| MDPI subsumption paper | From Subsumption to Semantic Mediation: A Generative Orchestration Architecture for Autonomous Systems | https://www.mdpi.com/1999-4893/18/12/773 | [SUMMARY] |
| LeowBrandon entry | repository README | https://github.com/LeowBrandon/Generalist-Gaming-Agent | [SUMMARY] |
| AshishGautamX entry | repository README | https://github.com/AshishGautamX/generalist-gaming-agent | [SUMMARY] |
| RRYagan entry | repository README | https://github.com/RRYagan/gga | [SUMMARY] |
| Pavogani entry | repository README | https://github.com/Pavogani/klaus-gamer | [SUMMARY] |
| priyanshuanubis entry | repository README | https://github.com/priyanshuanubis/Generalist-Gaming-Agent | [SUMMARY] |
| BKAmos entry | repository README | https://github.com/BKAmos/GeneralistGamingAgent | [SUMMARY] |
| Junaid2-7777 entry | repository README | https://github.com/Junaid2-7777/Generalist-Gaming-Agent | [SUMMARY] |
| Kenjaro70 entry | repository (404 on fetch) | https://github.com/Kenjaro70/Generalisy-Gaming-Agent | [SECONDHAND] |
| Kaggle discussion 766900 | title only returned | https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/766900 | [SECONDHAND] |
