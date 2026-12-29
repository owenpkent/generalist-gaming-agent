# Active inference: the four papers Owen supplied

Read 2026-12-28, each text extraction from the first line to the last. No web search, nothing run.
The question and clauses A1 to A7 are in [00_question_and_clauses.md](00_question_and_clauses.md).

Tags:

- **[TEXT]**: quoted or read from the paper. `L123` is the line in the text extraction, `p.` the printed page.
  Equations did not survive extraction cleanly and none is quoted.
- **[MEMORY]**: from the reader's own recollection, not from these files and not checked.
- **Judgement**: the reader's own view.

## 1. Friston and others, "Active Inference: A Process Theory"

### What it is

- Theory paper with simulation studies. Neural Computation 29, 2017.
- Claims that perception, action choice and learning all come from minimising one quantity, variational free energy.
- Claims the update rules this gives reproduce many known neural responses, and reward seeking, context learning and
  information seeking.

### Measured, simulated, argued

- **Measured:** nothing from animals, people or a comparison with another agent. The one timing is the authors'
  own simulation clock, shown normalised, so it gives no time per decision (L1015-1018, p.22).
- **Simulated:** one task, a T-maze, built by the authors.
  - **States:** 8 (4 places times 2 contexts: is the reward left or right).
  - **Observations:** 7. **Actions:** 4 (go to the centre, left, right or lower arm).
  - **Trials and policies:** two moves a trial, 10 policies of two moves.
  - **Model:** likelihood and transitions given to the agent as known. Only the belief about the starting state
    (the context) is learned (L958-963, p.20; L1319-1321, p.31).
  - **Preferences:** set by the authors: utility +3 for the rewarding outcome, -3 for the unrewarding one, 0 otherwise
    (L963-965, p.20).
- The runs on that task:

| Figure | Run | Trials |
|---|---|---|
| 4 | Context learning: looks at the cue first, later goes straight to the reward | 32 |
| 5 | Simulated neural activity | 1 |
| 6, 7 | Simulated rhythms and place cells | first 8 |
| 8 | Two identical trials, before and after the context is familiar | 2 |
| 9 | A violated expectation (the agent is forced to stay) | 2 |
| 10 | Utilities all set equal | 32 |

- **Argued:** the match with real brain recordings (by resemblance only), and that expected free energy contains many
  earlier objectives as special cases.

### Clauses

**A1, the seeking half**

- [TEXT L536-537, p.11] "Epistemic value is the expected information gain (i.e., mutual information) afforded to
  hidden states by future outcomes and vice-versa."
- [TEXT L578-581, p.12] "when there is no posterior uncertainty and the agent is confident about the state of the
  world, there can be no further information gain"
- [TEXT L583-585, p.12] "with no preferences (i.e., all outcomes are deemed equally likely), the most likely policies
  maximize uncertainty over outcomes"
- [TEXT L1409-1411, p.33] "In every trial, the agent moves to the cue location to resolve ambiguity about the context"
- [TEXT L1411-1413, p.33] "After the cue is sampled, uncertainty cannot be reduced further, and the agent either stays
  where it is or returns to the central location, avoiding the baited arms."
- [TEXT L1433-1434, p.34] "epistemic value can, on its own, specify behavior even if there are no explicit or
  extrinsic goals."
- No random or curiosity baseline. So: shown in a toy, not MEASURED in the clause's sense.
- **Judgement:** with preferences off, the agent asks the one question and then does nothing, and it stays away from
  arms with chancy outcomes. In a game, that is a reason to sit still.

**A2, where the preferences come from**

- [TEXT L178-180, p.4] "This allows one to frame behavior as fulfilling optimistic predictions, where the optimism is
  prescribed by prior preferences or goals"
- [TEXT L521-524, p.10-11] "By associating the log-prior over outcomes with utility or prior preferences"
- [TEXT L532-533, p.11] "This means prior preferences depend only on utility differences and are inherently context
  sensitive"
