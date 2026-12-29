# Active inference: it names the missing step and does not fill it

Searched 2026-12-28, after Owen asked to "research feasibility of active inference" and supplied four papers.

> **Status.** Three helpers searched the open web, each on a part of the question. A fourth read Owen's four papers
> from the first line to the last. The question, seven clauses and four look-alikes were fixed before the search
> ([00_question_and_clauses.md](../research_notes/Active%20inference/00_question_and_clauses.md)). A fifth helper then
> attacked the first draft (section 10: 12 attacks landed, 6 glanced, 14 missed; all are corrected here). Nothing was
> downloaded into the repo, nothing was run, no game was played. Good for: deciding whether to build on active
> inference (no). Not good for: any claim about how an active inference agent would play our games, since nobody has
> published that and we have not tried. The method is the one written down for the
> [behavior-based robotics pass](../research_notes/Behavior-based%20robotics/00_question_and_method.md).

## 1. The question and the answer

**Question.** Does active inference give this agent a way to choose what to do without the score, that is measured to
work better than plain stand-ins, and that one developer could build and test before 2027-03-01?

**Answer. No. A small chooser in its form is easy to write. An active inference player is not, and neither is shown
to add anything for us.**

- **It does not supply the missing step.** The framework chooses actions by what the agent "prefers to see" plus what
  it would learn. In every working system found, the preferences were typed in by the builder, or were the reward, a
  goal picture or expert demonstrations (section 5). The sources of preference that are open to us have no measured
  success, and two have measured failures.
- **The seeking half is measured only on small tasks.** With preferences off it did well against random play and
  against curiosity on small control tasks and mazes. It has not been tested that way on a game or from pixels.
  Seeking alone does not reach goals: once nothing is left to learn, it stops.
- **No system plays from the screen at our speed.** The only game agent with named hardware plans in 252 to 534 ms
  on an A100, over our 200 ms even on a data-centre GPU. Kaggle does offer a large one (the RTX Pro 6000, D35), and
  nobody has timed that agent on it. It uses the reward, and was tested only on games its authors made.
- **As a small chooser over our skills, a plain rule is expected to do as well,** and our code already has three such
  choosers (section 6). Nothing measured covers a choice as small as ours.
- **Its advocates do not claim a measured gain.** The engineering paper Owen supplied argues that the choosing rule
  follows from ordinary inference and that its built-in balance of exploring and exploiting is "a key advantage over
  standard reinforcement learning", and says of itself: "We do not present benchmark comparisons with existing
  methods" [2].

**What follows for the work:** nothing to build now. If a chooser is wanted later, the order is: first a sign that
goes with the score, then a plain bandit on it, then the active inference form only if it chooses differently
(section 7). Our own records already say that the one sign tried so far helps in one game and hurts in another.

## 2. What active inference says, in plain words

- An agent holds a model of how what it sees comes about. It does two things with it: it updates its beliefs from
  what it sees, and it picks actions.
- It picks the action with the lowest **expected free energy**. That number has two parts [1, 5]:
  - **what it prefers:** how close the predicted observations are to the ones the agent "expects" to see. The
    preferences are written as a probability over observations. In the standard paper they are "the (relative)
    utilities of a rewarding and unrewarding outcome", set to 3 and -3 by the authors [1].
  - **what it would learn:** the expected information gain about what is hidden. "Epistemic value is the expected
    information gain (i.e., mutual information) afforded to hidden states by future outcomes and vice-versa." [1]
- With no preferences only the second part is left. With nothing left to learn only the first is left.
- No reward appears in the formula. That is why it looked like the framework to ask about. The preferences take the
  reward's place.

## 3. The seven clauses

Answers were fixed in advance: **MEASURED** (a comparison with numbers), **DEMO** (shown working, no comparison),
**ARGUED** (prose only), **NOT FOUND** (in what was searched).

| # | Clause | Answer | The strongest thing found |
|---|---|---|---|
| A1 | The seeking half alone beats random play and plain curiosity | **MEASURED** on small control tasks and mazes. **NOT FOUND** on a video game or from pixels | Reward-free MountainCar: ahead of two prediction-error curiosity methods, level with an older information-gain method (curves, 10 seeds) [10] |
| A2 | Preferences set from what the agent sees, not from a score | **NOT FOUND** for a start screen, screen change, a number read off the screen, or a written description. **DEMO** for preferences learned from the agent's own history, and it learned to like the wrong things | Section 5 |
| A3 | More than reward plus a curiosity bonus | **MEASURED** on small discrete problems, with split results | The two are proved the same at one fixed weight in one class of problems, and that weight did as well as hand tuning [46]. Against a learner built for low regret, the information term brought "no advantage" [47] |
| A4 | From pixels, at 5 decisions a second | **DEMO** | A robot scores 64 ready-made actions in 2.37 ms, hardware not stated, taught by human demonstrations [30]. The game agent AXIOM: 252 to 534 ms to plan on an A100 [26] |
| A5 | A game's model learned in about 3,000 steps, on a game the builders had not seen | **NOT FOUND** | Nearest: 3,000 to 5,000 steps on four classic control tasks, from state numbers and with the reward function handed over [11] |
| A6 | A small chooser over ready-made skills, against a plain bandit rule | **MEASURED** on plain bandits, with split results. **NOT FOUND** over skills | Better early and worse later on fixed bandits; mostly better on changing ones; the authors expect less advantage with few arms and slow change, which is our case [33] |
| A7 | Software one developer can use | **DEMO** | pymdp is MIT licensed and pulls in JAX; no time per step is published [42]. A model of our size needs no library |

