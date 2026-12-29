# Active inference: acting without a reward (surveyor 1 of 3)

Written 2026-12-28. Clauses A1 (seeking half alone), A2 (preferences without a score), A3 (more than reward plus
curiosity). The clauses are in [00_question_and_clauses.md](00_question_and_clauses.md), the tags and rules in
[the behavior-based method](../Behavior-based%20robotics/00_question_and_method.md).

How [TEXT] was seen here: the fetch tool returned raw PDF bytes and saved the file; `pdftotext` in the session
scratchpad gave the text, and some tables were checked on the page image. Line breaks and end-of-line hyphens are
joined in quotations; maths symbols that did not survive are written out. Nothing was added to the repo but this file.

## Short answer

| Clause | Answer | In one line |
|---|---|---|
| A1, seeking half alone | **MEASURED**, on small control tasks and mazes; **not** on a video game | Information gain beats random and prediction-error curiosity there. On FrozenLake it equals a coin flip, on dSprites (Champion) it failed. No comparison with count-based novelty on a game by an agent that calls itself active inference: NOT FOUND |
| A2, preferences without a score | **NOT FOUND** for the four named sources (start screen, screen change, a read number, a written description); **DEMO** for preferences learned from the agent's own history | Every working system got its preferences from a reward function, a goal picture the builder chose, expert demonstrations, or hand-written numbers |
| A3, more than reward plus bonus | **NOT FOUND** (searched: critiques, equivalences, head-to-heads) | The proofs say equivalence under a temperature, or differences that are not in active inference's favour. The nearest head-to-head does not use the same bonus |

The irreducible step named in advance holds: nothing found supplies preferences for free.

## The approaches

### 1. Expected free energy with the preference term off (A1)

**The idea**
- [TEXT] Friston and others 2015: "Minimizing expected free energy is therefore equivalent to maximizing extrinsic
  value or expected utility (defined in terms of prior preferences or goals), while maximizing information gain or
  intrinsic value (or reducing uncertainty about the causes of valuable outcomes)."
- [TEXT] Da Costa and others 2020: "if we ignore prior preferences, then the expected free energy reduces to
  information gain [113, 157] or intrinsic motivation [145, 150, 151]. This is mathematically the same as expected
  Bayesian surprise and mutual information".
- The Parr, Pezzulo, Friston book (MIT Press 2022) was not fetched. [MEMORY] It states the same split.

**What was tried**
- FrozenLake with flat preferences (Sajid and others), ant maze against random (Tschantz 2020), MountainCar coverage
  (Tschantz 2019), reward-free MountainCar against ICM, RND, VIME (Malekzadeh and Plataniotis), pendulum etc. with
  and without the information terms (Nuijten and de Vries 2026). Numbers in table (a).

**What was learned**
- [TEXT] Sajid: the flat-preference agent scores 50.03 (deterministic) and 50.22 (stochastic). "The low score for the
  null (active inference) model reflects the lack of prior preferences for the type of outcomes the agent would like
  to observe". Exploring is not the same as doing well.
- [TEXT] Sajid, likelihood learning only: "there is no behavioral imperative other than pure exploration", and the
  trajectory has "no revisiting of locations that have already been encountered (Figure 5.1)". Shown as trajectories
  on a 3 x 3 grid, with no baseline and no count.
- [TEXT] Malekzadeh: reward-free, information-gain agents (theirs and VIME) learn faster than ICM and RND. "Notably,
  G-SAC performs slightly better than VIME because it directly assesses uncertainty reduction based on inferred
  states, while VIME considers uncertainty reduction based on observations". Curves only, 10 seeds.

**Why it stopped or failed**
- [TEXT] Champion and others (dSprites, pixels): "the CHMM minimising expected free energy always picks the action
  down, and does not gather enough data for the other actions." That agent had reward preferences plus the epistemic
  term; the reward-only twin solved the task. A published-style deep form of the epistemic value did the opposite of
  exploring.
- Every positive result has a low-dimensional state (a few numbers). From pixels on a game: NOT FOUND here.

