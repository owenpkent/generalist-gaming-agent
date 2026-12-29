# Active inference as a small chooser over ready-made skills, and the software (clauses A6, A7)

Surveyor 3 of 3. Written 2026-12-28. The question and clauses are in
[00_question_and_clauses.md](00_question_and_clauses.md). No repository code or test was run, no game was played.
Papers were downloaded to a session scratch folder outside the repo and read as text extractions.

Tags: **[TEXT]** seen in the paper's, code's or API's own words. **[SUMMARY]** seen only through a fetch tool's
summary. **[SECONDHAND]** another source's account, including search results and notes already in this repo.
**[MEMORY]** recollection. **[OWN]** my own arithmetic, inference or judgement, not a source.

Grades: **compared**, **single**, **demo**, **argued**. Scores R1 to R6: **F** fits, **P** fits in part, **O** off target.
R1 unseen task, R2 real time from pictures, R3 no reward or score, R4 minutes of experience, R5 one developer in days,
R6 measured evidence.

## Short answer

- **A6: MEASURED on plain bandits, NOT FOUND for our case.** [OWN]
  - Active inference has been compared with Thompson sampling and UCB on bandits. The results are split, and in all of
    them the "preference" is a preference for the reward outcome. [TEXT, rows in table (a)]
  - I found no comparison of an active inference chooser against a bandit or fixed rules over ready-made behaviours,
    and none with a signal that is not a reward. Choosing skills with it has been shown working (**DEMO**). [OWN]
- **A7: DEMO.** Usable libraries exist with open licences (pymdp MIT, RxInfer.jl MIT, cpp-AIF BSD-3). I found no
  published time per step for pymdp. A model of our size needs no library. [TEXT for licences, OWN for the rest]
- **Would a plain bandit do as well? Probably yes.** [OWN] With two or three arms and a hand-set model, expected free
  energy is "expected preference plus expected information about which arm is right", which is a Bayesian bandit with a
  bonus. No source I read measures two or three arms over 20 to 30 pulls, so this is judgement, not a result.
- **The thing that decides it is not the chooser.** It is whether the signs (ended, screen answered) rank our ways of
  playing the same way the score does. That can be checked offline on saved runs. [OWN]

## The approaches

### 1. Active inference on bandits, against the standard rules

**Marković, Stojić, Schwöbel, Kiebel (Neural Networks 2021; arXiv 2101.08699).**

- **Idea.** Choose a bandit arm by approximate expected free energy, with a precision (lambda) on the preferred
  outcome. [TEXT]
- **Tried.** An approximate (A-AI) and exact (G-AI) form against Bayesian UCB and optimistic Thompson sampling, on
  stationary and switching Bernoulli bandits, K = 10 to 80 arms, ensembles of 10^3 runs. All share the same learning
  rule. [TEXT]
- **Learned.** Abstract: "Our empirical evaluation shows that the active inference algorithm does not produce
  efficient long-term behaviour in stationary bandits. However, in the more challenging switching bandit problem active
  inference performs substantially better than the two state-of-the-art bandit algorithms." [TEXT]
  - Stationary: "The comparison reveals that the A-AI agent on average outperforms the bandit algorithms, but only up
    until some trial t that depends on the task difficulty" (a stray glyph in the extraction removed). [TEXT]
  - Switching: "We find better performance for the active inference agents compared to other bandit algorithms in all
    conditions. However, we observe that the more difficult the task is [...] the less pronounced is the performance
    advantage of the active inference based agents." [TEXT]
  - But: "for [rho] = 0.005 and K = 10, where B-UCB achieves higher performance then A-AI algorithm, but is matched
    with the G-AI algorithm." (The symbol rho was lost in extraction.) [TEXT]
  - **The sentence nearest our case:** "we would expect that for small number of arm (K < 10) and slower changing
    environments ([rho] < 0.001) the drop in performance of the AI agents becomes even more pronounced, as we are
    approaching the stationary limit." This is their expectation, not a measurement. [TEXT]
  - Lambda was set "based on a visual inspection" of regret against lambda, separately for stationary (0.1) and
    switching (0.5) bandits. [TEXT]
  - Time per decision, their own JAX code on a Threadripper 3955WX with an RTX 4000: A-AI 0.034 to 0.040 ms, exact
    G-AI 0.041 to 0.072 ms, K = 10 to 80 (Table .1, column order reconstructed from the extraction). [TEXT]
- **Why it stopped.** Not asymptotically efficient on stationary bandits. They put it down to the fixed lambda, and a
  decay schedule and a hyper-prior did not fix it. [TEXT]
- **Open.** A lambda that adapts. Behaviour at K < 10. [OWN]
- **Scores.** R1 P, R2 O, R3 O, R4 P, R5 F, R6 F. **Grade: compared.** [OWN]

**Later bandit comparisons, 2022 to 2026.**

- **Wakayama and Ahmed (arXiv 2209.09185, 2022 and 2023).** Contextual bandit, synthetic data, against epsilon-greedy,
  UCB and logistic Thompson sampling, 100 runs of about 100 steps. "active inference generally requires far fewer
  iterations to identify optimal options and generally achieves superior cumulative regret" [TEXT]. With a preference
  that does not seek reward, it is only "comparable". [TEXT] **compared.**
