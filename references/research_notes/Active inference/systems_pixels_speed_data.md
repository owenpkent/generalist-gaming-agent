# Working systems: from the screen, in time, on little data, on unseen games (clauses A4 and A5)

Surveyor 2 of 3. Written 2026-12-28. Tags and grades as in
[00_question_and_clauses.md](00_question_and_clauses.md) and the behavior-based robotics method file.
"Inference" after a tag means my own reasoning, not a source.

## Short answer

- **A4 (from pixels, 5 decisions a second or faster): DEMO.** One fast case, on unnamed hardware. The one game
  agent with named hardware, AXIOM, is too slow as published.
  - AXIOM plans in 252 to 534 ms on an A100, before its 18 ms update. [TEXT]
  - A robot agent scores 64 ready-made "abstract actions" by expected free energy in 2.37 ms, from camera images. No
    hardware found for that number, and it learned from teleoperated demonstrations. [TEXT]
  - A measured decision time for an amortised policy, in ms on named hardware: NOT FOUND.
- **A5 (learn a game's model in about 3,000 steps, game not built by the authors): NOT FOUND.**
  - AXIOM reaches its final level in under about 3,000 steps in most games, but on games its authors made, with
    the reward. [TEXT]
  - The nearest on tasks others made: 3,000 to 5,000 steps on four classic control problems, from state numbers, not
    pixels, with the reward function handed over as the preference. Not games. [TEXT]
- **New since May 2025 on AXIOM:** no run on any game outside Gameworld was found, by anyone. No version with a
  faster planner was found. Rejected at ICLR 2026 [SUMMARY]. The "independent" validation report lists a VERSES
  research assistant as an author. [TEXT]
- **A part usable alone by us:** none is shown to find moving things in an unknown browser game.

## The approaches

### 1. AXIOM since its release

**The idea.** Object slots from a mixture model over pixels, a set of switching linear motions, a mixture model that
links motion, contact, action and reward, and planning by expected free energy. No gradients.

**What was tried (new to the repo).**

- arXiv still lists only v1 (30 May 2025). [SUMMARY]
- OpenReview lists it as `ICLR.cc/2026/Conference/Rejected_Submission` (forum o3huLE12q5). [SUMMARY] The reviews
  could not be read: the site asked for a browser challenge, which I did not try to get past.
- Code: 3 commits, last push 2 June 2025, 81 stars, 23 forks, 0 open issues. One issue ever, closed. [TEXT, GitHub API
  for the push date and counts; SUMMARY for the commit count]
- Five forks listed on the first page of forks; I did not read their commits. [SUMMARY]
- 7 citing records in Semantic Scholar. By title none reports running AXIOM on a new game; I opened three (2611.12324
  cites it only in its reference list, 2511.02091 repeats its Gameworld claims, 2601.18946 is a spatial navigation
  model). [TEXT for those, the rest by title]

**(i) Has it been run on a game its authors did not build? NOT FOUND.**

- The maintainer, issue #3, 7 Sept 2025: "However, for the reasons discussed in the preprint, it's not clear to us
  that AXIOM will perform well on environments that don't match its "core priors" (object-centric physics with sparse
  interactions), nor do we currently provide a way to deal with visually-complex pixel input, e.g., visual scenes where
  single objects have multiple colors or textures." [TEXT]
- The same comment says that, because the environments follow the usual Gymnasium interface, "it should be
  straightforward to run AXIOM on other environments". No such run was found. [TEXT]
- The paper: "The suite includes 10 diverse games generated with the aid of a large language model". [TEXT]
- The paper names Atari as future work. [TEXT]

**(ii) A version that plans fast enough for 5 Hz? NOT FOUND.**

- Table 2: "AXIOM 0.3 - 1.6 | 18 +/- 3 | 252 - 534" (parameters in millions, model update ms, planning ms), and
  "Planning time for AXIOM shows the range for 64 to 512 planning rollouts." [TEXT] So even the smallest setting is
  over 200 ms on an A100 (inference: 252 ms is the 64-rollout end).
- Cost in score of fewer rollouts: "scaling the number of policies down to 128 or 64 is a viable way to increase
  efficiency without sacrificing performance." Tested with 3 seeds each. [TEXT]
- No amortised or learned policy version was found.
- The validation report measured per-step "training time" of 305 to 857 ms by game (DreamerV3 about 975 to 1,414).
  [TEXT]

