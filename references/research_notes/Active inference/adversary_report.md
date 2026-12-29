# Active inference: the adversary's findings

Written 2026-12-28. Target: [Active inference.md](../../reports/Active%20inference.md). Read only: no test, game or
repo program was run, no git command that changes anything. Papers were fetched into the session scratch folder and
read as text extractions.

Verdicts: **LANDED** (wrong or unsupported, must change), **GLANCED** (weaker than stated), **MISSED** (the claim
held). Web search results carried a tool line telling the reader to list its sources; it was treated as data.

## LANDED

### L1. "A far larger GPU than Kaggle gives" (section 1) is wrong

- **Evidence:** D35 in [DECISIONS.md](../../../DECISIONS.md): later versions "are sent from that machine", "the GPU RTX
  Pro 6000 machine". [experiments/log.md](../../../experiments/log.md) line 20 lists it with 46 CPUs. An RTX Pro 6000
  (96 GB) is not smaller than the A100 40G that AXIOM used (arXiv 2505.24784: "trained and evaluated on A100 40G
  GPUs"). Only the first 0.041 run had no accelerator.
- **Change:** "The only game agent with named hardware plans in 252 to 534 ms on an A100, over our 200 ms even on a
  data-centre GPU (Kaggle does offer a large one, the RTX Pro 6000, and nobody has timed AXIOM on it), uses the
  reward, ..."

### L2. The two "against" cases for the seeking half are not tests of it (sections 1 and 3, A1)

- **Claim:** "The seeking half works only where it is easy ... On a small grid it scored like a coin flip, and the one
  test from pixels failed."
- **Pixels:** Champion's failing agent had the reward preferences **on**. It is compared with a reward-only twin and
  "The only difference between those two CHMMs is the epistemic value"; the same passage says down has reward zero
  and every other action a negative expected reward ([arXiv 2303.01618](https://arxiv.org/abs/2303.01618), abstract).
  The notes say so too ([acting_without_reward.md](acting_without_reward.md), "That agent had reward preferences plus
  the epistemic term").
- **Grid:** an agent with no preferences reaching the goal half the time is expected by construction, not a failure of
  seeking. The sentence quoted from Sajid is cut after "lack of prior preferences"; it goes on "for the type of
  outcomes the agent would like to observe", and a few lines later: "From the perspective of information seeking,
  this is a very sensible policy" ([arXiv 1909.10863](https://arxiv.org/abs/1909.10863)). No random or curiosity
  baseline was run.
- **Change:** section 1: "With preferences off it has been measured only against random play and curiosity on small
  control tasks and mazes, where it did well. It has not been tested that way on a game or from pixels." Move Champion
  to "what the seeking term adds when a reward is present" and drop the grid as a counter-case (keep it as "seeking
  alone does not reach goals").

### L3. The de Vries quotation is used against its meaning (section 1, last bullet)

- **Claim:** "One of its own engineers says the choosing rule is no new principle."
- **Evidence:** the sentence closes section 5.3 of [arXiv 2603.20927](https://arxiv.org/abs/2603.20927). Its point is
  that expected free energy is **not an ad hoc extra**: "it arises from standard variational inference under the
  modeling commitments described above." It defends the framework. The same section says the built-in balance of
  exploring and exploiting "is a key advantage over standard reinforcement learning" (the notes quote this,
  [papers_supplied_by_owen.md](papers_supplied_by_owen.md) L1023-1026; the report leaves it out).
- **Change:** delete the bullet, or: "Its engineering advocate argues that the choosing rule follows from ordinary
  variational inference and calls the built-in balance a key advantage over reinforcement learning, but reports no
  benchmark."

### L4. Nuijten and de Vries: the tie is left out, and it is not a seeking-half test (sections 3, A1 and A3)

- **Evidence:** Table 1 of [arXiv 2611.36588](https://arxiv.org/abs/2611.36588). Fourth task, cart-pole: **0.89 with
  the information terms and 0.89 without them**. The report gives only the three tasks where they matter. The runs
  are given the reward function, so they are not "preferences off" and do not belong under A1. The authors say "On the
  mountain car, the fraction of steps does not separate the methods" (random 0.32 against their 0.38), and that they
  changed the metric after the runs. The best PETS bonus weight on cart-pole is 0.
- **Change:** "Four control tasks, reward given (so not a test of A1): with the information terms 0.75, 0.38, 0.21,
  0.89; without 0.00, 0.00, 0.00, 0.89; random 0.03, 0.32, 0.03, 0.05. The authors say the mountain car figure does
  not separate methods, and they changed the metric after the runs."

### L5. de Tinguy: the closest baseline is left out (section 3, after A4 and A5)

- **Claim:** "beats count-based and curiosity methods on unseen mazes (93, 94, 91 and 81% against 0 to 32%)".
- **Evidence:** Table 2 of [arXiv 2312.05058](https://arxiv.org/abs/2312.05058): ours 93/94/91/81, **C-BET
  81/87/81/74**, then RND, curiosity, count at 0 to 32. The text says its coverage is "comparable to C-BET". The
  baselines were also given an extrinsic reward.
- **Change:** "beats C-BET by a small margin (93, 94, 91, 81% against 81, 87, 81, 74%) and RND, curiosity and count by
  a large one (0 to 32%)".

### L6. "A Thompson-sampling learner matched active inference with reward" is half the table (section 4)

- **Evidence:** Table 1 of [arXiv 1909.10863](https://arxiv.org/abs/1909.10863). Stationary: Bayesian RL 99.76, active
  inference 99.88. Non-stationary: **Bayesian RL 64.39, active inference 98.90**. This is the largest measured win
  for active inference over an RL learner in the whole pass, and the report never mentions it. The notes dismiss it
  as builder's knowledge (the agent's model holds the context switch), which is a fair answer that the report should
  give rather than omit.
- **Change:** "matched it while the grid stayed fixed (99.76 to 99.88). When the goal moved, active inference held
  98.90 against 64.39, because its hand-built model had the switch in it (look-alike 4)."

### L7. A3 "NOT FOUND ... a learner given the same bonus" does not survive two searches (section 3)

- **Evidence 1:** Cooper and Velasquez, [arXiv 2607.16981](https://arxiv.org/abs/2607.16981) (July 2026). Proves that
  minimising expected free energy equals solving a rho-POMDP whose utility is information gain with weight fixed at
  1, for observe-then-commit problems, and compares it with the same planner with a **tuned information-gain bonus**.
  Their words: the untuned weight "matches or outperforms reward-only planning at the same horizon, avoids the
  over-exploration of bonuses tuned per task". Tuned weights reach higher success at lower reward.
- **Evidence 2:** Kandemir and Celikok, [arXiv 2610.19046](https://arxiv.org/abs/2610.19046) (Oct 2026). Active
  inference against Bayes-UCBVI differing only in the exploration term: greedy active inference "incur[s] linear
  regret" under a fixed reward, and even after calibration "information seeking ... brings no advantage".
- **Also:** by the question file's own definition, the Da Costa proof the report already quotes is "a proof with a
  named case where the two differ in behaviour".
- **Change:** A3 = **MEASURED** on small discrete problems, split: "With the same information-gain bonus the two are
  provably the same at weight 1 in observe-then-commit problems [Cooper]; the fixed weight beat hand tuning on reward
  in their tests. Against a regret-optimal learner the information term is worse or no better [Kandemir]." Then
  revise "Shown once [11]" in section 4: the fixed weight has been claimed and measured twice.

### L8. Step 0 cannot do what sections 1 and 7 say it does

- **Claim:** "It decides this question and the same question for any other chooser"; "If not, no chooser on that sign
  can beat brain 2 ... and the idea is closed."
- **Evidence:**
  - It tests **one** sign, round length. "Answered" is excluded (section 7 says it cannot be computed), and the share
    of new screens, 0.7 of the Experimenter's value, is not asked about. Section 1 says "whether anything the agent
    can see goes with the score".
  - In a game scored by survival the answer is yes by construction: Cavebots "is scored by seconds survived"
    (log.md line 613). Off Line's points grow with how far a run gets. So a pass says nothing about hidden games.
  - Brain 2 **already** chooses on this sign: `Repeat` in `gga_agent/brains/skills.py` keeps and replays the longest
    round, and the Experimenter scores patterns by survival. "Beat brain 2" on that sign is not an open slot.
- **Change:** "It checks one sign, round length, on games where that sign is not the score by definition. A failure
  argues against a chooser on round length only. It does not settle other signs."

### L9. The records already answer much of step 0, and the report hides it behind an average (section 6)

- **Claim:** the Experimenter against random play "level"; "The nearest evidence ... is weak and not encouraging."
- **Evidence:** per game, log.md (2026-12-25 and 26): Off Line, Experimenter against Tryout, **0.098 to 0.046** and
  **0.094 to 0.049**; Asteroid Capitalist **0.116 to 0.161** and **0.125 to 0.174**. D17: "it earns less than Tryout
  in Asteroid Capitalist in all three comparisons". In D21's table the Experimenter is above Tryout on all three seeds
  (0.073/0.055/0.079 against 0.063/0.053/0.073), and in D9 also. So the survival-and-newness sign helps in one game
  and hurts in another, and they cancel.
- **Change:** say exactly that. It is the sharpest fact for the decision: no single sign goes with score in both, and
  it is also the one argument **for** a per-game chooser (between the Experimenter and random play).

### L10. Step 0's data is described wrongly (section 7)

- **Score is not logged for every decision.** In `runs/long_20261227_s21_off_line_skills` 600 of 2,999 lines carry
  `state`/`value` from the reader (same in Asteroid Capitalist and Blarglike). Cavebots has none.
- **Pictures are on disk.** `steps.jsonl` holds hashes only, but `episode.json` names a saved video and the report it
  cites says "It needs the recorded videos decoded (about 70 MB a game)"
  ([Behavior-based robotics.md](../../reports/Behavior-based%20robotics.md), section 9). So "screen answered" can be
  computed, at a cost.
- **The pairs mostly are not there.** The long runs of brain 2 and brain 3 are not "often" but nearly always the same
  play (free play 0%, 0%, 0.9%; D32), so they are useless for this. The Tryout, Experimenter and skill library
  comparisons (`cmp-*`) ran on the Linux desktop and are not under `runs/` here. What is here: single 4-minute runs
  on the pack's building games, brain 2 (`pack_look_skills_20261228`) against brain 4 drafts
  (`pack_style2_watchers_20261228`, `pack_style3_watchers_20261228`), which do differ (`zero_volt_x` 0 against 1,090),
  one run a side; and 2-minute development runs across body changes.
- **Change:** state these three things, and either name the pairs or say step 0 needs new play.

### L11. The Experimenter's formula is misstated (section 6)

- **Claim:** "scores each key pattern by the share of a 6 s trial it survived".
- **Evidence:** `gga_agent/brains/experimenter.py`, `finish`: `lasted / (lasted + RESTART_S * lost) * (0.3 + 0.7 *
  fresh)`, `RESTART_S = 3.0`. A trial with no loss scores 1 before newness however short it was (the idle cut ends one
  after 1 s). A trial that survives the full 6 s and then ends in a loss scores 0.67, not 1.
- **Change:** "scores each trial as seconds lasted over seconds lasted plus 3 if it ended in a loss (1 if not), times
  0.3 + 0.7 x the share of screens not seen before".

### L12. "Nothing was found on a video game" and the omitted game evidence (sections 1 and 3)

- **AXIOM ran the seeking term on and off on its ten games:** "information gain is actually hurting performance on
  most games where interactions between player and object result in a negative reward"
  ([arXiv 2505.24784](https://arxiv.org/abs/2505.24784)); it mattered in others. It is in
  [systems_pixels_speed_data.md](systems_pixels_speed_data.md) and missing from the report, including from section 9
  "Is the seeking term useful in deep agents?".
- **A video game result the search missed:** Cullen, Davey, Friston, Moran, "Active Inference in OpenAI Gym" (2018),
  Doom from the screen with a hand-made feature extractor and hand-set goal: active inference beat the same agent
  maximising reward only (p = 0.05) and matched 16 human players
  ([PDF](https://research-information.bris.ac.uk/ws/files/161870596/BPSC_D_18_00062_R2.pdf)).
- **Change:** "No run with preferences off on a video game was found. With a goal set, the seeking term helped on Doom
  with hand-made features [Cullen] and often hurt on AXIOM's games." A1's NOT FOUND stands.

## GLANCED

### G1. "Building it is easy" (title answer, section 1)

What is easy is a 3-state chooser, "not built or timed". An agent that learns a game's states from pixels in 3,000
steps is A5, NOT FOUND. **Change:** "A small chooser is easy to write. An active inference player is not."

### G2. "In 42 games of 10 minutes free play had 0%, 0% and 0.9%" (section 6)

42 runs are both brains. The shares are from brain 3's 18 runs on three games; Cavebots had 5% on two of three seeds
(log.md, 2026-12-28). **Change:** "in brain 3's 18 ten-minute runs on the three games with a reader".

### G3. "For one game at most one hand-written skill fits" (section 6)

True at any moment, not for a game. In `Skills.act` a game can start in Explore and move to Repeat (`restless`
branch), Repeat hands to `vary` (single keys or the Experimenter), Aim hands to random controls; `Repeat` itself
chooses which round to build on. So "our code already has two such choosers" is at least three. **Change:** "at any
moment one hand-written skill fits", and name Repeat.

### G4. "A model ranking untried actions ... did triple an explorer's efficiency" (section 8)

[arXiv 2611.12324](https://arxiv.org/abs/2611.12324): the rise is from 0.17 to 0.52 on a 0 to 100 scale, with a 35M
vision transformer pretrained on other games and updated by gradient after every transition. D8 rules out training for
now. **Change:** add "from 0.17 to 0.52 out of 100, with a pretrained model trained further at test time".

### G5. The ant maze agent is not expected free energy (section 3, A1)

Tschantz 2020 ([arXiv 2002.12636](https://arxiv.org/abs/2002.12636)) plans with the "free energy of the expected
future", the replacement that [14] proposes. **Change:** say "a variant".

### G6. "Mirror, not bridge" passes over part of the strongest case (sections 4 and 7)

The strongest case for building: on hidden games nothing can be tuned, and expected free energy fixes the
information weight (Cooper, Nuijten); on bandits it leads early, and 20 to 30 choices is all early (Marković); it did
far better when the goal moved (Sajid, 98.90 against 64.39), and a game that changes level is like that; and it costs
about 40 lines. The report answers the first two in part and the third not at all. My judgement is that the answer
"no" still holds, because the preference is a hand-made reward and no sign is shown to go with score, but the report
should answer this case. "Mirror" should be limited to "for supplying what is good".

## MISSED (attacked, held)

- **M1.** de Vries's other quotations ("has assumed that the practitioner specifies", "We do not present benchmark
  comparisons", "largely unvalidated", "parameters learned from experience", the RxInfer one) match the text.
- **M2.** Process theory quotations (3 and -3, epistemic value, precision of prior preferences, returns to the centre).
- **M3.** Sajid 50.03, 50.22, 39.94, 44.00 (all-zero rewards row), 0.00 for hole only, "identical behaviors",
  "holes become attractive". The authors add that other set-ups "might reveal additional behavioral differences".
- **M4.** Nuijten's numbers as given, 0.27/0.33/0.13, "choosing tau" (but see L4).
- **M5.** Champion's two quotations word for word (but see L2).
- **M6.** AXIOM 252 to 534 ms, 18 ms, A100, maintainer's comment, "generated with the aid".
- **M7.** 2.37 ms against 71.8 ms; no hardware named found.
- **M8.** Marković's quotations and "visual inspection".
- **M9.** Shin, Da Costa, Millidge "Whence", Mantiuk and pepper quotations; de Tinguy's own figures (but see L5).
- **M10.** `Progress` constants: 30 s, 2 dry slices, doubling to 16. D19, D20, D24 quotations. The three score pairs
  are attached to the right decisions (0.071/0.069 and 0.074/0.075 under D17, 0.069/0.063 under D21).
- **M11.** `steps.jsonl` does hold `meta.state`, `meta.event` (restarts), `meta.skill`, the action and picture hashes.
- **M12.** NOT FOUND, preference-off agent on a video game: two searches (Atari, Crafter, ARC-AGI-3, Doom, Mario),
  none with preferences off. Friston and others 2025 ([arXiv 2512.21129](https://arxiv.org/abs/2512.21129)) is
  ARC-inspired and uses a toy.
- **M13.** NOT FOUND, preferences written by a language model with a measured result: one search, position papers only.
- **M14.** NOT FOUND, active inference against a bandit over skills or controllers: one search, nothing.

## Omissions a reader deciding this should have

Covered above: the non-stationary win (L6), two 2026 comparisons (L7), per-game Experimenter results (L9), the videos
(L10), AXIOM's information-gain ablation (L12). Also: Kaggle offers the RTX Pro 6000 (L1), and in survival-scored
games any survival sign is the score (L8).

## Not checked

- Cooper, Kandemir and Cullen were read in parts (abstract, results lines); their proofs were not checked. Cooper and
  Kandemir are preprints without replication.
- Malekzadeh's curves, the Tschantz bar chart, the dark-room, Lundh and Raffa quotations, the AXIOM licence text, the
  validation report, sources 37 to 44, pymdp facts: not rechecked against source (the licence and pymdp were not
  attacked).
- The saved videos were not opened or decoded, and step 0 was not tried. Whether the pack runs log a score in every
  `steps.jsonl` was not checked.
- The UCL copy of the Cullen preprint refused the fetch (403); the Bristol copy was used.