- **Wakayama, Candela, Hayne, Ahmed (arXiv 2408.04119, 2024 and 2025).** Simulated mineral survey, against
  epsilon-greedy, softmax, UCB, Thompson sampling. Each method's constant "set ... after initial trials". "AIF agents
  demonstrated on par or superior performance compared to other existing option selection methods." In the stationary
  case active inference and softmax did best. [TEXT] **compared.**
- **Gautheron, Jacoby, Harrison (arXiv 2603.29003, 2026).** Adaptive experiments, against Thompson sampling and
  exploration sampling. "active inference can compete with and occasionally outperform Thompson and exploration
  sampling"; "In simpler settings, however, Thompson sampling is expected to perform better when evaluated against its
  own objective (Marković et al., 2021)." [TEXT] **compared.**
- **Restless bandits with expected free energy:** beyond Marković's switching bandit, NOT FOUND in two searches. [OWN]

### 2. Active inference joined to behaviour trees or skills

**Pezzato, Hernández Corbato, Bonhof, Wisse (IEEE T-RO; arXiv 2011.09756).**

- **Idea.** A behaviour-tree leaf states a wanted state, not an action. Active inference picks the skill that gets
  there, one step ahead. [TEXT]
- **What it chooses among.** Robot skills such as `moveTo`, `pick`, `place`, `push`, `placeOnPlate`, each with
  pre- and postconditions. States are logical beliefs: at the goal location, holding, reachable, placed, location free.
  Preferences are over states, set by the tree. [TEXT] "In this work, we assume the model parameters such as likelihood
  and transition matrices to be known." [TEXT]
- **Tried.** Two mobile manipulation scenarios, simulated and real. The comparison is of design effort: a classical tree
  needs "a total of 27 nodes compared to the 6 needed in our approach". [TEXT]
- **Learned.** It recovers from conflicts and noisy readings with fewer hand-written nodes. [TEXT, paraphrase]
- **Why it stopped.** No measured comparison of the choosing itself against a rule or bandit. Nothing is learned and
  nothing is sought: states are observed through hand-made predicates. [OWN]
- **Open.** Learning the matrices; habits as priors over plans (left to future work there). [TEXT]
- **Scores.** R1 O, R2 P, R3 F (no reward, but hand-set goals), R4 F, R5 P, R6 O. **Grade: demo.** [OWN]
- Code: `cpezzato/discrete_active_inference`, Apache-2.0, last commit 2025-08-13, 24 stars. [TEXT]

**Follow-up: Pezzato, Çatal, Van de Maele, Pitliya, Verbelen (VERSES; arXiv 2507.17338, 2025).**

- A high-level active inference model "selects among discrete skills". On the Habitat benchmark's three long tasks:
  66.5% completion against 54.7% for the best reinforcement learning baseline, which needed offline training. [TEXT]
- "we still rely on privileged information, such as the floor map for path planning and articulated object states."
  [TEXT] The skills are hand-tuned. [TEXT]
- The comparison is whole system against whole system with different skills, so it says nothing about the chooser
  against a plain rule on the same skills. [OWN] **single (not an A6 comparison).**
- Scores: R1 P, R2 P, R3 F, R4 P, R5 O, R6 P. [OWN]

### 3. Hierarchical, options and habit forms

- **Friston, Lin, Frith, Pezzulo, Hobson, Ondobaka, "Active inference, curiosity and insight" (2017).** Learning which
  hidden rule applies, our "which kind of game". Simulation only, 32 trials: "After the 14th trial, performance becomes
  perfect." They say people need about seven to eight and get there by model reduction. [TEXT] The feedback is correct
  or incorrect, so the signal is a reward. [OWN] **demo.** R1 O, R2 O, R3 O, R4 F, R5 P, R6 O.
- **Friston, Rosch, Parr, Price, Bowman, "Deep temporal models and active inference" (2018, PMC5998386).** A higher
  level whose states entail sequences at the level below. "This review offers some answers by appealing to active
  inference based on deep temporal models." Simulations of reading; no comparison with another chooser seen. [TEXT for
  the abstract] **demo.**
- **Pezzulo, Rigoli, Friston, "Hierarchical active inference: a theory of motivated control" (2018, PMC5870049).**
  "Motivated control refers to the coordination of behaviour to achieve affectively valenced outcomes or goals." A
  review with a worked waiting-game simulation. [TEXT] **argued.**
- **Cognitive control review (Physics of Life Reviews 2025).** A meta level that decides between habit and
  deliberation, in a 32-trial simulated driving task. [TEXT, only the section text on the task] No comparison with a
  non active inference rule seen. [OWN] **demo.**
- **A discrete active inference meta-controller over reinforcement-learned skills:** NOT FOUND in the searches in the
  log. [OWN]

### 4. Task inference without the active inference name

**Bayesian policy reuse, BPR (Rosman, Hawasly, Ramamoorthy, Machine Learning 2016; arXiv 1505.00284).** The task
brief names Hernandez-Leal among its authors; the 2016 journal paper's authors are these three. BPR+ is the
Hernandez-Leal line. [TEXT]

