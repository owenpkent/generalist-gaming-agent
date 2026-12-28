# Contest notebooks and similar contests (collected 2026-12-28)

How to read the tags on each item: **[full]** = page or file read in full; **[summary]** = abstract, README head, truncated file or machine-summarised fetch only; **[second]** = secondhand (reported by another source, page not read here). Kaggle pages (code, discussion, data) return only the page title without a browser session, so **every Kaggle notebook and forum item below is [second]**, mostly from the research snapshot by GitHub user Junaid2-7777. Licence "none" means GitHub shows no licence (treat as not reusable). No page contained instructions addressed to the researcher.

Main secondhand source: **"Generalist Gaming Agent" research snapshot**, Junaid2-7777, 2026-12-20, https://github.com/Junaid2-7777/Generalist-Gaming-Agent , MIT. Plan only (no agent built), but holds `docs/evidence/notebooks.csv` (223 scored notebook links, 94 owners), `discussions.csv` (61 forum topics with one-line summaries) and `repositories.csv` (52 repos pinned by commit). Best single index found. [summary]

## Q1. Which public notebooks, repos, datasets and write-ups exist for this contest, what do they claim, what is the idea, and do they use a model?

### Takeaway
The public scene is one family: a large vision-language model (mostly Qwen3.8-Flash-Next) as a fast actor plus a slow "coach" that keeps notes and sometimes writes controller code, with hand-written solvers for the four sample games bolted on; best scored public notebook 0.429, leader 0.588 (as of Dec 20). No-model agents sit at about 0.196 to 0.215 and that comes almost wholly from sample-game specialists.

### Cited Findings

