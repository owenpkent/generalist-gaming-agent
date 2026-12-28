# Zero-shot VLM/LLM game agents on unseen games: papers and code (2023 to December 2026)

## Which papers report results on games held out from training, and how large is the drop from seen to unseen games?

### Takeaway
Few papers give a clean seen-versus-unseen pair on the same metric. Where they do, gains from training on games mostly shrink or vanish on distant unseen games, except when the training games are deliberately diverse or include many browser games (Game2Player, Player-1).

How to read the confidence marks below: nothing was read in full by a human or directly by me. "summary of full text" means a fetch tool summarised the arXiv HTML (often truncated at 100k characters) and is weaker than "read in full"; "abstract only" means the abs page; "secondhand" means a search snippet or another paper's citation. Check any number against the PDF before relying on it. PDF sizes were not shown except where stated.

### Cited Findings
Measured seen and unseen results:
- QuickGameBench, online GRPO on a 35B VLM, final suite held-out test: base 0.117, best checkpoint 0.115, paired difference -0.002 [-0.042, +0.036]. An earlier 16-game suite (11 trained, 5 held out) showed held-out 0.209 to 0.336, which the authors say overstated transfer. The fetched summary says 10 trained and 14 held out, which does not add up to 20 games, so check the split. [Source](https://arxiv.org/html/2612.40075)
- GameScaling: in-corpus loss follows a scaling law (R2 0.995); unseen-game loss beats the base model by 50 h of data, then rises slightly in all 20 curves. Diversity helps related 3D worlds, little on 2D/2.5D browser games; the 27B-S3 model gains 16.0 points on OmniGameArena but loses 4.0 on GameWorld; Minecraft-only 27B-S1 loses about 17 on GameWorld. [Source](https://arxiv.org/html/2610.28698)
- Player-1 (held-out benchmarks, SFT then RL on 16 synthetic environments): MineDojo-300 success 10.54% to 38.33% (9B); ViZDoom-10 return 0.436 to 0.692; GameWorld progress 31.43% to 34.45% (9B), 38.79% for 35B-A3B. No in-suite success figures in the part fetched. [Source](https://arxiv.org/html/2610.20584)
- Game2Player (568 training games; 50 held out in PlayerBench; GameWorld shares none): PlayerBench progress, base Qwen3.5-9B 14.3% to 31.2%; GameWorld 30.0% to 53.1%. Humans on PlayerBench 69.4%. [Source](https://arxiv.org/html/2611.24154)
- Script2Play (synthetic data from Minecraft and Roblox only): seen OpenHA 69.6%; unseen OmniGameArena 0.640 vs best commercial VLM shown 0.473; unseen ViZDoom 12.92 vs Game-TARS zero-shot 14.54. Different metrics, so no seen-to-unseen drop can be computed. [Source](https://arxiv.org/html/2611.11136v2)
- Orak: fine-tuned small LLMs gain on held-out games only slightly (Llama-3.2-3B Super Mario 31.8 to 34.4, 2048 0.1 to 3.1). [Source](https://arxiv.org/html/2506.03610v3)
- SIMA 2: over 10% above SIMA 1 on held-out ASKA and MineDojo; naive humans about 32% and 19%. Exact agent rates are in charts and were not retrieved. [Source](https://arxiv.org/html/2512.04797)
- Action-history copying: open game VLAs repeat stale actions because of a few late attention heads; a paired-history LoRA trained on Minecraft cut empty-air firing in unseen ViZDoom from 51.1% to 4.6%. [Source](https://arxiv.org/abs/2612.05412)

Papers (catalogue):
- **Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds** (GameScaling). Kuan Zhang et al., Oct 2026, [2610.28698](https://arxiv.org/html/2610.28698). Weights 0.8B/2B/9B/27B, Apache-2.0, [repo](https://github.com/THUSI-Lab/GameScaling) (inference code only, no training code or data). Why: strongest ready-made open game policies. 9B-S3 averages 25.3 in real time vs 19.2 for the best frontier model, but it is weak on 2D browser games. Sure: summary of full text + repo page.
- **Player-1: Learning to Play from Synthetic Experience.** Mingyu Ouyang et al., Oct 2026 (v2 30 Nov), [2610.20584](https://arxiv.org/html/2610.20584). [Code, MIT](https://github.com/TencentARC/Player-1), weights [9B](https://huggingface.co/yyyang/Player-1-9B) and 35B-A3B, data released. Why: richer computer-use actions (relative pointer, holds, composites) and a released synthetic gym with RL recipes. Sure: summary of full text + repo page.
- **Game2Player: Scaling Gameplay Experience for Visual Agents through Environment-Player Co-Development.** Xirui Jiang et al., 18 Nov 2026, [2611.24154](https://arxiv.org/html/2611.24154). [Code and Game2Player-4B/9B weights, Apache-2.0](https://github.com/game2player/Game2Player); dataset "coming soon". Why: closest match to the contest (browser games, keyboard and mouse, small open students, held-out games). Caveat: players pause the game while reasoning. Sure: summary of full text + repo page.
- **QuickGameBench** (see benchmarks section). [2612.40075](https://arxiv.org/html/2612.40075).
- **From Game Generation to Game Playing** (Script2Play). Changran Liu et al., 19 Nov 2026, [2611.11136](https://arxiv.org/html/2611.11136v2). [Project page](https://assettool-labs.github.io/script2play/); no code or weights URL stated. Why: coding agent builds games plus scripted teachers, behaviour cloning on a 4B model, no human data. Sure: summary of full text.
- **SIMA 2: A Generalist Embodied Agent for Virtual Worlds.** SIMA Team (Google DeepMind), Dec 2025, [2512.04797](https://arxiv.org/html/2512.04797). No code or weights seen. Why: held-out 3D world reference and self-improvement idea; not usable offline. Sure: summary of full text (truncated).
- **When Action History Overrides Vision.** Zhecheng Hu et al., 3 Dec 2026, [2612.05412](https://arxiv.org/abs/2612.05412). No code linked. Why: names a specific failure (repeating the last action) that a 5 Hz agent with action history will likely hit. Sure: abstract only.
- **Orak: A Foundational Benchmark for Training and Evaluating LLM Agents on Diverse Video Games.** Dongmin Park et al., Jun 2025 (v3 Apr 2026), [2506.03610](https://arxiv.org/html/2506.03610v3). [Code, MIT](https://github.com/krafton-ai/Orak), [data](https://huggingface.co/datasets/KRAFTON/Orak). Why: held-out game test and image-versus-text ablation. Sure: summary of full text (truncated).
- **D2E: Scaling Vision-Action Pretraining on Desktop Data.** Suhwan Choi et al., Oct 2025 (ICLR 2026), [2510.05684](https://arxiv.org/abs/2510.05684v2). [Project](https://worv-ai.github.io/d2e), [Generalist-IDM-1B weights](https://huggingface.co/open-world-agents/Generalist-IDM-1B), licence not checked. Why: inverse dynamics to label gameplay video; transfer results are to robotics, not unseen games. Sure: secondhand.
- **Learning to Play: A Multimodal Agent for 3D Game-Play.** Yuguang Yue et al., Oct 2025, [2510.16774](https://arxiv.org/html/2510.16774); earlier Pixels2Play-0.1, [2508.14295](https://arxiv.org/abs/2508.14295). No weights. Why: 20 Hz pixel policy on an RTX 5090; unseen-game evidence is qualitative only. Sure: summary of full text / abstract only.
- **Agents Play Thousands of 3D Video Games** (PORTAL). Zhongwen Xu et al. (Tencent), Mar 2025, [2503.13356](https://arxiv.org/html/2503.13356). [Project](https://zhongwen.one/projects/PORTAL), no code. Why: LLM writes behaviour trees that run in real time; no quantitative held-out numbers. Sure: summary of full text.

### Inferences
- For a browser-game contest, training on many diverse 2D browser games appears to matter more than model size or 3D gameplay hours (Game2Player and GameScaling point the same way, but they are different setups and not a controlled comparison).
- GameWorld numbers are not comparable across papers: Game2Player reports 53.1% for a 9B model while Player-1 reports 38.79% for a 35B one. Protocols (pause, step budget, action space) likely differ.
- Held-out sets of 5 or 6 games are too small to decide anything (QuickGameBench authors' own finding).

### Gaps
- No paper was found that reports a same-metric seen-to-unseen drop for a zero-shot agent on browser games.
- AceAction-5M ([2611.04241](https://arxiv.org/pdf/2611.04241)), 3A-VLA ([2602.02212](https://arxiv.org/pdf/2602.02212)), PRISM ([2612.01586](https://arxiv.org/pdf/2612.01586)) surfaced in search but were not opened.

## Which slow-plus-fast designs were measured against a single-model baseline, and what did the slow part add?

### Takeaway
The measured wins for a slow part are mostly offline or between-episode work (writing guidance, writing code, post-training), or a planner that runs concurrently without blocking the actor. An in-play "consult the thinker when unsure" gate gave no reliable advantage in one small Doom study.

### Cited Findings
- RealtimeBench/TORSI: a slow teacher studies a fast student's failures in paused copies, writes reusable guidance, and is not called during play. Test average 13.51 to 24.19 after two rounds (19.35 after one; 13.08 without the practice step). [Source](https://arxiv.org/html/2610.20665v1)
- Code as policy vs small controller on 170 GameWorld tasks: Qwen3.8-27B writing and revising a program over up to eight 60 s runs reaches 47.80% progress vs 30.90% for a 2B real-time controller (RTC-2B). The program's round trip was 5.47 ms in the 2048 example. Code development uses repeated attempts on the task, so it is not zero-shot. [Source](https://arxiv.org/html/2611.24590v1)
- Same paper: on a 31-task subset RTC-2B (RL) 21.82% vs Qwen3.8-27B 21.83% at a 3 s configuration (27B reaches 26.46% at 6 s). [Source](https://arxiv.org/html/2611.24590v1)
- System Switch (Doom): offline, deferring the actor's least confident 30% to a reasoning VLM gave 0.75 vs 0.56 fast-only and 0.69 slow-only; on held-out games +0.05 [-0.12, 0.11], not reliable. Closed loop, no variant finished; fast-only had the most kills (11.0). [Source](https://arxiv.org/html/2610.09683v1)
- AgileThinker: a reactive thread reads the planning thread's partial reasoning; it beats either alone in Freeway, Snake and Overcooked as time pressure rises. Needs access to reasoning traces (open models). Numbers not retrieved. [Source](https://arxiv.org/abs/2511.04898); [summary](https://iclr.cc/virtual/2026/poster/10007516)
- Real-time reasoning training (single model, Qwen3-4B, Frogger and Snake): +33% in distribution and +55% on the out-of-distribution task over the best non-trained baseline, which may be an alternative to two models. [Source](https://arxiv.org/html/2611.33513)
- TaskFrame (9B planner once per task, frame transformer every step): kill tasks 51% with goal, 25% empty goal, 13% wrong goal, 31% planner without observation; baseline JARVIS-VLA-7B 31%. [Source](https://arxiv.org/html/2610.40276v1)
- JoyTwin (already held) reports, per snippet, 42.6% higher cumulative score and 90.7% of executor steps running during planner inference vs synchronous VISTA. [Source](https://arxiv.org/html/2612.07498v1)

Papers (catalogue):
- **The World Won't Wait: Evaluating and Teaching Agents Under a Live Clock.** Ningxin Pan et al., 14 Oct 2026, [2610.20665](https://arxiv.org/html/2610.20665v1). No code URL yet. Why: coach-offline, act-fast design with a large measured gain; guidance can be produced before the run, but per unseen game at run time it needs a local teacher. Sure: summary of full text.
- **Think Offline, Act in Real Time: Self-Improving Visual Game Agents through Code.** Zipeng Qiu et al., 18 Nov 2026, [2611.24590](https://arxiv.org/html/2611.24590v1). [Code](https://github.com/TabibitoQZP/SIGame) (no licence stated), RTC-2B checkpoint on ModelScope. Why: direct evidence on code reflexes vs small learned controller in browser games. Sure: summary of full text (truncated).
- **System Switch: When Should a Fast Decision Model Stop and Think?** Gianluca Bailo, 7 Oct 2026, [2610.09683](https://arxiv.org/html/2610.09683v1). [Code, Apache-2.0](https://github.com/dexmac221/system-switch). Why: negative-leaning evidence for uncertainty gating. Single author, one Doom map. Sure: summary of full text.
- **Real-Time Reasoning Agents in Evolving Environments.** Yule Wen et al., Nov 2025 (ICLR 2026), [2511.04898](https://arxiv.org/abs/2511.04898). [Project](https://realtimegym.saltlab.stanford.edu). Why: the standard fast-and-slow parallel thread baseline. Sure: abstract only.
- **Learning to Reason in Real-Time.** Xavier Schneider et al., 24 Nov 2026, [2611.33513](https://arxiv.org/html/2611.33513). No code linked. Why: training one model to act while time passes. Sure: summary of full text.
- **TaskFrame: Connecting Task-Level Planning with Frame-Level Control for Game Agents.** Guangzhi Wang et al., Oct 2026, [2610.40276](https://arxiv.org/html/2610.40276v1), PDF 2.2 MB. [Project](https://task-frame.github.io/), no code link seen. Why: shows the plan must be grounded in the observation; Minecraft only. Sure: summary of full text (truncated).
- **Cultivating Game Sense for Yourself: Making VLMs Gaming Experts** (GameSense). Wenxuan Lu et al., Mar 2025 (ACL 2025), [2503.21263](https://arxiv.org/abs/2503.21263), [ACL](https://aclanthology.org/2025.acl-long.643). No code linked. Why: VLM builds rule-based or RL reflex modules for ACT, FPS and Flappy Bird; margins not retrieved, and building modules needs iteration on the game. Sure: abstract only.
- **Can Vision-Language Models Synthesize Executable Game-Playing Programs?** (PlayScriptBench). Yao Tong et al., Nov 2026, [2611.27741](https://arxiv.org/html/2611.27741). No code URL. Why: on 16 HTML5 games, script writing scored 0.600 vs 0.357 for per-step VLM play (10 seeds, perception not matched), about 43x fewer VLM calls for one seed. Sure: summary of full text.

### Inferences
- With no internet and unseen games, the usable form of "coach" is a local model that reads the brief plus first screens and emits rules or code, or revises guidance between attempts. None of the measured code-writing results used a single first attempt with a local model under the contest's time limits.
- A slow planner should be compared against the same fast model with a static prompt built from the brief; several reported gains do not isolate that.

### Gaps
- No paper found that measures a slow-plus-fast design against a single model on unseen games, zero-shot, in browser games with a live clock.
- WISE ([2606.12852](https://arxiv.org/pdf/2606.12852)) runs its VLM asynchronously but no synchronous comparison surfaced.

## What limits VLMs in real-time games (latency, perception errors, spatial reasoning), and which fixes were measured?

### Takeaway
Under a live clock, latency dominates: slow strong models lose to fast weak ones. When the game is paused, the main errors are motion and trajectory prediction, control decisions, spatial relations and object detection; thinking longer usually hurts in real time.

### Cited Findings
- QuickGameBench: same model scores 0.605 in a live-video harness and 0.018 turn-based (about 2.71 s per request). A local 35B with thinking off (0.21 s) scores 0.126, above a frontier model at 2.82 s (0.105). Named failures: about 2.3 cursor events/s vs 19.7 for humans, hold timing, stale frames, not leading moving targets, small VLMs repeating one action. [Source](https://arxiv.org/html/2612.40075)
- Same paper, harness fixes: one game at a time plus constrained valid-action output raised zero-shot 0.099 to 0.270 (effects not separated); thinking on every turn cut a trained model from 0.194 to about 0.14. [Source](https://arxiv.org/html/2612.40075)
- RealtimeBench: paused, the strongest model beats a 0.52 s decision model in 5 of 6 game types; live, 1.51 vs 13.51. [Source](https://arxiv.org/html/2610.20665v1)
- GameDojo: frontier models go to 0% win and below-random progress in real time (e.g. 44.8% to 2.7% progress). [Source](https://arxiv.org/html/2611.30771)
- Orak StarCraft II hard setting: all models perfect paused, all 0 live; latencies 19.6 to 99.2 s. [Source](https://arxiv.org/html/2506.03610v3)
- Win Fast or Lose Slow: choosing smaller or quantised models on the fly (FPX) raised Street Fighter win rate by up to 80%. [Source](https://arxiv.org/abs/2505.19481)
- AtariBench error audit (106 failures): motion and trajectory 38.7%, decision and control 25.5%, spatial relations 17.9%, visual perception 14.2%, rule understanding 0.9%. Using only the current frame cut spatial-relation failures from 39.3% to 10.7% (p=0.039). Text feedback helped one model, not another. [Source](https://arxiv.org/html/2611.08755)
- See, Symbolize, Act: supplying object positions helps only if accurate. Ground-truth symbols: Claude 4 Sonnet Pong -16 to -1, Space Invaders 80 to 175. Self-extracted symbols hurt GPT-4o on Space Invaders (130 to 65). [Source](https://arxiv.org/html/2603.11601v1)
- lmgame-Bench harness (symbolic perception plus memory): runs beating random rose from 60% to 86.7%; e.g. o4-mini Sokoban 1.3 to 5.3. [Source](https://arxiv.org/html/2505.15146)
- BALROG: several VLMs score lower with images than text (GPT-4o 32.34 to 22.56 progress). [Source](https://arxiv.org/html/2411.13543v2)
- Memory across repeated games: models record the right observations but rarely change play ("memory-doing gap"); fixed by post-training (card games, not video). [Source](https://arxiv.org/abs/2611.21710)

Papers (catalogue):
- **AtariBench: Evaluating Spatiotemporal Reasoning of VLMs in Atari Gameplay.** Mingjia Huo et al., 5 Nov 2026, [2611.08755](https://arxiv.org/html/2611.08755). [Project](https://mignonjia.github.io/AtariBench/); code licence not seen. Why: error taxonomy and a cheap history fix. Sure: summary of full text.
- **See, Symbolize, Act.** Ashish Baghel and Paras Chopra, 12 Mar 2026, [2603.11601](https://arxiv.org/html/2603.11601v1). No code. Why: value and risk of feeding detected positions to the model. Sure: summary of full text.
- **lmgame-Bench: How Good are LLMs at Playing Games?** Lanxiang Hu et al., May 2025 (ICLR 2026), [2505.15146](https://arxiv.org/html/2505.15146). [Code, MIT](https://github.com/lmgame-org/GamingAgent) (game ROMs separate). Why: module on/off ablations. Sure: summary of full text + repo page.
- **Win Fast or Lose Slow.** Hao Kang et al., May 2025 (NeurIPS 2025), [2505.19481](https://arxiv.org/abs/2505.19481). Code location not retrieved. Why: quantify the speed/quality trade before picking model size. Sure: abstract only.
- **Learning In-Context Adaptivity for LLMs through Continual Gameplay.** Jiale Liu et al., 16 Nov 2026, [2611.21710](https://arxiv.org/abs/2611.21710). No code. Why: warns that a memory alone may not change behaviour across attempts. Sure: abstract only.
- **GameVerse: Can VLMs Learn from Video-based Reflection?** Kuan Zhang et al., Mar 2026, [2603.06656](https://arxiv.org/abs/2603.06656). [Code](https://github.com/THUSI-Lab/GameVerse), licence not checked. Why: reflect-and-retry on failed video helps; no numbers in abstract. Sure: abstract only.
- **Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks.** Authors not retrieved, Oct 2026, [2610.11794](https://arxiv.org/abs/2610.11794). Why: frozen model keeps a revisable rulebook of environment dynamics (shown on Pong). Sure: secondhand.

### Inferences
- At 5 decisions a second the budget is 200 ms, so a large VLM cannot sit in the decision loop; either a very small policy with thinking off, or code/reflexes with a model beside them.
- Frontier-API results do not carry over (no internet at run time); use them only as upper bounds under pause.

### Gaps
- No controlled study was found of grid or coordinate overlays on in-game click accuracy. GUI grounding work reports gains from coordinate labels ([2509.11548](https://arxiv.org/html/2509.11548v2), secondhand), not for games.
- No measured study of input resolution or frame count versus score under a fixed latency budget was found.

## Which benchmarks use browser or HTML5 games, and what do the best models score relative to humans?

### Takeaway
The direct matches are GameWorld (held), QuickGameBench and Game2Player's PlayerBench. On all of them the best systems are below humans, and open local models are far below, especially on a live clock.

### Cited Findings
- QuickGameBench (20 browser games, at most 60 s, live clock, frames plus mouse and keyboard): human panel (n=5) 0.793; best system GPT-6.1 Terra in a live-video harness 0.605; best local Qwen4-35B 0.126; other API harnesses at most 0.105. [Source](https://arxiv.org/html/2612.40075)
- PlayerBench (50 held-out web games, paused during inference): first-time humans (n=15) 69.4% progress / 51.8% success; GPT-6.1 Sol 62.7% / 39.0%; Qwen3.8-Flash 45.1% / 24.7%; Game2Player-9B 31.2% / 15.0%; base Qwen3.5-9B 14.3% / 5.2%. [Source](https://arxiv.org/html/2611.24154)
- GameWorld (held) for reference: top agent 41.9% progress vs human novice 64.1%, expert 82.6% (snippet). [Source](https://arxiv.org/pdf/2604.07429)
- Apprentice (9 browser games, 45 tasks, seen games, new seeds): trained 4B 57.8% success vs 18.1% for Qwen3.5-397B; no human baseline, no unseen games. [Source](https://arxiv.org/html/2611.37849)
- V-ICAL (342 tasks, 37 environments, with demo video): best model 54.4/100 vs human 83.6. Not specifically browser games. [Source](https://arxiv.org/abs/2609.15683)
- V-MAGE (5 games, 30+ levels): best model 43.4% of a novice human ratio. [Source](https://arxiv.org/html/2504.06148)
- PlaySuite (5,000+ PyWeek/itch.io games, including HTML5; 14 open models): models struggle to make sustained progress; no scores retrieved. [Source](https://arxiv.org/abs/2610.07127)
- FlashAdventure (34 Flash adventure games): large gap to humans; only two hidden-object games completed (snippet). [Source](https://aclanthology.org/2025.emnlp-main.1192/)

Papers (catalogue):
- **QuickGameBench: Benchmarking AI Systems That See, Think, and Act in Realtime.** Hui Kang Tong et al., 23 Dec 2026, [2612.40075](https://arxiv.org/html/2612.40075). [Code and games, CC BY 4.0](https://github.com/gstar-2026-team-project/QuickGameBench), [site](https://quickgamebench.com). Why: nearest public replica of the contest setup; usable as an external test set. Sure: summary of full text + repo page.
- **Game2Player / PlayerBench**: listed above. Why: held-out web games with human scores.
- **Apprentice: Teaching Visual Game Agents to Play with Programmatic Experts.** Zhuotong Zhou et al., v2 1 Dec 2026, [2611.37849](https://arxiv.org/html/2611.37849). No code. Why: training recipe (action-first output, on-policy correction) for a small browser-game policy. Sure: summary of full text (truncated).
- **PlaySuite: A Large-Scale Benchmark for Interactive Visual Intelligence.** Dheeraj Varghese et al., 5 Oct 2026, [2610.07127](https://arxiv.org/abs/2610.07127). No code link seen. Why: huge pool of unseen indie games. Sure: abstract only.
- **GameDojo: Benchmarking Real-Time Interactive Agents in Video Games.** Kuan Zhang et al., 23 Nov 2026, [2611.30771](https://arxiv.org/html/2611.30771). [Code, non-commercial research licence](https://github.com/THUSI-Lab/GameDojo), [GameDojo-4B](https://huggingface.co/THUSI-Lab/GameDojo-4B). Not browser games; no human scores. Why: paused vs real-time measurement. Sure: summary of full text + repo page.
- **OmniGameArena: A Unified UE5 Benchmark for VLM Game Agents with Improvement Dynamics.** Mingxian Lin et al., 8 Jun 2026, [2606.09826](https://arxiv.org/html/2606.09826). [Project](https://mxlin043.github.io/OmniGameArena/). No human baseline. Why: learned skills transfer unevenly; the best skill is often mid-way, so keep rollback. Sure: summary of full text.
- **LiveCraft: Benchmarking Long-Horizon Visual Agents in Real-Time Open Worlds.** Chengxing Xie et al., 30 Nov 2026, [2611.40397](https://arxiv.org/abs/2611.40397). No code link. Why: live-clock screen control; best 30.3/100. Not browser. Sure: abstract only.
- **GameStation: Benchmarking Multimodal Agents on Long-Horizon Modern Games.** Xiaoran Shang et al., 3 Dec 2026, [2612.05164](https://arxiv.org/abs/2612.05164). No code link. Why: low relevance (modern games). Sure: abstract only.
- **V-ICAL Bench.** Ziqian Fan et al., Sep 2026, [2609.15683](https://arxiv.org/abs/2609.15683). [Code](https://github.com/VisionXLab/V-ICAL), licence not checked. Why: does a demo video help an agent. Sure: abstract only.
- **V-MAGE.** Xiangxi Zheng et al., Apr 2025 (v3 2026), [2504.06148](https://arxiv.org/html/2504.06148). [Code](https://github.com/CSU-JPG/V-MAGE), licence not checked. Why: vision-only control tests against novices. Sure: summary of full text.
- **FlashAdventure.** Jaewoo Ahn et al., EMNLP 2025, [ACL](https://aclanthology.org/2025.emnlp-main.1192/). No code link on that page. Why: low relevance (story games), clue memory idea. Sure: abstract only.
- **BALROG: Benchmarking Agentic LLM and VLM Reasoning On Games.** Davide Paglieri et al., Nov 2024 (ICLR 2025), [2411.13543](https://arxiv.org/html/2411.13543v2). [Site with code](https://balrogai.com). Why: images can hurt versus text. Sure: summary of full text (truncated).

### Inferences
- "Relative to human" on paused benchmarks overstates what a live 5 Hz agent will score; QuickGameBench is the better gauge.

### Gaps
- No benchmark found that matches all of: unseen browser games, text brief, live clock, 5 Hz, offline model, human reference.
- The question "which release code or weights" is answered per item above; licences marked "not checked" or "not stated" still need checking before any reuse.