- **Idea.** A library of policies, a belief over known task types, and offline "observation models" of what each policy
  produces on each type. A "signal" is "any information which is correlated with the performance of a policy". [TEXT]
  This is very close to our case. [OWN]
- **Tried.** Golf club choice with a coarse distance category as signal (weaker than the reward); phone personalisation
  with state transitions, rewards or return; a 68-task surveillance problem against UCB1 and GP-UCB. [TEXT]
- **Learned.** Golf: "by the second shot, the robot will have selected a club capable of bringing the ball within
  10-15 yards of the hole." Surveillance: several variants "converge in about 15 episodes, which is approximately a
  quarter the number that would be required by a brute force strategy"; UCB1 is slower. Richer signals gave lower
  regret. [TEXT]
- **Why it stops short for us.** It needs the observation and performance models measured offline on each task type.
  [TEXT] We would have to measure them on our sample and own games, and hope the hidden games fall into those types.
  [OWN]
- **Open.** What happens when the new task matches no type (BPR+ takes this up). [TEXT]
- **Scores.** R1 P, R2 O, R3 P, R4 F, R5 F, R6 F. **Grade: compared.** [OWN]

**BPR+ (Hernandez-Leal and others, 2016).** Adds switch detection and new-model learning against opponents who change
strategy, using rewards. [TEXT] Scores: R3 O. **compared** [SECONDHAND: I read the workshop paper's method, not its
results table].