- [TEXT L550-553, p.11] "It is these priors that lend inference and action a purposeful or goal-directed aspect
  because they represent preferences or goals. These preferences define agents in terms of characteristic states they
  expect to occupy and, through action, tend to frequent."
- [TEXT L963-964, p.20] "encode the utility of outcomes."
- [TEXT L964-965, p.20] "Here, the (relative) utilities of a rewarding and unrewarding outcome were 3 and -3"
- [TEXT L982-983, p.21] "the agent expects to find a reward."
- [TEXT L1435-1436, p.34] "the balance between purely exploratory and exploitative behavior rests on the precision of
  prior preferences."
- [TEXT L1450-1453, p.36] "The set of outcomes entailed by a particular generative model could be construed as
  preferred outcomes"
- [TEXT L1508-1509, p.37] lists among extensions "models in which prior preferences are absorbed into beliefs about
  state transitions or contingencies."
- Preferences from a written description, or learned without reward: nothing. In the simulations they are a
  hand-set reward.

**A3, against reward, KL control, planning as inference**

- [TEXT L249-251, p.5] "This distinction allows actions to be specified by beliefs about policies, effectively
  converting an optimal control problem into an optimal inference problem"
- [TEXT L601-602, p.12] "The expected complexity or cost is exactly the same quantity minimized in risk-sensitive or
  KL control"
- [TEXT L607-609, p.12] "expected free energy covers nearly all measures that have been proposed to explain adaptive
  behavior, and has each as a special case."
- No comparison with a reinforcement learner given the same bonus. ARGUED.
- **Judgement:** as written, expected free energy is (log preference, so a reward) plus information gain, with the
  weight fixed by the units. "Special case" claims coverage, not a difference in behaviour.

**A4, cost**

- [TEXT L853-855, p.17] "the scope and depth of the policy search is exhaustive, in the sense that all policies
  entertained by an agent are encoded explicitly"