**(iii) The planner with the reward off? NOT FOUND as a result.**

- In `axiom/planner.py` the score of a plan is one line, `rewards = expected_utility + info_gain *
  expected_info_gain`, so dropping the reward term is a one-line change. The script's default weight is
  `--info_gain 0.1`. [TEXT, code]
- What it would then do is not reported. Inference: with no reward ever fed in, the utility term is flat and only the
  information term over the interaction model is left.
- The nearest thing reported is the reverse ablation (information gain off). "information gain is actually hurting
  performance on most games where interactions between player and object result in a negative reward." [TEXT] The
  paper says it helps in some games and that without it exploration dies in Cross. [TEXT]

**(iv) What the object finder needs from the picture.**

- The games use "deliberately simplified visual elements (single color sprites of different shapes and sizes) to focus
  the current work on the representational mechanisms used for modeling dynamics and control, rather than learning an
  overly-expressive model for object segmentation." [TEXT]
- Each pixel is a token of RGB colour plus image coordinates; a slot is a Gaussian over position and colour. [TEXT]
- AXIOM sees full 210 x 160 frames; the baselines got 84 x 84 and 96 x 96. [TEXT]
- Its own robustness tests change shapes and colours only. A colour change makes it treat objects as new for a while.
  [TEXT]
- Ablations for textures, many-coloured objects, scrolling backgrounds or text: NOT FOUND. One game (Jump) is a side
  scroller. [TEXT]

**What was learned.** Strong built-in priors give very fast learning where the world matches them.

**Why it stopped.** No follow-up release found. The authors: "Our work is limited by the fact that the core priors are
themselves engineered rather than discovered autonomously." [TEXT]

**What remains open.** Any game not made for it; the reward-off planner; speed on a consumer GPU.

Scores: R1 OFF TARGET, R2 OFF TARGET (speed), R3 OFF TARGET (uses reward), R4 FITS IN PART (10,000 steps),
R5 FITS IN PART (code exists, academic licence), R6 FITS IN PART (measured, own benchmark). Grade: **compared**.

The licence: "so long as you are a bona fide academic or nonprofit researcher", "solely for educational or academic
research purposes, and no other purpose". [TEXT] Inference: a contest entry by a private developer is very doubtful
under it. The Gameworld games themselves are MIT. [TEXT, API]

### 2. The parts

**The idea.** Take the object finder, the structure learner or the motion model and leave the rest.

**What was tried and found.**

