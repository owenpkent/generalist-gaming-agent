# Exploration, reflection and LLM-written controllers for unknown games (searched 2026-12-28)

How sure: nothing here was read in full by me. "abstract only" = the arXiv abstract page. "secondhand" = a small fetch model's summary of the page or full text (often truncated), a README or a search snippet. Check any number against the paper before relying on it. "Size n/s" = PDF size not shown. Licences marked "(GitHub API)" were looked up on 2026-12-28; "none" means GitHub reports no licence, so treat the code as all rights reserved. No page seen contained instructions aimed at the reader.

## Q1. Which methods improved play within minutes of experience, with no gradient steps, and by how much?

### Takeaway
I found no result measured in wall-clock minutes on unseen real-time browser games. The closest gains without gradients are: rewriting a text "skill" between episodes (+130% to +437% on one UE5 game), graph-based exploration and verified code world models on turn-based ARC-AGI-3, and LLM-revised controllers on Atari, all with far more experience or compute than one short contest run.

### Cited Findings

Exploration and controls (objective a)
- **Graph-Based Exploration for ARC-AGI-3 Interactive Reasoning Tasks.** Rudakov et al. 2025-12-30. [2512.24156](https://arxiv.org/abs/2512.24156). 486 KB. Code [just-explore](https://github.com/dolphin-in-a-coma/arc-agi-3-just-explore) (MIT, GitHub API). Sure: abstract only, plus README secondhand.
  - No LLM, no training: segment the frame, mask status bars, rank click targets by how button-like they look, keep a state graph, try untested actions. Cheapest baseline idea for working out controls.
  - Abstract: median 30 of 52 levels on six games, 3rd on the preview private board. [README](https://github.com/dolphin-in-a-coma/arc-agi-3-just-explore): 12 of 25 private levels officially, median 17 after a bug fix.
- **StochasticGoose** (ARC-AGI-3 preview winner). Dries Smit, Tufa Labs. 2025. [Repo](https://github.com/DriesSmit/ARC3-solution), no licence (GitHub API). Sure: secondhand.
  - A CNN learns online which actions change the frame and explores those (this does use gradient steps). "Did the screen change" is a free signal for control discovery.
  - A third-party summary gives 12.58% for first place ([compsearch summary](https://compsearch.dev/competition/arc-prize-2026-arc-agi-3/summary)); the [Medium write-up](https://medium.com/@dries.epos/1st-place-in-the-arc-agi-3-agent-preview-competition-49263f6287db) refused the fetch (403).
- **Explore Before You Solve.** Liew Keong Han. 2026-05-25. [2605.25931](https://arxiv.org/abs/2605.25931). Size n/s. [Code](https://github.com/farmountain/aera-arc3-paper) (authors say CC0; GitHub API says NOASSERTION). Sure: abstract only.
  - Explore/verify/plan agent with a 0.5B model scores 0.2116 on public games against 0.0 for random and no-explore.
  - Warns that the public games fall to trivial strategies, so small-set scores mislead.
- **How Many Exposures Does a World Model Need?** Onoda et al. 2026-11-09, v3 12-21. [2611.12324](https://arxiv.org/abs/2611.12324). Size n/s (39 pages). [WARC](https://github.com/third-intelligence/WARC) (CC0-1.0, GitHub API). Sure: abstract only.
  - Pretrained frame predictor with test-time training triples a graph explorer's efficiency score on unseen ARC-AGI-3 games.
  - Uses gradient steps at test time and is grid-based; relevant for how few exposures a mechanic needs.
- **Twin: Playing an Unknown Game with a Test-Time Digital Twin.** Skoutnev et al. v2 listed 2026-12-08. [2608.14490](https://arxiv.org/html/2608.14490). Size n/s. [Code](https://github.com/Alexyskoutnev/TWIN-ARC-AGI-3) (MIT, GitHub API). Sure: secondhand.
  - Score 93.3 and 23/25 public games against 7.8 for direct play and 61.1 for the same coding harness without the twin; goals guessed from visual progress cues before any reward (first guess right on 156 of 179 levels).
  - Cost: GPT-5.6 Sol, 2.6 billion tokens, 91.4 hours. Not reachable offline or in minutes.
- **Look Before You Leap: Autonomous Exploration for LLM Agents.** Ye et al. 2026-05-15. [2605.16143](https://arxiv.org/abs/2605.16143). 1,088 KB. No code listed. Sure: abstract only.
  - A goal-free probing phase for action semantics, then a structured summary of preconditions and failures.
  - Abstract gives no numbers; environments are not games from pixels as far as seen.
- **Evolving Pixel-Based Game Agent (EPGA).** Liu et al. 2026-11-27. [2611.36945](https://arxiv.org/abs/2611.36945). 2,692 KB. No code listed. Sure: abstract only.
  - Object discovery, confidence-guided action updating and progress tracking from raw pixels, no predefined action space.
  - Tested only on slow strategy games (Slay the Spire, Civilization V).
- **GameReplica.** Qiao et al. 2026-09-15, v2 11-16. [2609.22308](https://arxiv.org/abs/2609.22308). Size n/s. [Project page](https://qqqqqqby.github.io/GameReplica/), no repo listed. Sure: abstract only.
  - 25 web games whose rules must be found by probing; most failures of weaker models happen during exploration, before any code.
  - Best model 71.6% overall, others 4.0% to 43.0%.
- **Mastering Atari 2600 Games with Discovered Options.** [2610.03604](https://arxiv.org/pdf/2610.03604). Authors, date detail, size, code not retrieved. Sure: secondhand (search snippet).
  - Skill discovery without task reward; it is RL with training, so background only.

Reflection, memory, in-context improvement (objective b)
- **OmniGameArena** (Improvement Dynamics). Lin et al. 2026-06-08. [2606.09826](https://arxiv.org/html/2606.09826). Size n/s. [Code](https://github.com/mxlin043/OmniGameArena) (Apache-2.0, GitHub API). Sure: secondhand.
  - Play 5 episodes, reflect, rewrite a text skill, repeat: best-round gains on LastStand +0.54 to +0.70 survival fraction (+130% to +437%); 11 to 44 more orders on SharedFloor.
  - Peak is mid-curve, some models then lose 0.40 to 0.52; transfer to variants can be negative. Keep the best version, not the last.
- **General Modular Harness for LLM Agents in Multi-Turn Gaming Environments.** Zhang et al. 2025-07-15. [2507.11633](https://arxiv.org/html/2507.11633v1). Size n/s. Code not stated on page; related [GamingAgent](https://github.com/lmgame-org/GamingAgent) (MIT). Sure: secondhand.
  - o4-mini zero-shot to memory-only: 2048 97.6 to 115.1, Candy Crush 110.7 to 202.3, no gain on Sokoban or Tetris. Perception-only: Tetris 15.0 to 38.0, Sokoban 1.3 to 5.3.
  - Memory helps long-horizon games, perception helps spatial ones. One table cell looked anomalous in the summary; verify.
- **lmgame-Bench: How Good are LLMs at Playing Games?** Authors not retrieved. 2025, ICLR 2026. [2505.15146](https://arxiv.org/abs/2505.15146). Size n/s. [GamingAgent](https://github.com/lmgame-org/GamingAgent) (MIT). Sure: secondhand (search snippet).
  - Toggleable perception, memory and reasoning modules; harness improves all models.
- **Learn2Play Bench.** Li et al. 2026-10-06, v2 10-08. [2610.08215](https://arxiv.org/abs/2610.08215). Size n/s. [Project page](https://liushiliushi.github.io/learn2play-bench-website/), no repo listed. Sure: abstract only.
  - Full records of actions and feedback support learning better than summaries into rules; humans vary strategies more and repeat less.
  - Text games only; no numbers in abstract.
- **The Idea Gap: Why Open LLM Agents Fail New Environments.** Dwivedi et al. 2026-12-05. [2612.08999](https://arxiv.org/abs/2612.08999). Size n/s. [Code](https://github.com/maestrosatyam/arc-prize-2026) (NOASSERTION). Sure: abstract only.
  - In 22 of 35 failures the agent understood mechanics but lacked the key idea; supplying it raised cleared levels 90 to 116 of 157.
  - The agent's self-written ideas did worse than none. A direct caution on self-reflection.
- **RSIGames-Play.** Wang et al. 2026-12-10. [2612.17004](https://arxiv.org/abs/2612.17004). Size n/s (51 pages). [Code](https://github.com/Coolnextai/RSIGames-Play) (Apache-2.0). Sure: abstract only.
  - Learned rules must cite confirmed action outcomes and pass a two-arm test; a learner wrote a 17-rule controller winning 28/30 sealed seeds.
  - Guards against reflection learning from actions that never happened.
- **Meta-RL Induces Exploration in Language Agents (LaMer).** Jiang et al. 2025-12-18, ICLR 2026. [2512.16848](https://arxiv.org/abs/2512.16848). Size n/s. No code listed. Sure: abstract only.
  - Reflection across episodes adapts without gradients at test time, but the policy was RL-trained first; +11% Sokoban, +14% MineSweeper, +19% WebShop over RL baselines.
- **AstronautBench.** Yu, Tian. 2026-11-19. [2611.26910](https://arxiv.org/abs/2611.26910). Size n/s (11 pages). No code listed. Sure: abstract only.
  - Over 8 loops of Outer Wilds, correct answers rose 14.6% to 26.8%, no new facts after loop 3.
  - Knowledge, evidence and progress did not move together.
- **EMemBench.** Authors not retrieved. 2026-01. [2601.16690](https://arxiv.org/html/2601.16690v1), [ACL](https://aclanthology.org/2026.findings-emnlp.905/). Size, code not retrieved. Sure: secondhand.
  - Memory agents help on text games; gains on visual games are small or negative.
- **Hierarchical Experimentalist Agents.** [2606.29315](https://arxiv.org/pdf/2606.29315). Authors, size, code not retrieved. Sure: secondhand.
  - Episodic retrieval fell below zero-shot on interactive games with gpt-oss-120b; a distilled skill bank helped.
- **AgentOdyssey.** [2606.24893](https://arxiv.org/pdf/2606.24893). Authors, size, code not retrieved. Sure: secondhand.
  - Long-context agent's action diversity collapsed over long play.
- **Reflexion.** Shinn et al. 2023-03 (v4 10-10). [2303.11366](https://arxiv.org/abs/2303.11366). 386 KB. [Code](https://github.com/noahshinn/reflexion) (MIT). Sure: abstract only.
  - Seed method: verbal failure notes across attempts. HumanEval 91% against 80% for GPT-4; needs a success/failure signal, which this contest does not give.
- **Voyager.** Wang et al. 2023-05. [2305.16291](https://arxiv.org/abs/2305.16291). 13,649 KB. [Code](https://github.com/MineDojo/Voyager) (MIT). Sure: abstract only.
  - Seed method for a code skill library (3.3x more items); relies on game APIs and state, not pixels.
- **Intelligent Go-Explore.** Lu, Hu, Clune. 2024-05 (v4 2025-02). [2405.15143](https://arxiv.org/abs/2405.15143). 315 KB. [Code](https://github.com/conglu1997/intelligent-go-explore) (MIT). Sure: abstract only.
  - A model judges which states are interesting to return to; text environments, needs state restore.
- **Atari-GPT.** Waytowich et al. 2024-08. [2408.15950](https://arxiv.org/abs/2408.15950). Size, code not retrieved. [Project](https://sites.google.com/view/atari-gpt/). Sure: secondhand.
  - Direct per-frame play by frontier multimodal models reached 10% to 25% of human; added demonstrations had little effect.
- **LMAct.** [2412.01441](https://arxiv.org/html/2412.01441v3). Authors, size, code not retrieved. Sure: secondhand.
  - In-context imitation from long demonstration contexts works for some models; contrasts with Atari-GPT.
- Also listed for Orak: reflection-planning 38.9, reflection 36.1, planning and zero-shot 33.3 (GPT-4o). Authors not retrieved, 2025-06, [2506.03610](https://arxiv.org/html/2506.03610), size n/s, [code](https://github.com/krafton-ai/Orak) (MIT). Sure: secondhand.
  - Module ablations on commercial games; agents there get harness access that this contest does not.

### Inferences
- With no score given, any Reflexion-style loop needs its own judge of failure (game-over screen, stall, no screen change). That judge is the weak link.
- Evidence favours short factual notes tied to observed outcomes ("key X moved the object") over self-generated strategy ideas (Idea Gap, Learn2Play, RSIGames-Play).

### Gaps
- No controlled "minutes of play, no gradients" comparison on real-time pixel games was found.
- No paper found that measures control discovery (which key does what) in real-time browser games against a baseline.

## Q2. Which methods have an LLM write a controller or rule set that runs without the LLM in the loop, and where did it work or fail?

### Takeaway
Writing code beats per-step model calls on several recent game suites, but most strong results use object-level state or grid input, or large construction budgets. From raw pixels, perception is the usual failure point.

### Cited Findings

Directly on real-time visual games
- **Think Offline, Act in Real Time (SIGame).** Qiu et al. 2026-11-18. [2611.24590](https://arxiv.org/html/2611.24590). Size n/s. [Code](https://github.com/TabibitoQZP/SIGame) (none). Sure: secondhand.
  - GameWorld, 170 tasks: Qwen3.8-27B writing and revising a pixel-reading program (up to eight 60 s runs) gets 47.80% progress, 27.79% success against 30.90%/12.65% for a trained 2B controller; on a 31-task subset 32.3% against 26.46% direct control, and 32.26% from a single initial frame.
  - Open model, pixels only, no model at play time. Four independent developers, best taken: 65.21%. The most directly relevant paper found.
- **From Watching to Playing (PlaySmith).** Tong et al. 2026-11-26. [2611.35702](https://arxiv.org/html/2611.35702). Size n/s. No code listed. Sure: secondhand.
  - Code world model plus controller on 8 browser games: normalised mean 0.103 (direct VLM) to 0.299, step latency 4.5 s to 0.29 s. Separates the player's effects from background motion by pairing actions with object displacements.
  - Gets native score and end signals from the benchmark and 6 construction episodes; fails on small or rare objects; Happy Hop near zero.
- **Can VLMs Synthesize Executable Game-Playing Programs? (PlayScriptBench).** Tong et al. 2026-11-25. [2611.27741](https://arxiv.org/html/2611.27741). Size n/s. No code seen. Sure: secondhand.
  - 16 HTML5 games, 13 models, rules plus screenshot: average joint score only 0.155, best 0.265.
  - Failures: guessed colour thresholds, perception errors cascading, code that runs but plays badly. Removing the API-building stage cut strategy score 0.255 to 0.036.
- **Code to Control.** Ahmed, Tenenbaum, Bates, Gershman. 2026-09-30. [2609.38733](https://arxiv.org/html/2609.38733). Size n/s. [Code](https://github.com/ZerghamAhmed/code-to-control) (MIT). Sure: secondhand.
  - LLM revises a Python reflex controller after each episode: Pong +18 against -17 for ReAct; beats WorldCoder and ReAct on six Atari games; 11 microseconds per action. Flappy Bird solved in 20 calls.
  - Object-level state (OCAtari), not pixels, and uses the return. Revision not monotonic: 72% of episodes scored below the run's best.
- **Learning Game-Playing Agents with Generative Code Optimization.** Kuang et al. 2025-08-27. [2508.19506](https://arxiv.org/abs/2508.19506). 479 KB. No code listed. Sure: abstract only.
  - Python Atari policies refined from execution traces, competitive with deep RL; object-level observations (secondhand).
- **Code Evolution for Control.** Guo et al. 2026-01-11. [2601.06845](https://arxiv.org/abs/2601.06845). 31 KB as shown. [EvoControl](https://github.com/pgg3/EvoControl) (MIT). Sure: abstract only.
  - Evolves populations of policy programs; needs a scoring objective.
- **MEMENTO.** Sygkounas et al. 2026-07-24. [2607.22832](https://arxiv.org/abs/2607.22832). 22,395 KB. [Code](https://github.com/sygkounas/MEMENTO) (none). Sure: abstract only.
  - Evolves the evaluator first, then code policies; robotics, not games. Relevant because we also lack a score.
- **Continuation-Guided LLM Evolution of Program Policies in Craftax.** [2611.19537](https://arxiv.org/pdf/2611.19537). Authors and content not retrieved. Sure: secondhand (title only).
- **Code as Policies.** Liang et al. 2022-09. [2209.07753](https://arxiv.org/abs/2209.07753). 9,117 KB. [Project](https://code-as-policies.github.io). Sure: abstract only. Seed for the controller idea.
- **Eureka.** Ma et al. 2023-10. [2310.12931](https://arxiv.org/abs/2310.12931). 3,306 KB. [Code](https://github.com/eureka-research/Eureka) (MIT). Sure: abstract only. Seed for LLM-written progress/reward functions (beats human rewards on 83% of 29 tasks, simulator state).

Rule induction and world models as code (objective c)
- **Executable World Models for ARC-AGI-3 in the Era of Coding Agents.** Rodionov. 2026-05-06. [2605.05138](https://arxiv.org/abs/2605.05138). Size n/s. [Code](https://github.com/astroseger/arc-3-agents-baseline1) (MIT). Sure: secondhand.
  - Python world model checked against past frames, plans halt on first misprediction.
  - Numbers conflict: [v1 text](https://arxiv.org/html/2605.05138v1) says mean RHAE 32.58%, 7 games solved; a search summary of a later abstract says 58.12%, 15 games; Twin and OPINE cite about 63.8. Failures: early tunnel vision, weak planning, high variance.
- **OPINE-World.** Courtis, Li, Sanner. 2026-07 (v2 07-15). [2607.01531](https://arxiv.org/html/2607.01531v2). Size n/s. No code seen. Sure: secondhand.
  - Object-factored code model; probes objects whose type or effect is most uncertain; 78.4 and 20/25 games against 63.8 baseline. No ablations.
- **Tycho.** Lehmann, Aioanei, Vahdati. 2026-07-29. [2607.28287](https://arxiv.org/html/2607.28287v1). Size n/s. [Code](https://github.com/NIMI-research/Tycho) (Apache-2.0). Sure: secondhand.
  - Ablation on the same model: no world model 79.07, single agent 85.36, orchestrator 88.49. Cost several thousand dollars per 25-game run.
- **PoE-World.** Piriyakulkij et al. 2025-05 (v4 11-19), NeurIPS 2025. [2505.10819](https://arxiv.org/abs/2505.10819). 32,231 KB. [Code](https://github.com/topwasu/poe-world) (MIT). Sure: abstract only plus secondhand.
  - Many small LLM-written rules, weighted; learns Pong and Montezuma dynamics from few observations (object-level).
- **Code World Models for General Game Playing.** Lehrach et al. (DeepMind). 2025-10-06, ICLR 2026. [2510.04542](https://arxiv.org/abs/2510.04542). 500 KB. No code listed. Sure: abstract only.
  - LLM writes the game in Python from rules plus trajectories, then classic search; matches or beats Gemini 2.5 Pro in 9/10 board-style games.
- **When a Verified World Model Still Loses.** Aguilar Martin. 2026-07-15. [2607.14169](https://arxiv.org/abs/2607.14169). About 100 KB as shown. [Code](https://github.com/JaviMaligno/code-world-models) (Apache-2.0). Sure: abstract only.
  - Models can be 100% accurate on sampled transitions and still lose because of one rare missing rule. Test by playing, not by prediction accuracy.

### Inferences
- A practical shape: during the first seconds, a local model writes or parameterises a pixel controller from a few frames and the brief, then the controller plays while the model revises it in the background. SIGame and Code to Control support this shape; neither tests it under a single few-minute attempt with no score.
- Turn-based world-model-and-search methods do not transfer to real-time games without large changes.

### Gaps
- No method found that writes a controller from pixels with no score or end signal at all.
- Licences for PlaySmith, PlayScriptBench, OPINE-World and Code World Models could not be established (no repo found).

## Q3. What is known about detecting progress (score, level, death) from pixels alone?

### Takeaway
Very little is game-specific. What exists: ordering frames with a vision-language model as a progress estimator, visual cues used to propose goals, and checkpoint image matching (which needs per-game references).

### Cited Findings
- **Vision Language Models are In-Context Value Learners (GVL).** Ma et al. 2024-11-07. [2411.04549](https://arxiv.org/abs/2411.04549). 26,156 KB. [Project](https://generative-value-learning.github.io/), no repo listed. Sure: abstract only.
  - Estimates task progress by asking a VLM to order shuffled frames, zero-shot or few-shot, across 300+ real-world tasks. Robotics; untested on games as far as seen.
- **Rank-Then-Act.** Maksyuta et al. 2026-07-02. [2607.01897](https://arxiv.org/abs/2607.01897). 2,768 KB. No code listed. Sure: abstract only.
  - Fine-tunes a VLM offline to rank frames by progress and uses rank correlation as reward; tested on PyBoy games. Needs expert video and training.
- **VITA** [2506.10085](https://arxiv.org/html/2506.10085) (zero-shot value with test-time adaptation) and **VICTR** [2611.08698](https://arxiv.org/html/2611.08698v1) (progress in context from a reference demo). Authors, size, code not retrieved. Sure: secondhand. Both robotics.
- **PlaySuite.** [2610.07127](https://arxiv.org/html/2610.07127). Authors, size, code not retrieved. Sure: secondhand.
  - A video judge model extracts milestones (score increase, new level, completion) on a five-level scale. Offline judging, but a ready list of signals.
- Twin proposes goal states from visual progress signals and accepts a goal only if false on all earlier frames; a level change confirms it. [2608.14490](https://arxiv.org/html/2608.14490)
- PlayScriptBench and PlaySmith are given score and end signals rather than detecting them. [2611.27741](https://arxiv.org/html/2611.27741), [2611.35702](https://arxiv.org/html/2611.35702)
- ARC-AGI-3 work uses the score change the environment reports, and StochasticGoose and graph exploration use frame change and status-bar masking. [2612.07885](https://arxiv.org/html/2612.07885v1), [just-explore](https://github.com/dolphin-in-a-coma/arc-agi-3-just-explore)

### Inferences
- Generic heuristics (large sudden screen change, return to an earlier menu-like frame, small region of digit-like changes) are not validated by any paper found here; they would need our own tests.
- Frame-ordering prompts to a local VLM are a cheap experiment that can be checked against our local score readers.

### Gaps
- No paper found on detecting score, level or death/game-over from pixels in unseen games with measured accuracy.

## Q4. Which ARC-AGI-3 entries or write-ups are public, and what did the leaders do?

### Takeaway
The 2026 final results were published 2026-12-04 with code and write-up links; winners ran open-weight models offline as coding agents that write Python to inspect frames, test rules and simulate before acting.

### Cited Findings
- **ARC Prize 2026 Results and Analysis.** Mike Knoop. 2026-12-04. [arcprize.org](https://arcprize.org/blog/arc-prize-2026-results-analysis). Sure: secondhand. Private scores, 4,923 teams:

| Place | Team | Score | Code | Write-up |
|---|---|---|---|---|
| 1 | Tufa Labs | 72.56% | [notebook](https://www.kaggle.com/code/jeroencottaar/tufa-labs-arc3-final-solution) | [write-up](https://www.kaggle.com/competitions/arc-prize-2026-arc-agi-3/writeups/general-approaches-now-beat-domain-specific-tricks) |
| 2 | Chen, Fields Model | 71.16% | [notebook](https://www.kaggle.com/code/threerabbits/arc-code-hs110-click?scriptVersionId=362591255) | [preprint](https://preprints.friederrrr.org/ARC_Prize_2026_Chen_Frieder.pdf) |
| 3 | NVARC3 | 59.30% | [notebook](https://www.kaggle.com/code/eladsarafian/arc3-c237-j30vfh-20261102) | [write-up](https://www.kaggle.com/competitions/arc-prize-2026-arc-agi-3/writeups/arc-agi-3-nvidia-team-solution) |
| 4 | xz | 56.68% | [notebook](https://www.kaggle.com/code/xiaoz259/arc3-solution-2) | [write-up](https://www.kaggle.com/competitions/arc-prize-2026-arc-agi-3/writeups/public-lb-4th) |
| 5 | Zatravkin and co | 55.67% | [notebook](https://www.kaggle.com/code/grigoriyzatravkin/franzen-bulletk400hb1101) | [write-up](https://www.kaggle.com/competitions/arc-prize-2026-arc-agi-3/writeups/6th-public-54-55-let-the-model-tell-you-where-t) |

  - The post says winning solutions are open source and run offline; it names no licences (check each Kaggle page).
  - Tufa used nearly the same Python harness as for static puzzles; the agent could write an emulator and try a plan before spending a move. [same source]
- **No Silver Bullets for Top-Ranked ARC-AGI-2 and 3 Agents** (2nd place report). Chen, Frieder. 2026-12-04. [2612.07885](https://arxiv.org/html/2612.07885v1). Size n/s. Paper CC BY 4.0. [ARC-Forge](https://github.com/fieldsmodelorg/ARC-Forge) (MIT-0, GitHub API). Sure: secondhand.
  - One Codex agent per game, `act` command, notes and scripts on disk, click report, reread notes after compaction; Qwen3.8-Flash-Next.
  - Ablations: a reviewer agent netted about zero; compaction at every level hurt (32.08 vs 36.20); medium vs low effort +20.97; animation frames as PNG 18/24 vs 11 to 15 for mp4.
- **Duck Harness** (Milestone 1 winner). Bessis, Cottaar et al. 2026-07-01. [tufalabs.ai](https://tufalabs.ai/research/duck-harness/). [Code](https://github.com/Tufalabs/duck-harness) (no licence). Sure: secondhand.
  - Qwen 3.6 27B in a Python REPL with frames as variables, image plus text grid, old messages evicted. Public-set score 1.60 +/- 0.45. No ablations.
- **Milestone 2 write-up on Duck.** Daniel Franzen. 2026. [WRITEUP.md](https://github.com/da-fr/arc-agi-3-solution/blob/main/WRITEUP.md), repo Apache-2.0 (GitHub API). Sure: secondhand. Public score 27.89.
  - Helped (no per-change numbers): animation frames to code, 10x image upscaling, difference images, the fatal frame after game over, undo, persistent helper functions, turning OFF the structured text world model once context was larger.
  - Did not help: summarising old context, repeated-state and no-op guards, death-ledger guidance, composite animation images.
- **SARBLOH / Perception, Not Planning, Governs ARC-AGI-3.** Banwait. 2026-11-04. [2611.06793](https://arxiv.org/abs/2611.06793). Size n/s. [Code](https://github.com/Harsidak/SARBLOH) (MIT-0). Sure: abstract only.
  - Parameter-free object extraction and tracking before the LLM: rubric 3/28 to 25/28, about 89% fewer tokens, 16.53 hidden score. Invariants held; single-frame affordance guesses were unreliable.
- **ARC-AGI-3 preview** entries: see StochasticGoose and graph exploration under Q1. A second place "Blind Squirrel" at 6.71% appears only in a search summary ([compsearch](https://compsearch.dev/competition/arc-prize-2026-arc-agi-3/summary), secondhand).
- Resource lists, not checked: [arc.markbarney.net](https://arc.markbarney.net/home), [arcagibook](https://arcagibook.com/arc-agi-3/).

### Inferences
- ARC-AGI-3 allows hours per run, pauses while the model thinks, and reports level completion. Its methods are upper bounds for a few-minute, real-time, no-score contest. The transferable parts are cheap perception, code tools, click reports, frame differences and keeping the fatal frame.

### Gaps
- Kaggle write-up bodies are script-rendered and could not be read; the Tufa, NVARC3, xz and Zatravkin final methods are not described here. A summary of an "NVIDIA team" write-up (96 games in parallel, Python tool, notes kept across trims, about 2,000 synthetic games) is from a search snippet and not confirmed to be NVARC3.

## Reading the rules from a manual or instructions (objective d)

### Takeaway
Manual-reading work is mostly 2023; 2026 activity is thin and mostly folded into code world models or controller synthesis that take the rules text as input.

### Cited Findings
- **Read and Reap the Rewards.** Wu et al. 2023-02 (v4 2024-07). [2302.04449](https://arxiv.org/abs/2302.04449). Size n/s. No code listed. Sure: abstract only.
  - Extracts from Atari manuals which object contacts are good or bad and gives auxiliary reward; used to speed RL, but the extraction step fits our text brief.
- **SPRING.** Wu et al. 2023-05 (v3 12-11). [2305.15486](https://arxiv.org/abs/2305.15486). 3,839 KB. [Code](https://github.com/Holmeswww/SPRING) (MIT). Sure: abstract only.
  - Question-graph over the game's paper beats 1M-step RL on Crafter with no training; needs a text observation of state.
- **Tutorial Agentic Learning** (learning from tutorial videos). [2611.01460](https://arxiv.org/html/2611.01460v1). Authors, size, code not retrieved. Sure: secondhand. Chess and Photoshop only.
- **AutoManual.** [2405.16247](https://arxiv.org/pdf/2405.16247). Authors, size, code not retrieved. Sure: secondhand. Agent writes its own manual from interaction (text environments).
- PlayScriptBench gives rules plus one screenshot and still scores low; Code World Models use rules plus trajectories and do well on simple board-style games. [2611.27741](https://arxiv.org/html/2611.27741), [2510.04542](https://arxiv.org/abs/2510.04542)

### Gaps
- No 2025 to 2026 paper found that isolates how much a short text brief improves play of an unseen action game.

## Q5. Which papers release code (repo and licence)?

### Takeaway
Most ARC-AGI-3 and controller work has public repos, mostly MIT or Apache; several relevant ones have no licence.

### Cited Findings
Licences from the GitHub API (`gh api repos/<name>`) on 2026-12-28.

| Repo | Licence |
|---|---|
| [dolphin-in-a-coma/arc-agi-3-just-explore](https://github.com/dolphin-in-a-coma/arc-agi-3-just-explore) | MIT |
| [ZerghamAhmed/code-to-control](https://github.com/ZerghamAhmed/code-to-control) | MIT |
| [Alexyskoutnev/TWIN-ARC-AGI-3](https://github.com/Alexyskoutnev/TWIN-ARC-AGI-3) | MIT |
| [astroseger/arc-3-agents-baseline1](https://github.com/astroseger/arc-3-agents-baseline1) | MIT |
| [topwasu/poe-world](https://github.com/topwasu/poe-world) | MIT |
| [pgg3/EvoControl](https://github.com/pgg3/EvoControl) | MIT |
| [fieldsmodelorg/ARC-Forge](https://github.com/fieldsmodelorg/ARC-Forge) | MIT-0 |
| [Harsidak/SARBLOH](https://github.com/Harsidak/SARBLOH) | MIT-0 |
| [NIMI-research/Tycho](https://github.com/NIMI-research/Tycho) | Apache-2.0 |
| [Coolnextai/RSIGames-Play](https://github.com/Coolnextai/RSIGames-Play) | Apache-2.0 |
| [mxlin043/OmniGameArena](https://github.com/mxlin043/OmniGameArena) | Apache-2.0 |
| [da-fr/arc-agi-3-solution](https://github.com/da-fr/arc-agi-3-solution) | Apache-2.0 |
| [JaviMaligno/code-world-models](https://github.com/JaviMaligno/code-world-models) | Apache-2.0 |
| [third-intelligence/WARC](https://github.com/third-intelligence/WARC) | CC0-1.0 |
| [farmountain/aera-arc3-paper](https://github.com/farmountain/aera-arc3-paper) | NOASSERTION (authors say CC0) |
| [maestrosatyam/arc-prize-2026](https://github.com/maestrosatyam/arc-prize-2026) | NOASSERTION |
| [Tufalabs/duck-harness](https://github.com/Tufalabs/duck-harness) | none |
| [DriesSmit/ARC3-solution](https://github.com/DriesSmit/ARC3-solution) | none |
| [TabibitoQZP/SIGame](https://github.com/TabibitoQZP/SIGame) | none |
| [sygkounas/MEMENTO](https://github.com/sygkounas/MEMENTO) | none |
| [noahshinn/reflexion](https://github.com/noahshinn/reflexion), [MineDojo/Voyager](https://github.com/MineDojo/Voyager), [eureka-research/Eureka](https://github.com/eureka-research/Eureka), [Holmeswww/SPRING](https://github.com/Holmeswww/SPRING), [conglu1997/intelligent-go-explore](https://github.com/conglu1997/intelligent-go-explore) | MIT |
| [balrog-ai/BALROG](https://github.com/balrog-ai/BALROG) (benchmark, not reviewed here), [krafton-ai/Orak](https://github.com/krafton-ai/Orak), [lmgame-org/GamingAgent](https://github.com/lmgame-org/GamingAgent), [BAAI-Agents/Cradle](https://github.com/BAAI-Agents/Cradle) (screen-and-keyboard agent framework, not reviewed here) | MIT |

Training-based neighbours seen but outside the no-gradient scope (both abstract only, size 10,041 KB and n/s): **Game2Player**, Jiang et al. 2026-11-18, [2611.24154](https://arxiv.org/abs/2611.24154), [project](https://game2player.github.io), no repo (568 web games, progress 14.3% to 31.2%; GameWorld 30.0% to 53.1%). **Apprentice**, Zhou et al. 2026-11-27, [2611.37849](https://arxiv.org/abs/2611.37849), no repo (programmatic experts as demonstrators, +39.7% success over best VLM baseline). Both matter as ways to pre-train on our own web games.

### Inferences
- Start reading with: SIGame, PlaySmith, PlayScriptBench, the Franzen write-up, No Silver Bullets, just-explore, Code to Control, OmniGameArena.

### Gaps
- Licences of the Kaggle notebooks were not checked.
