# Behavior-based robotics: the question and the method, written before the search

Written 2026-12-28, before any page was fetched. Not edited after the search began, except to add the line at the end.

The method is taken from Owen's zeta-function research program and adapted: fix the question and its possible answers
first, log every search with its failures, mark how each source was seen, keep quotations word for word, run a control
on every claim, write failures down as findings, and have a separate helper attack the result before it is trusted.

## The agent this is for

An agent for the Kaggle Generalist Gaming Agent contest. One program plays 32 browser games it has never seen, from
screen pixels, in real time: one decision every 200 ms, the game never pauses, 10 minutes a game. It gets a short text
naming the controls. It is not given the score. One developer, deadline 2027-03-01.

What it does now, in the field's own terms:

- **Behaviours.** Three hand-written skills: Explore (find the piece that follows the arrow keys, remember blocked
  moves, go where it has not been), Aim (point the mouse a little ahead of something that moves), Repeat (replay the
  best short round and vary its end). A fallback tries keys and keeps what has an effect.
- **Arbitration.** Fixed rules on what the screen does and which controls the text names pick one skill at a time.
  A skill that does not fit gives way to another. No blending of two skills' outputs.
- **A supervising layer.** The "body" starts a game, notices that it has stopped (the screen looks like one we started
  from) and starts it again, whatever the skill is doing.
- **A slow layer.** A local vision-language model looks every few seconds, beside the play. So far it reads the score
  or the controls text. In 42 games it changed nothing in the score.
- **Perception.** Small pictures, frame differences, blobs, and "what moved along with a key". No map, no model of
  the game.

So the agent is already behaviour-based in shape. The search is therefore not "should it be", but the question below.

## The question

**What does behaviour-based robotics, and the work that grew out of it, offer this agent that it does not already
have: a tool, a measured result or a known failure, and not only a name for what is there?**

The test, from the zeta program: a reformulation is progress only when it imports power. Saying that our skill
library is a subsumption architecture gives new words. It counts only if it brings a method we can use or a failure
we can avoid.

## Clauses, each with its possible answers fixed now

Answers: **MEASURED** (a comparison with numbers exists), **DEMO** (a system was shown working, with no comparison),
**ARGUED** (claimed in prose only), **NOT FOUND** (in what was searched).

| # | Clause | What would count as MEASURED |
|---|---|---|
| C1 | Arbitration: is there a better way to pick between behaviours than fixed priority rules (suppression, blending of outputs, voting, spreading activation, utility)? | Two or more arbitration schemes compared on the same task and behaviours |
| C2 | Precedent in games: has a reactive or behaviour-based system played real-time video games, above all unseen ones, or from the screen, or from written instructions? | A score against a stated baseline in a game competition or benchmark |
| C3 | Growth: can behaviours be added without breaking the old ones, and how far did that go before it stopped? | A count of behaviours or layers reached, with what broke, from the builders or from critics who built one |
| C4 | A slow chooser over fast behaviours (three-layer and hybrid designs, and their modern forms with a language model on top): what goes wrong at the join between the layers? | An ablation with and without the slow layer, or a count of failures by kind |
| C5 | Learning which behaviour to use during a short run, with little or no reward | Learning shown within minutes of real time, with the signal it used stated |
| C6 | Seeing without a world model: do "the thing I control", "the thing coming at me" style representations, or visual routines, give methods beyond frame differencing? | A working system whose perception was built this way, with what it could and could not see |
| C7 | Since 2022: do agents with a reflex layer under a large model show, by ablation, that the reflex layer earns its place? | With and without the reflex layer, same model, same tasks |

## What each approach is scored against

FITS / FITS IN PART / OFF TARGET, for each:

- **R1** works on a task its builder had not seen
- **R2** acts in real time from pictures, about 5 decisions a second
- **R3** needs no reward or score
- **R4** needs only minutes of experience, or none
- **R5** one developer could build it in days
- **R6** its evidence is measured, not only shown

## The control (the look-alike that must not pass)

In the zeta program every method is run on a function that looks right and is known to fail; a method that also
"succeeds" there is discarded. Here the look-alikes are:

- **The designer's knowledge.** Most successes of this field came on a robot in a niche its builder knew, with
  behaviours written for that niche. Ask of every result: would a plain hand-tuned program for that one task explain
  it as well? If yes, the result says nothing about unseen games, whatever the architecture was called.
- **The same parts without the architecture.** Where a paper credits the layering or the arbitration, ask whether
  the same sensors and behaviours in one flat program were tried. If not, the credit is unproven.

## How every source is marked

- **[TEXT]**: the helper saw the page's or the paper's own words, and quotes the sentence or table row.
- **[SUMMARY]**: seen only through a fetch tool's summary. Never to carry a conclusion alone.
- **[SECONDHAND]**: another paper's or person's account, or a search result.
- **[MEMORY]**: the helper's own recollection, not fetched.

Evidence grade for each result: **compared** (against a baseline, with numbers), **single** (one measured system),
**demo**, **argued**.

## Rules for the helpers

1. Log every search and fetch, with what it returned, failures included.
2. Search again in the neighbouring words before writing "not found": reactive planning, situated action, action
   selection, animat, nouvelle AI, schema-based, command fusion, behaviour trees, teleo-reactive, layered control,
   embodied cognition, sense-act, dual-system.
3. Give each approach the same five parts: the idea, what was tried, what was learned, why it stopped or failed, what
   remains open.
4. A quotation is word for word or it is not a quotation. A number is cited only with the row or sentence that holds it.
5. Keep a list of places where sources disagree. Do not settle them silently.
6. "Not found" covers only what was searched. Say what was searched.
7. A failure or a dead end is a finding. Write it as one.

## After the search

- The findings are put together in [the report](../../reports/Behavior-based%20robotics.md).
- A separate helper, told to find what is wrong, repeats the decisive searches, fetches the quotations again by
  another route, and lists what must be fixed. Its report is kept beside the others, and each attack is marked
  LANDED, GLANCED or MISSED.
- Any test that follows gets its prediction and its rule written in `experiments/log.md` first.

Search began: 2026-12-28.
