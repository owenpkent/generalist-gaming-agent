# Active inference: the question and the clauses, written before the search

Written 2026-12-28, in the evening, before any page was fetched for this pass. Not edited after the search began,
except to add the line at the end.

The method is the one in
[the behavior-based robotics pass](../Behavior-based%20robotics/00_question_and_method.md): the source tags, the
scoring list R1 to R6, the rules for the helpers and the steps after the search all apply here unchanged. This file
adds only what is particular to this question.

## Where the agent stands tonight

- It plays 32 browser games it has never seen, from the screen, one decision every 200 ms, 10 minutes a game. It is
  not given the score. It is given a text of the controls and a short description of each game.
- Its first score on Kaggle's public board is 0.041 (brain 2, one run, D35). The go/no-go on January 31 asks later
  versions for 0.091. The saved runs lose much of their time outside play, in menus and after a game over.
- Three questions asked earlier today ended at the same missing step: with no score, what tells the agent that a
  skill, or a predicted future, is good? Stand-ins exist (go for what is new, go for what answers my actions) and go
  with the score only loosely ([behavior-based robotics](../../reports/Behavior-based%20robotics.md), section 8;
  [world models](../../reports/World%20models%20and%20Cosmos3-Nano.md), section 5).

## Why active inference is the question to ask next

It is the one framework that claims to answer that step directly. An active inference agent does not maximise a
reward. It picks the action whose expected outcome is least surprising under what it prefers to see, and most
informative about what it does not know. Both halves need no score in principle: the first needs stated preferences,
the second needs nothing.

So the test from the zeta program applies with full force: **does it import power, or only new words?** If "expected
free energy" turns out to be curiosity plus a reward under another name, the framework is a mirror, and the two
earlier reports already say what a mirror gives.

## What is already in the repo, and is not to be searched again

From the [predictive coding pass](../Predictive%20coding%20networks/games_control_video.md), checked in part by
[its checker](../Predictive%20coding%20networks/checked_numbers.md):

- AXIOM (VERSES, 2025): mixture models, not gradients. Uses the reward. 10,000 steps a game. 18 ms to update and 252
  to 534 ms to plan per step on an A100. Games built by its authors around its assumptions. Code under an academic
  research licence. No reproduction found as of this morning.
- Friston and others 2024: toy Pong and Breakout from 1,024 and 2,048 frames picked by reward.
- Fountas and others 2020; the Car Racing agent of 2021; ANGC (state vectors, not pixels); pymdp is for small
  discrete problems.
- From today's attacks: influence over what one sees ("empowerment") went with task reward at R = 0.41 across four
  games and near zero in one (Matusch, Ba, Hafner 2020). Curiosity with no reward is sometimes worse than random
  (Burda and others 2018). A small model ranking untried actions by predicted newness tripled an explorer's
  efficiency on unseen turn-based grid games (arXiv 2611.12324).

## The question

**Does active inference give this agent a way to choose what to do without the score, that is measured to work
better than plain stand-ins, and that one developer could build and test before 2027-03-01?**

## Clauses, each with its possible answers fixed now

Answers: **MEASURED** (a comparison with numbers exists), **DEMO** (a system was shown working, with no comparison),
**ARGUED** (claimed in prose only), **NOT FOUND** (in what was searched).

| # | Clause | What would count as MEASURED |
|---|---|---|
| A1 | The seeking half alone. With no preferences and no reward, does choosing actions by expected information gain beat random play and plain curiosity or novelty, on a game or a game-like task? | The same task, an active inference agent with the preference term off, against random and against a curiosity or count-based method |
| A2 | Preferences without a score. Can what the agent "prefers to see" be set from things it does see: not returning to a start screen, the screen changing, a number read off the screen rising, or a goal taken from a written description by a language model? | A system whose preferences came from one of these and not from the game's reward, with a result |
| A3 | Is it more than reward plus a curiosity bonus? | A comparison in which the active inference form beats a reinforcement learner given the same information-gain bonus, or a proof with a named case where the two differ in behaviour |
| A4 | From the screen, in time. Any agent that plans by expected free energy from pixels at 5 decisions a second or faster, or an amortised form that does | Time per decision on named hardware, from pixels |
| A5 | Learning a game's model in about 3,000 steps of one stream, in a game its builders had not seen | A count of steps to a stated level, on games not made by the authors |
| A6 | As a small chooser over ready-made skills. Active inference as the thing that picks between a handful of behaviours or controllers (a few hidden states such as "which kind of game is this", a few signs observed) | Against a plain bandit rule (Thompson sampling, UCB) or fixed rules on the same choice |
| A7 | Software one developer can use: licence, speed for a small problem, whether it installs offline | Read from the repositories. A timing of our own would be needed for speed |

## The look-alikes that must not pass

1. **Plain curiosity or novelty.** If an agent that simply goes for what is new or what it predicts badly does as
   well, the information-gain term has imported nothing we do not already have.
2. **A plain bandit.** For clause A6: if Thompson sampling or a count with a bonus chooses as well, the framework
   adds only vocabulary to a chooser of three skills.
3. **The reward by another name.** If the "preferences" are the game's score, or a hand-made progress signal that
   encodes the answer, the result says nothing about an agent with no score.
4. **The builder's knowledge.** If the games were made by the agent's authors, around its assumptions, the result
   says nothing about unseen games.

## The irreducible step, named in advance

After everything the framework supplies, one thing still has to come from somewhere: **the preferences.** The search
is to find out where each working system got them, and whether any source of them is open to us.

Search began: 2026-12-28.