More on each:

**A1, with preferences off.** All of these have a state of a few numbers.
- Ant maze, no reward, with a variant of expected free energy: about 85% of the maze covered against about 47% for
  random play, after 35 episodes, 4 seeds, read from a bar chart. No curiosity method was compared [8].
- Reward-free MountainCar, as in the table [10].
- A 3 x 3 grid with flat preferences: 50.03 and 50.22, where agents with a goal score 64 to 99.9 [7]. This is not a
  failure of seeking. An agent that wants nothing reaches the goal half the time, and the authors call its behaviour
  "a very sensible policy" from the point of view of information. It shows that seeking alone does not reach goals.
- In the standard paper's own toy, with preferences off, the agent looks at the one cue and then "either stays where
  it is or returns to the central location" [1].

**What the seeking term adds when a goal or reward is also present.** This is not clause A1, but it is the nearest
evidence on games and pixels, and it is mixed.
- Four control tasks, reward given [11]: with the information terms 0.75, 0.38, 0.21 and 0.89; without them 0.00,
  0.00, 0.00 and 0.89; random play 0.03, 0.32, 0.03 and 0.05. The authors say the second figure (mountain car)
  does not separate the methods, and that they changed the measure after the runs.
- Doom from the screen, with a hand-made feature extractor and a hand-set goal: active inference beat the same agent
  maximising reward only (p = 0.05) and matched 16 human players [48].
- AXIOM's ten games: "information gain is actually hurting performance on most games where interactions between
  player and object result in a negative reward". It helped in others, and in one game exploring died without it
  [26].
- From pixels, with reward preferences on: "the CHMM minimising expected free energy always picks the action down,
  and does not gather enough data for the other actions." Its twin without the seeking term solved the task: "the
  models able to solve the dSprites environment are the ones that maximise rewards." [12]
- An ablation on three control tasks: "the results were similar regardless of whether the epistemic value was used."
  [13]

**A3.** The first draft said NOT FOUND. The attack found two 2026 comparisons, read in parts and not replicated.
- For problems where the agent looks and then commits, minimising expected free energy is proved equal to a planner
  whose bonus for information has weight 1. That untuned weight "matches or outperforms reward-only planning at the
  same horizon, avoids the over-exploration of bonuses tuned per task". Tuned weights reach higher success at lower
  reward [46].
- Against a learner that differs only in its exploration term and is built for low regret, greedy active inference
  has regret that grows linearly under a fixed reward, and after calibration "information seeking ... brings no
  advantage" [47].
- Older proofs: "the standard active inference scheme can produce Bellman optimal actions for planning horizons of
  1, but not beyond." [16] The authors of [14] show that "exploration does not directly follow from free energy
  minimization into the future."
- On the scale of the preferences: "choosing tau is the same as choosing the weight of an exploration bonus." [11]
- With the reward as the preference, "one can elicit identical behaviors from reinforcement learning and active
  inference" [7].

So there is something beyond new words here: a fixed weight between getting and learning, in place of one tuned per
task. It has been claimed and measured twice [11, 46], on small problems with the reward given.

**A4 and A5.** AXIOM [26] is the system nearest to a game player.
- It uses the reward. Its ten games were "generated with the aid of a large language model" by its authors, with
  single-colour sprites.
- Its maintainer: "it's not clear to us that AXIOM will perform well on environments that don't match its \"core
  priors\"", and it has no way "to deal with visually-complex pixel input" [27].
- Its licence allows use "solely for educational or academic research purposes" [28].
- No run on any other game, no faster planner and no result with the reward off was found. The "independent"
  validation report lists a VERSES research assistant among its three authors [29].
- A maze explorer covers unseen mazes a little better than the best curiosity method compared (93, 94, 91 and 81%
  against 81, 87, 81 and 74% for C-BET) and far better than RND, curiosity and counts (0 to 32%). Its lower levels
  were trained beforehand on 100 mazes of the same family for 32 and 95 hours [31].

**A6.** See section 6. **A7.** See section 8.

## 4. The look-alikes

Four things were named in advance that must not pass as active inference at work.

