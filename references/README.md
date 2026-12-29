# References

Downloaded 2026-12-25. The PDFs and the `site/` snapshot are gitignored (this repo is public and they
are other people's work); this index is the tracked part. Notes come from the abstracts only, unless a
row says otherwise: the papers have not been read in full, and their results are the authors' own claims.

## Papers

| Title | arXiv | Local file | SHA-256 (first 12) | Why it matters here |
|---|---|---|---|---|
| NitroGen: An Open Foundation Model for Generalist Gaming Agents | [2601.02427](https://arxiv.org/abs/2601.02427) | `NitroGen-2026-2601.02427.pdf` | `c652f6da2880` | Open weights. Learned from 40,000 hours of video across 1,000+ games. Fast reactions, no written reasoning. |
| Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games | [2612.02332](https://arxiv.org/abs/2612.02332) | `Lumine2-2026-2612.02332.pdf` | `32e8ff109ae7` | Open weights. Runs in real time on one RTX 5090. Names memory and in-context learning as the remaining bottleneck. |
| Lumine: An Open Recipe for Building Generalist Agents in 3D Open Worlds | [2511.08892](https://arxiv.org/abs/2511.08892) | `Lumine-2025-2511.08892.pdf` | `9653e701cd8e` | Added 2026-12-26 and read, except pages 33 to 37. A 7B model that looks every 200 ms and writes six 33 ms key steps per look, with a written objective plus up to 20 recent frames as memory. Trained on 2,424 hours of one game. Untrained frontier models scored 17 to 32% on its simple tasks with the game paused. The paper states no release of weights. |
| Game-TARS: Pretrained Foundation Models for Scalable Generalist Multimodal Game Agents | [2510.23691](https://arxiv.org/abs/2510.23691) | `GameTARS-2025-2510.23691.pdf` | `7405e678f498` | Reports near fresh-human generality in unseen web 3D games. |
| Gamer: A Generalist Vision-Language-Action Foundation Model for Long-Horizon Real-Time Game Agent | [2611.18397](https://arxiv.org/abs/2611.18397) | `Gamer-2026-2611.18397.pdf` | `188b0290e63a` | Large keyboard and mouse pre-training, sparse thinking. |
| Acting by Intent, Reacting by Sight: Visually Conditioned Reflexes for Real-Time VLM Agents | [2611.18723](https://arxiv.org/abs/2611.18723) | `ViCoR-2026-2611.18723.pdf` | `bdbcb639b19a` | Closest to our plan: the slow model writes small detectors that watch every frame and trigger a fast model pass. Tested on 34 browser games. |
| The Latent Bridge: A Continuous Slow-Fast Channel for Real-Time Game Agents | [2606.24470](https://arxiv.org/abs/2606.24470) | `LatentBridge-2026-2606.24470.pdf` | `2200813ef590` | A slow helper pays off only in games where slow reasoning already beats fast reaction. |
| JoyTwin: Acting While Thinking in Real-Time 3D Games | [2612.07498](https://arxiv.org/abs/2612.07498) | `JoyTwin-2026-2612.07498.pdf` | `053a033fff7f` | Planner plus fast executor, no game-specific training. |
| What Makes a Good Move? Learning to Act from Experience in Visual Worlds | [2611.21065](https://arxiv.org/abs/2611.21065) | `LightAct-2026-2611.21065.pdf` | `470f5b424719` | Trained on 1,024 decision points from one game; gains of 13 to 29 points across 34 browser games for 2B to 9B models. |
| GameWorld: Towards Standardized and Verifiable Evaluation of Multimodal Game Agents | [2604.07429](https://arxiv.org/abs/2604.07429) | `GameWorld-2026-2604.07429.pdf` | `5966ec57c1ef` | 34 browser games, 170 tasks. Candidate source of practice games. |
| VideoGameBench: Can Vision-Language Models complete popular video games? | [2505.18134](https://arxiv.org/abs/2505.18134) | `VideoGameBench-2025-2505.18134.pdf` | `082f81ca15e4` | Names response delay as a major limit in real time. |
| ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence | [2603.24621](https://arxiv.org/abs/2603.24621) | `ARC-AGI-3-2026-2603.24621.pdf` | `e5681d56242b` | Working out unknown rules without instructions. Turn-based. |
| Towards Generalist Game Agents: A Survey of Foundation Models in Virtual Worlds | [2605.09965](https://arxiv.org/abs/2605.09965) | `Survey-2026-2605.09965.pdf` | `f7035bef714b` | Survey: start here for the wider field. |

## Found on 2026-12-28, not downloaded and not read

Owen asked for a wider collection. Six searches of the open web, by helpers, each on one theme: agents for unseen
games, exploring and notes and model-written controllers, pointing and reading the screen, open code, small models for
Kaggle's machines, and what this contest's entrants and like contests have made public.

- **The list:** [reports/Game agent papers and code.md](reports/Game%20agent%20papers%20and%20code.md), about 600 lines.
  It opens with what to collect first (15 papers, 10 repos or models), then what it may change for us, then tables by
  theme, then where its sources disagree.
- **The notes behind it:** [research_notes/Game agent papers and code/](research_notes/Game%20agent%20papers%20and%20code/),
  one file a theme.
- **How far to trust it: not yet.** Nothing in it was read in full. Most rows rest on a summary of a page made by a
  fetch tool, or on another person's account, and each row says which. No Kaggle notebook or forum page could be opened
  by the helpers, so every contest score in it is secondhand. Sizes are mostly unknown. A number from it goes into a
  decision only after its source has been read here.
- **Nothing was downloaded.** What to fetch is Owen's choice, from the list.
- **Licences, before any code is taken:** the report names repos with no licence, and ones for research use only. Those
  are read for ideas at most (D37).

## Predictive coding networks, searched 2026-12-28

Owen asked whether predictive coding networks could be used. Three searches of the open web, by helpers: how well such
networks work and what they cost, their use in games and control, and learning during play.

- **The report:** [reports/Predictive coding networks.md](reports/Predictive%20coding%20networks.md). Its answer: not
  as a part of the agent before the deadline. One side experiment off line is feasible. Whether to run it is Owen's
  choice, not made yet.
- **The notes behind it:** [research_notes/Predictive coding networks/](research_notes/Predictive%20coding%20networks/),
  one file a theme.
- **How far to trust it:** nothing was read in full, and each line of the notes says how it was seen. The numbers the
  report leans on were then checked against the pages by a fourth helper (40 checks, 2 corrected).
- **Nothing was downloaded** into the repo.

## Behavior-based robotics, searched 2026-12-28

Owen asked for a deep dive, by the method of his zeta-function research program: the question and its possible answers
fixed before the search, every source marked by how it was seen, a control on every claim, and a separate helper set
to attack the result.

- **The report:** [reports/Behavior-based robotics.md](reports/Behavior-based%20robotics.md). Its answer: the agent
  already has the field's shape. The field shows no better architecture. It gives a short list of known faults with
  their builders' cures. One is open in the agent, and our own review of 2026-12-26 had already found it (skills are
  not dropped for lack of effect). What our records can and cannot show about it is in its section 9.
- **The attack changed it:** 11 of the first draft's claims were wrong or unsupported, six of them about our own code
  and records. Its section 12 lists each.
- **The question and the method, written first:**
  [00_question_and_method.md](research_notes/Behavior-based%20robotics/00_question_and_method.md).
- **The notes:** [research_notes/Behavior-based robotics/](research_notes/Behavior-based%20robotics/), one file a
  theme, each ending in a table of its sources with links, and the attack in `adversary_report.md`.
- **Nothing was downloaded** into the repo, and nothing was tested on a game.

## A world model such as Cosmos3-Nano, searched 2026-12-28

Owen asked "what about using a world model like Cosmos3-Nano". One search, six questions fixed first, then an attack.

- **The report:** [reports/World models and Cosmos3-Nano.md](reports/World%20models%20and%20Cosmos3-Nano.md). Its
  answer: not as released. It takes robot and vehicle actions, not keys, it needs seconds for each look ahead, and
  nothing shows it on a 2D game.
- **The notes:** [research_notes/World models and Cosmos3-Nano/](research_notes/World%20models%20and%20Cosmos3-Nano/).
- **Nothing was downloaded or run.**

## Active inference, searched 2026-12-28

Owen asked to "research feasibility of active inference" and supplied four papers. Seven clauses and four look-alikes
fixed first, three searches, the four papers read in full, then an attack.

- **The report:** [reports/Active inference.md](reports/Active%20inference.md). Its answer: no. The framework chooses
  by what the agent prefers to see plus what it would learn, and in every working system found the preferences were
  typed in by the builder or were the reward. So it names the step the three earlier reports stopped at (with no
  score, what is good?) and does not fill it. Nothing to build now. Its section 6 has a fact from our own log worth
  knowing by itself: choosing by survival and newness about doubles the score in Off Line and costs about a quarter
  of it in Asteroid Capitalist, so no sign we have goes with the score in both.
- **The attack changed it:** 12 of the first draft's claims were wrong or unsupported, among them the check on saved
  runs it proposed, which cannot be done with the runs on this machine. Its section 10 lists each.
- **The question, written first:**
  [00_question_and_clauses.md](research_notes/Active%20inference/00_question_and_clauses.md).
- **The notes:** [research_notes/Active inference/](research_notes/Active%20inference/), one file a theme, each ending
  in a table of its sources with links. `papers_supplied_by_owen.md` covers the four papers, with a line number for
  every quotation. The papers themselves are not in the repo. The attack is in `adversary_report.md`.
- **Nothing was downloaded** into the repo, and nothing was tested on a game.

## Other teams' public notebooks

Read for ideas, which are written again as our own and credited (D37). Read on 2026-12-28, from the pages' own
text. Their figures are theirs, not checked here.

- **[GGA 0.410, Adaptive Coach + Failure Notes](https://www.kaggle.com/code/alexchilton/gga-0-410-adaptive-coach-failure-notes)**
  (alex chilton, Apache 2.0). By its own account a reading of other people's agent (dosjannazirbayev's v34, by way of
  flexonafft), with credits to about a dozen more. What runs:
  - **A fast actor and a coach.** The actor answers every step. One coach conversation a game runs in the background, and
    its replies become the actor's notes. The model is Qwen3.8-Flash-Next at 4 bits.
  - **The coach says whether the game is live or by turns.** By turns, a move is played once and the actor waits for a
    still screen. This is the "play style" of D37.
  - **The coach writes small controllers** for fast games: a function that runs every 0.2 s on the pixels (motion,
    colour, position). This is what our plan calls Watchers.
  - **Failure notes:** after a game over the coach writes one cause and one change, and the last three go into later
    prompts. A score that stays flat over three coach calls and 45 s brings a warning to change course.
  - **The four sample games are played by scripted solvers** (Tong Hui Kang's), and every other game by the model.
  - **Its own measurements:** the same code read 0.410 and 0.358 on the board. Fine-tuning did not help, and a larger
    model did (2B to 35B: about +0.23 on ten held-out games). A fast controller with no language model scored 0.014
    to 0.021, even when it searched with the true score.
- **[The practice pack](https://www.kaggle.com/datasets/teddybrown414/gga-practice-pack)** (teddybrown414): the 14
  games we test on (D37, [log](../experiments/log.md)).
- **Forum, [topic 766155](https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/766155)** (Arizal
  Muluk): three pack games score 0 for every agent. For two public notebooks the pack and the board agreed on the
  order. Taking the sample-game solvers to score about 1, those notebooks' mean on the hidden public games comes to
  0.10 and 0.15.

## Organisers' site

`site/` holds the pages and raw leaderboard data from [generalistgaming.org](https://generalistgaming.org/),
leaderboard dated 2026-11-21:

- Each game runs 10 minutes and scores from 0 (doing nothing) to 1 (the optimal score in that time).
- This is not Kaggle's scale: there, a human baseline scores 1.
- A human player scores 0.701 here. The best listed model scores 0.332 (GPT-6.2 Astra, medium reasoning).
- The agent gets a short description of each game and keeps its memory from one game to the next.
- Their paper, "Evaluating Real-Time Generalist Gaming Agents Across a Massive Number of Games", was
  listed as "arXiv soon", so it is not here yet.