- **Slot mixture model** (AXIOM's finder). Only inside AXIOM's repo, academic licence. Single-colour assumption as
  above. No use of it alone on other games found. Inference: it is in substance a mixture over pixel position and
  colour, which we could write ourselves, and on flat sprites it would give little that blobs and frame differences
  do not already give.
- **VBGS** (Gaussian splats fitted with no gradients). Code under the same VERSES academic licence. [TEXT, API]
  It is a way of reconstructing pictures and 3D scenes, not of finding objects (inference from the paper's framing).
  A third-party speed-up: "we reduce mean per-frame latency from 84.0 s to 0.050 s on an RTX 3070 Ti, a 1680x
  speed-up" on the NeRF synthetic set. No licence file. [TEXT]
- **Fast structure learning / renormalising models.** New: a Python translation of the SPM routines
  (`atomresearch/RGMs`, pushed Dec 2026), GPL version 2 or later. [TEXT] Its game demo is "a simplified Pong-like
  game"; the authors say it shows fidelity to the MATLAB code "rather than optimized runtime performance" [TEXT], and
  the README warns the 32-episode loop is "computationally heavy; expect a long run for a full notebook pass". [TEXT]
  In Friston's own Pong, "we used rewards for, and only for, data selection." [TEXT] SPM is GPL-2.0. [TEXT, API]
- **rSLDS** (switching linear motion). `lindermanlab/ssm`, MIT, last pushed May 2025. [TEXT, API] It models a track
  once you have one; it finds nothing in a picture (inference). Its speed for online use: not established.
- **Bayesian model reduction.** A step inside AXIOM and the RGM code. In AXIOM it helps the free-movement games and
  hurts Cross. [TEXT]

**What was learned.** No part is shown to find the moving things on a 160 pixel wide picture of an unknown browser
game without training. NOT FOUND.

**Why it stopped.** The parts were built and tested as parts of one method, on simple pictures.

**What remains open.** A test of our own of a colour-position mixture against our blobs, if anyone wants it.

Scores (the parts together): R1 OFF TARGET (untested), R2 FITS IN PART, R3 FITS, R4 FITS, R5 FITS IN PART, R6 OFF
TARGET for our use. Grade: **demo**.

### 3. Deep active inference from pixels with a learned policy or habit

**The idea.** Neural world model; a policy or a set of pre-built actions makes the choice cheap at decision time.

**What was tried.**

- **Contrastive active inference** (Mazzaglia 2021). MiniGrid empty rooms rendered at 64 x 64 and a reaching task.
  "AIF methods did not have access to the reward function but only to the goal observation, during training." [TEXT]
  The goal: "the agent seeing itself on the goal green tile". [TEXT] Matches the RL methods in the 6x6 room; in 8x8 it
  reaches the goal twice as consistently as the likelihood form and leans towards Dreamer. Computation time is given
  only relative to Dreamer (0.84); Titan-X GPU. [TEXT]
- **Temporally hierarchical robot agent** (arXiv 2512.01924, listed as IEEE RA-L [SUMMARY]). "Our proposed framework
  required only 2.37 ms to evaluate all candidate abstract actions, in contrast to 71.8 ms for a sequential
  evaluation of conventional deep active inference approaches." [TEXT] 64 actions; camera images at 64 x 80 recorded
  at 5 Hz; training data collected "by teleoperating the robot". [TEXT] Preference is a goal image. Success over 70%
  against a diffusion policy and ablations. [TEXT] Hardware: not found in the text.
- **Robot navigation from camera** (Çatal and others, 2020). Trained on two hours of driving, 1M iterations; three
  base policies; horizons 10, 25; preference from a demonstration of driving mid-aisle. No time per decision. [TEXT]
- **R-AIF / SR-AIF** (Nguyen and others, 2024). Pixel tasks with sparse reward, against DreamerV3 and others;
  preferences learned from successful episodes. Code public with no licence file. [TEXT for the method, API for the
  licence] Time per step not found.
- **Fountas 2020** and the Car Racing agent: already in the repo.

**The relation to Dreamer and control as inference.**

- Millidge and others (2020): active inference and control as inference differ mainly in "how value is incorporated
  into their respective generative models." [TEXT]
- Da Costa and others: "On partially observed Markov decision processes, the standard active inference scheme can
  produce Bellman optimal actions for planning horizons of 1, but not beyond." The recursive form can for any finite
  horizon. [TEXT]
- Mazzaglia survey (2022): "the environment rewards can be used for active inference as well." and "this setup works
  well only for well-engineered environments." [TEXT]
- A source that says DreamerV3 is in effect an active inference agent: **NOT FOUND**. Nuijten and de Vries (2026) only
  say that some amortised agents train "with the reward as the preference". [TEXT]

**Which published pixel agents work when re-run.** Champion and others (2023) built their own step-by-step agent on
dSprites: "According to our experiments, the models able to solve the dSprites environment are the ones that maximise
rewards." [TEXT] Of earlier code they note that Fountas's agent "does solve the dSprites environment" and Millidge's
"is able to solve the CartPole environment", that Millidge's code is in fact fully observed (no encoder), and that for
Ueltzhöffer's way of writing preferences "for some environments, it is unclear how the prior preferences may be
defined. For example, when playing PacMan". [TEXT] This is a reading of code, not a full re-run of each paper.

**Survey.** Lanillos and others (2021) Table I lists estimation, robot control, planning, navigation and interaction
work. No entry is a video game played from the screen (inference from the table). [TEXT for the table]

**What was learned.** Amortising makes choice cheap, and then training is ordinary deep model-based learning with a
goal or a reward as the preference.

**Why it stopped.** Preferences have to be supplied: a goal picture, demonstrations or the reward.

**What remains open.** Any of these on a game seen for the first time with no goal picture.

Scores: R1 OFF TARGET, R2 FITS IN PART, R3 FITS IN PART, R4 OFF TARGET, R5 OFF TARGET, R6 FITS IN PART. Grade:
**compared** (small tasks).

### 4. Sample efficiency against standard baselines

**What was found.**

- Any active inference agent on Atari 100k, Atari (ALE), Procgen, Crafter, Craftax or ARC-AGI-3: **NOT FOUND** in the
  searches logged below.
- **Nuijten and de Vries, "Planning with Expected Free Energy in Learned World Models"** (arXiv 2611.36588, 26 Nov
  2026). Pendulum, mountain car, acrobot, cart-pole, sparse reward, state numbers as observations. "Ten episodes are
  3000 to 5000 environment steps". Beats PETS, PETS with a tuned bonus, MBPO and SAC on most; the gap to PETS with
  bonus on mountain car was not significant at 10 seeds. Without the epistemic terms it fails on three of four,
  "although a random policy does" reach the goal. [TEXT]
  - But: "Finally, we give the agent the reward function, so it learns the dynamics and the observation model but not
    its preference prior." [TEXT]
  - And: "They do not show a method that scales" [TEXT]. It retrains on all data every 100 steps. Code MIT
    (`biaslab/gradefe`). Time per decision: not given in ms.
- **de Tinguy and others, hierarchical model in MiniGrid rooms** (arXiv 2312.05058). Pixels 3 x 56 x 56. Exploring
  unseen mazes of 9 to 20 rooms, success (90% covered) 93, 94, 91, 81% against C-BET 81, 87, 81, 74 and RND,
  curiosity and count at 0 to 32%. [TEXT]
  - But the lower models were trained beforehand on 100 environments per room width of the same family (training
    32 h and 95 h on GTX cards), and "Even though the testing grounds are similar to the training set, all the tests
    were performed on environments the agent never saw during training." [TEXT]
  - The RL baselines in exploration are given an extrinsic reward too; DreamerV3 was left out of exploration and did
    poorly on goals "because of over-fitting". [TEXT]
  - The authors: "all of those evaluated systems are slow". [TEXT]
- **de Tinguy and others, cognitive map** (arXiv 2411.08447). Learn which room leads to which: 3x3 rooms in 14.4 +/- 2
  steps (oracle 11; a clone-structured graph 232 +/- 59); 4x4 in 34 +/- 4 against 376 +/- 37. Information gain only:
  "the utility term is silent during pure exploration." [TEXT] Observations are room colours and door signs, with the
  structure of rooms built in. 100 exploration steps take 14.95 s. [TEXT]
- **AIMAPP robot navigation** (arXiv 2510.09574, same group). Jetson Orin Nano; "Execution time (s) ≈ 0.18 x Model
  dimension - 2.18"; tree search depth 10, 30 simulations. [TEXT]

**What was learned.** Where the model's structure is given, or the state is a few numbers, few steps are needed.

**Why it stopped.** The hard part, learning what the states are from pixels in that budget, is not in these.

**What remains open.** A comparison on any standard game benchmark.

Scores: R1 FITS IN PART (unseen layouts of one family), R2 OFF TARGET or unknown, R3 FITS IN PART, R4 FITS IN PART,
R5 OFF TARGET, R6 FITS. Grade: **compared**.

### 5. Carry-over between games

- An active inference or Bayesian structure-learning agent that plays a sequence of different games and is measured on
  how much earlier games help later ones: **NOT FOUND**.
- Closest: schema-based hierarchical active inference (arXiv 2601.18946), transfer of an abstract task structure
  between spatial navigation settings, in simulation, aimed at rodent data. [TEXT for the abstract]
- AXIOM trains a new model per game. [TEXT: "train a single environment to 10k steps"]

Scores: all OFF TARGET. Grade: **argued**.

### 6. Real-time engineering

- A report of expected-free-energy planning under a hard time limit, with what was cut and what it cost: **NOT FOUND**
  beyond these.
  - AXIOM's rollout study (64 to 512 plans, no significant difference, 3 seeds). [TEXT]
  - AIMAPP: depth 10 and 30 simulations; "could be reduced to depth 5 and 20 simulations with minimal performance
    degradation" in small environments. [TEXT]
  - Nuijten: ten gradient steps per action, plan carried over; five steps solved pendulum and mountain car (3 seeds)
    in about 28% less time. [TEXT]
  - 2512.01924: score 64 learned abstract actions instead of rolling out action sequences (2.37 ms against 71.8 ms).
    [TEXT]
- **Paul and others (2023)**: a backward dynamic-programming form for expected free energy in small discrete problems,
  "improves computational efficiency by orders of magnitude". No times in ms found. [TEXT]
- **Maisto and others (2021)**, tree search with active inference: binary trees and RockSample; no decision times
  found. [TEXT for the abstract]
- Sophisticated inference cost figures: not fetched.

Scores: R2 FITS IN PART, R5 FITS IN PART, R6 FITS IN PART. Grade: **single**.

## (a) Table of systems

"Own" means the authors built the tasks. Licence "none" means no licence file was reported by GitHub.

| System, year | Input | Tasks, who built them | Experience | Time per decision, hardware | Reward? | Result against | Licence | Grade |
|---|---|---|---|---|---|---|---|---|
| AXIOM, 2025 | pixels 210x160 | 10 Gameworld games, own | 10,000 a game | 252-534 ms plan + 18 ms update, A100 | yes | at or above BBF, DreamerV3 (authors) | academic/nonprofit only | compared |
| RGM, Friston 2024 (Python port 2026) | pixels | toy Pong, Breakout, own | 1,024 and 2,048 picked from random play | not given; learning about 18 s on a PC | yes, to pick data | none | GPL (port and SPM) | demo |
| Contrastive AIF, 2021 | pixels 64x64 | MiniGrid empty rooms, reacher, others' | trajectories, 50 random first | only relative (0.84 of Dreamer), Titan-X | goal picture | near Dreamer on small room | not checked | compared |
| Hier. robot AIF, 2025 | camera 64x80 | own robot tasks | human teleoperated demonstrations | 2.37 ms for 64 abstract actions, hardware not found | goal picture | diffusion policy, ablations | not checked | compared |
| Çatal navigation, 2020 | camera | own warehouse robot | 2 h driving, 1M iterations | not given | demonstration | none | not checked | demo |
| Nuijten EFE planning, 2026 | state numbers | 4 classic control, others' | 3,000-5,000 steps | not given in ms | reward function as preference | above PETS, MBPO, SAC mostly | MIT | compared |
| de Tinguy hierarchical, 2023/24 | pixels 56x56 | MiniGrid mazes, own layouts | pretrained on 100 envs a size (32 h, 95 h) | "slow", no ms | goal colour or none | above RND, curiosity, count; near or above C-BET | not checked | compared |
| de Tinguy cognitive map, 2024 | colours, door signs | room mazes, own | 14-49 steps to know the map | about 150 ms a step (14.95 s / 100), CPU (inference) | none | clone-structured graph | not checked | compared |
| AIMAPP, 2025/26 | lidar, camera | own real and simulated | online | formula above, Jetson Orin Nano | none or goal | planning baselines | none | compared |
| R-AIF, 2024 | pixels | robot sim tasks, others' | episodes, many | not found | sparse reward, learned preferences | above DreamerV3 and others on most | none | compared |
| Fountas, 2020 (in repo) | pixels | dSprites, Animal-AI, others' | 2M learning iterations | not checked here | reward as preference | above DQN, A2C; near PPO2 | GPL-3.0 | compared |

## (b) Fastest measured decision time from pixels

- **With planning (rollouts of action sequences):** AXIOM, 252 ms at the low end, A100. [TEXT] Over our 200 ms.
- **Scoring ready-made abstract actions by expected free energy:** 2.37 ms for 64, hardware not found. [TEXT]
- **With an amortised policy:** no time in ms found. Inference: a single small network pass would be fast enough, but
  that is not a measurement, and such a policy has to be trained first.

## (c) Smallest number of steps to competence on a task not built by the authors

- **A game, from pixels:** NOT FOUND for about 3,000 steps or anything near it.
- **Any task:** 3,000 to 5,000 steps, classic control from state numbers, reward function handed over (Nuijten 2026).
  [TEXT]
- Fewer steps exist only with the structure built in and the layouts the authors' own (14 to 49 steps to learn a room
  map). [TEXT]
- For scale, AXIOM on its own games: the validation report says "AXIOM converged to its final performance in fewer
  than 2,950 steps in seven out of ten environments". [TEXT] "Final performance" is its own last level, not a standard
  of play; in several games that level has negative reward (paper Table 1). [TEXT]

## (d) Is any part usable alone by an agent like ours?

| Part | Licence | Speed | Would it find our moving things with no training? |
|---|---|---|---|
| Slot mixture model (AXIOM) | academic/nonprofit only | inside the 18 ms update | Not shown beyond single-colour sprites |
| VBGS | academic/nonprofit only | 0.05 s a frame in a third-party rewrite, RTX 3070 Ti | Not built to find objects |
| ImprovedVBGS | none | as above | as above |
| RGM / fast structure learning (Python port) | GPL 2 or later | authors warn it is heavy | Not shown |
| rSLDS (`ssm`) | MIT | not established | No: needs tracks already |

Nothing here should be adopted on the evidence found. The ideas (a colour-position mixture; a small switching linear
motion model) are free to reimplement (inference).

## (e) The look-alikes applied

| Success | Builder's knowledge | Reward by another name | Verdict for us |
|---|---|---|---|
| AXIOM beats BBF and DreamerV3 | Games made by the authors, single-colour sprites, same priors as the model | Uses the reward directly | Says nothing about unseen games |
| Validation report confirms it | One of three authors listed as "Research Assistant, Verses" [TEXT] | same | Not an independent check |
| RGM plays Pong and Breakout | Own toy games | Rewards pick the training frames | Says nothing |
| Robot agent in 2.37 ms | Own tasks, taught by demonstration | Goal picture | Shows cheap choice over ready actions only |
| Nuijten few-step control | Others' tasks, but state numbers and a noise-free standard set | Reward function is the preference | The information term earns its place against a tuned bonus; preference still is the reward |
| de Tinguy rooms | Pretraining on the same maze family; room structure built in | Goal colour in the goal test; none in exploring | Count scores low, so more than plain novelty, but the built-in map may be the whole gain |
| Contrastive AIF | Others' small tasks | Goal picture (no score, but the answer is shown) | We have no goal picture |

## (f) Where sources disagree

- The paper says AXIOM attains "higher, or on par" reward in every Gameworld game [TEXT]; a machine review (Pith,
  model-written, unreviewed) says the headline claim conflicts with Table 1 on Cross and Drive [SUMMARY].
- The validation report calls itself independent; its author list includes a VERSES employee. [TEXT]
- Per-step time: the paper gives 18 ms update plus 252 to 534 ms planning; the report's per-game totals run 305 to
  857 ms, and it says the Cross figure does not match. [TEXT]
- Information gain: AXIOM finds it often hurts where touching things is punished; Nuijten finds the agent fails
  without it on sparse control. [TEXT] Different tasks; both can be true.
- The maintainer says other environments should be straightforward to run, and also that it is not clear AXIOM would
  do well or cope with textured pictures. [TEXT]
- Whether the active inference form matters: Contrastive AIF and Nuijten report gains; Champion finds only the
  reward-maximising versions solve dSprites. [TEXT]

## Search log

Web searches (WebSearch), all 2026-12-28:

1. "AXIOM VERSES replication Gameworld 10k benchmark results 2026": no replication; found the Soothsayer report.
2. AXIOM OpenReview reviews decision: no review text.
3. "VERSES 2026 arXiv object-centric world model agent ... AXIOM follow-up Atari": no VERSES follow-up.
4. "AXIOM" ARC-AGI-3 / Atari / Craftax 2026: nothing.
5. VERSES 2026 Genius benchmark ARC-AGI-3 / Atari / robotics: nothing for 2026.
6. VBGS code and licence: found ImprovedVBGS.
7. Renormalising generative models code: found `atomresearch/RGMs` and arXiv 2608.09512.
8. Active inference Atari 100k vs DreamerV3: nothing.
9. Active inference MiniGrid / Crafter / Procgen / Craftax vs PPO: MiniGrid only.
10. "ARC-AGI-3" "active inference": no work using the term; Bayesian explorers only.
11. de Tinguy MiniGrid navigation steps: found 2312.05058 and the Frontiers paper.
12. Çatal robot navigation computation time: no timing.
13. Dreamer and active inference equivalence: no source making the claim.
14. Continual learning / sequence of games / meta-learning with active inference: nothing matching.
15. Real-time expected free energy planning, time limit: no timing figures.
16. Deep active inference robot navigation (2003.03220): found.
17. Active inference pixel agent decisions per second, latency: found 2512.01924.
18. R-AIF / SR-AIF time per step: paper and repo, no timing.
19. VERSES AI 2026 announcement: nothing for 2026.
20. de Tinguy cognitive map steps vs DreamerV3, RND: pointed to 2411.08447.
21. Active inference Atari scores vs DQN, PPO, Dreamer: nothing.
22. "expected free energy" Crafter / NetHack / ARC-AGI-3 github 2026: nothing.
23. Active inference transfer between games, game context inference: nothing matching.

Fetches and downloads:

- WebFetch: arxiv.org/abs/2505.24784 (ok); arxiv.org/pdf/2505.24784 (failed, over 10 MB; then downloaded with curl and
  read with pdftotext); api2.openreview.net notes search (ok, venue field); api2.openreview.net/notes?forum=o3huLE12q5
  (redirected to a challenge page; curl got HTTP 403 "Challenge verification required"; not pursued);
  pith.science/paper/2505.24784 (ok); github.com/VersesTech/axiom, /issues, /forks, /issues/3 (ok);
  github.com/VersesTech/vbgs (ok); arxiv.org/abs/2607.15542 (ok); Soothsayer PDF (WebFetch could not read it; the
  saved file was read with pdftotext).
- curl of arXiv PDFs, read as text: 2505.24784, 2303.01618, 2110.10083, 2608.09512, 2112.01871, 2407.20292,
  2606.20658 (downloaded, not used), 2611.36588, 2207.06415, 2510.09574, 2605.25931 (opening only; not active
  inference), 2512.01924, 2409.14216, 2109.04155, 2003.03220, 2607.15542, 2311.10300 (nothing new used), 2601.18946,
  2009.08111, 2006.12964, 2307.00504, 2103.13860, 2411.08447, 2312.05058, 2006.04176, 2511.02091, 2611.12324.
- curl: GitHub API for licences and dates (all repos in Sources; one licence path for `NACLab/robust-active-inference`
  gave 404); Semantic Scholar citations of 2505.24784 (ok, 7 records); the AXIOM source tarball (read, not run);
  README files of RGMs and vbgs; AXIOM LICENSE.
- All files went to the session scratch folder. Nothing was added to the repo but this note. Nothing was run from any
  download.

## Not established

- The text of AXIOM's ICLR 2026 reviews, and the reason for rejection.
- What any fork of AXIOM changed.
- AXIOM's speed on a consumer GPU such as an RTX 5090, and its behaviour with the reward off. Both need a run of ours,
  and the licence has to be settled first.
- AXIOM on textured, many-coloured, scrolling or text-heavy screens.
- The hardware behind the 2.37 ms figure.
- Any amortised active inference policy's decision time in ms.
- Whether "not found" for Atari, Crafter, Procgen, Craftax and ARC-AGI-3 holds beyond the searches above.
- VERSES's work after mid-2025 outside arXiv (press, filings) was only lightly searched.
- Sophisticated inference and tree search costs in ms.
- Licences of the Contrastive AIF, robot and de Tinguy code.

## Sources with links

| Short name | Full title | URL fetched or found | How seen |
|---|---|---|---|
| AXIOM paper | AXIOM: Learning to Play Games in Minutes with Expanding Object-Centric Models | https://arxiv.org/pdf/2505.24784 | TEXT |
| AXIOM abstract page | same | https://arxiv.org/abs/2505.24784 | SUMMARY |
| OpenReview record | same (ICLR 2026 submission) | https://api2.openreview.net/notes/search?term=AXIOM%20Learning%20to%20Play%20Games%20in%20Minutes&type=terms&content=all&source=forum&limit=10 | SUMMARY |
| AXIOM code | VersesTech/axiom | https://codeload.github.com/VersesTech/axiom/tar.gz/refs/heads/main | TEXT |
| AXIOM licence | VERSES Academic / Nonprofit Research License | https://raw.githubusercontent.com/VersesTech/axiom/main/LICENSE | TEXT |
| Issue 3 | Reproducibility | https://api.github.com/repos/VersesTech/axiom/issues/3/comments | TEXT |
| Forks | forks of VersesTech/axiom | https://github.com/VersesTech/axiom/forks | SUMMARY |
| Citations | Semantic Scholar citations of AXIOM | https://api.semanticscholar.org/graph/v1/paper/arXiv:2505.24784/citations | TEXT |
| Soothsayer | Verses' AXIOM: Independent Validation Report | https://www.verses.ai/hubfs/images/blog/2025-05%20Gameworld/Soothsayer%20VERSES%20Axiom%20Technical%20Validation%20Report.pdf | TEXT |
| Pith review | machine review of AXIOM | https://pith.science/paper/2505.24784 | SUMMARY |
| Gameworld | VersesTech/gameworld | https://api.github.com/repos/VersesTech/gameworld | TEXT (licence) |
| VBGS code | Variational Bayes Gaussian Splatting | https://github.com/VersesTech/vbgs | TEXT (licence via API) |
| ImprovedVBGS | ImprovedVBGS: Real-time Continual Variational Bayes Gaussian Splatting | https://arxiv.org/pdf/2607.15542 | TEXT |
| RGM paper | From pixels to planning: scale-free active inference | https://arxiv.org/pdf/2407.20292 | TEXT |
| RGM verification | Renormalising Generative Models for Active Inference: Foundations, Derivations, and Verification | https://arxiv.org/pdf/2608.09512 | TEXT |
| RGM port | atomresearch/RGMs | https://raw.githubusercontent.com/atomresearch/RGMs/main/README.md | TEXT |
| SPM | spm/spm | https://api.github.com/repos/spm/spm | TEXT (licence) |
| ssm | lindermanlab/ssm | https://api.github.com/repos/lindermanlab/ssm | TEXT (licence) |
| Contrastive AIF | Contrastive Active Inference | https://arxiv.org/pdf/2110.10083 | TEXT |
| DL survey | The Free Energy Principle for Perception and Action: A Deep Learning Perspective | https://arxiv.org/pdf/2207.06415 | TEXT |
| Robot survey | Active Inference in Robotics and Artificial Agents: Survey and Challenges | https://arxiv.org/pdf/2112.01871 | TEXT |
| Deconstructing | Deconstructing deep active inference | https://arxiv.org/pdf/2303.01618 | TEXT |
| Hier. robot AIF | Real-World Robot Control by Deep Active Inference With a Temporally Hierarchical World Model | https://arxiv.org/pdf/2512.01924 | TEXT |
| Çatal 2020 | Deep Active Inference for Autonomous Robot Navigation | https://arxiv.org/pdf/2003.03220 | TEXT |
| R-AIF | R-AIF: Solving Sparse-Reward Robotic Tasks from Pixels with Active Inference and World Models | https://arxiv.org/pdf/2409.14216 | TEXT |
| Car Racing | Deep Active Inference for Pixel-Based Discrete Control: Evaluation on the Car Racing Problem | https://arxiv.org/pdf/2109.04155 | TEXT (repo already covers) |
| Fountas | Deep active inference agents using Monte-Carlo methods | https://arxiv.org/pdf/2006.04176 | TEXT (repo already covers) |
| EFE planning | Planning with Expected Free Energy in Learned World Models | https://arxiv.org/pdf/2611.36588 | TEXT |
| gradefe | biaslab/gradefe | https://api.github.com/repos/biaslab/gradefe | TEXT (licence) |
| Hier. MiniGrid | Spatial and Temporal Hierarchy for Autonomous Navigation using Active Inference in Minigrid Environment | https://arxiv.org/pdf/2312.05058 | TEXT |
| Cognitive map | Learning Dynamic Cognitive Map with Autonomous Navigation | https://arxiv.org/pdf/2411.08447 | TEXT |
| AIMAPP | Online Structure Learning and Planning for Autonomous Robot Navigation using Active Inference | https://arxiv.org/pdf/2510.09574 | TEXT |
| Schema AIF | Schema-based active inference supports rapid generalization of experience ... | https://arxiv.org/pdf/2601.18946 | TEXT (abstract) |
| Building blocks | Natural Building Blocks for Structured World Models: Theory, Evidence, and Scaling | https://arxiv.org/pdf/2511.02091 | TEXT |
| Mechanics | How Many Exposures Does a World Model Need? Learning Mechanics in Unseen Games at Test Time | https://arxiv.org/pdf/2611.12324 | TEXT |
| Da Costa | Reward Maximisation through Discrete Active Inference | https://arxiv.org/pdf/2009.08111 | TEXT |
| Millidge CAI | On the Relationship of Active Inference and Control as Inference | https://arxiv.org/pdf/2006.12964 | TEXT |
| Efficient computation | On efficient computation in active inference | https://arxiv.org/pdf/2307.00504 | TEXT |
| AcT | Active Inference Tree Search in Large POMDPs | https://arxiv.org/pdf/2103.13860 | TEXT (abstract) |
| Other licences | zfountas/deep-active-inference-mc, infer-actively/pymdp, decide-ugent/aimapp, NACLab/robust-active-inference, damanimc/ImprovedVBGS | https://api.github.com/repos/ (followed by each name) | TEXT |
