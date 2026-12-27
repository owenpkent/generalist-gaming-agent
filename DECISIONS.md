# Decisions

Newest first, cited elsewhere by number (D1, D2, ...). Numbers never change. Each entry says what was decided, by whom, why, and what was turned down. A decision that changes
gets a new entry, and the old one is marked replaced. Results are in [experiments/log.md](experiments/log.md),
the current plan is in [PLAN.md](PLAN.md).

**Who:** "Owen" means he chose it. "Default" means a working choice he was told about or can see here, and can
overturn.

## Open

| Question | Needed by |
|---|---|
| Do Kaggle's rules allow outside training data and reused agents? Rules page not read yet | first submission |
| When can the 5090 machine be used? Owen names the time windows | January 24 |

## 2026-12-26

### D21. The skill library becomes the base
**Default,** by the rule written before the runs: 0.097 to the Experimenter's 0.069 and Tryout's 0.063, ahead on all three
seeds (27 runs of 4 minutes, [log](experiments/log.md)).
- **Tryout stays** as the yardstick. The Experimenter stays in use inside the library, for key games no skill fits.
- **What it rests on:** 87% of the lead over the Experimenter is Aim in Asteroid Capitalist, a game used while building it. It is not shown
  to play unseen games better.
- **Turned down:** waiting for more seeds. They would repeat the same three games, and cannot answer that.

### D20. The skill library starts with three skills, picked by how the game behaves
**Default.** Explore for games that wait for a key, Aim for mouse games where things move by themselves, Repeat for short
rounds with keys. Everything else falls back to the Experimenter (keys) or random controls (mouse).
- **Why these:** each one uses something seen in the run records. Random play wastes moves on walls, clicks where
  nothing is, and starts from nothing after every loss.
- **How it picks:** simple rules on what the screen does and which controls the brief names, not a model. The plan said
  "small model"; that waits until there are enough skills for the choice to be hard.
- **Aim prefers colourful things** over grey ones. That is a guess about how games are drawn, and it was made while
  looking at Asteroid Capitalist, so it may not carry over.
- **Turned down for now:** steering by sight, timing jumps, matching puzzles and dragging. Each needs more work, and
  these three can be judged first.
- **Body change:** the wait after a start is now always the same number of decisions. Rounding made it vary by one,
  which broke Repeat.

### D19. Restart with what worked last, and simpler checks for life
**Default,** after Owen chose to fix before pushing. The start that worked last goes first, then the keys the brief
names, then Escape, then the rest. Any tap or click counts when judging a still screen.
- **Why:** the old order pushed a key that had just worked behind up to 11 other tries, in short rounds and
  turn-based games.
- **Cost:** a game whose picture hardly changes gets one extra look for another start button, about 6 seconds, once.
- **Turned down:** one general test, "does the screen change more after my input than without it?". The recorded runs
  show no difference between the two.
- **Kept after the rerun, 2026-12-26:** restarts take about half as long in Ice Burrow, and a little to a lot less in
  Rooftop Run. Off Line pays the 6 seconds once per run. No sample game scored clearly worse.

### D18. Our games' reference scores come from the scripted players, over 4 minutes
**Default.** 117, 4,100, 201 and 128 (salt `ours-1`). So 1.0 in our games means "as good as a player who sees inside the game", not the
human level the contest uses. The two scales must not be averaged together (D11).
- **Turned down:** a human score. Nobody has played them for a baseline yet.

## 2026-12-25

### D17. The Experimenter becomes the base, on a near tie (replaced by D21)
**Default.** The rule written before the first comparison was "higher average becomes the base". On the rerun it has
0.071 to Tryout's 0.069, which is within the noise. It is adopted because the rule says so and because later brains can
reuse its trials, not because it is shown to play better.
- **Tryout stays** as the yardstick: a new brain has to beat both.
- **Known weakness:** it earns less than Tryout in Asteroid Capitalist in all three comparisons. Not explained yet.
- **After the rerun of 2026-12-26:** 0.074 to Tryout's 0.075, still a tie. It stays the base because its trials can be
  reused, not because it scores higher.

