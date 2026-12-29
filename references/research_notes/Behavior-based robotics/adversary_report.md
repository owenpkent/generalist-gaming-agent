# Behavior-based robotics: the attack on the report

Written 2026-12-28 by a separate helper told to find what is wrong with
[the report](../../reports/Behavior-based%20robotics.md). "MISSED" means a claim survived this attack. It does not
mean the claim is correct.

## Scope and method

- Read: the question and method file, the report, the four notes files (by search, not in full), the agent's code in
  `gga_agent/` (read only), parts of `DECISIONS.md`, `experiments/log.md`, and the records under `runs/`.
- Figures were fetched again as PDFs or raw text with `curl` into a scratch folder outside the repo and read with
  `pdftotext` or as page images. Where only the surveyor's own URL or publisher was available, this is said.
- No agent code, test or game was run. No git command. The only programs run were throwaway lines that counted
  fields in existing `steps.jsonl` files.
- Result: 11 LANDED, 11 GLANCED, 5 MISSED (the MISSED rows group many single checks).

## Attacks, in order of severity

### L1. "No source tests whether that sign goes with the score" (section 8). LANDED, HIGH

- **Did:** searched for measured links between reward-free signals (curiosity, empowerment, novelty, "my action
  changed something") and game score.
- **Found:** it has been tested for close relatives of the sign, with known failures.
  - Matusch, Ba, Hafner, "Evaluating Agents without Rewards" ([arXiv 2012.11538](https://arxiv.org/pdf/2012.11538)),
    3 Atari games and Minecraft. Correlation with task reward: input entropy R=0.54, information gain R=0.49,
    empowerment (the agent's influence over what it sees) R=0.41. Per environment it is "weaker in Seaquest
    (0.22<=R<=0.61) and Montezuma (0.00<=R<=0.19)". And: "In Breakout, where almost all actions move the paddle and
    thus influence the input, the random agent achieves the highest empowerment." That is exactly the failure section
    8 fears.
  - Burda and others, [arXiv 1808.04355](https://arxiv.org/pdf/1808.04355): "a high degree of alignment between the
    intrinsic curiosity objective and the hand-designed extrinsic rewards of many game environments", but "sometimes
    a curious agent can even do worse than random agent! This happens when the extrinsic reward has little
    correlation with the agent's exploration" (Atlantis, IceHockey). Section 5 there shows the noisy-TV failure.
  - The repo already holds a related result: `DECISIONS.md` D19, "Turned down: one general test, 'does the screen
    change more after my input than without it?'. The recorded runs show no difference between the two."
  - The repo's own Predictive coding report already cites Burda (its reference 23).
- **Not found:** nobody measured the exact statistic (share of a skill's actions the screen answered) against score.
- **Fix:** replace the sentence with: "Related signals have been tested. Across four games, empowerment correlated
  0.41 with task reward, near zero in one, and random play scored highest on it in Breakout (Matusch and others);
  curiosity tracks score in many Atari games and does worse than random in some (Burda and others); D19 found no
  difference for a whole-screen version in our records. The per-skill share itself is untested." Lower the hopes for
  mechanisms 2 and 6 accordingly.

### L2. "'Try what you have not tried' as the one method measured on games its builder had not seen" (section 5, also section 4 C2). LANDED, HIGH

- **Did:** read [arXiv 2512.24156](https://arxiv.org/pdf/2512.24156), Figure 1 and the Results text (page 4).
- **Found:** two errors.
  - The paper's own ablation says trying untried actions is not what worked. Private games at 4,000 actions: random 6,
    plus frame segmentation 7, plus "Prioritize New Actions" **6**, plus graph exploration 10. "When, in each state,
    untested actions are favored without full state-graph exploration, performance slightly decreases on as66, and
    the method is able to solve only 4 levels." The gain is the stored graph of states with a path to the frontier,
    which the authors say "assumes deterministic, fully observable environments and would fail under stochasticity or
    partial observability."
  - It is not the only method measured on those games. The surveyor's own notes
    (`reactive_systems_in_video_games.md`, ARC-AGI-3) give StochasticGoose, which learns which actions change the
    frame, 12.58% and first place, and a state-graph entry 6.71%; the hand explorer placed third by levels. The
    report drops both. (These two figures were not re-fetched from the ARC paper; a search result repeats them.)
- **Fix:** "On held-back games, the best measured entry learned which actions change the screen (first place in the
  preview). A hand-written explorer came third; its gain over random came from keeping a graph of states, which needs
  a deterministic game that waits. Favouring untried actions alone did no better than random." Change mechanism 8 and
  the C2 answer to match, and name StochasticGoose under C5 and section 8.

### L3. Mechanism 3, "advice carries the moment it was read, and expires", listed as one of "the three to look at first" (section 6). LANDED, HIGH

- **Did:** read `brains/thinker.py` and `brains/watchers.py`, which the report says were "not checked".
- **Found:** there is little or nothing for it to cure, and part of it would do harm.
  - Brain 4 (`watchers.py`) asks the model once a game about the **controls text**, with no picture (`study`,
    `chat(None, BRIEF, ...)`). The answer is tied to the game number (`if nth == self.nth`). A controls text does not
    go stale on a restart or a change of screen. Expiring it there would throw away added keys every round.
  - Brain 3 (`thinker.py`) holds no advice. The model returns a score number. Answers from another game are dropped
    (`if game != self.game: return`). What is true: an answer carries no time (`self.done.append(text)`), may be up to
    `ANSWER_S = 20` s old, and a restart does not clear `model.done` or `progress.reads`. `Progress` takes the middle
    of three reads, counts a rise only if it holds, and ignores falls, so the exposure is one late number around a
    restart.
- **Fix:** remove mechanism 3 from the top three. State: "Checked. Brain 4's answer is about text and cannot go
  stale. Brain 3's score reads are not stamped or cleared on a restart; a minor point." Drop the matching open
  question in section 10.

### L4. "Mostly decided once a game"; "Nothing competes each tick, so it cannot dither"; "the choice is made once" (sections 3, 6 row 5, 9.1). LANDED, HIGH

- **Did:** read `skills.py` `Skills.act`, `thinker.py`, `watchers.py`, and counted `meta.skill` changes in the
  existing `runs/long_20261227_s2*` records (10-minute games).
- **Found:** only the branch (watch, explore, aim, repeat) is chosen rarely. Within it the skill changes per decision
  or per round: aim or random in `act` whenever Aim returns None; repeat, experiment or vary within a round. Brain 4's
  `Reach.act` draws aim, hover or drag **at random on every decision**. Brain 3 switches between the library and free
  play on 30 s slices. Measured label switches per game: Asteroid Capitalist 5 to 13, Blarglike 2 to 4, Off Line 76
  to 98, Cavebots 113 to 168.
  - Brain 3 already has mechanisms 2 and 5: `Progress` takes control from a library pick that earns nothing, gives it
    back later, backs off (`PATIENCE_MOST`), and uses a different bar to return (`MATCH`). The report says mechanism 5
    is "Not present now" and mechanism 2 "Likely open".
- **Fix:** "The branch is chosen rarely; within it the fallback takes single decisions or rounds, up to 168 changes in
  a 10-minute game. Brain 4 draws its mouse move at random each decision. Brain 3 already takes a turn away from a
  pick that earns nothing and gives it back." Withdraw prediction 9.1, which the records already contradict for at
  least two games.

### L5. "The builders of the humanoid Cog report 'incoherence and interference among the subsystems'" (C3), and "interference between parts that share state. These were observed" (section 5). LANDED, HIGH

- **Did:** fetched [the Cog chapter](https://people.csail.mit.edu/brooks/papers/CMAA-group.pdf) and read the sentence.
- **Found:** it is a prediction, not a report. "**If** all of these systems were active at once, competition for
  actuators and unintended couplings through the world **would** result in incoherence and interference among the
  subsystems." The fragment was cut from its condition.
  - Also under "observed": stale advice rests on Gat's design argument ("the world may change during the planning
    process"), not on an observed failure; interference otherwise rests on Hartley and Pipitone as told by Gat.
- **Fix:** "Cog's builders expected that running all subsystems at once would produce incoherence and interference;
  they had not yet demonstrated coherent behaviour." In section 5 separate observed faults (endless retry, the stuck
  recovery state, Mataric's thrashing) from argued ones (stale plans, interference).

### L6. "Read against our code, at least two of these faults are open in the agent" (section 1). LANDED, MED

- **Did:** compared with section 6, section 9.2, the body's code and the repo's records.
- **Found:**
  - The "two" are one fault family (holding on with no effect) in rows 1 and 2, one of them only "Likely". Section 6
    itself marks row 3 "Not checked" and row 4 "Mostly covered".
  - Section 9.2 says that if no run shows it, "mechanisms 1 and 2 cure a fault we do not have". The answer cannot
    assert what section 9 sets out to test. The report applied "a reading, not a test" to its table but not to its
    headline.
  - The body already bounds the still-screen case (`STILL_S`, probe, restart), which the report does not say.
  - The finding is not new and the report does not say so: `experiments/log.md` (review of 2026-12-26, findings 1, 4
    and 6) records that Explore can hold a standing game (seen in a made-up game), Repeat is never dropped for lack of
    progress, and Aim is never dropped (from reading only). `DECISIONS.md` D24 lists "skills that end with a reason"
    as worth taking later. So mechanism 1 is not something this search imported.
  - Section 9.2 looks only at the four sample games, which were used while building. No fault there does not show no
    fault in unseen games, so "they are dropped" does not follow.
- **Fix:** "One fault is open by our own earlier review: skills are not dropped for lack of effect (log, 2026-12-26;
  D24). Whether it costs anything is unmeasured." Cite those, and do not drop mechanism 1 on sample games alone.

### L7. "`ended()` does for the three read" (section 3, supervising layer; also row 4 "Mostly covered in ended()"). LANDED, MED

- **Did:** read `Skills.ended` in `skills.py`.
- **Found:** it resets `explore` (key, called, board), `calm_at`, `repeat`, `base` and `wild`. It does **not** touch
  `self.aim`: `old`, `target`, `since`, `keys`, `first` and `varied` survive a restart. Aim is one of the three skills.
  (`old` and `target` age out after 0.7 and 0.8 s; `first` and `varied` last the whole game.) `ended()` is also not
  called for a harness reload (`start_opening(obs, "reloaded")`).
- **Fix:** "`ended()` resets Explore, Repeat and the fallback, not Aim; Aim's target ages out in under a second, its
  `varied` measure does not."

### L8. "Not ruled out: that a smaller, faster model alone would do as well. No study compared that." and "The gain credited is that something cheap keeps acting while the model thinks." (C7). LANDED, MED

- **Did:** downloaded both papers, [ViCoR](https://arxiv.org/pdf/2611.18723) and
  [AutoPILOT](https://arxiv.org/pdf/2611.28202).
- **Found:** both sentences are wrong.
  - ViCoR Table 6(b), 4 games x 5 seeds x 5 episodes: "Periodic Fast-VLM Poll 42.3+-6.0" progress against "ViCoR
    (Event-Triggered) 58.8+-4.5"; direct rule execution 48.0. The paper also runs AgileThinker, "periodic fast-model
    polling", as a baseline: 21.0% success on hostile games against ViCoR's 22.0%.
  - AutoPILOT: "AutoPILOT leads even with the clock paused (73.1% vs. 56.1%), because one model call can execute a
    whole plan." "latency explains only part of the gap. The rest comes from executing a whole plan per model call."
- **Fix:** "One study compared a fast model polled on a timer (42.3 against 58.8 on four games). AutoPILOT credits
  only part of its gain to acting during thought; it beats its baseline by 17 points with the clock paused."

### L9. Section 9: "From records we have, with no new runs. `steps.jsonl` carries the skill behind every action." LANDED, MED

- **Did:** opened `runs/long_20261227_s21_blarglike_thinker/.../steps.jsonl` and counted fields across the long runs.
- **Found:**
  - Not every action has a skill: opening and probe lines have none (17 to 276 of about 2,999 lines a game).
  - There is no field for "the screen changed". The file holds only image hashes. The agent's own test (40 x 25 cells,
    more than 6 grey levels) must be recomputed from the `video/*.webm` (about 70 MB a game) or from a new run with
    `FRAMES=1`. So measurements 9.2 and 9.3 are not available from `steps.jsonl`.
  - Cavebots has no score in any line (no reader). Blarglike's score takes 3 to 5 values in a game, too few for a
    correlation. Brain 2 and brain 3 runs on one seed are often identical, so they are not independent points.
    Score against answered share "across runs" would have about five runs per game on two usable games.
- **Fix:** say that screen change needs decoding the videos, that lines without a skill are the body's, name the games
  usable for 9.3, and fix the statistic and the rule before looking.

### L10. "The version with the planner did worse under time pressure and better on two side tasks [15]." (C4). LANDED, MED

- **Did:** fetched [Blythe and Reilly](https://cdn.aaai.org/Symposia/Fall/1993/FS-93-03/FS93-03-001.pdf) (same URL as
  the surveyor) and read the text.
- **Found:** the authors disown the side-task gain: it "is either a matter of a limited data set (10 runs for each
  robot-environment pair) or a product of the logistics of this domain and not attributable to our architecture."
  The surveyor's notes carry this sentence; the report dropped it. Cleaning was "almost as well" at 10% and only
  "slightly better" at 5%.
- **Fix:** add the authors' sentence, or drop "better on two side tasks".

### L11. "by tests such as 'anything with an edge is not floor'" (C6). LANDED, LOW

- **Did:** fetched [the Polly paper](https://aaai.org/Papers/AAAI/1993/AAAI93-123.pdf) and searched it.
- **Found:** the words are not there. The paper says it can use "any operator which responds to the presence of
  texture. Polly presently uses a simple edge detector". The quoted phrase is the surveyor's own summary in a notes
  table. The method file says a quotation is word for word.
- **Fix:** remove the quotation marks.

### G1. "No scheme beats good priority rules with persistence" (section 1, C1). GLANCED, MED

- **Found** in [Bryson](https://www.joannajbryson.org/s/hierarchy-and-sequence-vs-full-parallelism-in-action-selection.pdf):
  overall F=1.36, not significant; per world her rules won three significantly, and the voting hierarchy won world 3
  significantly (13.38 against 11.23, F=-6.58). Her agent was also tuned on six thresholds over thousands of trials, a
  control the report applies to others and not to the source behind its own reading. Persistence was not ablated there
  (the notes say "no ablation of habituation or sequences"); it rests on Girard and Blumberg. "Never on games" is not
  established: the notes say of utility AI "no source fetched. NOT established."
- **Fix:** "In one study of one simulated world family, neither a tuned priority plan nor a voting hierarchy won
  overall. No game comparison was found; utility AI was not searched."

### G2. GVGAI "The builder knew the game? Probably: the games were public" (C2). GLANCED, LOW

- **Found:** settled. [Book chapter 5](https://raw.githubusercontent.com/GAIGResearch/gvgaibook/master/PDF/chapters/ch05.pdf):
  "The set of 10 games used in this learning competition is the training set 1 of the 2017 GVGAI Single-Player
  Planning Competition", a set the framework ships. Levels 4 and 5 were private. The "points" are ranking points, not
  game score. Entrants got the game state and score, not the screen.
- **Fix:** "Yes, the games were public; the two test levels were not. Ranking points; agents received state and score."
  Worth adding: on the training levels the winner ranked sixth of six and random second.

### G3. ARC-AGI-3 "10 levels at 4,000 actions, random 6, a language-model entry 5" on held-back games (C2). GLANCED, MED

- **Found:** the numbers are right. But they are the authors' re-runs after the official entry, which had a reset bug;
  the paper names the private games and reports each one, so the fix was made with them visible. 7 of the 10 are on one
  game, as66, where random already gets 5. The language-model figure is a single run.
- **Fix:** add "re-run after a bug fix; 7 of the 10 on one game".

### G4. C7 table and "In all three the fast layer is written by the model". GLANCED, MED

- **Found:** all the numbers match the papers (see checks). But ViCoR's "without 40.1" is the other harness (VISTA);
  ViCoR's own ablation of the reflex model is 40.9 and keeps the detectors. The entrant's repository
  ([README](https://raw.githubusercontent.com/LeowBrandon/Generalist-Gaming-Agent/main/README.md)) has a hand-written
  fast tier too (`reactive_policy.py`, "Tier-0 generalist CV reflex, menu navigator & controller templates"), so "in
  all three" is not right as worded, and the 0.787 row is "w/o Verified 5 Hz Controllers". AutoPILOT built its own 120
  games but says none of GameWorld's 34 are among them.
- **Fix:** label ViCoR's baseline; say the third mixes hand-written and model-written code; treat it as anecdotal.

### G5. Mataric: "reward for the goal alone, at most a third ... With hand-made 'progress estimators', at least two thirds" (C5). GLANCED, MED

- **Found** (thesis Table 8.3): three arms, not two. Goal reward only, "at most 1/3"; subgoal rewards without progress
  estimators, "at least 1/2"; subgoal rewards **plus** estimators, "at least 2/3". The sentence credits the estimators
  with a gain that is partly from the subgoal rewards. The same control the report uses against the modular learner
  applies here.
- **Fix:** give the middle arm.

### G6. "Brain 2 against random play (Tryout) on the reserved half of the practice pack" (section 10). GLANCED, MED

- **Found:** allowed by `AGENTS.md` only as a comparison, with prediction and rule written first and new seeds, which
  the report does not say. It would also play the five games before the brain 4 against brain 2 comparison that
  `experiments/log.md` wrote "before any of the five games has been played here" and that Owen chose not to run yet.
  Five downloaded games are a weak sense of "unseen".
- **Fix:** say this spends the reserved half and is Owen's call; give the rules it must follow.

### G7. Mechanism 4, "Not checked for a switch in mid-game". GLANCED, LOW

- **Found:** checked here. Aim's program ends with key and button held (one 400 ms step, no release), and the
  Experimenter's "hold" likewise. A following `skip` (Explore waiting, watch) leaves them down. Only `watchers.py`
  handles it, for its own restart of the library (`let_go`). Explore and Repeat paths were read, not run.
- **Fix:** "Not covered in general; handled in one case."

### G8. Section 1 wording: "The field's builders kept meeting the same few faults", "Each has a cure that costs a day or less", "random play has matched or beaten named methods in the first minutes". GLANCED, LOW

- **Found:** the stuck recovery state is one incident in one collision. No source gives any cost; "a day or less" is
  the author's guess. ARC's 4,000 actions are not "first minutes", and GVGAI's five minutes were training time.
- **Fix:** mark the cost as a guess; "in two settings"; "within a small budget".

### G9. C4 as a whole: "One comparison with and without the slow layer, in simulation". GLANCED, MED

- **Found:** the repo has its own: brain 3 against brain 2, the same play with and without the slow layer, 42 games,
  no difference in score (`PLAN.md`, D32). The report's answer omits it. The row "certain behaviors are active
  unnecessarily long" is about thrashing under one learning condition in Mataric's table of rewards, not about a slow
  layer joining fast ones.
- **Fix:** add our own result to C4; move or drop the Mataric row.

### G10. "Rule-based bots' median score about three times the learned bots'" (C2). GLANCED, LOW

- **Found:** [PMLR version](https://proceedings.mlr.press/v176/hambro22a/hambro22a.pdf): "the best symbolic bot's median
  score was nearly threefold that of the neural bot's". Best against best, not the two groups; the best neural entry
  was itself a hybrid.
- **Fix:** "The best symbolic bot's median was nearly three times the best neural one's."

### G11. "Papers from 2026 were seen through summaries ... no conclusion rests on them alone" (section 13). GLANCED, LOW

- **Found:** the whole C7 answer rests only on them. Both main papers exist as described and their headline rows were
  read here from the PDFs, so the fix is to say that, not to withdraw the numbers.

### M1. "No reactive or rule-based player has been measured on unseen games in real time against random play". MISSED

- Searched: GVGAI planning and learning tracks, zero-shot heuristic agents, Procgen and browser-game baselines.
- Nearest: GVGAI 2017 learning had one greedy heuristic (YOLOBOT, 112 points against random's 178), on private levels
  of public games, from state and not the screen. Kaggle contests with rule-based winners are one game on new maps.
- It survives only for "unseen games, from the screen, in real time". Not searched: Obstacle Tower, Animal-AI entries
  in detail, the Kaggle forum.

### M2. "No ablation of a hand-written reflex layer under a model on unseen games". MISSED

- One search in other words found ViCoR and unrelated harness papers. None fits. The nearest is the entrant in G4.

### M3. "No study measures old behaviours getting worse as new ones are added". MISSED

- One search found complaints and design arguments, no count of old behaviours degrading against behaviours added.

### M4. Quotations and numbers. MISSED (see "Checks that passed")

### M5. Code statements: Aim has no effect test; Explore gives way on restless keys; Repeat is dropped on stray screens; `steps.jsonl` records `meta.skill` for brain decisions; skills.py lines 345 to 402. MISSED

- One note: Explore gives way only when the screen will not rest, not when keys do nothing.

## Checks that passed

"Other route" says how independent the second look was.

| Claim | Seen | Other route |
|---|---|---|
| Tyrrell 8.31, 6.23, 6.11, 2.71, 0.25 | All five in the thesis text | No, same ERA PDF; a search found no second source. 8.31 is the third, re-tuned version |
| Bryson three of four worlds, not significant; "outperforms" | Table and F=1.36; abstract | Yes, author's own site |
| NetHack "nearly threefold" | Text | Yes, PMLR instead of arXiv |
| Mario 11, 40, 8, 3 of 40 | Table | No, same URL |
| GVGAI 184, 178, others below | Table 3 | Yes, book chapter from GitHub raw |
| ARC 10, 6, 5 at 4,000 | Figure 1 and text | Yes, a later arXiv PDF than the v1 cited |
| Sonja "no experiments", game stopped for advice, "Half the central system code" | DTIC text | No, same archive.org text |
| Pengi "plays Pengo badly", "looks at the screen" | Paper | Same publisher, other host |
| Gat "limits of what could be achieved", "fail cognizantly", "may change during the planning process" | Paper | Yes, flownet.com |
| Firby "such a loop could continue indefinitely" | Paper | Same publisher, other host |
| Fletcher "deleted after approximately 2 s...", "escalated state of blockage recovery" | Paper | Yes, a second MIT author's copy |
| Maes and Brooks 10 min, 1 min 45 s, two sensor kinds | Paper | Same publisher, other host |
| Mataric 15 minutes, 20 trials, 1/3 and 2/3 | Thesis (see G5) | No, same mirror |
| Polly 64 x 48, 66 ms | Paper | Same publisher, other host |
| Duchon 70% chases, 40% escapes | Paper ("escapes stopped soon after the target stopped"), no trial count | Partly, another eScholarship file |
| Crabbe -4.07% forces, +1.12% optimal, 50,000 cases | Tables 1 and 2 | No, same URL |
| Genghis 57 machines, "strictly additive" | Page images | No, same URL |
| AutoPILOT exists; 68.6, 64.7, 67.5, 45.8, VISTA 38.3; 120 games | Table 4 of the PDF | Yes, PDF instead of HTML, plus search |
| ViCoR exists; 45.6 against 40.1; 5 continual episodes | Tables 1 and 6 of the PDF | Yes, PDF instead of HTML, plus search |

## Summary

| # | Severity | Claim | Verdict |
|---|---|---|---|
| L1 | HIGH | No source tests the screen-answered sign against score | LANDED |
| L2 | HIGH | "Try what you have not tried" is the one method measured on unseen games | LANDED |
| L3 | HIGH | Stale advice is one of the three things to fix first | LANDED |
| L4 | HIGH | Skill chosen once; nothing competes; few switches | LANDED |
| L5 | HIGH | Cog reported interference; interference was observed | LANDED |
| L6 | MED | At least two faults are open in the agent | LANDED |
| L7 | MED | `ended()` clears all three skills | LANDED |
| L8 | MED | No study compared a fast model; gain is acting while thinking | LANDED |
| L9 | MED | Section 9 can be measured from `steps.jsonl` | LANDED |
| L10 | MED | Planner better on two side tasks | LANDED |
| L11 | LOW | Polly quotation | LANDED |
| G1 | MED | No scheme beats priority rules | GLANCED |
| G3 | MED | ARC held-back numbers without caveats | GLANCED |
| G4 | MED | Fast layer model-written in all three; "without" columns | GLANCED |
| G5 | MED | Mataric one third against two thirds | GLANCED |
| G6 | MED | Spend the reserved games on brain 2 against Tryout | GLANCED |
| G9 | MED | C4 omits our own with-and-without result | GLANCED |
| G2 | LOW | GVGAI games "probably" public | GLANCED |
| G7 | LOW | Held keys "not checked" | GLANCED |
| G8 | LOW | Wording of section 1 | GLANCED |
| G10 | LOW | NetHack "about three times" | GLANCED |
| G11 | LOW | No conclusion rests on 2026 summaries | GLANCED |
| M1 | | No rule-based player on unseen games in real time | MISSED |
| M2 | | No hand-written reflex ablation on unseen games | MISSED |
| M3 | | No study of old behaviours degrading | MISSED |
| M4 | | Quotations and numbers in the table above | MISSED |
| M5 | | The other code statements | MISSED |

## Not checked

- The report's sources 3 (Girard) and 24 (Blumberg), Herbert's "over 40 behaviours" (a summary only in the notes) and
  "over 100 pick-ups", Ballard, Horswill 1995, Pepels and Winands, the Agre thesis, the Mario and Pac-Man history
  beyond the rows above.
- Whether any run shows a skill holding with no effect (no video was decoded).
- StochasticGoose's figures from the ARC paper itself.

## Search and fetch log

**Downloaded and read (worked):** arXiv PDFs 2611.28202, 2611.18723, 2512.24156, 1802.10363, 1808.04355, 2012.11538;
PMLR hambro22a; flownet.com/gat/papers/tla.pdf; joannajbryson.org (Bryson); era.ed.ac.uk (Tyrrell); GVGAI book ch05
(GitHub raw) and ch06; julian.togelius.com (Mario); aaai.org AAAI87-036, AAAI90-119, AAAI93-123; cdn.aaai.org
AAAI87-048 and FS93-03-001; archive.org Sonja text; people.csail.mit.edu AIM-1091, elephants, CMAA-group,
lukesf/fletcherJFR08; usna.edu (Crabbe); ftp.mirrorservice.org (Mataric); escholarship.org noSplash file (Duchon, by
WebFetch, then `pdftotext`); LeowBrandon README (raw); github.com/DriesSmit/ARC3-solution (WebFetch: no results or
random baseline on the page).

**Failed:** arXiv 2512.24156v2 (404); cs.bath.ac.uk Bryson and Tyrrell (404); dspace.mit.edu direct PDFs for Maes,
Fletcher, Genghis, Mataric, Bryson's thesis (404 or 405); april.eecs.umich.edu (404; second URL too large for
WebFetch); people.csail.mit.edu/seth Fletcher (HTML, not the paper); cornell.edu guess (404);
people.csail.mit.edu/maja (403); escholarship.org direct Duchon PDF (403); robotics.stanford.edu (certificate);
GVGAI book ch10 (404).

**Searches:** AutoPILOT title; ViCoR title; GVGAI learning 2017 games; Burda curiosity and score; GVGAI planning
hidden sets; action-effect and intrinsic signals against score; ARC frame-change against random; Tyrrell figures;
Bryson claims; Skynet phrase; Mataric figures; Duchon figures (twice); Fletcher phrase; arbitration comparisons in
games; heuristic agents on unseen games; behaviours degrading as added; reflex-layer ablations. Searches for the
exact Tyrrell, Bryson, Skynet, Mataric and Duchon phrases found no second source.