| Look-alike | What it removed |
|---|---|
| Plain curiosity or novelty | A1 passes only against prediction-error curiosity. Against visit counts on a game: untested. Two 2026 papers on ARC-style games that use the framework's words fail here: in one the "epistemic value" is distance to the nearest visited state, which is plain novelty, on five games its author wrote [23]; the other has no novelty baseline [24] |
| A plain bandit | Nothing measured beats one at our size (2 arms, 20 to 30 choices). On the small grid a Thompson-sampling learner matched active inference while the grid stayed fixed (99.76 to 99.88), and scored 39.94 to its 44.00 with all rewards set to zero [7] |
| The reward by another name | Every strong result: [11] and [46] are given the reward, [7] turns the reward into preferences, AXIOM uses it [26], every bandit comparison prefers the reward outcome [33, 34, 35, 36] |
| The builder's knowledge | AXIOM's games and priors [26]. Goal pictures made by the authors [19]. The maze family used for pretraining [31]. Room maps learned in 14 to 49 steps with the structure of rooms built in [32]. The largest win over a reinforcement learner in this whole pass: when the goal on the grid moved, active inference held 98.90 against 64.39 [7], because its hand-built model had the switch written into it |

**Mirror or bridge.** In the zeta program's words: does it import power, or only new words?

- **For saying what is good: only new words.** That was the step we came for.
- **For weighing getting against learning: a small bridge, unmeasured at our size.** The weight between the two is
  fixed by the formula, and nothing can be tuned on hidden games. But the same paper that shows this says the scale
  of the preferences is that weight [11], and our preferences would be a hand-made reward on an unproven sign.
- **Information gain in place of prediction error** is real, and measured to resist noise [20]. It is an older idea
  that needs no framework (VIME, disagreement [22]). It is not safe in a short run: an information-gain agent "often
  risks dying in its quest to perfectly predict the stochastic dynamics in ice cells" [21].

**The strongest case for building it, and the answer.** The attack put it this way: nothing can be tuned on hidden
games and the formula fixes the weight; on bandits it leads early, and 20 to 30 choices is all early [33]; it did far
better when the goal moved [7], and a game that changes level is like that; and it costs about 40 lines.

- The fixed weight is worth as much as the sign it weighs. Section 6 shows the sign we have does not go with the
  score in both games where it was tried.
- The early lead is measured from 10 arms and 100 trials up, with a setting picked per kind of problem "based on a
  visual inspection" of the results [33].
- The moving-goal win came from a model that already held the switch. For a game that changes level we would have to
  write in what changes, and we do not know it.
- Forty lines is cheap. A comparison that could show a gain is not: brain 2 and brain 3 could not be told apart in 42
  ten-minute runs (D32).

## 5. The step named in advance: where the preferences come from

The question file said before the search that one thing would remain after everything the framework supplies: the
preferences. The search confirms it.

| Source of preferences | Who | Open to us? | Result |
|---|---|---|---|
| The game's reward, turned into preferences | [7], [8], [11], AXIOM [26] | No | As good as reinforcement learning, by equivalence |
| A picture of the goal | [19], [30] | No: no goal picture of an unseen game | Near model-based learners on small tasks |
| Expert demonstrations | [13], [30] | No | Better than a hand-coded preference |
| Numbers typed in by a builder who knows the task | [1], [48] and most small-world work | Not per game. A general one ("not the start screen") is possible and untested | Works in the builder's task |
| Counts of the agent's own observations | [7], [18] | Yes | "holes become attractive because they are encountered first" [7]. "Preference learning agents evinced a strong preference for looking at grey walls" [18]. For us: it would come to like the menu or the game over screen |
| Only "avoid the bad state" | [7] | Yes: the body already notices a stopped game | Survives to the time limit and never reaches the goal: score 0.00 |
| A language model writes them from a description | none found with a measurement | Yes, in principle | none |
| A number read off the screen | none found | Yes, for some games | none. It would be the reward by another name. Brain 3 already does this (D28) |

The four papers Owen supplied say the same in their own words:

- **Friston and others, the process theory** [1]: preferences are hand-set utilities, and "the balance between
  purely exploratory and exploitative behavior rests on the precision of prior preferences."
- **de Vries** [2]: the design discussion "has assumed that the practitioner specifies the generative model, composed
  of a predictive model and a preference model". Elsewhere it speaks of a preference model "with parameters learned
  from experience" and gives no method or signal. Its own limit: "The engineering case, however, remains largely
  unvalidated." It also derives the choosing rule from ordinary inference: "policy selection by EFE minimization does
  not introduce a new principle; it arises from standard variational inference under the modeling commitments
  described above." The paper means that as a defence, that the rule is no ad hoc extra. For us it also means the
  seeking comes from priors chosen for the purpose.
- **Lundh's review of the Parr, Pezzulo and Friston book** [4], quoting the book: "This acceptable range or comfort
  zone stipulatively defines the characteristic states something has to be in to be that thing." For a living thing
  that is its body's needs. Our agent has none.