- Pruning [TEXT L1045, p.22]: "we removed policies with a relative posterior probability of 1/128 or less."
  In words: once a policy is far less probable than the best one (Occam's window), its states are no longer updated.
- [TEXT L1040-1042, p.22] ties the drop in (simulated) reaction time to this omission.
- [TEXT L1830-1833, p.43] the deeper "sophisticated" variant "is computationally more involved than the naive scheme"
- No deadline, no anytime claim, no time per decision, no pixels.
- **Judgement:** pruning saves updates only after confidence exists; the first decisions cost the full search.

**A5, learning speed and structure**

- [TEXT L434, p.9] "For simplicity, we assume the agent has learned the consequences of action."
- [TEXT L960, p.20] "we will assume the agent knows (i.e., has very precise beliefs about) the contingencies."
- Only the context prior is learned; the agent turns pragmatic after about 20 trials with an unchanged context
  (L1055-1056, p.23). Structure learning: nothing.

**A6, choosing among ready-made policies; habits; context**

- **Policies** are short fixed action sequences. The agent holds a probability over them: a softmax of two things, how
  well each policy's predicted states have matched what was seen (free energy of the past) and its expected free
  energy (the future) (L664-667, L767-770, p.13 and 15-16).
- **Precision** (how sharply it commits) is itself updated from how much new observations lowered expected free
  energy (L777-783, p.16).
- **Context inference and learning:** after each trial, the count for each starting state grows by the probability,
  judged in hindsight, that the trial began there (L810-815, L675, p.14 and 16). That is a Dirichlet count.
  - [TEXT L812-815] "if a particular state is encountered frequently, it will come to dominate posterior expectations.
    This mediates context learning in terms of the initial state."
  - [TEXT L819-821, p.17] "the agent can learn about the initial state even if the initial cues were completely
    ambiguous."
- **Habits: this paper has no habit policy and no rule for learning one.** It only points to a companion paper
  [TEXT L86-88, p.2] on "learning and the emergence of habits as a natural consequence of observing one's own
  behavior" (Friston and others 2016, Neuroscience and Biobehavioral Reviews 68, doi:10.1016/j.neubiorev.2016.06.022).
- [MEMORY, not checked] In that companion paper the habit is one extra policy with its own state-to-state transition
  table, filled by counting the moves the agent sees itself make while behaving deliberately; it then competes with
  the other policies by free energy. Read the paper before relying on this.

**A7, software**

- No package named. MATLAB's timer is mentioned (L1016-1017, p.22).

### Limits the paper states

- [TEXT L81, p.2] "The level of detail we consider is fairly coarse"
- [TEXT L1462-1463, p.36] "the similarity between simulated and empirical responses is at best metaphorical"
- [TEXT L1494, p.36] "a simple (perhaps oversimplified) account of many empirical phenomena"
- [TEXT L1517-1522, p.37] on good theories sticking their neck out: "We will not meet this challenge here"
- [TEXT L1797-1799, p.42] the scheme "is naive or unsophisticated": it does not plan on how its own beliefs will
  change after future observations.
- **Judgement, a tension:** L1843-1849 says the naive agent's best first choice is to sample the cue and stay there,
  while the main runs show it choosing cue-then-reward. Appendix F and Figure 4 should not be quoted together
  without checking the equations.

### For our agent (judgement)

Most useful:

1. A chooser over a few policies, scored by "did its predictions come true" plus "what would it get or learn", with
   a confidence that controls how sharply it commits. Small enough to write in an evening.
2. Context as a count: which of a few kinds of situation is this, updated in hindsight.
3. The clear statement that information seeking stops when nothing is left to learn, so it cannot alone drive play.

Least applicable:

1. All the neuroscience (dopamine, rhythms, place cells).
2. The hand-given A and B tables: learning them from pixels is our whole difficulty.
3. Exhaustive policy search over fixed sequences in an 8-state world.

## 2. de Vries, "Active Inference for Physical AI Agents: An Engineering Perspective"

### What it is

- Engineering position paper with a tutorial. arXiv 2603.20927v1, 21 March 2026.
- Claims active inference is a principled base for robots: one objective for perception, learning, planning, control.
- Claims message passing on a factor graph suits hard deadlines, patchy data and changing power, and that coupled
  agents can be described as one larger agent.

### Measured, simulated, argued

- The sentence is there. [TEXT L38-39, p.1] "We do not present benchmark comparisons with existing methods"
- **No number in the paper is a measurement of an agent.** The numbers are textbook illustrations (a disease test
  L339-358, a coin L485-536, a logistic regression without results L689-737) and hypothetical budgets (power and
  time, L1530-1531). The robot football team is a sketch with nothing run.
  [TEXT L1673-1674, p.26] "a schematic application of the nesting conditions E1-E3"
- **Simulated:** nothing.
- **Argued or derived:** everything about behaviour and speed. The planning identity is a derivation (Appendix C).

### Clauses

**A1**

- [TEXT L956-957, p.15] the "epistemic (\"information-seeking\") priors beliefs" (the paper's wording).
- [TEXT L1018-1020, p.16] the ambiguity term "penalizes policies that are expected to generate uninformative
  observations, thus giving rise to information-seeking behavior."
- [TEXT L1021-1023, p.16] "Models that accurately predict future outcomes tend to favor goal-directed policies,
  whereas models with poor predictive accuracy naturally favor information-seeking policies."
- [TEXT L1031-1033, p.16] one prior assigns high probability to policies with high predicted-state entropy, "thereby
  biasing the agent toward maintaining flexibility"
- Parameter learning needs one more factor, which gives a novelty term (L1903-1918, p.29).
- Behaviour with preferences flat: nothing. No result of any kind. ARGUED.

**A2, where the preferences come from**

- [TEXT L953-955, p.15] "we assume preference priors" that "encode desired future states." (The symbol between the
  two quoted parts did not extract.)
- [TEXT L1050-1051, p.16] the policy prior "captures structural or habitual biases that favor certain policies
  independent of their predicted outcomes."
- [TEXT L1795-1796, p.27] on RL: the objective "is typically specified through a reward function"
- [TEXT L1865, p.28] "the reward functional still has to be designed by a human practitioner."
- [TEXT L1873-1875, p.28] "This distribution is composed of multiple submodels, including a predictive model of the
  environment and a preference model that encodes rewarding future states, with parameters learned from experience."
- [TEXT L1899-1901, p.29] "our discussion of synthetic AIF agent design has assumed that the practitioner specifies
  the generative model, composed of a predictive model and a preference model"
- [TEXT L1932-1935, p.29] "In an engineering context, the corresponding ideal would be that only high-level design
  constraints need to be specified in a preference model, such as the desired future states associated with a
  cleaning robot's task"
- **Judgement:** L1875 says the preference parameters are learned from experience, without saying from what signal
  or how; L1899-1901 says the practitioner specifies the model. The paper gives no method that learns preferences.
  Its complaint that RL's reward is hand-designed applies to its own preference model as far as it shows.
- From a written description, or from watching without reward: nothing.

**A3, expected free energy versus ordinary free energy with priors**

The construction [TEXT L964-1005, p.15-16]: take the predictive model and multiply in a preference prior and two
"epistemic priors" (one favouring actions whose next states are still open, one favouring states whose observations
are unambiguous). Minimising ordinary variational free energy on that product gives a policy belief that is a softmax
of three things: minus expected free energy G, minus a complexity cost C (how far the imagined future departs from
the learned model), minus the policy prior P.

- [TEXT L1007-1011, p.16] "The most important conclusion is that, in an AIF agent, updating beliefs about policies
  can be realized by standard VFE minimization in an appropriate generative model. In other words, the idea of
  planning-as-inference is fully realized in AIF agents"
- [TEXT L1029-1030, p.16] "The specific form of the epistemic priors in (29) is what makes the clean decomposition
  (31b) possible"
- [TEXT L1059-1061, p.16] "The crucial conclusion of this section is that policy selection by EFE minimization does
  not introduce a new principle; it arises from standard variational inference under the modeling commitments
  described above."
- [TEXT L1023-1026, p.16] "The emergence of a balanced exploration-exploitation trade-off is a key advantage over
  standard reinforcement learning and decision-theoretic approaches, where the objective is typically formulated as
  a value (or reward) function of states rather than as a function of beliefs about states."
- [TEXT L1861-1864, p.28] "The contrast is rather that these ingredients are often introduced as additional
  components or auxiliary objectives, whereas in active inference epistemic and goal-directed terms are combined
  within a single variational objective."
- [TEXT L1861-1862] and he grants that "Bayesian RL, POMDP-based control, and intrinsic-motivation methods all" can
  represent uncertainty or explore.
- [TEXT L1740-1741, p.27] against scalar novelty signals: such an agent "knows that it is uncertain, but not about
  what."
- ARGUED. No comparison, no named case where behaviour differs.
- **Judgement:** the result is a rewriting, not a new power: the information seeking is put in by choosing the
  priors, which are defined from the agent's own predicted entropies. The sum also carries the extra cost C, so it is
  not EFE alone.
- **Judgement:** here risk compares predicted and preferred *states*; the process theory paper compares predicted and
  preferred *observations*. For us that matters: preferring a screen and preferring a hidden state are different jobs.

**A4, deadlines**

- [TEXT L33-34, p.1] "performance can degrade gracefully under reduced resources"
- [TEXT L1514-1515, p.23] "Hard temporal deadlines can be handled by committing to the current beliefs at the
  required moment, regardless of whether message passing has converged."
- [TEXT L1516-1518, p.23] fewer resources mean fewer messages, "and since each completed local update is designed to
  reduce the CBFE, the system trades accuracy for speed in a principled fashion."
- [TEXT L1547-1548, p.24] "Anytime inference: reactive message passing can be interrupted at any point and returns
  the best available beliefs"
- [TEXT L1418-1419, p.22] "practical behavior still depends on the graph structure, update schedule, and
  approximation choices."
- [TEXT L1956-1959, p.30] "Most of the advantages claimed in this paper, including anytime inference, principled
  exploration, and graceful degradation under resource constraints, have been demonstrated in small-scale
  experiments" (none of those experiments is reported here).
- **ARGUED, not shown.** No time, message count, policy count or horizon. **Judgement:** "can be interrupted" does
  not say the answer at the deadline is any good; lowering the free energy bound a little does not bound the quality
  of the action.

**A5**

- [TEXT L1920-1921, p.29] "active learning does not require an ad hoc addition to the FEP framework"
- [TEXT L1936-1938, p.29] structure work aims "to use EFE to guide model selection and structure learning."
- [TEXT L1945-1946, p.29] how to do that inside message passing "remains, to our knowledge, an open question."
- No speed of learning, no trial counts.

**A6, choosing among behaviours; nesting**

- Section 5.4: a set of coupled agents can be *described* as one agent if three conditions hold (they touch only
  through their boundaries, inner updates are much faster than the coupling, the whole has a steady state).
  [TEXT L1102-1103, p.17] "a collection of coupled AIF agents can itself be described as a higher-level AIF agent."
- It is a description, not a chooser. Choosing one of a few behaviours, or inferring which context holds: nothing
  beyond the policy prior (L1050-1051) and, for model structures, L1938-1944.

**A7**

- [TEXT L1422-1423, p.22] "implemented in the open-source Julia toolbox RxInfer". A short model example follows
  (L1431-1445). Licence, speed and offline install: nothing.
- [TEXT L1966-1968, p.30] RxInfer "is the most mature open-source platform for this purpose" but "it is not yet at
  the level of robustness, documentation, and community support that engineers expect from production-grade tools."
- [MEMORY] RxInfer is MIT licensed, and Julia's first-call compilation delay would matter inside a game loop.

### Limits the paper states

- [TEXT L1956, p.30] "The engineering case, however, remains largely unvalidated."
- [TEXT L1969-1970, p.30] no well-maintained toolboxes: "a practical barrier to adoption"
- [TEXT L1971-1972, p.30] "the scarcity of engineering talent with the combined background"
- [TEXT L1994-1995, p.30] "The contribution of this paper is therefore not a benchmark study"

### For our agent (judgement)

Most useful:

1. The planning rule as three added scores per option (EFE, departure from what was learned, a standing bias),
   turned into a softmax. It needs no message passing and no RxInfer.
2. The point that "uncertain about what" matters: keep a belief per named question (which key moves what), not one
   novelty number.
3. The honest statement of what is unvalidated, which stops us from citing this paper for speed or robustness.

Least applicable:

1. RxInfer and Julia inside a Kaggle agent with hand-written Python skills.
2. The Free Energy Principle physics and the nesting conditions.
3. Power budgets, fault tolerance and silicon.

## 3. Raffa, "Active Inference for AI"

### What it is

- Short overview paper, 6 pages, CEUR Workshop Proceedings. The year is not clear: the stamp says 2020, but it cites
  work from 2023 (judgement: the stamp is a template left unchanged).
- Claims predictive processing and active inference connect to existing AI tools.
- Asks whether they could give explainable and sustainable architectures.

### Measured, simulated, argued

- **Measured:** nothing. **Simulated by the author:** nothing. Others' robot work is relayed in a sentence each.
- **Argued:** all of it. Its accounts of image generators and Bayesian networks are loose (judgement); do not cite it
  for them.

### Clauses

- **A1:** relayed only. [TEXT L141-143, p.3] a simulated robot agent "chooses the next visual position by evaluating
  the expected free energy." (Van de Maele and others 2021.)
- **A2:** nothing on how preferences are specified or learned. The nearest is [TEXT L183-184, p.4], quoting Albarracin
  and others, on systems that "are able to access and report on the reasons for their decisions", which is about
  explanation, not preferences.
- **A3:** nothing on reward, KL control or expected free energy. [TEXT L97, p.2] "the AIF framework, which is
  essentially Bayesian inference"
- **A4:** [TEXT L145-148, p.3] with enough GPU memory a larger model "could also be trained to compute the expected
  free energy for all potential viewpoints", which would allow real-time control. A forecast, not a result.
- **A5:** nothing. L101-102 says in passing that such algorithms learn from small data sets, with no number.
- **A6:** nothing beyond a mention of hierarchical generative models with attention weights (L187-191, p.4).
- **A7:** no software named for use.

### Limits the paper states

- [TEXT L155-158, p.3] it "may be risky to consider this type of algorithms as models for building AI cognition,
  since they rely on basic decision theory that assumes an optimal decision maker"
- [TEXT L158-159, p.3] "These theories of maximising expected utility have been criticised as being computationally
  intractable"
- [TEXT L229-230, p.4] the use of Markov blankets "cannot come only from the theoretical framework established by
  Friston and cannot be justified with traditional statistics."

### For our agent (judgement)

Most useful (all weak):

1. The pointer to the Lanillos, Meo, Pezzato survey of active inference in robots (arXiv:2112.01871, L294-296).
2. The pointer to Van de Maele's active vision: choosing where to look by expected free energy.
3. The caution that expected-utility planning can be intractable.

Least applicable:

1. Consciousness and introspection.
2. Image generators and Bayesian networks as explainable AI.
3. Markov blankets.

## 4. Lundh, review of Parr, Pezzulo and Friston, "Active Inference"

### What it is

- Book review by a psychologist. Journal for Person-Oriented Research 12(1), 63-69, 2026.
- Says the book presents free energy minimisation through perception and action.
- Says it may help unify psychology; much of the second half is the reviewer's own speculation.

### Measured, simulated, argued

- Nothing measured, nothing simulated. All reported from the book or argued. The book's words below are the book's,
  as the review quotes them.

### Clauses

- **A1:** [TEXT L245-248, p.66, book quoted] "Expected free energy is a way to score alternative policies for
  planning." On the dark room: [TEXT L272-276, p.67, Friston and others 2018 quoted] the first thing on entering one
  is that "we would turn on the lights." An argument, not a result.
- **A2:**
  - [TEXT L133-135, p.65, book quoted] "to survive, any living organism has to maintain itself in a suitable set of
    preferred states"
  - [TEXT L150-151, p.65, book quoted] "This acceptable range or comfort zone stipulatively defines the
    characteristic states something has to be in to be that thing."
  - [TEXT L134-136, p.65, book quoted] "the model must also specify the preferred conditions for the agent's
    existence"
  - [TEXT L293-295, p.67, reviewer] "Our specifically human generative models are the result of a long biological
    evolution, and they involve a preference for light against darkness."
  - [TEXT L305-312, p.67, reviewer] models are shaped over evolution and then "by learning experiences".
  - So: evolution, homeostatic ranges, and life experience. No engineering method, no written description, no
    learning of preferences from observation. Nothing for an agent with no body to keep alive.
- **A3:** [TEXT L146-148, p.65, reviewer] value "is re-described in terms of the belief that the preferred states are
  more likely to occur." Reward-based RL and KL control: nothing.
- **A4:** nothing.
- **A5:** nothing.
- **A6:** only hierarchy of goals: [TEXT L216-218, p.66] "action control is seen to involve goals at different levels
  of hierarchical control". L314-318 lists choosing among existing models to interpret a situation as one timescale
  of surprise minimisation, with no mechanism.
- **A7:** nothing.

### Every criticism or reservation in the review

About the book or the framework:

1. Unclear what is minimised (the authors' own admission, which the reviewer reports) [TEXT L90-93, p.64, book
   quoted] "their relations are not immediately clear, causing some confusion."
2. Everyday words mislead [TEXT L111-113, p.64] "it is important to not be misled by the everyday meaning of words
   like uncertainty and surprise."
3. Preferences as beliefs may not fit simple organisms [TEXT L148-151, p.65] "Here I have some difficulties
   following the authors' reasoning. Should this really apply also to simple unicellular organisms such as bacteria?"
4. Same point [TEXT L152-156, p.65] "beliefs about the likelihood of various events seem to be a much more advanced
   phenomenon"
5. A qualification he approves [TEXT L167-169, p.65] the two-sided formulation avoids reducing values to beliefs,
   "as prescriptions cannot be reduced to descriptions."
6. Generative models are underspecified [TEXT L280-282, p.67] "all this points to the need for a much more detailed
   understanding of the nature of generative models."
7. A missing dimension [TEXT L308-309, p.67] "Little is said, however, about the categorization/differentiation
   dimension."

Objections he reports and rejects:

8. The dark room [TEXT L245-246, p.66] "this critique does not hit the FEP." And [TEXT L279, p.67] "The dark room
   objection obviously does not affect the FEP."

No criticism about evidence, cost, testability or comparison with other methods appears anywhere in the review.

### For our agent (judgement)

Most useful:

1. A plain statement that preferences come from outside the framework: body, evolution, experience.
2. The dark room discussion: the answer to "why not stop" is a richer preference, which we would have to supply.
3. The warning that several words (surprise, uncertainty, error) are used loosely for what is minimised.

Least applicable:

1. Psychotherapy, placebo and self-discrepancy.
2. Homeostasis and biology.
3. Communication between agents (birdsong).

## What these four add to the question

- **Evidence:** almost none. The only runs are one authors' T-maze with a given model (process theory). No paper
  compares against anything. Nothing touches pixels, games, deadlines or unseen tasks.
- **A1:** DEMO in a toy: with flat preferences the agent reads the cue, then stops. No baseline.
- **A2:** NOT FOUND for any source open to us. **A3:** ARGUED. **A4:** ARGUED (de Vries), pruning in a toy (Friston).
- **A5:** NOT FOUND (the model is given). **A6:** DEMO at most (policy choice and a context count). **A7:** RxInfer
  named, untimed.
- **Where preferences come from, most clearly:** the designer types them in. The process theory gives +3 and -3
  (L964-965); de Vries says his design discussion "has assumed that the practitioner specifies the generative model"
  including the preference model (L1899-1901). Lundh's account of the book gives evolution and survival ranges.
- **Judgement:** this is the step named in advance in the question file, and it is still open.
- **One week from de Vries (judgement):** score our few skills or key probes each time as three numbers added and
  softmaxed: (a) expected information gain from a small Dirichlet count model of "does this action change the
  screen, and how", (b) a standing bias from the controls text, (c) a hand-stated preference such as "not a screen
  I started from" and "screen keeps changing". No factor graph, no Julia.
- **What it must beat (judgement):** Thompson sampling or UCB on the same counts, and plain novelty, with prediction
  and rule written in `experiments/log.md` first. If it does not, it has added only words. Note that (c) is our own
  stand-in preference, not something the framework supplies.

## Sources

| Short name | Full title | Authors | Year and venue | Public location as the file gives it |
|---|---|---|---|---|
| Process theory | Active Inference: A Process Theory | K. Friston, T. FitzGerald, F. Rigoli, P. Schwartenbeck, G. Pezzulo | 2017, Neural Computation 29 | doi:10.1162/NECO_a_00912 |
| de Vries | Active Inference for Physical AI Agents: An Engineering Perspective | B. de Vries | 2026, arXiv | arXiv:2603.20927v1 |
| Raffa | Active Inference for AI | M. Raffa | year unclear, CEUR Workshop Proceedings | CEUR-WS.org (no DOI or volume in the file) |
| Lundh | Book review: "Active inference. The free energy principle in mind, brain, and behavior" | L.-G. Lundh | 2026, Journal for Person-Oriented Research 12(1), 63-69 | doi:10.17505/jpor.2026.29052 |

No text in the four files addressed the reader with an instruction.