**Deep BPR with a transition-based observation model (Liu, Wang, Chen, Dong, arXiv 2204.07729).** Uses the sample
(s, a, r, s') as signal instead of the episode's return, because it arrives at once; the models are fitted from source
tasks. [TEXT] The reward is inside the signal. [TEXT]

**Policy reuse, PRQ (Fernández and Veloso, AAMAS 2006).** Weighs old policies by their "gain, or average expected
reward". [TEXT] The signal is reward and the setting is many episodes of learning. [OWN] R3 O, R4 O.

**Intrinsic reward matching (Adeniji, Xie, Abbeel, arXiv 2210.07426).** Picks a pretrained skill with no interaction,
by matching its intrinsic reward to the task's reward function. [TEXT] It needs the task reward function, which we do
not have. [OWN] R3 O.

**Per-game controller selection (general video game playing).**

- **Mendes, Togelius, Nealen, "Hyper-heuristic general video game playing" (CIG 2016).** Seven controllers, 41 games,
  14 features, classifiers trained on which controller won. "Except for number of NPCs, all of our features are static,
  i.e. they remain the same during gameplay." [TEXT] One look, no trials. Total wins: hyper-agent 721 (SVM) and 709
  (tree) against 654 for the best single controller (YOLOBOT). Held-out-game accuracy 0.64 for the SVM against 0.50 for
  the majority class (table columns reconstructed from the layout). [TEXT] The features come through the framework's
  API, which is privileged for us. [OWN] **compared.** R1 F, R2 O, R3 P (wins used offline only), R4 F, R5 P, R6 F.
- **Bontrager and others 2016**, already in the repo: two questions about the game pick among 23 controllers, 695 wins
  against 637 for the best single one, with no held-out split seen.
  [SECONDHAND: the behavior-based robotics notes, `hybrid_layers_and_learning.md` lines 263 to 268]

### 5. Choosers that work from a signal other than reward

- **S-Adapt (Hugessen and others, RLC 2024; arXiv 2405.17243).** A two-arm bandit picks "seek surprise" or "avoid
  surprise". Its feedback is how far the episode's state entropy moved from a random player's: "We devise a novel
  intrinsic feedback signal for the bandit". [TEXT] It works where control of entropy goes with the task; in some Atari
  style games "the extrinsic reward is not closely correlated with entropy control". [TEXT] It runs over a whole
  training run, not minutes. [OWN] **compared.** R1 P, R2 O, R3 F, R4 O, R5 P, R6 F.
- **Ours, the Experimenter** (next sections): a non-reward bandit that is already in the agent. [TEXT]
- **Ours, the dropped brain of D24:** a picker that "counted, per second of use, whether the game kept going and showed
  something new". Dropped for its probe's design, never compared. [TEXT, DECISIONS.md D24]
- A skill chooser from screen change or effect alone, in a game agent: NOT FOUND (one extended search). [OWN]

## (a) Measured comparisons of an active inference chooser against a plain rule

| Who, year | Task | Against | Result | Signal preferred | Grade |
|---|---|---|---|---|---|
| Marković and others 2021 | Stationary bandit, K 10 to 80 | Bayes UCB, optimistic Thompson | Better early, worse in the long run | Reward outcome | compared [TEXT] |
| Same | Switching bandit, K 10 to 80 | Same | Lower regret in the conditions of Figs 4 and 5, less so when harder; UCB wins at slow change, K=10 (Fig 6 text) | Reward outcome | compared [TEXT] |
| Wakayama and Ahmed 2022 | Contextual bandit, synthetic | eps-greedy, UCB, Thompson | Fewer iterations, lower regret; only comparable when the preference does not seek reward | Reward outcome | compared [TEXT] |
| Wakayama and others 2024 | Contextual bandit, mineral data | eps-greedy, softmax, UCB, Thompson | On par or better; softmax ties it when stationary; better when preferences shift | Wanted mineral | compared [TEXT] |
| Gautheron and others 2026 | Adaptive experiments | Thompson, exploration sampling | Competes, sometimes wins (contextual case) | Outcome preference | compared [TEXT] |
| Pezzato and others 2020/2023 | Robot skills | Classical and expanded behaviour trees | 6 nodes against 27; no performance comparison of the choice | Hand-set goal states | demo [TEXT] |
| VERSES 2025 | Habitat rearrangement | RL baselines (other skills) | 66.5% against 54.7% | Hand-set goals | single, not same choice [TEXT] |

Nothing in this table chooses among ready-made behaviours on the same behaviours against a bandit. [OWN]

## (b) Identifying the task or context to pick a ready-made policy

| Method | Signal at choosing time | Is it reward? | Trials needed | Offline data needed |
|---|---|---|---|---|
| BPR 2016 | Anything correlated with performance | Usually; golf uses a coarse category tied to it | 2 to 3 shots (golf, 4 clubs); about 15 episodes (68 tasks) | Models per policy and task type [TEXT] |
| BPR+ 2016 | Rewards | Yes | Not extracted | Models, learns new ones [SECONDHAND] |
| Deep BPR 2022 | Transitions (s, a, r, s') | Includes it | Within an episode (claimed) | Fitted source dynamics [TEXT] |
| PRQ 2006 | Average gain of each policy | Yes | Many episodes, count not extracted | Past policies [TEXT] |
| IRM 2022 | The task's reward function | Yes | Zero environment steps | Pretrained skills [TEXT] |
| Mendes 2016 | Game features from the engine | No | Zero | Wins on 41 games [TEXT] |
| Bontrager 2016 | Two facts about the game | No | Zero | Wins on 49 games [SECONDHAND] |
| S-Adapt 2024 | Change in state entropy | No | Over a training run | None [TEXT] |
| Friston 2017 rule learning | Correct or wrong | Yes (preference) | 14 trials | Hand-built model [TEXT] |
| Our Experimenter | Survival time and new screens | No | One 6 s trial per pattern, then 15% rechecks | None [TEXT] |
| Our brain 3 | Score read by a model | Yes | 2 dry slices of 30 s before the first change | None [TEXT] |

## What our code has today (read only)

Line numbers as of 2026-12-28. Another session may be editing.

### Signs available without new code [TEXT]

| Sign | Where |
|---|---|
| Which cells changed since the last decision | `gga_agent/body.py:52`, passed to `brain.act` |
| Back at a start screen | `body.py:159-162` and `205-221` (`at_front`); the brain is told by `ended`, at `body.py:116-117`, once the restart shows it was real |
| Still or stuck screen | `body.py:163-187`; `stopped` calls `brain.ended` at `body.py:223-224` |
| How long a round lasted | `gga_agent/brains/skills.py:334-344` (`Repeat.ended`), `experimenter.py:50` |
| Screen still changing with no key pressed | `skills.py:361-365` (`calm_at`, `waits`); the body's `churn` is measured only while opening (`body.py:135`) |
| Screen not seen before | `experimenter.py:70-72` |
| What the controls text names | `gga_agent/controls.py:19-29` (move, act, start, pointer, buttons, hover, drag) |
| A score number | `thinker.py:189-196`, brain 3 only, with a model server |

Not there as one number: "share of my inputs that changed the screen more than doing nothing does". It is a few lines.
D19 records that "does the screen change more after my input than without it?" showed no difference in the recorded
runs as a test for life. [TEXT, DECISIONS.md D19]

### How a skill is picked now [TEXT]

- `skills.py:356-386` (`Skills.act`): if the game waits, Explore; else if it uses the mouse, Aim, or random controls
  when Aim has nothing; else Repeat, or `vary` (single keys, or the Experimenter). D20: "simple rules on what the screen
  does and which controls the brief names, not a model."
- So for a given game there is **at most one hand-written skill that fits**. A chooser over "Explore, Aim, Repeat" has
  almost nothing to choose. The real choice is **the library's pick or the plain play under it**, and, in brain 4, which
  kind of mouse move (`Reach.act` in `watchers.py` draws aim, hover and drag evenly). [OWN]

### Brain 3's Progress, in bandit terms [TEXT for the code, OWN for the reading]

- Two arms: `skills` (the default) and `free`. One pull is a 30 s slice of play (`thinker.py:34`).
- Reward: score gain, from the median of the last three numbers read (`thinker.py:130-144`). A slice with fewer than 3
  reads is not judged (`:36`, `:153`).
- Policy (`thinker.py:159-177`): stay with the default; after 2 slices with no gain, try the other arm; double the wait
  up to 16 slices each time the other earns nothing either; after 4 earning slices of `free`, test the default, which
  must reach 75% of free's average.
- In bandit words: a default arm with win-stay, lose-shift, exponential back-off on exploration and a periodic recheck.
  It keeps no uncertainty.
- **The chooser proposed here already exists in this form**, with the score as its sign. D32: in 42 games free play had
  "0%, 0% and 0.9% of the play", and where the library earns nothing "most slices have too few answers to be judged".
- **The Experimenter is a second one**, with no score: arms are key patterns, the value is
  `survived share x (0.3 + 0.7 x new screens)` (`experimenter.py:48-53`), epsilon 0.15 and a margin over the mix
  (`:35-42`). It was level with random play: 0.071 to 0.069 (D17), 0.074 to 0.075 (after the rerun), 0.069 to 0.063
  (D21's comparison), three seeds or fewer each. This is the closest evidence we have about a non-score chooser, and it
  is weak and not encouraging. [TEXT for numbers, OWN for the reading]

**What an active inference version would add to Progress:** a belief with uncertainty instead of counters, several
signs instead of one, a priced decision to try the other arm, and grace with missing readings. It adds no new sign and
no new preference. [OWN]

## (c) The smallest chooser that would fit

All of this section is [OWN].

**When.** Every 20 s of play (about 25 decisions in a 10 minute game, fewer with time lost in menus).

**Arms (actions, K = 2).** `L` = the library's pick, `P` = plain play (Experimenter for keys, random controls for a
mouse).

**Hidden state s (3 values).** `L is right`, `P is right`, `no difference`.

**Observation o (4 values)**, from two signs per slice:

| Sign | Yes means |
|---|---|
| `ended` | `brain.ended` was called in the slice |
| `answered` | the screen changed after our inputs clearly more than in decisions with no input |

**Matrices.**

| Matrix | Size | Free numbers | Filled from |
|---|---|---|---|
| A, `P(o given s, a)` | 4 x 3 x 2 = 24 entries | built from two 4-vectors, `good` and `poor` (6 numbers); "no difference" is their mean | counts in saved runs of sample and own games: which way scored more, and what signs it showed |
| B, `P(s' given s)` | 3 x 3, same for both arms | 1 (`rho`, about 0.05): `(1-rho)I + rho/3` | set by hand |
| C, preference `ln P(o)` | 4 | 2 (prefer not ended, prefer answered) | set by hand: this is the hand-made reward |
| D, prior on s | 3 | 2 | the controls text rule we already have; e.g. 0.6 on `L` when a skill fits |

**Per decision.**

```
q     = B @ q                          # 9 multiplies
for a in (L, P):
    qo    = A[:, :, a] @ q             # 12 multiplies
    value = qo @ lnC                   # 4
    info  = H(qo) - q @ H_cols[:, a]   # 4 logs and 3 multiplies (H_cols computed once)
    G[a]  = -(value + info)
a     = argmin(G)                      # or softmax(-gamma * G)
# after the slice:
q     = A[o, :, a] * q ; q /= q.sum()
```

About 60 multiplications and 10 logarithms every 20 s. In plain numpy, about 40 lines and well under a millisecond. No
library, no JAX. My estimate, not timed.

**Rules that hold.** It learns nothing about which game it is (D6) and reads no score or game state.

**What can go wrong.** `ended` is bad in a survival game and normal in a game of short levels, where reaching a new
screen can look like an end. `answered` is high for any busy screen and for a game over animation. The D27 and D23
notes show the body's own end detection misfiring on still scenes. A wrong sign is not repaired by any chooser.

### The cheapest experiment

**Step 0, no new play (an hour or two of analysis, my estimate of the work, not of its result).**

1. Take saved runs where two ways of playing met on the same game and seeds (skill library, Experimenter, Tryout).
   `steps.jsonl` holds `meta.event` (restarts), `meta.skill`, a hash of each observed picture and each step's action
   (I saw one record; `runs/` is gitignored and I did not check which runs are complete or recent enough). [TEXT for
   the fields]
2. Per 20 s slice and per arm, compute `ended` and `answered`.
3. Ask one question: in games where the arms differ in score, does the arm with the higher score also have the better
   signs, and by enough to tell apart in about 10 slices?

If not, **no chooser on these signs can beat brain 2**, active inference or other, and the idea is closed at almost no
cost. Write the rule for "enough" in `experiments/log.md` before looking.

**Step 1, only if step 0 passes.** Replay the same sign sequences through three choosers: brain 3's rule with the sign
in place of the score, discounted Thompson sampling with two Beta counts per arm, and the matrices above. Count how
often they pick differently. If they nearly always agree, keep the simplest.

**Step 2.** A written comparison on new seeds in play: brain 2 against brain 2 plus the simplest chooser. Active
inference enters only if step 1 showed it behaving differently.

**Cheaper than all of this to know:** brain 2 and brain 3 cannot be separated on the sample games today (D32), and only
three sample games have a reader, so a small gain will be hard to see at all.

### Would the plain bandit do as well?

- **Expected: yes.** [OWN] For:
  - Marković and others expect the advantage to shrink below K = 10 with slow change (their sentence above, an
    expectation). [TEXT] We have K = 2 and a game that mostly does not change.
  - Their better results used a lambda chosen per problem type by looking at the regret. [TEXT] We cannot tune C on the
    hidden games.
  - Wakayama's robot comes out only "comparable" once the preference stops seeking reward. [TEXT]
- **Against:** their stationary figures show active inference ahead **early**, "only up until some trial t" [TEXT], and
  20 to 30 pulls is early. The plots begin at 100 trials and 10 arms, so nothing measured covers our size. The
  contextual results (Wakayama 2024, Gautheron 2026) favour it when an arm's information differs by context. [TEXT]
- **So the honest statement:** it is not known to be worse, and there is no measured reason to think it better at this
  size. Build the bandit first. [OWN]

## (d) Software (A7)

GitHub figures read from the API on 2026-12-28. [TEXT unless marked]

| Library | Language | Licence | Last commit | Stars | Install | Fit for a small problem |
|---|---|---|---|---|---|---|
| [pymdp](https://github.com/infer-actively/pymdp) 1.0.5 | Python | MIT | 2026-12-24 | 766 | PyPI, pure-Python wheel (0.6 MB), Python 3.10+; pulls jax, jaxlib (compiled, about 70 to 83 MB a wheel), numpy, equinox, matplotlib, seaborn, mctx, networkx and more; `scipy` added on `main` after 1.0.5 | Works for discrete models; heavy for 3 states |
| [RxInfer.jl](https://github.com/ReactiveBayes/RxInfer.jl) 6.4.0 | Julia | MIT | 2026-12-24 | 429 | Julia package manager, many Julia dependencies | Poor: a second language in the submission [OWN] |
| [RxInfer.py](https://github.com/lazydynamics/RxInfer.py) 0.0.1 | Python | Apache (PyPI classifier) | released 2025-03-10 | not read | PyPI, "work in progress" | Not ready |
| [RxInferClient.py](https://github.com/lazydynamics/RxInferClient.py) | Python | not a standard one (NOASSERTION) | pushed 2025-04-10, **archived** | 9 | client to a running server | No |
| [ActiveInference.jl](https://github.com/ComputationalPsychiatry/ActiveInference.jl) 0.1.2 | Julia | MIT | 2025-11-19 | 43 | Julia 1.10 | Poor, same reason |
| [cpp-AIF](https://github.com/fgregoretti/Cpp-AIF) | C++ header only | BSD-3 | pushed 2024-03-25 | 23 | include a header | Needs a binding; no use at this size |
| Rust ports (for example [tira](https://github.com/sustia-llc/tira)) | Rust | Apache-2.0 or MIT | 2026 | 0 to 3 | cargo | Small personal projects |
| [AXIOM](https://github.com/VersesTech/axiom) | Python (JAX) | "VERSES Academic / Nonprofit Research License" | 2025-06-02 | 81 | from source | **No**: "solely for educational or academic research purposes"; licence file unchanged since 2025-06-02 |
| VERSES Genius | service | commercial, paid | n/a | n/a | API | No: paid and remote [SECONDHAND, search result] |
| SPM DEM toolbox | MATLAB | not checked | not checked | | | Note only [MEMORY] |
| Plain numpy | Python | BSD | n/a | | already installed | **Enough**: see (c) [OWN] |

- **pymdp and JAX.** README: "since 1.0.0, JAX is the main backend. The original NumPy implementation still ships as
  `pymdp.legacy` [...] but it is no longer actively developed or maintained". JAX is a listed dependency, so an install
  pulls it even for the legacy code. [TEXT]
- **Offline install:** wheels exist for Windows and Linux x86_64 for jaxlib, numpy and scipy, and pymdp's is pure
  Python, so a downloaded set should install with no network. Not tried; other dependencies' wheels not checked. [OWN]
- **Speed:** no published time for one pymdp inference and planning step was found (docs sparse benchmark page shows
  run totals of another kind; issue titles show a 2026 pull request "49.9% faster policy evaluation"). NOT FOUND.
  [TEXT for what was seen]

## The look-alikes applied

| Look-alike | Verdict [OWN] |
|---|---|
| Plain curiosity or novelty | The information term here is about **which arm is right**, not about new screens. Our Experimenter already uses novelty, and was level with random play. The term adds little with two arms and one noisy reading per 20 s. |
| Plain bandit | Not beaten at this size by anything measured. Passes only as "not shown worse". |
| Reward by another name | **Yes.** C is a hand-made reward ("do not end", "keep answering"). Every bandit comparison in (a) prefers the reward outcome. Calling it a preference imports nothing. |
| Builder's knowledge | **Yes, in part.** A, C and D come from our own reading of 4 sample games and our own games. BPR and the hyper-agents have the same dependence: models measured offline on known task types. |

## (e) Where sources disagree

- **Stationary bandits.** Marković: active inference "does not produce efficient long-term behaviour". Wakayama 2024: on
  par or superior in the stationary case. Likely the horizon (10^6 against 100 to 150 steps) and tuned constants, which
  is my reading, not either paper's. [TEXT, then OWN]
- **Switching bandits, within Marković.** "in all conditions" better (Fig 4 and 5 text) against UCB ahead at the slowest
  change with K = 10 (Fig 6 text, non-stationary difficulty). Different set-ups. [TEXT]
- **How good in general.** Gautheron cites Marković to say Thompson sampling is expected to do better on its own
  objective in simpler settings, while Marković's abstract stresses the switching win. [TEXT]
- **Non-reward signals.** BPR: richer signals than return identify faster. S-Adapt and our Experimenter: a signal can be
  rich and still not go with the score. Not a contradiction, but the first is measured with signals tied to the task and
  the second without. [OWN]
- **pymdp packaging.** PyPI 1.0.5 does not list `scipy`; `main` does, with a commit saying it declares it as a runtime
  dependency. [TEXT]
- **Hyper-agents on unseen games.** Mendes holds games out; the repo's note on Bontrager saw no held-out split. [TEXT,
  SECONDHAND]

## Search log

2026-12-28. "Search" is the web search tool (results are summaries, [SECONDHAND]).

| Query or fetch | Outcome |
|---|---|
| search: Marković empirical evaluation active inference bandits | Found |
| fetch: arxiv.org/abs/2101.08699, /abs/2011.09756 | Summaries only; PDFs then downloaded |
| download: arXiv PDFs 2101.08699, 2011.09756, 2603.29003, 2408.04119, 2209.09185, 1505.00284, 2204.07729, 2210.07426, 2405.17243, 2507.17338, 1802.10363 | All read as text (parts) |
| search: Bayesian policy reuse | Found |
| search (extended): active inference meta-controller skill selection over RL skills | No exact match |
| search (extended): active inference vs Thompson, restless, 2023 to 2025 | Only Marković and Gautheron |
| search: active inference curiosity and insight | UCL PDF downloaded; the discovery-pp mirror returned an HTML page instead |
| search: Pezzulo hierarchical active inference | PMC5870049 downloaded |
| fetch: pmc PMC5998386 (deep temporal models) | Downloaded |
| search: hyper-heuristic GVGP Mendes (3 queries) and OpenAlex record | Listed as closed; then found at julian.togelius.com/Mendes2016HyperHeuristic.pdf. Two other guessed addresses failed (404 or not a PDF) |
| download: guilleqp.github.io MRP_HyperAgent.pdf | A 2020 student follow-up, glanced at, not used |
| search: BPR+ Hernandez-Leal | Workshop PDF downloaded, method only |
| search: Fernández and Veloso policy reuse | TU Delft copy failed; CMU copy read |
| search (extended): policy selection without reward, bandit over skills | Led to IRM and S-Adapt |
| search (extended): choose policies by screen change or controllability, no score | Nothing matching |
| search: Surprise-adaptive intrinsic motivation | Found |
| search (extended): follow-up to Pezzato; search: Pezzato mobile manipulation 2025 | Found VERSES 2025 |
| search (extended): active inference controller selection, mode selection, task switching, context inference | Cognitive control review, Wakayama; nothing over RL skills |
| search (extended): active inference hierarchical RL options games | No active inference results |
| search (extended): expected free energy bandits regret bound | No bound or newer comparison found |
| search: pymdp JAX requirements; pymdp timing benchmark | No timing found |
| fetch: pymdp-rtd sparse benchmark page; GitHub issue search "slow OR benchmark" | No per-step time |
| GitHub API: pymdp, RxInfer.jl, ActiveInference.jl, axiom, discrete_active_inference, aibandits, Cpp-AIF, RxInferClient.py | Read. `samuel-nehrer/ActiveInference.jl` not found; `ilabcode/...` redirects to ComputationalPsychiatry |
| raw files: pymdp pyproject and README, axiom LICENSE, RxInfer and ActiveInference.jl Project.toml | Read. A first fetch of ActiveInference.jl from `main` gave 404; `master` worked |
| PyPI JSON: inferactively-pymdp, jax, jaxlib, numpy, scipy, rxinfer, rxinferclient | Read; rxinferclient output not used |
| GitHub search: active inference rust, c++; rxinfer python | Small projects only |
| search: VERSES Genius pricing | Commercial, no price list |

## Not established

- Whether any sign we can observe ranks our ways of playing as the score does. This decides everything. [OWN]
- Any result for active inference against a bandit at 2 to 3 arms and 20 to 30 pulls.
- Any active inference chooser over ready-made behaviours measured against a plain chooser on the same behaviours.
- Any active inference chooser driven by a signal that is not a reward or a hand-set goal.
- A time per step for pymdp. No timing of our own.
- Whether pymdp and JAX load inside the contest's notebook. Not checked.
- The numbers in Marković's figures 4 to 6 (only the text was read; the plots do not survive extraction).
- BPR+ results, and trial counts for PRQ.
- Which saved runs under `runs/` are fit for step 0.

## Sources with links

| Short name | Full title | URL | How seen |
|---|---|---|---|
| Marković 2021 | An empirical evaluation of active inference in multi-armed bandits | https://arxiv.org/pdf/2101.08699 | [TEXT] |
| aibandits | dimarkov/aibandits (GPL-3.0) | https://github.com/dimarkov/aibandits | [TEXT] API only |
| Wakayama 2022 | Active inference for contextual bandits (autonomous exploration) | https://arxiv.org/pdf/2209.09185 | [TEXT] parts |
| Wakayama 2024 | Active Inference in Contextual Multi-Armed Bandits for Autonomous Robotic Exploration | https://arxiv.org/pdf/2408.04119 | [TEXT] parts |
| Gautheron 2026 | Active Inference with People: a general approach to real-time adaptive experiments | https://arxiv.org/pdf/2603.29003 | [TEXT] parts |
| Pezzato 2020 | Active Inference and Behavior Trees for Reactive Action Planning and Execution in Robotics | https://arxiv.org/pdf/2011.09756 | [TEXT] parts |
| Pezzato code | cpezzato/discrete_active_inference | https://github.com/cpezzato/discrete_active_inference | [TEXT] API only |
| Pezzato 2025 | Mobile Manipulation with Active Inference for Long-Horizon Rearrangement Tasks | https://arxiv.org/pdf/2507.17338 | [TEXT] parts |
| Curiosity 2017 | Active Inference, Curiosity and Insight | https://discovery.ucl.ac.uk/id/eprint/1570070/1/Friston_Active%20Inference%20Curiosity%20and%20Insight.pdf | [TEXT] parts |
| Deep temporal 2018 | Deep temporal models and active inference | https://pmc.ncbi.nlm.nih.gov/articles/PMC5998386/ | [TEXT] abstract |
| Pezzulo 2018 | Hierarchical Active Inference: A Theory of Motivated Control | https://pmc.ncbi.nlm.nih.gov/articles/PMC5870049/ | [TEXT] parts |
| Cognitive control 2025 | Active inference and cognitive control: balancing deliberation and habits (title partly from a search result) | https://cris.unibo.it/retrieve/4f0ef4b4-b5f4-462d-8fe3-6e4fd3b7104b/Physic%20of%20life%20reviews%202025.pdf | [TEXT] small part |
| BPR 2016 | Bayesian Policy Reuse | https://arxiv.org/pdf/1505.00284 | [TEXT] parts |
| BPR+ 2016 | Identifying and Tracking Switching, Non-Stationary Opponents: A Bayesian Approach | https://cdn.aaai.org/ocs/ws/ws0172/12584-57491-1-PB.pdf | [TEXT] method part |
| Deep BPR 2022 | Efficient Bayesian Policy Reuse with a Scalable Observation Model in Deep Reinforcement Learning | https://arxiv.org/pdf/2204.07729 | [TEXT] abstract and intro |
| PRQ 2006 | Probabilistic Policy Reuse in a Reinforcement Learning Agent | https://www.cs.cmu.edu/~mmv/papers/06aamas-policy-reuse.pdf | [TEXT] small part |
| IRM 2022 | Skill-Based Reinforcement Learning with Intrinsic Reward Matching | https://arxiv.org/pdf/2210.07426 | [TEXT] abstract and intro |
| Mendes 2016 | Hyper-heuristic General Video Game Playing | http://julian.togelius.com/Mendes2016HyperHeuristic.pdf | [TEXT] |
| Bontrager 2016 | Matching Games and Algorithms for General Video Game Playing (title from memory) | https://cdn.aaai.org/ojs/12884/12884-52-16401-1-2-20201228.pdf | [SECONDHAND] repo note |
| GVGAI survey | General Video Game AI: a Multi-Track Framework for Evaluating Agents, Games and Content Generation Algorithms | https://arxiv.org/pdf/1802.10363 | [TEXT] section on hyper-heuristics |
| S-Adapt 2024 | Surprise-Adaptive Intrinsic Motivation for Unsupervised Reinforcement Learning | https://arxiv.org/pdf/2405.17243 | [TEXT] parts |
| pymdp | infer-actively/pymdp | https://github.com/infer-actively/pymdp and https://pypi.org/project/inferactively-pymdp | [TEXT] |
| RxInfer.jl | ReactiveBayes/RxInfer.jl | https://github.com/ReactiveBayes/RxInfer.jl | [TEXT] |
| RxInfer.py | lazydynamics/RxInfer.py | https://pypi.org/project/rxinfer | [TEXT] PyPI record |
| RxInferClient | lazydynamics/RxInferClient.py | https://github.com/lazydynamics/RxInferClient.py | [TEXT] |
| ActiveInference.jl | ComputationalPsychiatry/ActiveInference.jl | https://github.com/ComputationalPsychiatry/ActiveInference.jl | [TEXT] |
| cpp-AIF | fgregoretti/Cpp-AIF | https://github.com/fgregoretti/Cpp-AIF | [TEXT] |
| tira | sustia-llc/tira | https://github.com/sustia-llc/tira | [TEXT] search API only |
| AXIOM licence | VERSES Academic / Nonprofit Research License | https://raw.githubusercontent.com/VersesTech/axiom/main/LICENSE | [TEXT] |
| VERSES Genius | launch announcement | https://www.verses.ai/news/verses-announces-commercial-launch-of-genius | [SECONDHAND] search result |