- **Raffa** [3]: says nothing on how preferences are set.

The well-known objection that such an agent should sit in a dark room is answered by its defenders with the
preferences too: "The whole shape of the space of prior expectations is what determines surprise." [25]

## 6. What our agent already has

Checked in the code, in DECISIONS.md and in [experiments/log.md](../../experiments/log.md) on 2026-12-28.

- **At any moment one hand-written skill fits.** `Skills.act` picks by what the screen does and what the controls
  text names: Explore while the game waits, Aim if it uses the mouse, otherwise Repeat (D20). A game can move from
  Explore to Repeat when it turns out not to wait. Under each skill lies plain play: random controls for mouse
  games, the Experimenter for key games.
- **Chooser 1, brain 3's `Progress`, with the score as its sign.** Two ways of playing, each judged over 30 s of
  play. Free play gets a turn after 2 slices that earn nothing, and the wait doubles each time free play earns
  nothing either, up to 16 slices (`gga_agent/brains/thinker.py`). In brain 3's 18 ten-minute runs on the three
  games with a reader, free play had 0%, 0% and 0.9% of the play, and where the library earns nothing "most slices
  have too few answers to be judged" (D32).
- **Chooser 2, the Experimenter, with no score.** It scores each trial of a key pattern as seconds lasted over
  seconds lasted plus 3 if the trial ended in a loss (1 if it did not), times `0.3 + 0.7 x` the share of screens not
  seen before (`gga_agent/brains/experimenter.py`). That is "avoid the end, seek the new" in one number.
- **Chooser 3, Repeat.** It keeps the longest round so far and replays its start. Its sign is round length.
- **A fourth was built and dropped.** The brain of D24 had a picker that "counted, per second of use, whether the
  game kept going and showed something new". It was dropped for its probe and never compared.
- **A whole-screen test was turned down.** "does the screen change more after my input than without it?" showed no
  difference in the recorded runs (D19).

**What the Experimenter's record says about its sign.** On average it was level with random play: 0.071 to 0.069,
then 0.074 to 0.075 (D17), then 0.069 to 0.063 (D21), on three seeds or fewer each. The average hides the games:

| Game | Random play (Tryout) | Experimenter | Runs |
|---|---|---|---|
| Off Line | 0.046, then 0.049 | 0.098, then 0.094 | 3 seeds, then 2 |
| Asteroid Capitalist | 0.161, then 0.174 | 0.116, then 0.125 | 3 seeds, then 2 |

- Choosing by survival and newness about doubles the score in one game and costs about a quarter of it in the other.
  D17 notes that the Experimenter "earns less than Tryout in Asteroid Capitalist in all three comparisons".
- So no single sign is shown to go with the score in both. Two games cannot show more than that.
- Brain 2 already acts on the split these two games suggest: it puts random controls under mouse games and the
  Experimenter under key games (`Skills.new_game`), by a fixed rule on the controls text.

An active inference chooser would add a belief with uncertainty in place of counters, and several signs in place of
one. It would add no new sign and no new preference.

## 7. If a chooser is wanted later

**First, a sign.** Everything depends on whether something the agent can see goes with the score in games it has
not seen. What is known:

- **Round length** is the score by definition in a game scored by survival (Cavebots is "scored by seconds
  survived", log), and nearly so where points grow with distance. A check there proves nothing about other games.
  Repeat and the Experimenter already use it.
- **Newness of screens** is 0.7 of the Experimenter's value, with the mixed record above.
- **"The screen answered my input"** is not in `steps.jsonl`, which holds picture hashes. The pictures are on disk
  as saved videos (about 70 MB a game), so it can be computed at a cost. D19 found no difference with a whole-screen
  version of it.

**What a check on saved runs could and could not do.** The first draft proposed one and overstated it.

- It needs pairs of runs that play differently on the same game. The ten-minute runs of brain 2 and brain 3 are
  nearly always the same play. The comparisons of Tryout, the Experimenter and the skill library ran on the Linux
  desktop and are not under `runs/` on this machine. What is here: single 4-minute runs of brain 2 and of brain 4
  drafts on the practice pack's building games, one run a side.
- The reader's score is logged on about one decision in five (600 of 2,999 lines in a ten-minute run of Off Line),
  and not at all for Cavebots.
- So a real check needs new play, or the desktop's records. It would test one sign at a time. A failure would argue
  against that sign only.
- If it is done, the rule for "goes with the score" is to be written in the log before looking.

**Then a plain bandit, then the active inference form.** Replay the same sequences of signs through brain 3's rule,
through Thompson sampling with two counts per way of playing, and through the form below. If they nearly always
choose alike, keep the simplest. Active inference enters a comparison in play only if it chose differently.

**The active inference form, for the record.** One helper's sketch, not built or timed:

- Two ways of playing: the library's pick, plain play. A hidden state with three values: the first is right, the
  second is right, no difference. Each slice gives one of four observations: ended or not, answered or not.
- Four small tables: what each state makes likely to be seen (6 free numbers, from counts in saved runs), how fast
  the state may change (1 number), the preferences (2 numbers, set by hand: prefer not ended, prefer answered), and
  a starting belief (from the controls text).
- About 60 multiplications every 20 s, about 40 lines of numpy, no library.
- The preferences in it are a hand-made reward. The tables come from our own sample games. Both are look-alikes
  named in section 4.

**Why a bandit first.** The authors of the largest bandit comparison expect active inference's lead to shrink "for
small number of arm (K < 10) and slower changing environments" [33]. Against that, the same paper finds it ahead
early, "only up until some trial t", and 20 to 30 choices is early. Nothing measured covers our size. It is not
known to be worse, and there is no measured reason to think it better.

## 8. Left alone, and what would reopen each

| Left alone | Why | Reopen if |
|---|---|---|
| AXIOM [26] | Uses the reward, over 250 ms to plan on an A100, own games with single-colour sprites, licence for academic research only | A run on games its authors did not make, with the reward off, under a licence a contest entry can use |
| Deep active inference from pixels [12, 19, 30, 31] | Needs a goal picture, demonstrations or long pretraining; D8 rules out training for now | D8 changes, and a preference source is found |
| pymdp [42], RxInfer [43] | A model of our size is 40 lines; pymdp pulls JAX and has no published time per step; RxInfer is Julia, and its own advocate says it "is not yet at the level of robustness, documentation, and community support that engineers expect" [2] | A model too large to write by hand |
| Preferences learned from the agent's own observations | Learned to like holes and grey walls [7, 18] | A version with a sign for good and bad |
| Preferences written by a language model from the game's description | No measurement found. It is the one open source of preferences that uses something we are given | A published result, or our own model shown to name the goal of a game from its description and point at it (it does not point: D30, D33, D34) |
| Information gain as the way to explore | Brain 2's Explore and the Experimenter already go for what is new. A model ranking untried actions by predicted newness about tripled an explorer's efficiency on unseen turn-based games (0.17 to 0.52 on a scale of 100, by one reading of its table), without this framework, with a pretrained model trained further during play [45]. D8 rules that out for now | A sign worth exploring for, and D8 changed |

## 9. Where the sources disagree

- **Does seeking follow from the principle?** [5] and [6] present it as built in. [14] shows it does not follow from
  minimising future free energy. [2] derives it from priors chosen for the purpose and counts that in its favour.
- **Is the seeking term useful when a goal is present?** Indispensable on three of four control tasks and no
  different on the fourth [11]. Helped on Doom [48]. Hurt on most of AXIOM's games where touching things is punished
  [26]. Made a pixel agent repeat one action [12]. No significant difference [13].
- **Is a fixed weight between getting and learning good?** As good as tuning, and safer [46, 11]. No advantage, and
  linear regret when greedy [47].
- **Is information gain immune to noise?** Argued yes [9]. Measured as strongly resistant [20, 10]. An
  information-gain agent walked into lava studying ice [21].
- **Bandits.** "does not produce efficient long-term behaviour in stationary bandits" [33], against "on par or
  superior" in the stationary case over 100 to 150 steps [35].
- **AXIOM.** The paper says "higher, or on par" reward in every game. Its validation report calls itself independent
  and lists a VERSES employee as an author [29]. Its maintainer says other games should be straightforward to run
  and that it is not clear it would do well [27].
- **Within one paper [7].** Its summary says behaviour is learned without rewards. Its own table has the agent with
  flat preferences at 50. Its authors add that other set-ups "might reveal additional behavioral differences"
  between the two kinds of learner.
- **Between Owen's papers.** [1] writes preferences over what is observed. [2] writes them over hidden states. For
  us these are different jobs: preferring a screen, or preferring a state we would first have to infer.

## 10. The attack

A separate helper attacked the first draft: 12 attacks landed, 6 glanced, 14 missed. The answer "no" stood. The
argument for it did not: the draft passed over the framework's best results and overstated its own proposed check.
Each landed attack on our code or records was checked in the files before the report was changed. The full findings
are in [adversary_report.md](../research_notes/Active%20inference/adversary_report.md).

| # | The draft said | What was wrong | Now |
|---|---|---|---|
| L1 | AXIOM plans "on a far larger GPU than Kaggle gives" | Kaggle offers the RTX Pro 6000 (D35), which is not smaller than an A100 | Section 1 |
| L2 | The seeking half "scored like a coin flip" on a grid and "failed" from pixels | The pixel agent had reward preferences on. The grid result is expected of an agent that wants nothing, and the quotation was cut short | Sections 1 and 3 |
| L3 | "One of its own engineers says the choosing rule is no new principle" | The sentence defends the framework | Sections 1 and 5 |
| L4 | Three control tasks where the information terms matter | The fourth, a tie at 0.89, was left out; the reward was given, so it is not a test of A1 | Section 3 |
| L5 | The maze explorer against "0 to 32%" | The closest baseline, C-BET at 81, 87, 81 and 74%, was left out | Section 3 |
| L6 | A Thompson-sampling learner "matched" active inference | Only while the grid stayed fixed. With a moving goal: 64.39 against 98.90 | Section 4 |
| L7 | A3: NOT FOUND | Two 2026 comparisons exist [46, 47] | Section 3; A3 is now MEASURED, split |
| L8 | The check on saved runs "decides this question and the same question for any other chooser" | It tests one sign, which is the score by definition in survival games, and brain 2 already uses it | Sections 1 and 7 |
| L9 | The Experimenter was "level" with random play | Level on average: about double in Off Line, about a quarter lower in Asteroid Capitalist | Section 6 |
| L10 | The saved runs hold the score for every decision and can be used | About one decision in five; the comparison runs are not on this machine; videos are on disk | Section 7 |
| L11 | The Experimenter scores "the share of a 6 s trial it survived" | The formula is seconds lasted over seconds lasted plus 3 on a loss | Section 6 |
| L12 | "Nothing was found on a video game" | True with preferences off. With a goal set there is Doom [48] and AXIOM's own ablation [26] | Sections 1 and 3 |

Glanced, and what changed:

- **G1.** "Building it is easy" holds for a small chooser only. Said in section 1.
- **G2.** The free-play shares come from brain 3's 18 runs, not from 42. Section 6.
- **G3.** "One skill fits" is true of a moment, not of a game, and Repeat is a third chooser. Section 6.
- **G4.** The tripled efficiency is 0.17 to 0.52 on a scale of 100, with a model trained during play. Section 8.
- **G5.** The ant maze agent uses a variant of expected free energy. Section 3.
- **G6.** "Mirror" was too broad. It is now limited to saying what is good, and the strongest case for building is
  answered in section 4.

Held under attack (14): the quotations and figures from de Vries, the process theory, Sajid, Nuijten, Champion,
AXIOM, the robot paper, Marković, Shin, Da Costa, Millidge, Mantiuk and the preference-learning paper as
transcribed; brain 3's constants and the D19, D20 and D24 quotations; what `steps.jsonl` holds; and three NOT FOUNDs
that the attacker searched again (an agent with preferences off on a video game, preferences written by a language
model with a measured result, active inference against a bandit over skills).

## 11. Limits

- One search pass and one attack. Most papers were searched by keyword and read around their results, not end to
  end. Owen's four were read in full, as text extractions in which equations did not survive; no equation is quoted.
- Sources 46 to 48 were found by the attack and read in parts (abstract and result lines). Their proofs were not
  checked. 46 and 47 are preprints of 2026 with no replication.
- Not read: the Parr, Pezzulo and Friston book itself, the companion paper on habits (Friston and others 2016), and
  several papers marked secondhand in the notes.
- "Not found" means not found in the searches logged in the notes. Each notes file ends with its search log.
- The reviews of AXIOM at ICLR 2026 could not be opened. That it was rejected rests on a fetch tool's summary of the
  record, and is not used in the argument.
- Figures read from charts ([8], [10]) are approximate. The efficiency figures of [45] were read two ways by two
  helpers in an earlier pass (0.149 to 0.455, and 0.17 to 0.52).
- No timing of ours exists for anything here. The sketch in section 7 is an estimate.
- The saved videos were not decoded. No check of any sign against the score was run.
- The per-game record in section 6 is two games, five seeds in all.

## 12. Sources

Seen as text unless marked. "Parts" means read around the results.

**Supplied by Owen, read in full:**

1. Friston, FitzGerald, Rigoli, Schwartenbeck, Pezzulo, "Active Inference: A Process Theory", Neural Computation 29,
   2017. [doi:10.1162/NECO_a_00912](https://doi.org/10.1162/NECO_a_00912)
2. de Vries, "Active Inference for Physical AI Agents: An Engineering Perspective", 2026.
   [arXiv 2603.20927](https://arxiv.org/abs/2603.20927)
3. Raffa, "Active Inference for AI", CEUR Workshop Proceedings, year unclear. No link in the file.
4. Lundh, review of Parr, Pezzulo and Friston, "Active Inference", Journal for Person-Oriented Research 12(1), 2026.
   [doi:10.17505/jpor.2026.29052](https://doi.org/10.17505/jpor.2026.29052)

**Found in the search:**

5. Friston and others, "Active inference and epistemic value", 2015.
   [PDF](https://www.fil.ion.ucl.ac.uk/~karl/Active%20inference%20and%20epistemic%20value.pdf) (parts)
6. Da Costa and others, "Active inference on discrete state-spaces: a synthesis", 2020.
   [arXiv 2001.07203](https://arxiv.org/abs/2001.07203) (one passage)
7. Sajid, Ball, Parr, Friston, "Active inference: demystified and compared", 2021.
   [arXiv 1909.10863](https://arxiv.org/abs/1909.10863)
8. Tschantz, Millidge, Seth, Buckley, "Reinforcement Learning through Active Inference", 2020.
   [arXiv 2002.12636](https://arxiv.org/abs/2002.12636)
9. Tschantz, Baltieri, Seth, Buckley, "Scaling active inference", 2019.
   [arXiv 1911.10601](https://arxiv.org/abs/1911.10601) (parts)
10. Malekzadeh, Plataniotis, "Active Inference and Reinforcement Learning: a unified inference on continuous state
    and action spaces under partial observability". [arXiv 2212.07946](https://arxiv.org/abs/2212.07946) (parts)
11. Nuijten, de Vries, "Planning with Expected Free Energy in Learned World Models", 2026.
    [arXiv 2611.36588](https://arxiv.org/abs/2611.36588)
12. Champion and others, "Deconstructing deep active inference", 2023.
    [arXiv 2303.01618](https://arxiv.org/abs/2303.01618) (parts)
13. Shin, Kim, Hwang, "Prior Preference Learning from Experts: Designing a Reward with Active Inference", 2021.
    [arXiv 2101.08937](https://arxiv.org/abs/2101.08937) (parts)
14. Millidge, Tschantz, Buckley, "Whence the Expected Free Energy?".
    [arXiv 2004.08128](https://arxiv.org/abs/2004.08128) (parts)
15. Millidge and others, "On the Relationship Between Active Inference and Control as Inference".
    [arXiv 2006.12964](https://arxiv.org/abs/2006.12964) (parts)
16. Da Costa and others, "Reward Maximisation through Discrete Active Inference", 2023.
    [arXiv 2009.08111](https://arxiv.org/abs/2009.08111) (parts)
17. Wei, "Value of Information and Reward Specification in Active Inference and POMDPs", 2024.
    [arXiv 2408.06542](https://arxiv.org/abs/2408.06542) (parts)
18. Sajid, Tigas and others, "Exploration and preference satisfaction trade-off in reward-free learning", 2021.
    [arXiv 2106.04316](https://arxiv.org/abs/2106.04316) (parts)
19. Mazzaglia, Verbelen, Dhoedt, "Contrastive Active Inference", 2021.
    [arXiv 2110.10083](https://arxiv.org/abs/2110.10083) (parts)
20. Mazzaglia and others, "Curiosity-Driven Exploration via Latent Bayesian Surprise", 2022.
    [arXiv 2104.07495](https://arxiv.org/abs/2104.07495)
21. Mantiuk, Zhou, Wu, "From Curiosity to Competence: How World Models Interact with the Dynamics of Exploration",
    2025. [arXiv 2507.08210](https://arxiv.org/abs/2507.08210) (parts)
22. Sekar and others, "Planning to Explore via Self-Supervised World Models", 2020.
    [arXiv 2005.05960](https://arxiv.org/abs/2005.05960)
23. "F3-AGI v4.0: Bioenergetically-Gated Active Inference, Metaplastic Preconditioning, and Residual Program
    Synthesis for Sample-Efficient Abstract Reasoning", 2026. [arXiv 2611.13325](https://arxiv.org/abs/2611.13325)
    (parts)
24. "Explore Before You Solve: The Speed-Depth Trade-off in Epistemic Agents for ARC-AGI-3", 2026.
    [arXiv 2605.25931](https://arxiv.org/abs/2605.25931)
25. Friston, Thornton, Clark, "Free-energy minimization and the dark-room problem", 2012.
    [PDF](https://www.fil.ion.ucl.ac.uk/~karl/Free-energy%20minimization%20and%20the%20dark-room%20problem.pdf)
    (parts)
26. Heins and others (VERSES), "AXIOM: Learning to Play Games in Minutes with Expanding Object-Centric Models", 2025.
    [arXiv 2505.24784](https://arxiv.org/abs/2505.24784)
27. AXIOM repository, issue 3, the maintainer's comment of 2025-09-07.
    [GitHub](https://github.com/VersesTech/axiom/issues/3)
28. AXIOM licence. [GitHub](https://raw.githubusercontent.com/VersesTech/axiom/main/LICENSE)
29. Soothsayer, "Verses' AXIOM: Independent Validation Report".
    [PDF](https://www.verses.ai/hubfs/images/blog/2025-05%20Gameworld/Soothsayer%20VERSES%20Axiom%20Technical%20Validation%20Report.pdf)
30. "Real-World Robot Control by Deep Active Inference With a Temporally Hierarchical World Model", 2025.
    [arXiv 2512.01924](https://arxiv.org/abs/2512.01924)
31. de Tinguy and others, "Spatial and Temporal Hierarchy for Autonomous Navigation using Active Inference in
    Minigrid Environment". [arXiv 2312.05058](https://arxiv.org/abs/2312.05058)
32. de Tinguy and others, "Learning Dynamic Cognitive Map with Autonomous Navigation", 2024.
    [arXiv 2411.08447](https://arxiv.org/abs/2411.08447)
33. Marković, Stojić, Schwöbel, Kiebel, "An empirical evaluation of active inference in multi-armed bandits", 2021.
    [arXiv 2101.08699](https://arxiv.org/abs/2101.08699) (text; the figures did not survive extraction)
34. Wakayama, Ahmed, "Active inference for contextual bandits", 2022.
    [arXiv 2209.09185](https://arxiv.org/abs/2209.09185) (parts)
35. Wakayama and others, "Active Inference in Contextual Multi-Armed Bandits for Autonomous Robotic Exploration",
    2024. [arXiv 2408.04119](https://arxiv.org/abs/2408.04119) (parts)
36. Gautheron, Jacoby, Harrison, "Active Inference with People: a general approach to real-time adaptive
    experiments", 2026. [arXiv 2603.29003](https://arxiv.org/abs/2603.29003) (parts)
37. Pezzato and others, "Active Inference and Behavior Trees for Reactive Action Planning and Execution in
    Robotics". [arXiv 2011.09756](https://arxiv.org/abs/2011.09756) (parts)
38. Pezzato and others (VERSES), "Mobile Manipulation with Active Inference for Long-Horizon Rearrangement Tasks",
    2025. [arXiv 2507.17338](https://arxiv.org/abs/2507.17338) (parts)
39. Rosman, Hawasly, Ramamoorthy, "Bayesian Policy Reuse", 2016.
    [arXiv 1505.00284](https://arxiv.org/abs/1505.00284) (parts)
40. Mendes, Togelius, Nealen, "Hyper-heuristic general video game playing", 2016.
    [PDF](http://julian.togelius.com/Mendes2016HyperHeuristic.pdf)
41. Hugessen and others, "Surprise-Adaptive Intrinsic Motivation for Unsupervised Reinforcement Learning", 2024.
    [arXiv 2405.17243](https://arxiv.org/abs/2405.17243) (parts)
42. pymdp. [GitHub](https://github.com/infer-actively/pymdp), [PyPI](https://pypi.org/project/inferactively-pymdp)
43. RxInfer.jl. [GitHub](https://github.com/ReactiveBayes/RxInfer.jl)
44. Matusch, Ba, Hafner, "Evaluating Agents without Rewards", 2020.
    [arXiv 2012.11538](https://arxiv.org/abs/2012.11538) (secondhand, from the earlier passes)
45. "How Many Exposures Does a World Model Need? Learning Mechanics in Unseen Games at Test Time", 2026.
    [arXiv 2611.12324](https://arxiv.org/abs/2611.12324) (from the earlier passes)

**Found by the attack, read in parts:**

46. Cooper, Velasquez, 2026, on expected free energy and planning with an information-gain bonus (title not
    recorded in the attack's findings). [arXiv 2607.16981](https://arxiv.org/abs/2607.16981)
47. Kandemir, Celikok, 2026, active inference against a regret-optimal Bayesian learner (title not recorded in the
    attack's findings). [arXiv 2610.19046](https://arxiv.org/abs/2610.19046)
48. Cullen, Davey, Friston, Moran, "Active Inference in OpenAI Gym", 2018.
    [PDF](https://research-information.bris.ac.uk/ws/files/161870596/BPSC_D_18_00062_R2.pdf)

Sources 37 to 41 and 44 are used in the notes and not in this report's argument. 37 to 41 are listed because they
are the nearest work on choosing among ready-made behaviours: none compares an active inference chooser with a plain
one on the same behaviours.

## 13. Notes

In [research_notes/Active inference/](../research_notes/Active%20inference/):

- [00_question_and_clauses.md](../research_notes/Active%20inference/00_question_and_clauses.md): the question, the
  clauses and the look-alikes, written before the search.
- [acting_without_reward.md](../research_notes/Active%20inference/acting_without_reward.md): clauses A1 to A3.
- [systems_pixels_speed_data.md](../research_notes/Active%20inference/systems_pixels_speed_data.md): clauses A4 and
  A5, and AXIOM since its release.
- [chooser_over_skills_and_software.md](../research_notes/Active%20inference/chooser_over_skills_and_software.md):
  clauses A6 and A7, what our code has, and the sketch.
- [papers_supplied_by_owen.md](../research_notes/Active%20inference/papers_supplied_by_owen.md): the four papers,
  with line numbers for every quotation.
- [adversary_report.md](../research_notes/Active%20inference/adversary_report.md): the attack.