**What remains open**
- Whether any form of the information gain beats a visit count on an unseen game from pixels in about 3,000 steps.

**Score:** R1 FITS IN PART, R2 OFF TARGET (nothing shown from pictures at 5 per second in these; A4 is another
surveyor's), R3 FITS, R4 FITS IN PART, R5 FITS IN PART, R6 FITS IN PART. Grade: **compared** (small tasks).

#### Known failures: the dark room and noise

- [TEXT] Friston, Thornton, Clark 2012 answer the dark room with priors: "Agents that predict rich stimulating
  environments will find the \"dark room\" surprising and will leave at the earliest opportunity." and "The whole shape
  of the space of prior expectations is what determines surprise." So the answer to the dark room is **the
  preferences**, which is exactly the part we lack. Argued, no experiment.
- Noise, the claim: [TEXT] Tschantz and others 2019: "information gain helps overcome what is known as the
  \"TV-problem\" [34], where (unpredictable) noise in the environment is mistakenly treated as epistemically valuable.
  This is because information gain considers the amount of information provided for beliefs, as opposed to the amount
  of information provided by the signal per se." **Argued** there, not tested.
- Noise, tests: [TEXT] Mazzaglia and others (latent Bayesian surprise, an information gain, not presented as active
  inference), stochastic MountainCar coverage drops by 10% and 5% for theirs, 69% and 81% for ICM (table below).
  Disagreement and VIME also hold up. Malekzadeh reports the same shape.
- Noise, a counter-result: [TEXT] Mantiuk, Zhou, Wu 2025 (MiniGrid, information gain computed after the fact as a KL
  divergence): the information-gain agent discovers most, but "The agent often risks dying in its quest to perfectly
  predict the stochastic dynamics in ice cells, making it slip into lava." Also [TEXT] "empowerment fails to explore
  and stays in the starting state, avoiding death entirely." Immunity to noise is a property of the exact quantity
  with enough data, not a promise for an approximation in a short run.

### 2. Preferences learned from the agent's own history (A2)

- **Idea:** keep Dirichlet counts over what was observed and treat the frequent as preferred. Needs no score.
- **Tried:** Sajid and others (FrozenLake); "pepper", Sajid, Tigas and others 2021 (FrozenLake, TileWorld).
- **Learned:** [TEXT] pepper measures a trade-off between repeating trajectories and exploring (Hausdorff distance),
  not success at any task.
- **Failed:** [TEXT] "in the absence of negative preferences, holes become attractive because they are encountered
  first - and this is what the agent learns about its behavior (and implicit preferences)." [TEXT] pepper in
  TileWorld: "Preference learning agents evinced a strong preference for looking at grey walls", and next to a wall
  "these agents were happy to satisfy their preferences and not move". For us: it would learn to like the game-over
  screen or the menu it sits on most.
- **Open:** a sign for what is good. Frequency has none.
- **Score:** R1 FITS IN PART, R2 OFF TARGET, R3 FITS, R4 FITS IN PART, R5 FITS, R6 OFF TARGET. Grade: **demo**.

### 3. Preferences from a goal picture or from experts

- **Idea:** the preferred observation is a picture of the goal, or is learned from an expert's trajectories.
- **Tried:** Contrastive active inference (Mazzaglia, Verbelen, Dhoedt 2021), Prior Preference Learning (Shin, Kim,
  Hwang 2021).
- **Learned:** [TEXT] "AIF methods did not have access to the reward function but only to the goal observation, during
  training." On MiniGrid "our method performs comparably to the MBRL methods in the 6x6 grid". The picture was made
  by the authors: [TEXT] "we defined the preferred outcome as the agent seeing itself on the goal green tile".
  [TEXT] Shin: "PPL is more efficient than the conventional global preference as expected"; it needs expert
  demonstrations.
- **Failed:** pixel distance to the goal is a poor signal; the likelihood version "struggles".
- **Open:** where a goal picture comes from in an unseen game.
- **Score:** R1 OFF TARGET, R2 FITS IN PART (amortised policy, speed not checked), R3 FITS IN PART, R4 OFF TARGET,
  R5 OFF TARGET, R6 FITS. Grade: **compared**.

### 4. Preferences from staying alive or from empowerment

- **Idea:** the only preference is "not the dead state", or influence over what comes next.
- **Tried, the nearest thing:** [TEXT] Sajid, Table 2, preference only against the hole (-100): score 0.00 and 15.00
  moves (the time limit) for Q-learning, Bayesian RL and active inference alike. The agent survives and does nothing.
  "since there is no notion of goal-seeking behavior, do not learn to go to the goal state."
- A game-playing active inference agent told only "not game over" or "keep seeing change": NOT FOUND.
- Empowerment as the pragmatic term in active inference: NOT FOUND. As a bonus: Mantiuk (stays at start), and
  Matusch 2020, already in the repo.
- **Score:** R1 FITS IN PART, R3 FITS, R5 FITS, R6 OFF TARGET for an agent like ours. Grade: **argued** (one tiny
  grid result, and it is a warning).

### 5. Preferences written from language

- **Idea:** a language model reads the description and writes the preferred outcomes.
- A measured active inference agent doing this on a task: **NOT FOUND** (four searches).
- Near misses: [SECONDHAND] Matsumoto (Topics in Cognitive Science) plans toward language goals by expected free
  energy; the page returned 403, and the earlier model (arXiv 2403.19995) is said to learn the language binding by
  training. [SECONDHAND] "Active Inference as Context Acquisition for AI Agents" (arXiv 2608.19202) is about which
  context to fetch, not games. [TEXT] Bo Wen, "The Missing Reward" (arXiv 2508.05619): position paper; only a
  keyword pass was made, which showed no experiment section.
- VERSES Genius with language-written preferences: NOT FOUND (one search; company pages only).
- **Score:** R1 to R4 FITS IN PART by design, R6 OFF TARGET. Grade: **argued**.

### 6. Preferences from a number read off the screen

- An active inference agent that prefers a displayed counter to rise, read by a vision model: **NOT FOUND** (one
  search, plus the game searches).
- It would be look-alike 3 (the reward by another name): legitimate for a player, since the agent only reads what a
  player sees, but it imports nothing from active inference. [TEXT] "reward functions can be absorbed into expected
  free energy" (Sajid). Our repo's brain 4 reading work is the relevant measurement, not this literature.

### 7. Is it more than reward plus a curiosity bonus? (A3)

**Equivalences and critiques**
- [TEXT] Sajid and others: "This equivalence rests on treating prior preferences as a reward function." "This means
  one can elicit identical behaviors from reinforcement learning and active inference." Table 2 shows it: Bayesian RL
  and active inference within a fraction of a point in every row with a goal.
- [TEXT] Millidge and others, "Whence": the authors show that "exploration does not directly follow from free energy
  minimization into the future." The epistemic term comes from how expected free energy was defined.
- [TEXT] Millidge and others, control as inference: the likelihood form of active inference is equivalent to control
  as inference on MDPs; "Specifically, AIF is endowed with an expected information gain that CAI lacks." That is a
  difference from a learner **without** a bonus.
- [TEXT] Da Costa and others 2023: "On partially observed Markov decision processes, the standard active inference
  scheme can produce Bellman optimal actions for planning horizons of 1, but not beyond. In contrast, a recently
  developed recursive active inference scheme (sophisticated inference) can produce Bellman optimal actions on any
  finite temporal horizon." A proven difference, to the standard scheme's cost.
- [TEXT] Wei 2024: "EFE approximates the Bayes optimal RL policy via epistemic value." and the specification must
  "balance reward with information gain in the environment, via an appropriate temperature parameter".
- [TEXT] Nuijten and de Vries 2026, on the preference's temperature: "Both costs have the same minimizer, so choosing
  tau is the same as choosing the weight of an exploration bonus." (tau is written for the symbol.)
- [SECONDHAND] Champion and others, "Reframing the expected free energy" (2024): the root definition from which the
  four formulations follow lacks a rigorous justification. Not read.
- [SUMMARY] Biehl, Pollock, Kanai 2021 attack the free energy principle's mathematics, not expected free energy as a
  decision rule. It does not bear on A3.

**Head-to-heads**
- [TEXT] Champion 2023: DQN and reward-only variants solve dSprites; the expected-free-energy variants do not.
  "According to our experiments, the models able to solve the dSprites environment are the ones that maximise
  rewards." The same paper says of earlier deep active inference agents that "a fully complete implementation has not
  yet been published." **Checked against the coordinator's belief:** that is what it says. It does not say each
  published agent was rerun and failed.
- [TEXT] Shin: "the results were similar regardless of whether the epistemic value was used." and on CartPole the
  version without it learned faster at first.
- [TEXT] Nuijten and de Vries: their expected-free-energy planner beats PETS, PETS with a tuned
  ensemble-disagreement bonus, MBPO and SAC (table a). All get the reward: [TEXT] "Finally, we give the agent the
  reward function". The bonus baseline differs in model (ensemble, not Bayesian last layer), in the information
  measure and in the planner (CEM, not gradient), so this is **not** "the same information-gain bonus". What it does
  isolate (same model, same planner) is information gain against none, which is A1 and not A3.
- **A case where the active inference form and an RL agent with the same information-gain bonus behave differently:
  NOT FOUND.**
- **Score:** R6 FITS IN PART. Grade: **argued** for "more"; **compared** for "not more" on FrozenLake.

## Table (a): measured comparisons, epistemic-only or reward-free

Look-alikes: C curiosity or novelty, B bandit, W reward by another name, K builder's knowledge. "Survives" means the
result still says something after that test. B applies to A6 and is marked only where relevant.

| Who, year | Task | Against | Result | Seen, grade | Survives |
|---|---|---|---|---|---|
| Sajid and others, 2019/2021 | FrozenLake 3x3, flat preferences | Q-learning, Bayesian RL, with reward | 50.03 and 50.22; others 64 to 99.9 | TEXT, compared | Nothing to survive: equals a coin flip. No curiosity baseline |
| same, Table 2 row 1 | same, all rewards zero | Q-learning, Bayesian RL | score (moves): 0.00 (15.00), 39.94 (9.17), 44.00 (8.67) | TEXT, compared | Fails C: Thompson-sampling Bayesian RL does about the same without any epistemic term |
| same, likelihood learning | same | none | covers all cells without revisits | TEXT, demo | No |
| Tschantz, Millidge, Seth, Buckley, 2020 | Ant maze, no reward | random | about 85% against about 47% covered after 35 episodes, 4 seeds (read from the bar chart) | TEXT, compared | Fails C (no curiosity baseline) |
| Tschantz, Baltieri, Seth, Buckley, 2019 | MountainCar, no reward | reward agent, epsilon-greedy | "explore more of the state space"; plots only | TEXT, compared (weak) | Fails C |
| Malekzadeh, Plataniotis, 2022/2024 | MountainCarContinuous, velocity only, reward-free, plain and noisy | ICM, RND, VIME | ahead of ICM and RND, slightly ahead of VIME; curves, 10 seeds | TEXT, compared | Survives C against prediction error only; VIME (not active inference) nearly equal |
| Nuijten, de Vries, 2026 (information terms on or off; reward given) | pendulum, mountain car, acrobot, cart-pole, 10 episodes, 10 seeds | same agent without information terms; random | without: 0.00, 0.00, 0.00 on the first three; with: 0.75, 0.38, 0.21; random 0.03, 0.32, 0.03 | TEXT, compared | Survives "none"; does not test C. Not reward-free |
| same | same | PETS + disagreement bonus at its best weight | 0.27, 0.33, 0.13 | TEXT, compared | C: confounded (model, planner). Mountain car does not separate |
| Champion and others, 2023 | dSprites, pixels | DQN, reward-only twin, random | EFE agent fails; random play about -7K reward, DQN about 50K | TEXT, compared | Negative result |
| Shin, Kim, Hwang, 2021 (ablation) | Acrobot, MountainCar, CartPole | same without epistemic value | no significant difference | TEXT, compared | Negative result for the epistemic term |
| F3-AGI, 2026 (arXiv 2611.13325) | 5 games the author wrote, 15 levels, ARC-style, not ARC-AGI-3 | random/greedy, pragmatic-only, its own ablations | levels solved: random 5/15, pragmatic-only 3/15, "epistemic" 15/15; weighted RHAE 6.19, 9.68, 46.24, and 89.44 with dead-action pruning | TEXT, compared (one author, one run stated) | Fails C (its "epistemic" term is distance to the nearest visited state in a random projection, which is plain novelty) and fails K |
| "Explore Before You Solve", 2026 (arXiv 2605.25931) | ARC-AGI-3 public games, small language model | random, no-explore | 4/25, RHAE 0.2116; baselines 0.0000 | TEXT, compared | Fails C: no novelty baseline; "entropy" is a proxy from the length of the model's UNCERTAIN field; the no-explore baseline takes no actions by construction |

Look-alike neighbours (not active inference):

| Who | Task | Result | Seen |
|---|---|---|---|
| Mazzaglia and others, 2022, latent Bayesian surprise | stochastic MountainCar, state coverage %, plain / frozen / evolving, 8 seeds | LBS 91.75 / 82.38 / 87.0; Disagreement 90.88 / 68.75 / 77.38; ICM 91.75 / 28.75 / 17.25; RND 67.38 / 30.75 / 28.38; VIME 89.57 / 69.38 / 84.12; Random 15.0 / 11.5 / 12.62 | TEXT, table read on the page |
| Sekar and others, 2020, Plan2Explore (disagreement, learned world model, pixels) | 20 DeepMind control tasks, zero-shot after 3.5M reward-free steps, task average | Plan2Explore 563.58, Curiosity 489.26, Random 342.11, supervised Dreamer 694.77; after 150K adaptation steps on 8 tasks: 643.73, 537.95, 155.23 | TEXT, table read on the page |

Plan2Explore is the backprop look-alike that does what active inference promises, without the name, at 3.5 million
steps. That is about a thousand times our 3,000-step budget. Curiosity beats it on several single tasks.

## Table (b): where preferences came from

"Our agent" has a controls text, a game description, the screen, and no score.

| Source | Who | Needs | Open to us? | Result |
|---|---|---|---|---|
| Environment reward turned into log preferences | Sajid; Tschantz 2020; Nuijten; Shin ("global" preference is hand-coded) | a reward function or hand coding | No | Works as well as RL, by equivalence |
| Goal picture | Contrastive AIF | a picture of success, chosen by the builder | No (no goal picture of an unseen game) | Near model-based RL on MiniGrid, Reacher |
| Expert demonstrations | Shin and others (PPL) | expert trajectories in that task | No | Better than hand-coded global preference |
| Hand-written distribution | Torresan, Kanai, Baltieri 2025; most grid-world work | the builder knows the maze | No per game. A generic one ("not the start screen") is possible and untested | [TEXT] "goal shaping enables the best performance overall" while it hampers exploration |
| Counts of own observations | Sajid; pepper | nothing | Yes | Prefers holes and grey walls. No task success measured |
| Only "avoid the bad state" | Sajid Table 2 row 2 | a detector of the bad state | Yes (our body already detects a stopped game) | Survives to the time limit, never reaches the goal |
| Empowerment | NOT FOUND inside active inference | a model of own influence | In principle | Unknown; as a bonus it stayed put (Mantiuk) |
| Language model writes preferences | NOT FOUND with a measurement | a model and the description | Yes in principle | none |
| Displayed number read by a vision model | NOT FOUND | a readable counter | Yes for some games | none; would be reward by another name |

The bottom four rows are what is open to us. None has a measured success inside active inference.

## (c) Mirror or bridge

**Mirror, on what was found, for choosing actions without a score.**

What active inference supplies that curiosity plus a stand-in goal does not, with evidence: **nothing measured**.

The candidates, and why each does not count:
- **One currency for preference and information**, so no bonus weight to tune. Nuijten: one scale served four
  problems while the best PETS bonus weight changed (10, 1, 0.1, 0). But the same paper says the preference scale
  **is** the weight, chosen by the builder, with the reward given, on low-dimensional states, and the authors expect
  it to change on larger problems. A tuning convenience at most, shown once, unreplicated.
- **Information gain instead of prediction error.** Real and measured (noise results), but it is the older
  information-gain idea (VIME, Bayesian surprise, Plan2Explore's disagreement), usable without the framework.
- **A way to write a goal as a distribution over observations**, including things to avoid. A useful notation; the
  content still has to come from somewhere.
- **Learning preferences with no signal.** It does exist and reward-maximising RL has no native form of it, but what
  it learns has no sign: holes, grey walls.
- **Planning as inference under a switched context** (Sajid's non-stationary FrozenLake, 98.90 against 64.39): that
  came from the hand-built model holding the context variable, look-alike K; the authors concede that Bayesian RL
  with added design choices may match it.

A practical thing worth borrowing, as an idea and not as a result: score each untried skill or action by expected
information gain under a small count model, with a separate list of observations to avoid (game over, start screen).
That is curiosity plus a stand-in goal, written in one formula.

## (d) Where sources disagree

- **Does exploration follow from the free energy principle?** Friston 2015 and Da Costa 2020 present it as built in.
  Millidge "Whence" shows it does not follow from minimising future free energy.
- **Is the epistemic term useful in deep agents?** Nuijten: indispensable on three of four tasks. Champion: it made
  the dSprites agent repeat one action. Shin: made no significant difference.
- **Is information gain immune to noise?** Tschantz 2019 argues yes; Mazzaglia and Malekzadeh measure strong
  resilience; Mantiuk's information-gain agent walks into lava studying ice.
- **Is the dark room solved?** Friston and others say yes, by priors. F3-AGI reports "Dark Room pathology" for its
  pragmatic-only variant, which is consistent: without the right priors the problem is there.
- **"Explore Before You Solve" against itself:** it says all 25 public games are reachable by non-intelligent
  strategies, and reports its own random baseline at 0 of 25 with 200 actions.
- **Reward needed?** Sajid's abstract-level claim that behaviour is learned without rewards, against her own Table 1
  (flat preferences score 50).

## Look-alikes, applied to the clauses

1. **Curiosity or novelty:** A1 passes only against prediction-error curiosity on noisy control. Against counts or
   novelty on a game: untested. F3's win is novelty under another name.
2. **Bandit:** Bayesian RL with Thompson sampling matched active inference on FrozenLake with reward and nearly
   without (39.94 against 44.00).
3. **Reward by another name:** all the strong A2/A3 successes (Nuijten, Sajid with reward) are.
4. **Builder's knowledge:** FrozenLake model with the two goal places written in, goal pictures, F3's own games.

## Search log

Searches (web search tool; each returned links and a tool summary):

| # | Query | Outcome |
|---|---|---|
| 1 | Friston 2015 Active inference and epistemic value | found PDF |
| 2 | Sajid Ball Parr Friston demystified FrozenLake | found |
| 3 | Tschantz Millidge Seth Buckley RL through active inference | found |
| 4 | arXiv 2611.13325 F3-AGI | found |
| 5 | Mazzaglia latent Bayesian surprise | found |
| 6 | Mazzaglia contrastive active inference | found |
| 7 | Champion deconstructing deep active inference | found |
| 8 | Champion reframing the expected free energy | found, not read |
| 9 | Millidge Whence the expected free energy | found |
| 10 | Da Costa reward maximisation | found |
| 11 | Friston Thornton Clark dark room | found |
| 12 | Schwartenbeck curiosity eLife 2019 | found |
| 13 | Sekar Plan2Explore | found |
| 14 | Sajid Tigas preference satisfaction trade-off | found |
| 15 | active inference language model prior preferences from task description (extended) | no match |
| 16 | EIG versus novelty on games, ARC-AGI-3, ablation, 2025 2026 (extended) | Mantiuk, CIG (2605.20878, not fetched); no active inference |
| 17 | Shin prior preference learning from experts | found |
| 18 | homeostatic, stay-alive preferences, games (extended) | no survival-only game study |
| 19 | Tschantz Scaling active inference | found |
| 20 | Biehl technical critique | found |
| 21 | Millidge active inference and control as inference | found |
| 22 | LLM writes generative model for active inference (extended) | no match |
| 23 | critique, EFE against RL with information bonus (extended) | Wei 2408.06542 |
| 24 | score read from screen, preference, vision-language model (extended) | no match |
| 25 | empowerment and score, Matusch | found (already in repo) |
| 26 | noisy TV, expected information gain, active inference (extended) | no direct experiment from the search |
| 27 | VERSES Genius language goals | nothing of the kind |
| 28 | Active Inference as Context Acquisition | abstract only |
| 29 | VLM goal prior, active inference robot (extended) | Matsumoto; no VLM prior |
| 30 | Malekzadeh Plataniotis unified inference | found |
| 31 | active inference on Atari, Procgen, MiniGrid against RND (extended) | none; Nuijten 2611.36588 |
| 32 | active inference video game, avoid game over, survive only (extended) | only the Pong paper (2312.07547, builder's goals), not fetched |
| 33 | Sajid Bayesian brains and Renyi divergence | abstract via search: about behavioural variability on a bandit, not about where preferences come from |

Fetches:
- Raw PDF returned, text extracted with pdftotext: arXiv 1909.10863, 2002.12636, 2611.13325, 2605.25931, 2303.01618,
  2104.07495, 2110.10083, 2004.08128v5, 2009.08111, 2106.04316, 2101.08937v3, 2005.05960, 1911.10601, 2006.12964,
  2512.03293, 2507.08210, 2408.06542, 2001.07203, 2508.05619, 2212.07946, 2611.36588, and the two fil.ion.ucl.ac.uk
  PDFs (Friston 2015, dark room).
- PMC3347222: tool summary with quoted lines (dark room; quotations above are from the PDF instead).
- PMC6510535: summary of the first 100,000 characters only.
- arXiv abs 2001.06408: summary.
- **Failed:** arXiv pdf 2504.11075 (over the size limit); onlinelibrary.wiley.com 10.1111/tops.70081 (HTTP 403, not
  retried); arXiv abs 2107.06469 (my wrong number, a different paper).

## Not established

- Any comparison of epistemic-only active inference with count-based or RND exploration **on a video game**, from
  pixels, at thousands (not millions) of steps.
- Any active inference agent whose preferences came from the start screen, screen change, a read number or a written
  description, with a result.
- A measured or proven difference between active inference and an RL learner holding the same information-gain bonus
  and the same model.
- The Parr, Pezzulo, Friston book, Champion's "Reframing", Matsumoto, and arXiv 2403.19995 were not read.
- Schwartenbeck 2019: [SUMMARY] compares with random exploration and with its own lesioned agents, no novelty
  baseline; simulations of a small task. Not used for any answer.
- Where F3-AGI's goal grid comes from: not stated in the parts read.
- Nuijten (November 2026) has no replication; its metric was changed after the runs (the authors say so).
- Most papers were searched by keyword and read around the results, not end to end.

## Sources with links

| Short name | Full title | URL | How seen |
|---|---|---|---|
| Friston 2015 | Active inference and epistemic value | https://www.fil.ion.ucl.ac.uk/~karl/Active%20inference%20and%20epistemic%20value.pdf | TEXT (parts) |
| Dark room | Free-energy minimization and the dark-room problem | https://www.fil.ion.ucl.ac.uk/~karl/Free-energy%20minimization%20and%20the%20dark-room%20problem.pdf | TEXT (parts) |
| Da Costa 2020 | Active inference on discrete state-spaces: a synthesis | https://arxiv.org/pdf/2001.07203 | TEXT (one passage) |
| Sajid 2021 | Active inference: demystified and compared | https://arxiv.org/pdf/1909.10863 | TEXT |
| Tschantz 2020 | Reinforcement Learning through Active Inference | https://arxiv.org/pdf/2002.12636 | TEXT |
| Tschantz 2019 | Scaling active inference | https://arxiv.org/pdf/1911.10601 | TEXT (parts) |
| Malekzadeh | Active Inference and Reinforcement Learning: a unified inference on continuous state and action spaces under partial observability | https://arxiv.org/pdf/2212.07946 | TEXT (parts) |
| Nuijten 2026 | Planning with Expected Free Energy in Learned World Models | https://arxiv.org/pdf/2611.36588 | TEXT |
| Champion 2023 | Deconstructing deep active inference | https://arxiv.org/pdf/2303.01618 | TEXT (parts) |
| Champion 2024 | Reframing the Expected Free Energy: Four Formulations and a Unification | https://arxiv.org/abs/2402.14460v1 | SECONDHAND |
| Whence | Whence the Expected Free Energy? | https://arxiv.org/pdf/2004.08128v5 | TEXT (parts) |
| Millidge CAI | On the Relationship Between Active Inference and Control as Inference | https://arxiv.org/pdf/2006.12964 | TEXT (parts) |
| Da Costa 2023 | Reward Maximisation through Discrete Active Inference | https://arxiv.org/pdf/2009.08111 | TEXT (parts) |
| Wei 2024 | Value of Information and Reward Specification in Active Inference and POMDPs | https://arxiv.org/pdf/2408.06542 | TEXT (parts) |
| Biehl 2021 | A Technical Critique of Some Parts of the Free Energy Principle | https://arxiv.org/abs/2001.06408 | SUMMARY |
| LBS | Curiosity-Driven Exploration via Latent Bayesian Surprise | https://arxiv.org/pdf/2104.07495 | TEXT |
| Contrastive AIF | Contrastive Active Inference | https://arxiv.org/pdf/2110.10083 | TEXT (parts) |
| Shin 2021 | Prior Preference Learning from Experts: Designing a Reward with Active Inference | https://arxiv.org/pdf/2101.08937v3 | TEXT (parts) |
| Pepper | Exploration and preference satisfaction trade-off in reward-free learning | https://arxiv.org/pdf/2106.04316 | TEXT (parts) |
| Renyi | Bayesian brains and the Renyi divergence | https://arxiv.org/abs/2107.05438 | SECONDHAND |
| Torresan 2025 | Prior preferences in active inference agents: soft, hard, and goal shaping | https://arxiv.org/pdf/2512.03293 | TEXT (abstract) |
| Plan2Explore | Planning to Explore via Self-Supervised World Models | https://arxiv.org/pdf/2005.05960 | TEXT |
| Mantiuk 2025 | From Curiosity to Competence: How World Models Interact with the Dynamics of Exploration | https://arxiv.org/pdf/2507.08210 | TEXT (parts) |
| F3-AGI | F3-AGI v4.0: Bioenergetically-Gated Active Inference, Metaplastic Preconditioning, and Residual Program Synthesis for Sample-Efficient Abstract Reasoning | https://arxiv.org/pdf/2611.13325 | TEXT (parts) |
| Explore before solve | Explore Before You Solve: The Speed-Depth Trade-off in Epistemic Agents for ARC-AGI-3 | https://arxiv.org/pdf/2605.25931 | TEXT |
| Schwartenbeck 2019 | Computational mechanisms of curiosity and goal-directed exploration | https://pmc.ncbi.nlm.nih.gov/articles/PMC6510535 | SUMMARY |
| Missing Reward | The Missing Reward: Active Inference in the Era of Experience | https://arxiv.org/pdf/2508.05619 | TEXT (keyword pass only) |
| Matsumoto | Goal-Directed Latent Variable Inference: A Unified Active Inference Framework for Embodied Intelligence in Continuous Spatiotemporal Domains | https://onlinelibrary.wiley.com/doi/10.1111/tops.70081 | SECONDHAND (403) |
| Context acquisition | Active Inference as Context Acquisition for AI Agents | https://arxiv.org/pdf/2608.19202 | SECONDHAND |
| Matusch 2020 | Evaluating Agents without Rewards | https://arxiv.org/pdf/2012.11538 | SECONDHAND (already in repo) |