**Kaggle notebooks, with a model** (all [second], scores as shown on Kaggle on Dec 20, licence unverified except where stated; URL prefix is https://www.kaggle.com/code/)
- ozertuu, "GGA agent 0.429" V21, **0.429**: opening probe, four specialist paths, Qwen3.8 image actor, stateful coach, turn mode, controller trials, motion and grid tools. **Apache-2.0** (copy and licence in [alpatrykos repo](https://github.com/alpatrykos/generalist-gaming-agent), 2026-12-08). [Notebook](https://www.kaggle.com/code/ozertuu/gga-agent-0-429?scriptVersionId=378721190); [Junaid2-7777 summary](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/public-work.md)
- dennis6886 0.420 (V70), "Qwen actor and background coach", later adds short diagnostic actions after failed moves ([link](https://www.kaggle.com/code/dennis6886/gga-agent-qwen-actor-and-background-coach)); kindasomethin **0.415**, "thinking coach, fast actor, turn mode", longer coach memory, visual controller between slow calls ([link](https://www.kaggle.com/code/kindasomethin/gga-0-415-thinking-coach-fast-actor-turn-mode)). [register](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/public-work.md)
- goodpjw2008, "17 versions, no clear gain", **0.414**: 57 runs across 17 variants, the most useful noise study (see Q2) ([link](https://www.kaggle.com/code/goodpjw2008/gga-17-versions-no-clear-gain-lb-0-414)).
- shoryakumarmishra rebuild 0.410; lopure "variance 0.332 to 0.409" (0.409); salemali7 v8 0.407; sonnguyen10 (longer coach history vs faster turns) 0.403; lightningv08 "fixes its code mid game" 0.401; dosjannazirbayev 0.401; flexonafft "You have 10 minutes" (clock-pressure prompting) 0.400; ctogaurav "coach specialists" 0.400; kalidenaiarys "visual cycle memory" (repeated-state detection) 0.398; ozertuu SGLang cache builder (reliable launch) 0.397; kozykappa grid navigation (moves as transactions) 0.396; piloli 0.394; evgendvorkin 0.392; ayhampar 0.390; skarin "scores and repairs" 0.390; ramprasadatluri turn mode 0.389; areebbb "when should an agent ignore its coach" (stale advice check) 0.387; kindasomethin stateful coach 0.388; kozykappa 0.360 (crop and action commitment); nihilisticneuralnet Qwen agent (ancestor of the family). [register](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/public-work.md)
- mansiaggarwal88: (a) ablation: full 0.353/0.350, without sample solvers **0.169**, without cropping 0.339, without controllers 0.367, without coach reasoning 0.374 (one run each) ([link](https://www.kaggle.com/code/mansiaggarwal88/gga-ablation-solvers-are-half-the-public-score)); (b) "practice arena on 41 open games": 186 plays over 45 games; a controller fix gained 0.125 over 24 pairs, 95% interval -0.055 to +0.306 ([link](https://www.kaggle.com/code/mansiaggarwal88/gga-practice-arena-test-agents-on-41-open-games)). [register](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/public-work.md)
- Starters: martynaplomecka Gemma 4 31B on transformers, single frame, one JSON action, **0.093**; martynaplomecka "Drex Max" decision model (one pass ranks 255 options: 59 keys, 195 click points), **0.058**. [register](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/public-work.md)
- alessandroflati Qwen4-35B two-tier **0.343**; sheroleg Gemma 4 background planner plus CPU reflex **0.304** (uses sample specialists); mforg74911 "QFN control, emptied solvers" (solver-free control, score not captured). [research.md](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/research.md)
- Diagnostic and study notebooks worth opening by hand (scores not captured): orel1986 trace referee toolkit; kuantumknight "which action moved the screen"; dariushafshar "game clock"; vaibhavmahore "20 Hz clock and CPU starter"; haileycheng "briefs and cost of thinking"; chenshiyo "what builds 0.38, sample games and the unseen gap"; handeakn "Drex agent + bandit/RL"; b05204047elias synthesis of 56 notebooks (0.325). [research.md](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/research.md)

**Kaggle notebooks, no model** ([second], [notebooks.csv](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/evidence/notebooks.csv))
- sheroleg "CPU specialists + adaptive explorer" **0.215** (best CPU-only seen; sample specialists).
- ctogaurav "gga-cpu-*" series (about 20 variants: wasd, mash, hold-release, menu, one-button, pointer, fire) **0.193 to 0.209**, spread looks like noise around the sample-solver floor.
- dariushafshar "CPU-only: 0.196 public LB, sample games alone"; huikang public solver (scripted sample solvers, ancestor of many specialists) about 0.198; amersacirovic scripted CPU 0.199; loubearden "extra games solvers" 0.197.
- hengck23 **random agent baseline 0.051**; arsen123 fast visual feedback on CPU **0.024**; robotoil rule-based heuristic **0.012**.

**GitHub repos by participants** (dates are created / last push; all self-reported scores)
- [cyber-winner/generalist-gaming-agent](https://github.com/cyber-winner/generalist-gaming-agent), 12-05 / 12-28, MIT. Model (Qwen3.8-Flash-Next, SGLang): opening/menu probing 15 s, 56-token fast actor on 0-999 grid, async thinking coach that may write a Python controller; separate sample solvers. **0.400** public (rank 68 at the time). Has a long version table with holdout vs LB (see Q2). [summary]
- [shawny1b0609/generalist-gaming-agent](https://github.com/shawny1b0609/generalist-gaming-agent) ("Lattice/Kite"), 12-15 / 12-22, MIT. 125B VLM plus fast visual controllers plus sample solvers; finds grid cells from repeated shapes, predicts a move's effect then checks the next frame. **0.400**, rank 325 of 3,314 on 12-22. Replay gallery and every submission logged in [RESULTS.md](https://github.com/shawny1b0609/generalist-gaming-agent/blob/HEAD/RESULTS.md). Reports 35B model variants far lower (0.181, 0.036). [summary]
- [AshishGautamX/generalist-gaming-agent](https://github.com/AshishGautamX/generalist-gaming-agent), 12-18, none. Three tiers: coach 6 to 12 s writing `control(s)`, actor 0.25 s, pixel controller under 180 ms. **0.366, 0.379, 0.381**. Technical writeup in `docs/`. [summary]
- [Gloria-Deng/generalist-gaming-agent](https://github.com/Gloria-Deng/generalist-gaming-agent), 12-01 / 12-25, non-standard licence. Coach feedback aligned to the observation the action was based on; peak **0.395** (rank 101 of 2,026), reruns mostly 0.35 to 0.37. [summary]
- [XDE10/generalist-gaming-agent](https://github.com/XDE10/generalist-gaming-agent), 12-02 / 12-28, none. Modular source-level rework of the ozertuu 0.429 notebook (Chinese docs); live controller keep / none / rollback; uses the practice pack. [summary]
- [phucthaiv02/generalist-gaming-agent](https://github.com/phucthaiv02/generalist-gaming-agent), 12-09 / 12-16, none. Vietnamese. No per-game code; ports ARC-AGI-3 ideas: probe every key in the brief at game start, full input/effect log (PRO-LONG), known-screen detection, lessons carried across games. Score not seen. [summary]
- [LeowBrandon/Generalist-Gaming-Agent](https://github.com/LeowBrandon/Generalist-Gaming-Agent), 12-07, MIT. CPU reflex tier plus VLM actor and coach. Claims **0.87 on its own 6 synthetic games, not a Kaggle score**; treat as unverified marketing. Useful only for its table of public notebook families and weaknesses. [summary]
- [BKAmos/GeneralistGamingAgent](https://github.com/BKAmos/GeneralistGamingAgent), 12-05 / 12-22, MIT. Timing analogue (20 fps, latch every 4 frames): aiming at the frame where the reply will apply beats aiming at the seen frame on 4 toy games. Gemma submit notebook, no score. [summary]
- [phylipgenty/gga-agent](https://github.com/phylipgenty/gga-agent), 12-12, none. Scaffold: actor, coach, per-game memory, dead-click blacklist. No score. [summary]
- [RRYagan/gga](https://github.com/RRYagan/gga), 12-23, none. LeWorldModel latent dynamics plus CEM planning, with async VLM. No score. [summary]
- [alvaschul/generalist-gaming-agent](https://github.com/alvaschul/generalist-gaming-agent), 12-12, none. Protocol mirror, stand-in games, never-idle baseline. [summary]
- [tonghuikang/generalist-gaming-agents](https://github.com/tonghuikang/generalist-gaming-agents), 11-25, repo none (games MIT). The four sample games rebuilt from their upstream MIT sources, playable in a browser, with upstream links. [summary]
- [Dan4Life/generalist-gaming-agent](https://github.com/Dan4Life/generalist-gaming-agent), 12-17, none. Small experiment log (frame differencing for click choice). [summary]
- Listed in [repositories.csv](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/evidence/repositories.csv), not read: Huzaifaaazhar (48 seeded practice games; 0.212 vs 0.199 on 42), Pavogani/klaus-gamer (MIT, six proxy games), pintu544/reflexlab-generalist (synthetic arena), aDragon0707/gga-lab (control remapping stress test), Fanwu-long/spatial-gga, nicholashui (Apache-2.0), reinaldyalt (Apache-2.0, probe and recover), NXTDRUGSVEDANSH (CPU perception plus async planner). [second]
- khangtruong-ui and johnlikescarrot repos appear in search and the register but returned 404 on Dec 28. Register says johnlikescarrot logged three scores of 0.403, 0.369, 0.321. [second]

**Shared games, data, host material**
- Organisers' site [generalistgaming.org](https://generalistgaming.org/) (Princeton, CMU, Hamburg, ETH, MSR, NYU, Google DeepMind): 32 games over 10+ genres chosen by automatic filter plus human audit; memory carries across games; games private; paper "on arXiv soon", no code repo. [summary]
- Forum leads ([discussions.csv](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/evidence/discussions.csv), all [second], URL prefix https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/): 761671 open game-jam test set; 761698 browser practice and solver demos; 761501 gameplay datasets; 766753 human demonstrations on game variants; 761726 AutoPILOT paper; 766215 literature and notebook survey (Dec 8); 768008 executable world models.
- [MineDojo/NitroGen](https://github.com/MineDojo/NitroGen), gameplay foundation model; non-standard licence; a participant flags eligibility doubt (thread 765399). [second]

### Inferences
- Of the 0.429 leading notebook, roughly half of the public score is sample specialists, which count for nothing on the private set (see Q2).
- Few public entries are model-free and honest about unseen games; the no-model numbers give no evidence that CPU heuristics score anything on hidden games beyond near zero.

### Gaps
- No notebook or thread body was read on Kaggle itself; versions, licences and current scores need a browser check.
- No public code for the leader's 0.588 was found.

## Q2. Score noise, hidden games, and what generalises beyond the four samples

### Takeaway
Identical submissions differ by several hundredths (sample SD about 0.02 on 57 runs), far larger than most claimed gains; sample specialists inflate public scores by up to about 0.18 to 0.2 and local holdout gains often fail to show on the leaderboard.

### Cited Findings
- goodpjw2008 17-version study, recomputed by Junaid2-7777: 57 runs, mean 0.3603, SD 0.0187, best 0.414; most-repeated variant (23 runs) mean 0.3676, SD 0.0217, best 0.414; permutation p about 0.70 for any difference among the 17 variants. Expected best of 1/3/5/10 draws of that variant: 0.368/0.386/0.393/0.402. [public-work.md](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/public-work.md) [second]
- Copies and reruns: a copy of the 0.429 notebook scored 0.358 (thread 766264); same turn-mode code 0.319 and 0.389, model startup 554 to 937 s (766295); identical checkpoint 0.406 and 0.371 (766900); "single runs can move by a full game equivalent" (762902); an early pooled SD of 0.0085 rested on 5 degrees of freedom (763810). The Data tab is reported to say typical movement is 0.001 to 0.01, which conflicts with the measured spread. [public-work.md](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/public-work.md), [discussions.csv](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/evidence/discussions.csv) [second]
- Public LB = mean over 16 games including the 4 samples; private = the other 16, none of them samples. Game score = clip((raw - idle floor)/(human reference - idle floor), 0, 1); best validated reading counts. [competition.md](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/competition.md) [second]
- Host answers: genre list undisclosed, no audio needed (768484); host stresses adapting during the scored episode (765426). Human calibration method unanswered (765384). [discussions.csv](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/evidence/discussions.csv) [second]
- cyber-winner holdout (24 open js13k-style games) vs LB: 14-game mean 0.493 gave LB 0.373; 0.483 gave 0.366; a 10-game mean of 0.510 gave 0.372; best LB 0.400 came from a 10-game 0.502. Versions cluster 0.334 to 0.400 on LB. Regressions found locally: an opening "observe first" probe; aggressive stall thresholds causing false stops. [BENCHMARKS.md](https://github.com/cyber-winner/generalist-gaming-agent/blob/HEAD/docs/BENCHMARKS.md) [summary]
- A 15-run generalist report saw worse LB despite local wins; an eight-game, 3 plays per arm comparison gave -0.008 (90% interval -0.107 to +0.096) (thread 769714). [public-work.md](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/public-work.md) [second]
- What failed to generalise: unconditional "unstick/restart" overrides dropped a ~0.36 baseline to 0.305, a restart variant to 0.227 and 0.219 (766295); a deterministic pause detector misclassified 37% of real-time games as waiting for input (kindasomethin notes); passive income fooled a progress proxy in Cavebots (763537); arbitrary restart/escape keys can end good play. [public-work.md](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/public-work.md) [second]
- What looked useful: selective restart detection on visibly moving games with explicit start keys (769714); deterministic opening to start the game while the model plans; multi-step input commitment; coach advice that current evidence can veto; crop to game area. [public-work.md](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/public-work.md) [second]
- Known broken readers in the practice pack: bounce_back, pulsegrid, a_dark_room (thread 766155, already known to us; listed for the game names). [discussions.csv](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/evidence/discussions.csv) [second]
- Latency: games do not pause; decision grid every 4 frames (200 ms). Threads 762744 (effective deadline), 763717 (delay tolerance; measure latency in applied frames). [discussions.csv](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/evidence/discussions.csv) [second]
- Hardware and serving: RTX Pro 6000 96 GB, offline; shared stack is SGLang (pennyroyal v2.5.3), Qwen3.8-Flash-Next W4A16, speculative drafter, warm compile cache; rerun takes 6 to 7 h (761523), queue delays (767994). Licence question on Qwen Community licence open (770253). [research.md](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/research.md) [second]
- Rules notes: staff say minimal copies cannot win (763335) and public visibility of a notebook grants no MIT rights (768887); controllers tied to known titles have no official approval (762534). [discussions.csv](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/evidence/discussions.csv) [second]

### Inferences
- With SD about 0.02 per run, a single submission cannot resolve a gain under about 0.05 (two-sample, roughly 95%); several runs per arm or large local paired tests are needed.
- Removing all sample solvers cost 0.18 in one ablation, implying about 0.7 average on the four samples with solvers and roughly 0.17 to 0.23 on the other 12 public games for the top public family. This rests on one run per arm.

### Gaps
- Nothing public describes the hidden games beyond "32 games, 10+ genres"; no participant report identifying them was seen.
- No per-genre breakdown of hidden performance exists (Kaggle returns one number).

## Q3. Which no-training techniques won in "unseen game" competitions, and which work without a forward model?

### Takeaway
In GVGAI the winners were search hybrids that needed the forward model; without it (learning track) entries were weak. The best recent evidence for model-free, training-free play on unseen games is ARC-AGI-3 exploration: segment the frame, try salient actions, remember which state-action pairs were tried, navigate to untried ones.

### Cited Findings
**GVGAI**
- "General Video Game AI: a Multi-Track Framework", Perez-Liebana et al., arXiv 1802.10363 (2018, rev.), https://ar5iv.labs.arxiv.org/html/1802.10363 . Survey of tracks, winners and methods. [summary: first 100k of 146k characters]
  - Planning winners: OLETS (open-loop tree search) CIG-14 and FDG-18 2P; YOLOBOT (hyper-heuristic) GECCO-15, GECCO-16, GECCO-17, WCCI-18; Return42 (A* in deterministic games, random walks in stochastic) CIG-15; YBCriber (Iterated Width) CEEC-15; MaastCTS2 CIG-16; ToVo2 and Number27 two-player. All used the forward model.
  - YOLOBOT picks best-first search for deterministic games and MCTS with informed priors for stochastic ones.
  - Unknown-game heuristics: knowledge base of sprite "interest" from curiosity plus experience (KB-MCTS); bias towards unknown object types; value heat-map initialised from inverse object-type frequency (Number27); avatar information and spatial exploration; potential fields beat Euclidean distance.
  - No single approach dominates; about 30x more compute gave only marginal MCTS gains.
  - Learning track (no forward model): 2017 won by a naive Q-learner (kkunan); a YOLOBOT adaptation (greedy approach to a chosen object) did poorly, blamed on its collision model; 2018 ranked Sarsa then Q-learning on screenshots first and second; Sarsa entries were "surprisingly bad" given very short learning time.
- Joppen et al., "Informed Hybrid Game Tree Search" (TU Darmstadt report on the 2015 winner family) https://ke-tud.github.io/publications/reports/tud-ke-2016-01.pdf [second: search snippet only]
- GVGAI book, chapter 4 (heuristics and planning) https://gaigresearch.github.io/gvgaibook/PDF/chapters/ch04.pdf [second: found, not read]
- "Ensemble Decision Systems for General Video Game Playing", arXiv 1905.10792 https://arxiv.org/abs/1905.10792 [second: found, not read]

**ARC-AGI-3 preview (2025; 64x64 grid games, no instructions, no forward model)**
- "ARC-AGI-3 Preview: 30-Day Learnings", ARC Prize, 2025-08-19, https://arcprize.org/blog/arc-agi-3-preview-30-day-learnings . [summary]
  - StochasticGoose (Tufa Labs): small CNN learns online which actions change the frame, then samples those; 12.58%, 18 levels, about 256k actions (first about 350 clicks did nothing). Uses light online learning.
  - Blind Squirrel: state graph, prunes loops and no-op actions, small value net; 6.71%, 13 levels. Other honourable mentions: frame-graph "smart random" 3.64%, 12 levels; rules-guided random 2.24%, 11 levels. LLM-only entries were weak or crashed.
  - Caveat: brute force used 100k+ actions; some games were friendly to random search.
- Rudakov, Shock, Cowley, "Graph-Based Exploration for ARC-AGI-3", arXiv 2512.24156, 2025-12-30, https://arxiv.org/abs/2512.24156 ; paper CC BY 4.0; code https://github.com/dolphin-in-a-coma/arc-agi-3-just-explore (licence not checked). **Training-free**: connected-component segmentation, salience-ordered actions, directed state graph, shortest path to untested state-action pairs; median 30 of 52 levels in 8 h runs, 3rd on private board. [summary]

**Other unseen-game settings**
- "Measuring Sample Efficiency and Generalization... NeurIPS 2020 Procgen Benchmark", Mohanty et al., 2021-03-29, https://arxiv.org/abs/2103.15332 : held-out test environments; all training-based; generalisation unsolved. [summary: abstract]

### Inferences
- Transferable without a forward model: detect effect of each input (frame change outside HUD), drop inputs that never change anything, prefer salient or rare-looking objects as targets, remember tried actions per screen state, detect loops. These are our extrapolation from ARC and GVGAI, not tested on real-time browser games.
- State graphs assume discrete, mostly static screens. They suit puzzle, menu and turn-based games, not scrolling action games, where "frame changed" is true regardless of input; there the test must be "what changed differently because of my input".
- ARC preview budgets (tens of thousands of actions) are far above the roughly 3,000 decisions in a 10 minute game at 5 per second, so exploration must be much more selective.
- "Avoid death" and "maximise change" heuristics: no source read here tested them as isolated competition winners.

### Gaps
- ALE generalisation work (for example Machado et al. 2018, sticky actions and held-out modes), MineRL Diamond, Crafter, Neural MMO details and Kaggle simulation write-ups were not read. Crafter is a benchmark; no challenge write-up was looked for.
- No GVGAI result list newer than 2018 was read.

## Q4. Engineering lessons repeating across 2024 to 2026 winning entries

### Takeaway
Repeated lessons: hybrid beats pure (model for understanding, code for fast reliable control), a harness with memory and verification matters as much as the model, test a move before or after committing to it, local public checks mislead, and measure with repeats.

### Cited Findings
- "ARC Prize 2026 Results and Analysis", ARC Prize, 2026-12-04, https://arcprize.org/blog/arc-prize-2026-results-analysis : ARC-AGI-3 private: Tufa Labs 72.56%, Yi-Chia Chen (Fields Model) 71.16%, NVARC3 59.30%, xz 56.68%, Zatravkin and co 55.67%; all open-sourced. Tufa: one Python harness for puzzles and interactive games; the agent can test a candidate move (even by writing its own emulator) before spending it. Paper awards: PRO-LONG (searchable log of everything seen and done, +18 points on 25 public games), OPINE-World (Python model of each game, revised when prediction fails). [summary]
  - Code: https://www.kaggle.com/code/jeroencottaar/tufa-labs-arc3-final-solution , https://www.kaggle.com/code/threerabbits/arc-code-hs110-click , https://www.kaggle.com/code/eladsarafian/arc3-c237-j30vfh-20261102 . Writeups: Tufa "General approaches now beat domain-specific tricks" https://www.kaggle.com/competitions/arc-prize-2026-arc-agi-3/writeups/general-approaches-now-beat-domain-specific-tricks ; NVARC3 .../writeups/arc-agi-3-nvidia-team-solution ; Chen and Frieder https://preprints.friederrrr.org/ARC_Prize_2026_Chen_Frieder.pdf . [second: not opened; licences not checked]
- "ARC Prize 2026: ARC-AGI-3 Milestone Prize #1", 2026-07-06, https://arcprize.org/blog/arc-prize-2026-milestone-1 : 1st "The Duck" (Qwen 3.6 27B writes and runs Python in a REPL, drops oldest messages; hand-crafted tools hurt); 2nd Reki (Gemma-4-31B, one JSON plan per step, reflection memory, numpy click heuristics, env-var ablation toggles); 3rd forge (its best run had every optional extra switched off); local public games did not predict the leaderboard. [summary]
- Banwait, "Perception, Not Planning, Governs ARC-AGI-3", arXiv 2611.06793, 2026-11-04, https://arxiv.org/abs/2611.06793 : per-frame object inventory plus code-as-action; invariants generalised on 23 held-out games while single-frame affordance guesses were only 6 to 50% right, so verify by acting. Single-author preprint. [summary: abstract]
- "The PokeAgent Challenge", Karten et al. (NeurIPS 2025 competition; 100+ teams), arXiv 2603.15563, https://arxiv.org/html/2603.15563 , CC BY-NC-SA 4.0. Speedrun winner Heatz: LLM splits the task into subgoals and writes scripted policies, then distils and refines with RL; 2nd pure PPO; battling won by RL and search entries. Raw frontier LLMs without harness made essentially no progress; long-run memory and latency mattered. [summary: first 100k characters; team appendix unread]
- "Retrospective of the MineRL BASALT 2022 Competition", Milani et al., arXiv 2303.13512, https://arxiv.org/abs/2303.13512 : winner GoUp mixed scripted state machine with learned detectors and a fine-tuned base model, exploiting a shared flow (explore, find target, finish); 2nd used nearest-demonstration search. Evaluation by human judges was noisy. [summary]
- "Insights From the NeurIPS 2021 NetHack Challenge", Hambro et al., PMLR 176, https://proceedings.mlr.press/v176/hambro22a.html (arXiv 2203.11889): symbolic bots beat neural ones by a wide margin (top symbolic about 3x top neural median); the best neural-track entry was a hybrid switching on monster proximity. [second: search summaries]
- Neural MMO 2023: "Results of the NeurIPS 2023 Neural MMO Competition", arXiv 2508.12524, https://arxiv.org/abs/2508.12524 : 200+ participants, winners judged over 9 rounds on different seeds, top entry 4x baseline after 8 h training on one 4090. [second: search summary]
- Related 2026 benchmarks (not contests): Game2Player / PlayerBench, arXiv 2611.24154 https://arxiv.org/abs/2611.24154 (50 held-out games, humans 69.4% progress); OmniGameArena arXiv 2606.09826 (12 UE5 games, open-weight VLMs well behind commercial). [second: search summaries]

### Inferences
- Lessons that carry to a one-GPU, real-time, 32-game contest: keep the fast path independent of the slow model; make each optional feature a switch and ablate it (Reki, forge, public ablations); keep a searchable effect log; verify affordances by acting; hold out games never used while building; repeat runs before believing a gain.
- ARC's "simple harness beat hand-built tools" concerns turn-based games with no real-time pressure; it may not carry over where a reply 200 ms late changes the outcome.

### Gaps
- Procgen 2020 winners' methods, Lux AI Season 3 write-ups, Neural MMO lessons and other Kaggle simulation write-ups were not read. No 2026 LLM/VLM game-agent competition other than this one and ARC-AGI-3 was found (search for Orak or similar returned benchmarks only).
- Explicit time-budget and fallback designs inside the ARC winners' write-ups need the Kaggle writeup pages opened in a browser.