### D16. Working rules live in AGENTS.md
**Owen** asked for the approach of another of his projects to be learned from. Taken over: numbered decisions cited from the code,
rules that must not break, and a checklist for what tests miss. [CLAUDE.md](CLAUDE.md) only points to
[AGENTS.md](AGENTS.md), so every tool reads the same rules.
- **Turned down:** a log of AI use. That project's brief asked for one, and nothing here does.

### D15. Keep this file
**Owen.** Decisions were spread over the plan, the run log and conversation.

### D14. Game over means "looks like a screen we started from"
**Default.** The body remembers each start screen and treats a return to something similar as a game over. A wrong
guess costs about 1.6 seconds and that screen is then forgotten. Before calling a still screen a game over, it taps
every listed key once.
- **Why:** measured on recorded frames. In Asteroid Capitalist the game-over screen differs from the start screen in
  about 22% of cells, and live play in 35% or more.
- **Turned down:** watching only for stillness (missed menus with moving backgrounds, and took walls for a game over).
- **Known gap:** a game-over screen that looks nothing like the start, in front of a moving background.
- **Correction, 2026-12-26:** in a scrolling game a wrong guess can seem confirmed, because the picture changes anyway.
  Then the screen is not forgotten, and the mistake can repeat.

### D13. Build the four games before the first Kaggle submission
**Owen** (option A). The review advised the opposite order. The games test exactly what was broken, and a first
submission with that fault would have told us little.

### D12. Four of our own games, not twelve
**Owen,** after an independent review. Rooftop Run, Gem Swap, Ice Burrow and Cargo Sort. At most one week.
- **Why:** the agent was failing at starting and restarting, so varied menus and endings matter more than many
  genres. The first list was all real-time and missed turn-based play, dragging and right-clicking.
- **Turned down:** twelve games in three batches. The other ideas are kept in [experiments/games.md](experiments/games.md).

### D11. Our games are for building, never for ranking
**Default.** Games by one author feel alike, so a good score on them may not carry over.

### D10. The scripted players use the agent's own controls and timing
**Default,** from the review. They can see a game's inner state, but act every 200 ms through the same tools. Otherwise
their play could not be copied by an agent that only sees the screen.

### D9. The Experimenter is not adopted yet (replaced by D17)
**Default.** It won the first comparison 0.068 to 0.053, but the review found a loop that wasted 79% of its decisions
in Blarglike, and one of the three wins was by 0.0006. Fix, rerun on new seeds, then decide.

### D8. No training of our own models for now
**Default.** Use open models as they are. Revisit once the fast model plays: training is worth trying if it reads the
screen well but picks poor actions.
- **Why:** 28 of the 32 games are hidden, so a model trained on the four samples would mostly learn those four.
- **Turned down:** training a vision model from scratch (far beyond one GPU).

### D7. Order of the brains: Experimenter, skill library, fast model, watchers
**Default.** Least hardware first. The first needs no GPU, and later ones can reuse earlier parts.

### D6. One shared body, swappable brains
**Default.** All four ideas need the same starting and restarting, and sharing it means a comparison differs only in
the brain. The body is never told which game it is playing.

### D5. Build our own agent and try all four ideas
**Owen.** The goal is something to show: a clear, documented agent with good replays. Score comes second. Reusing
models, ideas and code is fine.
- **Turned down:** reproducing the best public agent first, as a review recommended.

### D4. Kaggle ranks the versions that need a model; local runs rank only what runs fully here
**Default,** from a review. The large model does not fit our GPU, and one participant's local scores did not track their
Kaggle scores (correlation -0.22 over nine versions). Brains without a model run here in full, so we do compare those
locally, as an early filter.
- **Replaces:** six comparison games by other people, each with a score reader and a human reference.

### D3. Between close versions, submit the higher average
**Default,** from a review. Keeping the simpler version unless the other is proven better gives away score.

### D2. Go/no-go on January 31: 0.05 above the no-model base
**Owen** approved 0.05. **Default** to keep it there after a later review called it too easy and 0.10 was proposed,
because this is a project to show. Still his to change.
- **Replaces:** "public score under 0.30", since scripts for the four sample games may reach 0.196 alone.

### D1. A score of 1 means human level
**Correction.** Kaggle's data page defines 0 as doing nothing and 1 as the human baseline. The organisers' benchmark
site uses another scale (1 is optimal), so the two are not compared directly.
