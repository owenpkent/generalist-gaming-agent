# Collect code-writing agents, live benchmarks, small readers

Collect three things first: work on **code or controllers written by a model** ([SIGame](https://arxiv.org/html/2611.24590v1), [PlaySmith](https://arxiv.org/html/2611.35702)), **live-clock browser game tests** ([QuickGameBench](https://arxiv.org/html/2612.40075), [Game2Player](https://arxiv.org/html/2611.24154)), and the **MIT repos built for this contest**. No paper or repo found matches the whole contest: unseen browser games, a text brief, a live clock, 5 decisions a second, an offline model and no score signal. The public field is mostly one design: a large model acts, a slower "coach" call keeps notes or writes controllers, and hand-written solvers play the four sample games. Best public notebook 0.429 and leader 0.588 on 2026-12-20, both secondhand. Identical submissions differ by several hundredths, so most claimed gains are not proven. Nothing below was read in full.

## Collect first

### Papers, in order

| # | Paper | Why, in one line | Size |
|---|---|---|---|
| 1 | [Think Offline, Act in Real Time (SIGame)](https://arxiv.org/html/2611.24590v1) | A 27B model writing pixel-reading code beats a trained 2B controller on browser games | not known |
| 2 | [QuickGameBench](https://arxiv.org/html/2612.40075) | Nearest public copy of the contest: live clock, mouse and keyboard, browser games | not known |
| 3 | [Game2Player and PlayerBench](https://arxiv.org/html/2611.24154) | Small open models that generalise to held-out web games (paused while thinking) | 10,041 KB |
| 4 | [From Watching to Playing (PlaySmith)](https://arxiv.org/html/2611.35702) | World model and controller as code on browser games, with its failure cases | not known |
| 5 | [PlayScriptBench](https://arxiv.org/html/2611.27741) | Where generated game programs fail: mostly perception | not known |
| 6 | [The World Won't Wait (RealtimeBench, TORSI)](https://arxiv.org/html/2610.20665v1) | A slow teacher that writes guidance between runs, with a large measured gain | not known |
| 7 | [Code to Control](https://arxiv.org/html/2609.38733) | A model revises a Python reflex controller between episodes (object state, not pixels) | not known |
| 8 | [Scaling in Games (GameScaling)](https://arxiv.org/html/2610.28698) | Ready open weights that emit 200 ms key and mouse chunks, and their limits on 2D games | not known |
| 9 | [Graph-Based Exploration for ARC-AGI-3](https://arxiv.org/abs/2512.24156) | Training-free way to find out what inputs do | 486 KB |
| 10 | [AtariBench](https://arxiv.org/html/2611.08755) | Error types for vision models in games, and a cheap history fix | not known |
| 11 | [No Silver Bullets (ARC-AGI-3 2nd place)](https://arxiv.org/html/2612.07885v1) | Ablations of notes, review and context handling in a winning agent | not known |
| 12 | [Low-Cost Post-Training for Faster Pointing](https://arxiv.org/html/2612.06627) | A small adapter makes Qwen3.5 point much better and faster | not known |
| 13 | [PointerBench](https://arxiv.org/html/2610.31274) | The wrong coordinate frame destroys pointing scores | not known |
| 14 | [Player-1](https://arxiv.org/html/2610.20584) | Released synthetic gym, data and training recipe, MIT code | not known |
| 15 | [OmniGameArena](https://arxiv.org/html/2606.09826) | Rewriting a text skill between episodes helps, then can fall back | not known |

### Repos and models, in order

| # | Item | Why, in one line | Licence | Size |
|---|---|---|---|---|
| 1 | [cyber-winner/generalist-gaming-agent](https://github.com/cyber-winner/generalist-gaming-agent) | Full contest agent: menu probing, fast actor, coach, offline serving | MIT | not known |
| 2 | [shawny1b0609/generalist-gaming-agent](https://github.com/shawny1b0609/generalist-gaming-agent) | Grid finding and predict-then-check, every submission logged. Check third-party parts | MIT | not known |
| 3 | [Junaid2-7777 research snapshot](https://github.com/Junaid2-7777/Generalist-Gaming-Agent) | Best single index of notebooks, forum threads and repos | MIT | not known |
| 4 | [QuickGameBench code and games](https://github.com/gstar-2026-team-project/QuickGameBench) | External live-clock test set | CC BY 4.0 | not known |
| 5 | [LittleJSArcade](https://github.com/KilledByAPixel/LittleJSArcade) | 65 self-contained practice games | MIT | not known |
| 6 | [GameWorld](https://github.com/gameworld-project/GameWorld) | Pause and speed control of page time. Keep its games out of the repo | Apache-2.0 harness, games non-commercial | not known |
| 7 | [Qwen3.5-4B](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/tree/main) and [9B](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/main) GGUF | Best-documented small default. Third-party conversion | Apache 2.0 | Q4_K_M 2.74 GB + 672 MB (4B); 5.68 GB + 918 MB (9B) |
| 8 | [Gemma 4 12B QAT](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/tree/main) | Fixed image token budget gives predictable delay | Apache 2.0 | 6.98 GB + 175 MB |
| 9 | [PP-OCRv6](https://arxiv.org/html/2606.13108) run through [RapidOCR](https://github.com/RapidAI/RapidOCR) | Cheap CPU reader of instructions and buttons. Check weight terms | Apache-2.0 (per third-party guide and repo) | 7.7M parameters (small) |
| 10 | [Game2Player-4B and 9B](https://github.com/game2player/Game2Player) | Closest open weights to our task | Apache-2.0 | not known |

## What this changes for us

- **One submission cannot show a small gain.** 57 runs of 17 variants: mean 0.3603, SD 0.0187, no clear difference among variants. The notes infer that one run per arm cannot resolve under about 0.05. ([public-work.md](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/public-work.md); second, the 0.05 is our inference)
- **Sample-game solvers inflate public scores and count for nothing in private.** Private is 16 games, none of them samples. One ablation fell from about 0.35 to 0.169 without the solvers (one run per arm). No-model agents sit near 0.196 to 0.215, almost all from sample specialists. ([ablation notebook](https://www.kaggle.com/code/mansiaggarwal88/gga-ablation-solvers-are-half-the-public-score), [competition.md](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/competition.md); second)
- **Local wins often fail on the leaderboard.** A 14-game holdout mean of 0.493 gave 0.373, and a 10-game mean of 0.502 gave 0.400. Keep every optional feature a switch and ablate it. ([BENCHMARKS.md](https://github.com/cyber-winner/generalist-gaming-agent/blob/HEAD/docs/BENCHMARKS.md); summary)
- **The hardware on offer is None, T4 x2, TPU and RTX Pro 6000 (96 GB). No P100.** This was seen on the competition notebook on 2026-12-28 and recorded in the project's `experiments/submitting.md` (official, seen first hand). Public entrants target the RTX Pro 6000 (anecdotal). No image timing on a T4 was found for any 2026 model, so it must be measured.
- **Model size seems to matter.** One entrant scored 0.181 with a 35B model plus controller and 0.376 with a 125B model plus fast routines. It is confounded and single-run, as the repo itself says. ([RESULTS.md](https://github.com/shawny1b0609/generalist-gaming-agent/blob/HEAD/RESULTS.md); summary, README read)
- **Delay dominates on a live clock.** The same model scored 0.605 with live video and 0.018 turn by turn. A local 35B at 0.21 s beat a frontier model at 2.82 s. A large model cannot sit inside a 200 ms loop with long answers. ([QuickGameBench](https://arxiv.org/html/2612.40075); summary of full text)
- **Code beside the model is promising, with perception as the weak point.** SIGame reached 47.80% progress against 30.90%, but it had up to eight tries per task. PlayScriptBench averaged only 0.155 with rules and a screenshot. No method found writes a controller from pixels with no score or end signal at all. ([SIGame](https://arxiv.org/html/2611.24590v1), [PlayScriptBench](https://arxiv.org/html/2611.27741); summary of full text, secondhand)
- **Prefer reading and choosing over pointing.** Use OCR for labelled buttons. When pointing, use the model's native coordinate frame, and consider crop-and-reask. No measured transfer from desktop grounding to game screens exists. ([PointerBench](https://arxiv.org/html/2610.31274), card; [skydive-grounder](https://github.com/a2783187493-boop/skydive-grounder), self-reported, thresholds tuned on the test split)
- **Store observed facts, not the agent's own ideas, and keep the best version.** Self-written ideas did worse than none in one study. Some learned skills lost 0.40 to 0.52 after their peak. We get no score, so judging failure is the weak link. ([Idea Gap](https://arxiv.org/abs/2612.08999), abstract only; [OmniGameArena](https://arxiv.org/html/2606.09826), secondhand)
- **Licences: a winning submission and its source must be MIT**, with no duty to relicense incompatible pretrained models or data ([rules](https://www.kaggle.com/competitions/generalist-gaming-agent/rules); relayed by search summary, so read the page). Keep out NitroGen, GameDojo, GameWorld's games, CoTracker, AGPL or GPL code, and code from any repo with no licence. ([NitroGen LICENSE](https://github.com/MineDojo/NitroGen/blob/HEAD/LICENSE), [GameWorld README](https://github.com/gameworld-project/GameWorld); README read)

## How to read the confidence tags

The tags are the ones the research notes used. They differ by topic and have not been upgraded.

| Tag | Meaning |
|---|---|
| code read | Lines of source were read |
| full | Page or file read in full |
| summary of full text | A fetch tool summarised the paper's HTML, often cut off. Weaker than read in full |
| README read | README or licence text, often only keyword excerpts |
| card | Model card, abstract, repo or project page, through a summarising fetch tool |
| official | Vendor card, docs or competition page |
| measured | Third party with stated hardware ("local" means this project) |
| summary | Abstract, README head, cut-off file or machine-summarised fetch |
| abstract only | The arXiv abstract page only |
| secondhand, second, 2nd | Reported by another source, or a search summary. In the exploration notes it also covers fetch-tool summaries |
| anecdotal | Blog, README or issue without a full method |
| search summary | Only a search tool's summary of the page was seen |
| mem | Background knowledge, not re-checked |

"none" under licence means no licence was detected: treat as all rights reserved. "not known" means the notes give no value. Dates are 2026 unless shown. Check any number against the source before relying on it.

## Papers by theme

"Licence" is that of released code or weights. "Size" is the PDF size.

### Zero-shot and general game agents

| Paper | Authors | Date | Licence | Size | Why it matters | How sure |
|---|---|---|---|---|---|---|
| [Scaling in Games (GameScaling)](https://arxiv.org/html/2610.28698) | Kuan Zhang et al. | Oct | Apache-2.0 (inference code, weights; no training code or data) | not known | 9B averages 25.3 live vs 19.2 best frontier model. Weak on 2D browser games | summary of full text + repo page |
| [Player-1: Learning to Play from Synthetic Experience](https://arxiv.org/html/2610.20584) | Mingyu Ouyang et al. | Oct, v2 11-30 | MIT code, weights and data released | not known | Holds, relative pointer, synthetic gym. GameWorld 31.43% to 34.45% (9B) | summary of full text + repo page |
| [Game2Player](https://arxiv.org/html/2611.24154) | Xirui Jiang et al. | 11-18 | Apache-2.0 code and weights; dataset "coming soon" | 10,041 KB | Held-out web games 14.3% to 31.2%. Game pauses while the model reasons | summary of full text + repo page; abstract only in exploration notes |
| [Apprentice](https://arxiv.org/html/2611.37849) | Zhuotong Zhou et al. | 11-27, v2 12-01 | no code | not known | Programmatic experts as teachers for a 4B. Seen games only | summary of full text (cut off); abstract only |
| [From Game Generation to Game Playing (Script2Play)](https://arxiv.org/html/2611.11136v2) | Changran Liu et al. | 11-19 | no code or weights stated | not known | A coding agent builds games and teachers, then a 4B is cloned from them | summary of full text |
| [SIMA 2](https://arxiv.org/html/2512.04797) | Google DeepMind SIMA Team | 2025-12 | no code or weights seen | not known | 3D reference for held-out games and self-improvement. Not usable offline | summary of full text (cut off) |
| [Orak](https://arxiv.org/html/2506.03610v3) | Dongmin Park et al. | 2025-06, v3 04 | MIT code, data released | not known | Small fine-tunes gain only slightly on held-out games | summary of full text (cut off); secondhand |
| [D2E: Scaling Vision-Action Pretraining on Desktop Data](https://arxiv.org/abs/2510.05684v2) | Suhwan Choi et al. | 2025-10 | weights released, licence not checked | not known | Labels actions in gameplay video. Transfer shown to robotics, not games | secondhand |
| [Learning to Play (3D game-play)](https://arxiv.org/html/2510.16774) and [Pixels2Play-0.1](https://arxiv.org/abs/2508.14295) | Yuguang Yue et al. | 2025-10, 2025-08 | no weights | not known | 20 Hz pixel policy on an RTX 5090. Unseen-game evidence is qualitative | summary of full text; abstract only |
| [Agents Play Thousands of 3D Video Games (PORTAL)](https://arxiv.org/html/2503.13356) | Zhongwen Xu et al. | 2025-03 | no code | not known | A model writes behaviour trees that run live. No held-out numbers | summary of full text |
| [When Action History Overrides Vision](https://arxiv.org/abs/2612.05412) | Zhecheng Hu et al. | 12-03 | no code | not known | Policies repeat stale actions. A fix cut empty firing 51.1% to 4.6% | abstract only |
| [Mastering Atari with Discovered Options](https://arxiv.org/pdf/2610.03604) | not retrieved | 10 | not known | not known | Skills found without reward, but by training. Background only | secondhand (search snippet) |
| [Evolving Pixel-Based Game Agent (EPGA)](https://arxiv.org/abs/2611.36945) | Liu et al. | 11-27 | no code | 2,692 KB | Finds objects and actions from raw pixels. Slow strategy games only | abstract only |

### Slow planner plus fast actor

| Paper | Authors | Date | Licence | Size | Why it matters | How sure |
|---|---|---|---|---|---|---|
| [The World Won't Wait](https://arxiv.org/html/2610.20665v1) | Ningxin Pan et al. | 10-14 | no code yet | not known | Teacher studies failures, writes guidance, is not called in play: 13.51 to 24.19 | summary of full text |
| [System Switch](https://arxiv.org/html/2610.09683v1) | Gianluca Bailo | 10-07 | Apache-2.0 ([code](https://github.com/dexmac221/system-switch)) | not known | "Think when unsure" gave no reliable held-out gain. One Doom map | summary of full text |
| [Real-Time Reasoning Agents in Evolving Environments](https://arxiv.org/abs/2511.04898) (AgileThinker) | Yule Wen et al. | 2025-11 | not known ([project](https://realtimegym.saltlab.stanford.edu)) | not known | Fast thread reads the slow thread's partial thoughts. Numbers not retrieved | abstract only |
| [Learning to Reason in Real-Time](https://arxiv.org/html/2611.33513) | Xavier Schneider et al. | 11-24 | no code | not known | One trained model may replace two: +55% on an unseen task | summary of full text |
| [TaskFrame](https://arxiv.org/html/2610.40276v1) | Guangzhi Wang et al. | 10 | no code seen | 2.2 MB | A plan made without seeing the screen did no better than none. Minecraft only | summary of full text (cut off) |
| [Cultivating Game Sense (GameSense)](https://arxiv.org/abs/2503.21263) | Wenxuan Lu et al. | 2025-03 | no code linked by paper | not known | A model builds reflex modules. Needs iteration on the game | abstract only |
| [Win Fast or Lose Slow](https://arxiv.org/abs/2505.19481) | Hao Kang et al. | 2025-05 | code not located | not known | Switching to smaller models raised win rate by up to 80% | abstract only |

JoyTwin and Latent Bridge are already held. A new detail from a JoyTwin snippet: 42.6% higher cumulative score than synchronous VISTA ([source](https://arxiv.org/html/2612.07498v1)).

### Model-written controllers and world models

| Paper | Authors | Date | Licence | Size | Why it matters | How sure |
|---|---|---|---|---|---|---|
| [Think Offline, Act in Real Time](https://arxiv.org/html/2611.24590v1) | Zipeng Qiu et al. | 11-18 | none ([SIGame](https://github.com/TabibitoQZP/SIGame)) | not known | Code 47.80% vs 30.90% progress on 170 tasks. Repeated tries, not zero-shot | summary of full text (cut off); secondhand |
| [PlaySmith](https://arxiv.org/html/2611.35702) | Tong et al. | 11-26 | no code listed | not known | 0.103 to 0.299; step 4.5 s to 0.29 s. Gets score signals; fails on small objects | secondhand |
| [PlayScriptBench](https://arxiv.org/html/2611.27741) | Yao Tong et al. | 11-25 | no code seen | not known | Scripts 0.600 vs per-step play 0.357 (perception not matched). Joint average 0.155 | summary of full text; secondhand |
| [Code to Control](https://arxiv.org/html/2609.38733) | Ahmed, Tenenbaum, Bates, Gershman | 09-30 | MIT ([code](https://github.com/ZerghamAhmed/code-to-control)) | not known | Pong +18; 11 microseconds per action. 72% of episodes scored below the run's best | secondhand |
| [Generative Code Optimization for game agents](https://arxiv.org/abs/2508.19506) | Kuang et al. | 2025-08 | no code | 479 KB | Python policies refined from traces. Object-level input | abstract only |
| [Code Evolution for Control](https://arxiv.org/abs/2601.06845) | Guo et al. | 01-11 | MIT ([EvoControl](https://github.com/pgg3/EvoControl)) | 31 KB as shown | Evolves policy programs. Needs a score | abstract only |
| [MEMENTO](https://arxiv.org/abs/2607.22832) | Sygkounas et al. | 07-24 | none | 22,395 KB | Evolves the judge first, which matters with no score. Robotics | abstract only |
| [Continuation-Guided Evolution of Program Policies](https://arxiv.org/pdf/2611.19537) | not retrieved | 11 | not known | not known | Craftax program policies. Content not retrieved | secondhand (title only) |
| [Code as Policies](https://arxiv.org/abs/2209.07753) | Liang et al. | 2022-09 | not known | 9,117 KB | Seed paper for the controller idea | abstract only |
| [Eureka](https://arxiv.org/abs/2310.12931) | Ma et al. | 2023-10 | MIT | 3,306 KB | Model-written reward functions, from simulator state | abstract only |
| [Executable World Models for ARC-AGI-3](https://arxiv.org/abs/2605.05138) | Rodionov | 05-06 | MIT ([code](https://github.com/astroseger/arc-3-agents-baseline1)) | not known | World model checked against past frames. Its numbers conflict, see below | secondhand |
| [OPINE-World](https://arxiv.org/html/2607.01531v2) | Courtis, Li, Sanner | 07, v2 07-15 | no code seen | not known | Probes the most uncertain object. 78.4 vs 63.8, no ablations | secondhand |
| [Tycho](https://arxiv.org/html/2607.28287v1) | Lehmann, Aioanei, Vahdati | 07-29 | Apache-2.0 | not known | World model ablation 79.07 to 88.49. Very costly | secondhand |
| [PoE-World](https://arxiv.org/abs/2505.10819) | Piriyakulkij et al. | 2025-05, v4 11 | MIT | 32,231 KB | Many small written rules, learned from few observations. Object state | abstract only + secondhand |
| [Code World Models for General Game Playing](https://arxiv.org/abs/2510.04542) | Lehrach et al. (DeepMind) | 2025-10 | no code | 500 KB | Writes the game as code, then searches. Board-style games | abstract only |
| [When a Verified World Model Still Loses](https://arxiv.org/abs/2607.14169) | Aguilar Martin | 07-15 | Apache-2.0 | about 100 KB as shown | Test by playing, not by prediction accuracy | abstract only |
| [Twin (test-time digital twin)](https://arxiv.org/html/2608.14490) | Skoutnev et al. | v2 12-08 | MIT ([code](https://github.com/Alexyskoutnev/TWIN-ARC-AGI-3)) | not known | 93.3 vs 7.8 direct play, but 91.4 hours of a hosted model | secondhand |

### Exploration without rewards, and working out controls

| Paper or work | Authors | Date | Licence | Size | Why it matters | How sure |
|---|---|---|---|---|---|---|
| [Graph-Based Exploration for ARC-AGI-3](https://arxiv.org/abs/2512.24156) | Rudakov, Shock, Cowley | 2025-12-30 | paper CC BY 4.0; code MIT | 486 KB | Segment, rank clickable areas, keep a state graph, try untested actions | summary; abstract only + README secondhand |
| [StochasticGoose](https://github.com/DriesSmit/ARC3-solution) | DriesSmit, Tufa Labs | 2025 | none | not known | A small net learns online which actions change the screen (uses training steps) | secondhand |
| [Explore Before You Solve](https://arxiv.org/abs/2605.25931) | Liew Keong Han | 05-25 | authors say CC0; GitHub NOASSERTION | not known | 0.5B explore agent 0.2116 vs 0.0 random. Warns small sets mislead | abstract only |
| [How Many Exposures Does a World Model Need?](https://arxiv.org/abs/2611.12324) | Onoda et al. | 11-09, v3 12-21 | CC0-1.0 ([WARC](https://github.com/third-intelligence/WARC)) | not known (39 pages) | Triples a graph explorer's efficiency. Grid games, trains at test time | abstract only |
| [Look Before You Leap](https://arxiv.org/abs/2605.16143) | Ye et al. | 05-15 | no code | 1,088 KB | A goal-free probing phase, then a summary of what actions do | abstract only |
| [GameReplica](https://arxiv.org/abs/2609.22308) | Qiao et al. | 09-15, v2 11-16 | no repo | not known | 25 web games: weak models fail mostly during probing | abstract only |

### Reflection, memory and failure notes

| Paper | Authors | Date | Licence | Size | Why it matters | How sure |
|---|---|---|---|---|---|---|
| [OmniGameArena](https://arxiv.org/html/2606.09826) | Mingxian Lin et al. | 06-08 | Apache-2.0 ([code](https://github.com/mxlin043/OmniGameArena)) | not known | Reflect and rewrite a skill: +130% to +437% on one game. Transfer can be negative | secondhand; summary of full text |
| [The Idea Gap](https://arxiv.org/abs/2612.08999) | Dwivedi et al. | 12-05 | NOASSERTION | not known | Given ideas helped (90 to 116 of 157). Self-written ideas hurt | abstract only |
| [RSIGames-Play](https://arxiv.org/abs/2612.17004) | Wang et al. | 12-10 | Apache-2.0 | not known (51 pages) | Rules must cite confirmed outcomes and pass a two-arm test | abstract only |
| [Learn2Play Bench](https://arxiv.org/abs/2610.08215) | Li et al. | 10-06, v2 10-08 | no repo | not known | Full action records beat summaries into rules. Text games | abstract only |
| [Modular Harness for Multi-Turn Gaming](https://arxiv.org/html/2507.11633v1) | Zhang et al. | 2025-07 | code not stated on page | not known | Memory helps long games, perception helps spatial ones. One table cell looked odd | secondhand |
| [lmgame-Bench](https://arxiv.org/html/2505.15146) | Lanxiang Hu et al. | 2025-05 | MIT | not known | Module on/off tests: runs beating random 60% to 86.7% | summary of full text + repo page; secondhand |
| [Continual Gameplay adaptivity](https://arxiv.org/abs/2611.21710) | Jiale Liu et al. | 11-16 | no code | not known | Models record the right facts but rarely change play. Card games | abstract only |
| [GameVerse](https://arxiv.org/abs/2603.06656) | Kuan Zhang et al. | 03 | MIT ([repo](https://github.com/THUSI-Lab/GameVerse), secondhand; zero-shot notes: not checked) | not known | Reflecting on failed video helps | abstract only; 2nd |
| [Memento 3](https://arxiv.org/abs/2610.11794) | not retrieved | 10 | not known | not known | A frozen model keeps a revisable rulebook of how the game works | secondhand |
| [Meta-RL Induces Exploration (LaMer)](https://arxiv.org/abs/2512.16848) | Jiang et al. | 2025-12 | no code | not known | Reflection adapts without test-time training, after RL training | abstract only |
| [AstronautBench](https://arxiv.org/abs/2611.26910) | Yu, Tian | 11-19 | no code | not known (11 pages) | No new facts after the third loop | abstract only |
| [EMemBench](https://arxiv.org/html/2601.16690v1) | not retrieved | 01 | not known | not known | Memory gains on visual games are small or negative | secondhand |
| [Hierarchical Experimentalist Agents](https://arxiv.org/pdf/2606.29315) | not retrieved | 06 | not known | not known | Episode retrieval hurt; a distilled skill bank helped | secondhand |
| [AgentOdyssey](https://arxiv.org/pdf/2606.24893) | not retrieved | 06 | not known | not known | Action variety collapsed over long play | secondhand |
| [Reflexion](https://arxiv.org/abs/2303.11366) | Shinn et al. | 2023-03 | MIT | 386 KB | Seed method for failure notes. Needs a success signal | abstract only |
| [Voyager](https://arxiv.org/abs/2305.16291) | Wang et al. | 2023-05 | MIT | 13,649 KB | Code skill library. Relies on game APIs | abstract only |
| [Intelligent Go-Explore](https://arxiv.org/abs/2405.15143) | Lu, Hu, Clune | 2024-05 | MIT | 315 KB | A model picks states worth returning to. Needs state restore | abstract only |
| [Atari-GPT](https://arxiv.org/abs/2408.15950) | Waytowich et al. | 2024-08 | not known | not known | Per-frame play reached 10% to 25% of human; demos had little effect | secondhand |
| [LMAct](https://arxiv.org/html/2412.01441v3) | not retrieved | 2024-12 | not known | not known | Long demonstration context works for some models | secondhand |

### Reading instructions and detecting progress

| Paper | Authors | Date | Licence | Size | Why it matters | How sure |
|---|---|---|---|---|---|---|
| [Read and Reap the Rewards](https://arxiv.org/abs/2302.04449) | Wu et al. | 2023-02 | no code | not known | Pulls "good and bad contacts" from a manual. Fits our brief | abstract only |
| [SPRING](https://arxiv.org/abs/2305.15486) | Wu et al. | 2023-05 | MIT | 3,839 KB | Questions over a game's paper. Needs text state | abstract only |
| [AutoManual](https://arxiv.org/pdf/2405.16247) | not retrieved | 2024-05 | not known | not known | Agent writes its own manual. Text environments | secondhand |
| [Tutorial Agentic Learning](https://arxiv.org/html/2611.01460v1) | not retrieved | 11 | not known | not known | Learns from tutorial videos. Chess and Photoshop only | secondhand |
| [VLMs are In-Context Value Learners (GVL)](https://arxiv.org/abs/2411.04549) | Ma et al. | 2024-11 | no repo | 26,156 KB | Order shuffled frames to judge progress. Robotics | abstract only |
| [Rank-Then-Act](https://arxiv.org/abs/2607.01897) | Maksyuta et al. | 07-02 | no code | 2,768 KB | Frame ranking as reward. Needs expert video and training | abstract only |
| [VITA](https://arxiv.org/html/2506.10085) | not retrieved | 2025-06 | not known | not known | Zero-shot value estimate. Robotics | secondhand |
| [VICTR](https://arxiv.org/html/2611.08698v1) | not retrieved | 11 | not known | not known | Progress judged from a reference demo. Robotics | secondhand |

No paper was found that detects score, level or game over from pixels in unseen games with measured accuracy. PlaySuite (below) lists judge signals: score rise, new level, completion.

### Limits of vision models in games

| Paper | Authors | Date | Licence | Size | Why it matters | How sure |
|---|---|---|---|---|---|---|
| [AtariBench](https://arxiv.org/html/2611.08755) | Mingjia Huo et al. | 11-05 | code licence not seen | not known | Motion 38.7% of errors. Current frame only cut spatial errors 39.3% to 10.7% | summary of full text |
| [See, Symbolize, Act](https://arxiv.org/html/2603.11601v1) | Baghel, Chopra | 03-12 | no code | not known | Object positions help only if accurate; wrong ones hurt | summary of full text |

### Browser and arcade benchmarks

| Benchmark | Authors | Date | Licence | Size | Why it matters | How sure |
|---|---|---|---|---|---|---|
| [QuickGameBench](https://arxiv.org/html/2612.40075) | Hui Kang Tong et al. | 12-23 | CC BY 4.0 ([code and games](https://github.com/gstar-2026-team-project/QuickGameBench)) | not known | 20 games, live. Human 0.793, best system 0.605, best local 0.126 | summary of full text + repo page |
| [PlayerBench](https://arxiv.org/html/2611.24154) (in Game2Player) | Jiang et al. | 11-18 | Apache-2.0 | 10,041 KB | 50 held-out web games, paused. Human 69.4% progress, base 9B 14.3% | summary of full text |
| [PlaySuite](https://arxiv.org/abs/2610.07127) | Dheeraj Varghese et al. | 10-05 | no code link | not known | 5,000+ indie games, some HTML5. Pool of unseen games | abstract only; secondhand |
| [GameDojo](https://arxiv.org/html/2611.30771) | Kuan Zhang et al. | 11-23 | non-commercial research | not known | Paused vs live: 44.8% to 2.7% progress. Not browser | summary of full text + repo page |
| [V-ICAL Bench](https://arxiv.org/abs/2609.15683) | Ziqian Fan et al. | 09 | not checked | not known | Does a demo video help? Best 54.4 vs human 83.6 | abstract only |
| [V-MAGE](https://arxiv.org/html/2504.06148) | Xiangxi Zheng et al. | 2025-04 | not checked | not known | Vision-only control: 43.4% of a novice | summary of full text |
| [FlashAdventure](https://aclanthology.org/2025.emnlp-main.1192/) | Jaewoo Ahn et al. | 2025 | MIT repo (code notes) | not known | Mouse-only story games. Low relevance | abstract only |
| [BALROG](https://arxiv.org/html/2411.13543v2) | Davide Paglieri et al. | 2024-11 | MIT | not known | Some models do worse with images than text | summary of full text (cut off) |
| [LiveCraft](https://arxiv.org/abs/2611.40397) | Chengxing Xie et al. | 11-30 | no code link | not known | Live-clock screen control, best 30.3/100. Not browser | abstract only |
| [GameStation](https://arxiv.org/abs/2612.05164) | Xiaoran Shang et al. | 12-03 | no code link | not known | Modern games. Low relevance | abstract only |
| [VLATIM](https://arxiv.org/html/2605.11223) | not listed | 05 | not known | not known | Point-and-click puzzles: planning fails more than clicking | card |
| [VideoGameQA-Bench](https://arxiv.org/html/2505.15952) | Taesiri et al. | 2025-05 | not known | not known | Game UI checks are hard: best 53.0 visual, 40.0 UI | card |
| [GPTNT](https://arxiv.org/pdf/2606.28514) | not listed | 06 | not known | not known | A game task: GPT 80.4 with marks vs 4.5 with coordinates | 2nd |
| [StarBench](https://arxiv.org/abs/2510.18483) | not listed | 2025-10 | not known | not known | Related game-agent benchmark | 2nd |

### Grounding and screen-reading papers

| Paper | Authors | Date | Licence | Size | Why it matters | How sure |
|---|---|---|---|---|---|---|
| [PointerBench](https://arxiv.org/html/2610.31274) | Sacco et al. | 10 | not known | not known | Frame conversion moved one model 3.1% to 78.1% | card |
| [Faster Pointing](https://arxiv.org/html/2612.06627) | Hindsbo, Lei et al. | 12-03 | not known | not known | 2B 57.2 to 71.0; per-point 64.5 to 4.8 ms (H100). Natural images | card |
| [ScreenSpot-Pro](https://arxiv.org/abs/2504.07981) | Li et al. | 2025-04 | not known | not known | Main yardstick, desktop apps only | 2nd |
| [GUI-Lens](https://arxiv.org/html/2608.03270) | not listed | 08 | not known | not known | Coarse-to-fine crops: +10.3 points at 1.27x delay (hosted model) | secondhand (part read) |
| [GUI-Primitives](https://arxiv.org/pdf/2608.21832v1) | not listed | 08 | not known | not known | Numbered marks recover 35 to 57 points | 2nd |
| [Set-of-Mark prompting](https://arxiv.org/abs/2310.11441) | Yang et al. | 2023 | not known | not known | Original numbered-marks method | mem |
| [NodeSnap](https://arxiv.org/abs/2612.32392) | Testi, Favarelli, De Crescenzo | 12-16 | paper CC BY 4.0 | 6.5M-parameter head | Snap a point to a candidate box. Needs a DOM as published | card |
| [ClickWise](https://arxiv.org/abs/2612.11116) | Park et al. | 12-07 | not known | not known | Self-judging a click raised a combined score 56.1 to 75.7 | card |
| [IGG (hidden targets)](https://arxiv.org/abs/2610.32536) | Kim, Son, Oh | 10-23 | not known | not known | Best open model 31.6% vs humans 94.6: revealing targets is the hard part | card |
| [VenusBench-GD](https://arxiv.org/html/2512.16501) | not listed | 2025-12 | not known | not known | Find-by-text: Qwen3-VL-4B 69.8 | card |
| [HunyuanOCR report](https://arxiv.org/pdf/2511.19575) | Tencent | 2025-11 | not checked | not known | Has a game-screenshot OCR category. Vendor benchmark | 2nd |
| [Hawkeye](https://arxiv.org/pdf/2610.41254) | not listed | 10 | not known | not known | Classic OCR degrades faster on blurred frames | 2nd |
| [Video OCR study](https://arxiv.org/abs/2502.06445) | not listed | 2025-02 | not known | not known | Stylised text troubles OCR | 2nd |
| [Qwen2-VL-2B 4-bit study](https://arxiv.org/pdf/2601.22709) | not listed | 01 | not known | not known | 4-bit lost about 4 to 5 points on average | measured, search summary |
| [UVLM](https://arxiv.org/pdf/2603.13893) | not listed | 03 | not known | not known | The only T4 per-image timing found | measured |
| [GHOST-Q](https://arxiv.org/abs/2609.29999) | not listed | 09 | not known | not known | Grounding loss under 8-bit and 4-bit. Not examined | 2nd |
| [4-bit safety shift](https://arxiv.org/html/2612.17862) | not listed | 12 | not known | not known | Not central here | measured, search summary |
| [Phi-Ground](https://arxiv.org/pdf/2507.23779) | not listed | 2025-07 | not known | not known | Training recipe if we fine-tune | 2nd |
| [GroundGUI](https://arxiv.org/pdf/2610.19100) | not listed | 10 | not known | 586K screenshots (dataset) | Training data if we fine-tune | 2nd |
| [UI-E2I-Synth](https://arxiv.org/pdf/2504.11257) | not listed | 2025-04 | not known | not known | Synthetic training data recipe | 2nd |
| [Ferret-UI](https://arxiv.org/abs/2404.05719v1) and Ferret-UI 2 (2410.18967) | You et al. (Apple) | 2024-04 | not known | not known | Earlier mobile UI line. Background | 2nd |

## Open code

Stars and last commit were read from the GitHub API on 2026-12-28.

### Repos built for this contest (scores are self-reported)

| Repo | Stars, last commit | Licence | Size | Why it matters | How sure |
|---|---|---|---|---|---|
| [cyber-winner](https://github.com/cyber-winner/generalist-gaming-agent) | 1, 12-28 | MIT | not known | Two tiers, menu probing, DSL, offline SGLang runner. 0.400 public, 0.5097 peak 10-game holdout | README read; summary |
| [shawny1b0609](https://github.com/shawny1b0609/generalist-gaming-agent) | 0, 12-22 | MIT (see NOTICE.md, licences/) | not known | Grid finding, predict-then-check, drag geometry. 0.400, rank 325 of 3,314 | README read; summary |
| [AshishGautamX](https://github.com/AshishGautamX/generalist-gaming-agent) | created 12-18 | none | not known | Three tiers: coach, actor, pixel controller. 0.366 to 0.381 | summary |
| [Gloria-Deng](https://github.com/Gloria-Deng/generalist-gaming-agent) | 12-25 | non-standard | not known | Ties coach feedback to the frame acted on. Peak 0.395, reruns 0.35 to 0.37 | summary |
| [XDE10](https://github.com/XDE10/generalist-gaming-agent) | 0, 12-28 | none | not known | Modular rework of the 0.429 notebook with controller rollback. Ideas only | README read; summary |
| [phucthaiv02](https://github.com/phucthaiv02/generalist-gaming-agent) | 12-16 | none | not known | Probes every key in the brief, full effect log, no per-game code | summary |
| [LeowBrandon](https://github.com/LeowBrandon/Generalist-Gaming-Agent) | 0, 12-07 | MIT | not known | CPU reflex tier and notebook survey. Its 0.87 is on its own games: unverified | README read; summary |
| [BKAmos](https://github.com/BKAmos/GeneralistGamingAgent) | 12-22 | MIT | not known | Aim at the frame where the reply lands, not the frame seen (4 toy games) | summary |
| [RaySpaniare/pixel-pilot](https://github.com/RaySpaniare/pixel-pilot) | 0, 12-26 | MIT (stated in README) | single file | CPU-only, key experiments and motion. No official score | README read |
| [Fanwu-long/spatial-gga](https://github.com/Fanwu-long/spatial-gga) | 1, 12-18 | none | not known | Non-blocking action scheduler, reset detection | README read |
| [phylipgenty/gga-agent](https://github.com/phylipgenty/gga-agent) | 12-12 | none | not known | Scaffold with dead-click blacklist. No score | summary |
| [RRYagan/gga](https://github.com/RRYagan/gga) | 12-23 | none | not known | Latent world model with planning. No score | summary |
| [alvaschul](https://github.com/alvaschul/generalist-gaming-agent) | 12-12 | none | not known | Protocol mirror and stand-in games | summary |
| [tonghuikang](https://github.com/tonghuikang/generalist-gaming-agents) | 11-25 | repo none, games MIT | not known | The four sample games rebuilt, with upstream links | summary; secondhand |
| [Dan4Life](https://github.com/Dan4Life/generalist-gaming-agent) | 12-17 | none | not known | Small log on choosing clicks by frame difference | summary; secondhand |
| [panethan810-create](https://github.com/panethan810-create/generalist-gaming-agent) | not known | none | not known | Actor and coach logs | secondhand |

Listed in [repositories.csv](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/evidence/repositories.csv) but not read (second):

| Repo (handle) | Licence | Why it might matter |
|---|---|---|
| Huzaifaaazhar | not known | 48 seeded practice games |
| Pavogani/klaus-gamer | MIT | Six proxy games |
| pintu544/reflexlab-generalist | not known | Synthetic arena |
| aDragon0707/gga-lab | not known | Control remapping stress test |
| Fanwu-long/spatial-gga | none (see above) | Also in the table above |
| nicholashui | Apache-2.0 | Purpose not noted |
| reinaldyalt | Apache-2.0 | Probe and recover |
| NXTDRUGSVEDANSH | not known | CPU perception plus async planner |

The khangtruong-ui and johnlikescarrot repos returned 404 on 12-28 (second).

### Kaggle notebooks (all secondhand, scores as shown on 2026-12-20)

No Kaggle page could be read. Licences are unverified unless stated. Date and size are not known for any.

| Notebook (handle) | Score | Licence | Idea |
|---|---|---|---|
| [ozertuu, "GGA agent 0.429"](https://www.kaggle.com/code/ozertuu/gga-agent-0-429?scriptVersionId=378721190) | 0.429 | Apache-2.0 ([copy](https://github.com/alpatrykos/generalist-gaming-agent)) | Opening probe, four specialists, Qwen3.8 actor, coach, turn mode, controller trials |
| [dennis6886, actor and background coach](https://www.kaggle.com/code/dennis6886/gga-agent-qwen-actor-and-background-coach) | 0.420 | unverified | Short diagnostic actions after failed moves |
| [kindasomethin, thinking coach](https://www.kaggle.com/code/kindasomethin/gga-0-415-thinking-coach-fast-actor-turn-mode) | 0.415 | unverified | Longer coach memory, visual controller between slow calls |
| [goodpjw2008, 17 versions](https://www.kaggle.com/code/goodpjw2008/gga-17-versions-no-clear-gain-lb-0-414) | 0.414 | unverified | The best noise study |
| shoryakumarmishra rebuild | 0.410 | unverified | Rebuild |
| lopure, variance study | 0.409 (0.332 to 0.409) | unverified | Spread across runs |
| salemali7 v8 | 0.407 | unverified | Not noted |
| sonnguyen10 | 0.403 | unverified | Longer coach history vs faster turns |
| lightningv08 | 0.401 | unverified | Fixes its code mid game |
| dosjannazirbayev | 0.401 | unverified | Not noted |
| flexonafft, "You have 10 minutes" | 0.400 | unverified | Clock-pressure prompting |
| ctogaurav, coach specialists | 0.400 | unverified | Coach specialists |
| kalidenaiarys | 0.398 | unverified | Detects repeated states |
| ozertuu, SGLang cache builder | 0.397 | unverified | Reliable launch |
| kozykappa, grid navigation | 0.396 | unverified | Moves as transactions |
| piloli | 0.394 | unverified | Not noted |
| evgendvorkin | 0.392 | unverified | Not noted |
| ayhampar | 0.390 | unverified | Not noted |
| skarin | 0.390 | unverified | Scores and repairs |
| ramprasadatluri | 0.389 | unverified | Turn mode |
| areebbb | 0.387 | unverified | When to ignore stale coach advice |
| kindasomethin, stateful coach | 0.388 | unverified | Coach with state |
| kozykappa | 0.360 | unverified | Crop and action commitment |
| nihilisticneuralnet, Qwen agent | not noted | unverified | Ancestor of the family |
| alessandroflati | 0.343 | unverified | Qwen4-35B two-tier |
| b05204047elias | 0.325 | unverified | Synthesis of 56 notebooks |
| sheroleg, Gemma 4 planner | 0.304 | unverified | Background planner plus CPU reflex, sample specialists |
| [mansiaggarwal88, ablation](https://www.kaggle.com/code/mansiaggarwal88/gga-ablation-solvers-are-half-the-public-score) | 0.353 / 0.350 full | unverified | Without solvers 0.169, cropping 0.339, controllers 0.367, coach reasoning 0.374 (one run each) |
| [mansiaggarwal88, practice arena](https://www.kaggle.com/code/mansiaggarwal88/gga-practice-arena-test-agents-on-41-open-games) | n/a | unverified | 186 plays over 45 games; a fix gained 0.125, 95% interval -0.055 to +0.306 |
| martynaplomecka, Gemma 4 31B starter | 0.093 | unverified | One frame, one JSON action |
| martynaplomecka, "Drex Max" | 0.058 | unverified | Ranks 255 options in one pass (59 keys, 195 click points) |
| mforg74911, "QFN control, emptied solvers" | not captured | unverified | Control with no solvers |
| sheroleg, CPU specialists and explorer | 0.215 | unverified | Best CPU-only seen, sample specialists |
| ctogaurav, "gga-cpu-*" (about 20) | 0.193 to 0.209 | unverified | Spread looks like noise around the solver floor |
| amersacirovic, scripted CPU | 0.199 | unverified | Scripted |
| huikang, public solver | about 0.198 | unverified | Ancestor of many specialists |
| loubearden, extra games solvers | 0.197 | unverified | Scripted |
| dariushafshar, CPU-only | 0.196 | unverified | Sample games alone |
| hengck23, random agent | 0.051 | unverified | Baseline |
| arsen123, CPU visual feedback | 0.024 | unverified | No model |
| robotoil, rule heuristic | 0.012 | unverified | Baseline |
| orel1986, trace referee | not captured | unverified | Diagnostic toolkit, open by hand |
| kuantumknight | not captured | unverified | Which action moved the screen |
| dariushafshar, game clock | not captured | unverified | Timing study |
| vaibhavmahore | not captured | unverified | 20 Hz clock and CPU starter |
| haileycheng | not captured | unverified | Briefs and cost of thinking |
| chenshiyo | not captured | unverified | What builds 0.38, and the unseen gap |
| handeakn | not captured | unverified | Drex agent with bandit or RL |

Notebook links without a URL above sit in the [public-work register](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/public-work.md) and [research.md](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/research.md).

### Contest data, host material and forum leads

| Item | By, date | Licence | Why it matters | How sure |
|---|---|---|---|---|
| [Research snapshot](https://github.com/Junaid2-7777/Generalist-Gaming-Agent) (223 notebook links, 61 topics, 52 repos) | Junaid2-7777, 12-20 | MIT | Index of the public scene. A plan only, no agent | summary |
| [Organisers' site](https://generalistgaming.org/) | Organisers, not dated | not known | 32 games, 10+ genres, memory carries across games, games private | summary |
| [Competition page](https://www.kaggle.com/competitions/generalist-gaming-agent) and [rules](https://www.kaggle.com/competitions/generalist-gaming-agent/rules) | Host | n/a | 15 min start, 90 s per decision, 9 h total, no internet | official as relayed, search summary |
| Forum [761671](https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/761671) | not known | not known | Open game-jam test set | second |
| Forum [761698](https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/761698) | not known | not known | Browser practice and solver demos | second |
| Forum [761501](https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/761501) | not known | not known | Gameplay datasets | second |
| Forum [766753](https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/766753) | not known | not known | Human demonstrations on game variants | second |
| Forum [761726](https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/761726) | not known | not known | AutoPILOT paper | second |
| Forum [766215](https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/766215) | 12-08 | not known | Literature and notebook survey | second |
| Forum [768008](https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/768008) | not known | not known | Executable world models | second |
| Forum [766155](https://www.kaggle.com/competitions/generalist-gaming-agent/discussion/766155) | not known | not known | Broken practice-pack readers: bounce_back, pulsegrid, a_dark_room | second |

Other forum facts (all second, same base URL): 762744 and 763717 cover delay and deadlines. 763335 says minimal copies cannot win. 768887 says a public notebook grants no MIT rights. 762534 says controllers tied to known titles have no official approval. 765399 raises a NitroGen eligibility doubt. 770253 leaves a Qwen Community licence question open. 768484 says no audio is needed. 765426 stresses adapting during the scored episode.

What the notes say generalised (second): restart detection only on visibly moving games with explicit start keys; a fixed opening while the model plans; committing to multi-step inputs; vetoing stale coach advice; cropping to the game area. What did not: unconditional "unstick or restart" overrides (0.36 down to 0.305, 0.227, 0.219), and a pause detector that misread 37% of live games as waiting. ([public-work.md](https://github.com/Junaid2-7777/Generalist-Gaming-Agent/blob/HEAD/docs/public-work.md))

### Agent frameworks and harnesses

| Repo | Stars, last commit | Licence | Offline? | Reusable part | How sure |
|---|---|---|---|---|---|
| [GameWorld](https://github.com/gameworld-project/GameWorld) | 333, 12-07 | Apache-2.0; games non-commercial | local vLLM or hosted | Time control script, seeded random, pause during inference | code read (excerpts) |
| [GameScaling](https://github.com/THUSI-Lab/GameScaling) | 665, 12-18 | Apache-2.0 (code, weights) | yes | 200 ms action format, vLLM script. 27B needs 2 GPUs | README read |
| [videogamebench](https://github.com/alexzhang13/videogamebench) | 381, 2025-05-30 | MIT per file (API "other") | Ollama possible | Playwright controller, mouse helpers, live mode | README read |
| [GameDojo](https://github.com/THUSI-Lab/GameDojo) | 32, 12-18 | non-commercial research | endpoint | Paused and live modes. Do not reuse | README read |
| [GamingAgent](https://github.com/lmgame-org/GamingAgent) | 1,016, 2025-09-12 | MIT | hosted as shipped | Perception, memory, reasoning modules | README read |
| [BALROG](https://github.com/balrog-ai/BALROG) | 280, 04-09 | MIT | local or hosted | Agent loops, evaluator. Grid and text only | README read |
| [VISTA](https://github.com/joshhhhhan/VISTA) | 674, 11-05 | MIT | no | Episode and tool harness | README read |
| [ARC-AGI-3-Agents](https://github.com/arcprize/ARC-AGI-3-Agents) | 341, 08-03 | MIT | not known | Template loop, grid games | secondhand |
| [ARC-AGI toolkit](https://github.com/arcprize/ARC-AGI) | 93, 11-12 | MIT | not known | Environment toolkit | secondhand |
| [Retrodict](https://github.com/ryanbbrown/Retrodict) | 53, 08-11 | none | no | Playbook memory, stuck escalation | README read |
| [polyphony-arc-3](https://github.com/Mininglamp-AI/polyphony-arc-3) | 7, 07-06 | MIT | local vLLM | State, planner, verifier with a 27B | README read |
| [NitroGen](https://github.com/MineDojo/NitroGen) | 2,284, 01-25 | NVIDIA non-commercial | yes | Gamepad policy, not mouse. Do not reuse | README read |
| [Gamer](https://github.com/RainBowLuoCS/Gamer) | 1,707, 11-16 | Apache-2.0 | not known | Streaming serving box is still unchecked | README read |
| [open-p2p](https://github.com/elefant-ai/open-p2p) | 228, 01-30 | MIT | yes | 150M to 1.2B keyboard and mouse policies. Live play needs Windows | README read |
| [Video-Pre-Training](https://github.com/openai/Video-Pre-Training) | 1,770, 2025-09-03 | MIT | not known | Action head ideas, Minecraft | secondhand |
| [Cradle](https://github.com/BAAI-Agents/Cradle) | 2,620, 2024-11-07 | MIT | no | Task inference, reflection, skill curation | README read |
| [Agent-S](https://github.com/simular-ai/Agent-S) | 13,365, 12-26 | Apache-2.0 | Ollama option | Desktop agent, seconds per step | README read |
| [UI-TARS](https://github.com/bytedance/UI-TARS) (archived) | 11,714, 2025-09-05 | Apache-2.0 | yes (weights) | Action parser and coordinate conversion | README read |
| [UI-TARS-desktop](https://github.com/bytedance/UI-TARS-desktop) (archived) | 39,597, 10-09 | Apache-2.0 | local or hosted | Browser operators | README read |
| [fara](https://github.com/microsoft/fara) | 6,265, 07-22 | MIT | yes | 4B to 27B web models | README read |
| [ShowUI](https://github.com/showlab/ShowUI) | 1,941, 04-24 | Apache-2.0 | yes | 2B GUI action model | secondhand |
| [trycua/cua](https://github.com/trycua/cua) | 37,298, 12-28 | MIT | not known | General computer control, low value | secondhand |
| [browser-use](https://github.com/browser-use/browser-use) | 124,589, 12-26 | MIT | not known | General browser control, low value | secondhand |
| [playwright-mcp](https://github.com/microsoft/playwright-mcp) | 41,607, 12-28 | Apache-2.0 | not known | Browser control, low value | secondhand |
| [midscene](https://github.com/web-infra-dev/midscene) | 16,106, 12-28 | MIT | not known | UI automation, low value | secondhand |
| [open-computer-use](https://github.com/e2b-dev/open-computer-use) | 2,433, 10-23 | Apache-2.0 | not known | Low value | secondhand |
| [MobileAgent](https://github.com/X-PLUG/MobileAgent) | 9,474, 12-14 | MIT | not known | Low value | secondhand |
| [AppAgent](https://github.com/TencentQQGYLab/AppAgent) | 6,938, 2025-03-19 | MIT | no | Explore then document | secondhand |
| [OSWorld](https://github.com/xlang-ai/OSWorld) | 3,345, 12-27 | Apache-2.0 | not known | Desktop benchmark, low value | secondhand |
| [computer_use_ootb](https://github.com/showlab/computer_use_ootb) | 1,977, 2025-05-21 | Apache-2.0 | not known | Low value | secondhand |
| [SerpentAI](https://github.com/SerpentAI/SerpentAI) (archived) | 6,984, 2020-05-22 | MIT | yes | Old sprite and OCR helpers | secondhand |
| [PufferLib](https://github.com/PufferAI/PufferLib) | 7,155, 12-09 | MIT | yes | RL tooling | secondhand |
| [Stable-Retro](https://github.com/Farama-Foundation/Stable-Retro) | 1,043, 12-28 | MIT | yes | RL tooling, needs ROMs | secondhand |

### Planner, memory, controller and exploration repos

| Repo | Stars, last commit | Licence | Reusable part | How sure |
|---|---|---|---|---|
| [jevfire](https://github.com/kikoncuo/jevfire) | 78, 12-19 | MIT | Fills action fields in parallel by scoring single tokens. 71 ms per action (0.8B, Mac) | README read |
| [latent-bridge-games](https://github.com/19PINE-AI/latent-bridge-games) | 5, 06-29 | MIT | Slow-to-fast text bridge. MsPacman, n=3, wide spread | README read |
| [MOSS-ZETA](https://github.com/OpenMOSS/MOSS-ZETA) ([paper](https://arxiv.org/abs/2611.36517)) | 131, 12-01 | none | 200 ms cadence executor and brain scheduler. Ideas only | README read |
| [SIGame](https://github.com/TabibitoQZP/SIGame) | 2, 11-19 | none | Code-as-policy loop; 2B controller [weights](https://modelscope.cn/models/TabibitoQZP/Qwen3.5-2B-RTC32-RL-STEP229). Ideas only | README read |
| [AutoPILOT page](https://autopilot-harness.github.io/) | no repo, "code coming soon" | not stated | Primitive, macro or controller per call. 68.6% live success on 120 games (hosted model) | README read (page) |
| [just-explore](https://github.com/dolphin-in-a-coma/arc-agi-3-just-explore) | 22, 01-07 | MIT | State-graph explorer, status-bar masking | README read |
| [code-to-control](https://github.com/ZerghamAhmed/code-to-control) | not known | MIT | Controller revision loop | secondhand |
| [TWIN-ARC-AGI-3](https://github.com/Alexyskoutnev/TWIN-ARC-AGI-3) | not known | MIT | Test-time twin | secondhand |
| [arc-3-agents-baseline1](https://github.com/astroseger/arc-3-agents-baseline1) | 51, 10-28 | MIT | World model baseline, mostly README and papers | secondhand |
| [Voyager](https://github.com/MineDojo/Voyager) | 7,402, 2023-07-27 | MIT | Code skill library, needs hosted model | README read |
| [OS-Copilot](https://github.com/OS-Copilot/OS-Copilot) | 1,800, 2024-09-09 | MIT | Self-improving skills | secondhand |
| [GameVerse](https://github.com/THUSI-Lab/GameVerse) | 54, 10-07 | MIT | Reflection from video | secondhand |
| [Orak](https://github.com/krafton-ai/Orak) | 176, 2025-06-17 | MIT | Memory, reflection, planning modules | secondhand |
| [FlashAdventure](https://github.com/ahnjaewoo/FlashAdventure) | 30, 04-26 | MIT | Mouse-only adventure agent | secondhand |
| [GameSense](https://github.com/ipsss2/GameSense) | 13, 2025-11-06 | none | Action manager and memory | secondhand |
| [pokechamp](https://github.com/sethkarten/pokechamp) | 191, 2025-10-27 | MIT | Model inside search, game-specific | README read |
| [ClaudePlaysPokemonStarter](https://github.com/davidhershey/ClaudePlaysPokemonStarter) | 212, 2025-04-03 | none | Summarised-history memory | secondhand |
| [llm_pokemon_scaffold](https://github.com/cicero225/llm_pokemon_scaffold) | 34, 2025-05-02 | GPL-3.0 | Same. Avoid copying | secondhand |
| [poe-world](https://github.com/topwasu/poe-world), [EvoControl](https://github.com/pgg3/EvoControl), [Eureka](https://github.com/eureka-research/Eureka), [SPRING](https://github.com/Holmeswww/SPRING), [intelligent-go-explore](https://github.com/conglu1997/intelligent-go-explore), [reflexion](https://github.com/noahshinn/reflexion) | not known | MIT | Code for the papers above | secondhand (licence from GitHub API) |
| [Tycho](https://github.com/NIMI-research/Tycho), [RSIGames-Play](https://github.com/Coolnextai/RSIGames-Play), [code-world-models](https://github.com/JaviMaligno/code-world-models) | not known | Apache-2.0 | Code for the papers above | secondhand (licence from GitHub API) |
| [SARBLOH](https://github.com/Harsidak/SARBLOH) | not known | MIT-0 | Parameter-free object tracking | abstract only (paper) |
| [awesome-LLM-game-agent-papers](https://github.com/git-disl/awesome-LLM-game-agent-papers) | 987, 12-07 | none | Reading list | secondhand |
| [Awesome-LFMs-Play-Games](https://github.com/THUSI-Lab/Awesome-LFMs-Play-Games) | 64, 12-18 | not known | Reading list | secondhand |

### Similar contests (methods and write-ups)

| Item | By, date | Licence | Why it matters | How sure |
|---|---|---|---|---|
| [ARC Prize 2026 results](https://arcprize.org/blog/arc-prize-2026-results-analysis) | ARC Prize, 12-04 | open source, licences not named | Winners run open models offline and write code to test moves. 4,923 teams | summary; secondhand |
| 1st, Tufa Labs, 72.56%: [notebook](https://www.kaggle.com/code/jeroencottaar/tufa-labs-arc3-final-solution), [write-up](https://www.kaggle.com/competitions/arc-prize-2026-arc-agi-3/writeups/general-approaches-now-beat-domain-specific-tricks) | 12 | not checked | Can test a move in its own emulator first | secondhand, not opened |
| 2nd, Fields Model, 71.16%: [notebook](https://www.kaggle.com/code/threerabbits/arc-code-hs110-click?scriptVersionId=362591255), [preprint](https://preprints.friederrrr.org/ARC_Prize_2026_Chen_Frieder.pdf), [ARC-Forge](https://github.com/fieldsmodelorg/ARC-Forge) | 12 | paper CC BY 4.0; ARC-Forge MIT-0 | Reviewer netted about zero; compaction hurt | secondhand |
| 3rd, NVARC3, 59.30%: [notebook](https://www.kaggle.com/code/eladsarafian/arc3-c237-j30vfh-20261102), [write-up](https://www.kaggle.com/competitions/arc-prize-2026-arc-agi-3/writeups/arc-agi-3-nvidia-team-solution) | 12 | not checked | Method not readable | secondhand, not opened |
| 4th, xz, 56.68%: [notebook](https://www.kaggle.com/code/xiaoz259/arc3-solution-2), [write-up](https://www.kaggle.com/competitions/arc-prize-2026-arc-agi-3/writeups/public-lb-4th) | 12 | not checked | Method not readable | secondhand |
| 5th, Zatravkin and co, 55.67%: [notebook](https://www.kaggle.com/code/grigoriyzatravkin/franzen-bulletk400hb1101), [write-up](https://www.kaggle.com/competitions/arc-prize-2026-arc-agi-3/writeups/6th-public-54-55-let-the-model-tell-you-where-t) | 12 | not checked | Method not readable | secondhand |
| [Milestone 1 results](https://arcprize.org/blog/arc-prize-2026-milestone-1) | ARC Prize, 07-06 | n/a | 3rd place's best run had every extra switched off | summary |
| [Duck Harness](https://tufalabs.ai/research/duck-harness/) ([code](https://github.com/Tufalabs/duck-harness)) | Tufalabs, 07-01 | none | 27B writing Python in a REPL | secondhand |
| [da-fr write-up](https://github.com/da-fr/arc-agi-3-solution/blob/main/WRITEUP.md) | da-fr | Apache-2.0 | Difference images and keeping the fatal frame helped; summaries did not | secondhand |
| [ARC-AGI-3 preview learnings](https://arcprize.org/blog/arc-agi-3-preview-30-day-learnings) | ARC Prize, 2025-08 | n/a | Cheap exploration beat model-only entries. Some games suit random search | summary |
| [Perception, Not Planning, Governs ARC-AGI-3](https://arxiv.org/abs/2611.06793) | Banwait, 11-04 | MIT-0 | Object list first: 3/28 to 25/28, about 89% fewer tokens | summary; abstract only |
| [GVGAI multi-track framework](https://ar5iv.labs.arxiv.org/html/1802.10363) | Perez-Liebana et al., 2018 | not known | Winners needed a forward model; learning-track entries were weak | summary (first 100k) |
| [Informed Hybrid Game Tree Search](https://ke-tud.github.io/publications/reports/tud-ke-2016-01.pdf) | Joppen et al., 2016 | not known | The 2015 winner family | second (snippet) |
| [GVGAI book, chapter 4](https://gaigresearch.github.io/gvgaibook/PDF/chapters/ch04.pdf) | not listed | not known | Heuristics and planning | second (not read) |
| [Ensemble Decision Systems for GVGP](https://arxiv.org/abs/1905.10792) | not listed, 2019 | not known | Related method | second (not read) |
| [NeurIPS 2020 Procgen](https://arxiv.org/abs/2103.15332) | Mohanty et al., 2021 | not known | Held-out tests, all training-based | summary (abstract) |
| [PokeAgent Challenge](https://arxiv.org/html/2603.15563) | Karten et al., 03 | CC BY-NC-SA 4.0 | Model writes scripted policies, then refines. Raw models stall | summary (first 100k) |
| [MineRL BASALT 2022 retrospective](https://arxiv.org/abs/2303.13512) | Milani et al., 2023 | not known | Winner mixed a state machine with learned detectors | summary |
| [NetHack Challenge insights](https://proceedings.mlr.press/v176/hambro22a.html) | Hambro et al., 2022 | not known | Symbolic bots beat neural ones widely | second |
| [Neural MMO 2023 results](https://arxiv.org/abs/2508.12524) | not listed, 2025 | not known | Judged over 9 rounds on different seeds | second |
| [PRO-LONG and OPINE paper awards](https://arcprize.org/blog/arc-prize-2026-results-analysis) | 12 | not known | Searchable log added 18 points on 25 public games | summary |

## Models and serving

### General small vision models

Sizes are download or parameter sizes. T4 speed is not known for any of these unless stated.

| Model | Owner, date | Licence | Size | Why it matters | How sure |
|---|---|---|---|---|---|
| [Qwen3.5 0.8B / 2B](https://huggingface.co/Qwen/Qwen3.5-2B) | Alibaba, 03-02 | Apache 2.0 | not known | CPU candidates. ScreenSpot-Pro 46.5 / 54.5 | official; date anecdotal; Pro figures 2nd |
| [Qwen3.5 4B](https://huggingface.co/Qwen/Qwen3.5-4B) | Alibaba, 03-02 | Apache 2.0 | Q4 2.74, Q8 4.48, BF16 8.42 GB, projector 672 MB | Default choice. OCRBench 85.0, Pro 60.3. Turn thinking off | official; card |
| [Qwen3.5 9B](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/main) | Alibaba, 03-02 | Apache 2.0 | Q4 5.68, Q6 7.46, Q8 9.53, BF16 17.9 GB, projector 918 MB | OCRBench 89.2, Pro 65.2. BF16 does not fit one T4 | official; card |
| [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | Alibaba, 08 | Apache 2.0 | 27B parameters | Used by SIGame and ARC winners. Two T4s at 4-bit, or RTX Pro 6000 | official |
| [Qwen3.8-Flash-Next](https://github.com/LeowBrandon/Generalist-Gaming-Agent) | Alibaba, not known | open question (forum 770253) | not known | The leading public actor. About 220 ms per decision on RTX Pro 6000 (self-reported) | anecdotal |
| [Qwen4-35B-A3B](https://www.neonrev.com/news/qwen-4-9b) | Alibaba, early 12 | not noted | 35B | First open Qwen4. Two T4s only, partly in host memory | anecdotal, search summary |
| [Qwen3-VL 2B/4B/8B](https://arxiv.org/pdf/2511.21631) (also 30B to 235B) | Alibaba, 2025-09 | Apache 2.0 | 2B about 1.9 GB (Ollama) | Base of most grounders. Pro 48.5 / 59.5 / about 54.6 | anecdotal, 2nd |
| [Qwen2.5-VL 3B/7B](https://aiwiki.ai/wiki/qwen2_5_vl) | Alibaba, 2025-01 | 7B Apache 2.0; 3B non-commercial | not known | On T4: 0.73 s (3B), 2.17 s (7B) per image, short answers | anecdotal; timing measured |
| [Gemma 4 E2B](https://gemma.ai/models/gemma-4/model-card/) | Google, 2026 | Apache 2.0 | 2.3B effective (5.1B with embeddings) | T4 text decode about 40 to 190 tok/s across setups | official; speeds measured |
| [Gemma 4 E4B](https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf/tree/main) | Google, 2026 | Apache 2.0 | 5.15 GB + 992 MB | Fixed image budgets. Weak ScreenSpot-v2 50.9 (measured by a rival) | official; card |
| [Gemma 4 12B](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/tree/main) | Google, 2026 | Apache 2.0 | 6.98 GB + 175 MB | Practical on one T4 | official |
| [Gemma 4 26B / 31B](https://gemma.ai/models/gemma-4/model-card/) | Google, 2026 | Apache 2.0 | 26B A4B, 31B | Larger options. 31B was a weak starter entry | official |
| [Gemma 3 and PaliGemma 2](https://roboflow.com/blog/best-small-vision-language-models) | Google, not known | Gemma Terms (custom) | PaliGemma 3B/10B/28B | Superseded, or a fine-tuning base | anecdotal, search summary |
| [MiniCPM-V 4.6](https://huggingface.co/openbmb/MiniCPM-V-4.6-gguf) | OpenBMB, 05-11 | Apache 2.0 | about 1.6 GB (community Q4) | CPU candidate | anecdotal, search summary |
| [MiniCPM-V 4.7 (1B, 35B-A3B)](https://openbmb.cn/docs/en/guides/minicpm-v/minicpm-v-4.7/deploy) | OpenBMB, late 2026 | reported Apache 2.0 | not known | Newer CPU candidate | anecdotal, search summary |
| [LFM2.5-VL 1.6B](https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B) | Liquid AI, not known | LFM 1.0, revenue cap | 1.6B | Very fast on CPU, weak OCR (41.4) | official; cap anecdotal |
| [LFM2.5-VL 3B](https://huggingface.co/LiquidAI/LFM2.5-VL-3B) | Liquid AI, 08-12 | lfm1.0 | under 3.3 GB memory | ScreenSpot-v2 80.7, built for edge; 450M sibling | card |
| [LFM3-VL-2B](https://sumus.ai/blog/lfm3) | Liquid AI, not known | LFM Open 1.0 | 2B | Reported newer; llama.cpp support unclear | anecdotal, search summary |
| [SmolVLM2 256M/500M/2.2B](https://roboflow.com/blog/best-small-vision-language-models) | Hugging Face, 2025 | Apache 2.0 | as named | CPU fallback only | anecdotal, search summary |
| [InternVL3.5 4B](https://huggingface.co/OpenGVLab/InternVL3_5-4B) | OpenGVLab, 2025 | weights Apache 2.0, repo MIT | BF16 8.83 to Q2 1.80 GB | Viable, older | anecdotal, search summary |
| [Phi-4-reasoning-vision-15B](https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B) | Microsoft, 03-04 | MIT | 15B | ScreenSpot-v2 88.2, heavy for a T4 | official |
| [Molmo3 4B/8B](https://huggingface.co/allenai/Molmo3-4B) | Ai2, 12-03 | Apache 2.0, research guidance, some non-commercial data | about 20 GB fp32 (4B) | Pointing head. Card says it does not target computer use | anecdotal, search summary; card |
| [Moondream 2](https://blog.roboflow.com/local-vision-language-models/) | Moondream, not known | Apache 2.0 | about 1.9B | Small, has pointing (not re-checked) | anecdotal; pointing mem |
| [Moondream 3 preview / 3.1](https://moondream.ai/models/moondream_3-1_9B_A2B) | Moondream, 2025-09 | BSL 1.1 / Moondream License (conflict) | 9B MoE, 2B active | Licence limits | 2nd |
| [Florence-2](https://arxiv.org/abs/2311.06242) | Microsoft, 2023-11 | MIT | 0.23B / 0.77B | OCR and boxes by task prompt, poor on GUI | anecdotal; 2nd; MIT mem |
| [Pixtral 12B](https://roboflow.com/blog/best-small-vision-language-models) | Mistral, 2024 | Apache 2.0 | 12B | Superseded | anecdotal, search summary |
| [LLaVA-OneVision-2.5](https://github.com/EvolvingLMMs-Lab/LLaVA-OneVision-2.5) | EvolvingLMMs-Lab, not known | Apache 2.0 | 4B | No reason to prefer it | anecdotal, search summary |
| [VisionPsy2-850M](https://github.com/charlie-morrison/vlm-cpu-timing) | not known | not noted | 850M | 6.3 s per screenshot on 4 CPU cores; read all 12 labels, missed a box | measured |

### GUI grounding models

SSPro and SSv2 are ScreenSpot-Pro and v2 percent. Protocols differ, so figures are not strictly comparable.

| Model | Owner, date | Licence | Size | Why it matters | How sure |
|---|---|---|---|---|---|
| [UI-Venus-2](https://huggingface.co/inclusionAI/UI-Venus-2-9B) | inclusionAI, 08 | weights pending: not usable yet | 9B, 27B | Best small SSPro found, 73.0 / 74.1 | card |
| [Manina-4B-HD-1.0](https://huggingface.co/manina-ai/Manina-4B-HD-1.0) | Henry Yuan, 12-01 | not stated (paper CC BY 4.0) | 4B | SSv2 94.2 at a low token budget, mobile focus | card |
| [ReadPoint](https://github.com/naver-ai/ReadPoint) | NAVER, 11-28 | CC BY-NC 4.0 | 0.8B, 2B adapters | 2.4 to 2.8x faster pointing with a confidence check | card |
| [skydive-grounder](https://github.com/a2783187493-boop/skydive-grounder) | a2783187493-boop, 12-22 | MIT code, Apache bases | recipe | Crop-and-reask 58.8 to 67.68. Tuned on test split, unreplicated | card |
| [BrowserVLM](https://www.browseros.com/blog/browservlm/) | BrowserOS, 08-17 | not stated | 0.54B (0.94B with vision) | Weights "coming soon". Pro 36.4 | card |
| [Holo3.1](https://huggingface.co/Hcompany/Holo-3.1-4B) | H Company, 06 | Apache-2.0 | 0.8B, 4B, 9B, 35B | Permissive action models. Grounding figures not captured | card |
| [Ferret-UI Lite](https://arxiv.org/abs/2509.26539) | Apple, 2025-09 | none found, no weights | 3B | Shows what 3B can reach: Pro 53.3 | 2nd |
| [MolmoPoint-GUI-8B](https://huggingface.co/allenai/MolmoPoint-GUI-8B/blob/main/README.md) | Ai2, 03 | Apache-2.0, research guidance, partly non-commercial data | 8B | Pro 61.1, pointing tokens, remote code | card |
| [KV-Ground-4B](https://huggingface.co/vocaela/KV-Ground-4B-BaseQw3vl) | Vocaela, about 03 | CC BY-NC-SA 4.0 | 4B | Pro 63.2 (self-reported). Restricted | card |
| [UI-Venus-1.5](https://huggingface.co/inclusionAI/UI-Venus-1.5-2B) | inclusionAI, 02 | Apache tag vs "research only" README | 2B, 8B, 30B | Best-evidenced 2B: Pro 57.7 | card |
| [GUI-Owl-1.5](https://huggingface.co/mPLUG/GUI-Owl-1.5-2B-Instruct) | Alibaba mPLUG, 02 | MIT | 2B, 4B, 8B, 32B | Permissive small grounder | card |
| [MAI-UI](https://huggingface.co/Tongyi-MAI/MAI-UI-2B) | Alibaba Tongyi, 2025-12-29 | Apache-2.0 | 2B, 8B | Pro 57.4 / 65.8 | 2nd |
| [Step-GUI-4B](https://www.sota2.com/research/sota/gui-grounding-on-screenspot-pro) | not listed | not checked | 4B | Pro 60.0 | 2nd |
| [Holo2](https://hcompany.ai/research/models) | H Company, 2025-11 | conflict: CC BY-NC 4.0 or Apache-2.0 | 4B, 8B, 30B | 8B Pro 58.9 | card; 2nd |
| [Holo1.5 and Holo4 27B](https://hcompany.ai/research/models) | H Company | CC BY-NC 4.0; research only | various | Restricted | card |
| [UI-TARS](https://huggingface.co/bytedance-research/UI-TARS-7B-DPO) | ByteDance, 2025-01 | Apache-2.0 | 2B, 7B | Has an action prompt, not only clicks. 1.5-7B Pro 61.6 | card/2nd |
| [GTA1-7B, OpenCUA-7B, Molmo2-GUI-8B, InfiGUI-G1-7B](https://www.sota2.com/research/sota/gui-grounding-on-screenspot-pro) | various | not checked | 7B to 8B | Pro 50.1, 50.0, 52.3, 51.9 | 2nd |
| [UGround-V1](https://huggingface.co/osunlp/UGround-V1-2B) | OSU, 2024-10 | Apache-2.0 | 2B, 7B | Simplest "describe it, get a point". Dated | card |
| [OS-Atlas](https://huggingface.co/OS-Copilot/OS-Atlas-Base-4B) | OS-Copilot, 2024-10 | Apache-2.0 | 4B, 7B | Points or boxes. 7B Pro 18.9 | card |
| [ShowUI-2B](https://huggingface.co/showlab/ShowUI-2B) | showlab, 2024-11 | MIT (repo listed Apache-2.0) | 2B | Old small models collapse at high resolution: Pro 7.7 | card |
| [Aria-UI](https://huggingface.co/Aria-UI/Aria-UI-base) | Aria-UI, 2024-12 | Apache-2.0 | about 50 GB (estimate) | Does not fit one T4 | card |
| [CogAgent-9B](https://huggingface.co/zai-org/cogagent-9b-20241220) | Tsinghua and Zhipu, 2024-12 | custom | about 14B | Superseded | card |
| [SeeClick](https://arxiv.org/pdf/2401.10935) | Cheng et al., 2024-01 | not known | not known | Early GUI grounding line | card/2nd |
| [TinyClick](https://arxiv.org/html/2410.11871v1) | Pawlowski et al., 2024-10 | not checked | 0.27B | Proof that a tiny fine-tune works: 73.8 | 2nd |
| [GUI-Actor](https://microsoft.github.io/GUI-Actor/) | Microsoft, 2025-06 | not noted | 3B, 7B | Coordinate-free grounding, 7B Pro 44.6 | 2nd |
| [MolmoWeb 2](https://www.jansverre.net/en/molmoweb-2-open-visual-web-agent/) | Ai2, about 12-03 | reported Apache-2.0 | 4B, 9B, 27B | Newest open web-clicking agents | 2nd |
| [Rex-Omni](https://github.com/IDEA-Research/Rex-Omni) | IDEA, 2025-10 | IDEA 1.0 plus Qwen research | 3B | OCR boxes and pointing in one model | card |

### Detectors, OCR and helpers

| Tool | Owner, date | Licence | Size | Why it matters | How sure |
|---|---|---|---|---|---|
| [PP-OCRv6](https://arxiv.org/html/2606.13108) | Baidu, 06 | Apache-2.0 (third-party guide) | 1.5M / 7.7M / 34.5M parameters | CPU 0.20 / 0.59 / 1.40 s per image | card |
| [RapidOCR](https://github.com/RapidAI/RapidOCR) | RapidAI, 12-23 | Apache-2.0 (weight terms not checked) | not known | Runs PaddleOCR models on ONNX, no Paddle | card; secondhand |
| [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | PaddlePaddle, 12-03 | Apache-2.0 | not known | Text reading | secondhand |
| [tesseract](https://github.com/tesseract-ocr/tesseract) | tesseract-ocr, 12-25 | Apache-2.0 | not known | Text reading | secondhand |
| [EasyOCR](https://github.com/JaidedAI/EasyOCR) | JaidedAI, 11-13 | Apache-2.0 | not known | Text reading | secondhand |
| [OCRia-nano-1](https://arxiv.org/pdf/2611.38018) | not listed, 11 | not known | 8.1M parameters | CPU document parsing, not examined | 2nd |
| [OmniParser v2](https://huggingface.co/microsoft/OmniParser-v2.0) | Microsoft, 2024-08 | new detector MIT, old detector AGPL, repo CC-BY-4.0 | not known | Boxes plus OCR for numbered marks. 0.8 s on RTX 4090 | card; README read |
| [ScreenParser / ScreenVLM](https://huggingface.co/docling-project/ScreenParser) | IBM, ETH Zurich, Microsoft, 02 to 05 | card says Apache-2.0; AGPL training code risk (mem) | 316M (VLM) | Web-screenshot element boxes | card |
| [OpenCV](https://github.com/opencv/opencv) | opencv, 12-25 | Apache-2.0 | not known | Frame difference, templates, optical flow | secondhand |
| [supervision](https://github.com/roboflow/supervision) | roboflow, 12-28 | MIT | not known | Box tracking | secondhand |
| [GroundingDINO](https://github.com/IDEA-Research/GroundingDINO) | IDEA, 2024-08 | Apache-2.0 | not known | Detect by text. Weight licence not checked | secondhand |
| [SAM2](https://github.com/facebookresearch/sam2) | Meta, 2024-12 | Apache-2.0 | not known | Masks. Weight licence not checked | secondhand |
| [YOLOX](https://github.com/Megvii-BaseDetection/YOLOX) | Megvii, 2025-06 | Apache-2.0 | not known | Fast detector | secondhand |
| [ultralytics](https://github.com/ultralytics/ultralytics) | ultralytics, 12-28 | AGPL-3.0: avoid | not known | Detector | secondhand |
| [co-tracker](https://github.com/facebookresearch/co-tracker) | Meta, 2025-01 | CC BY-NC 4.0: avoid | not known | Point tracking | README read (licence) |

### Offline serving on Kaggle

| Item | Owner | Licence | Why it matters | How sure |
|---|---|---|---|---|
| [llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/cli/README.md) | ggml-org | not noted | Simplest offline choice on one T4; needs a separate projector file; also runs on CPU | official |
| [Six engines on one T4](https://dev.to/gde/six-serving-engines-on-one-tesla-t4-gemma-4-e2b-on-a-turing-gpu-3a6i) | dev.to | n/a | Single-request speed within about 16% across five engines. Text only | measured |
| [Gemma 4 QAT on T4](https://dev.to/gde/gemma-4-on-a-tesla-t4-qat-weights-decode-179x-faster-than-bf16-2fi4) | dev.to | n/a | T4 needs float16 and a patch in vLLM 0.29.0 | measured |
| [vLLM](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/) | vLLM | not noted | Faster with drafters or many requests; current wheels are CUDA 13.0 | official |
| [kaggle-vllm kit](https://github.com/kaggle-vllm/kaggle-vllm) | kaggle-vllm | not known | Claimed dual-T4 set-up. Page returned 404 | anecdotal, search summary |
| [llama-cpp-python fork](https://github.com/JamePeng/llama-cpp-python) | JamePeng | not noted | Maintained multimodal Python route | anecdotal, search summary |
| [Ollama structured output](https://docs.ollama.com/capabilities/structured-outputs) | Ollama | not noted | JSON schema works, but ignored with thinking off in one report ([issue](https://github.com/ollama/ollama/issues/14645)) | official; bug anecdotal |
| [llama.cpp offline demo](https://www.kaggle.com/code/richolson/llama-cpp-offline-demo) | richolson | not known | Working T4 x2 example | anecdotal |
| [llama-server-t4](https://github.com/yuvarajamaniraj/llama-server-t4) | yuvarajamaniraj | not known | Building on Kaggle takes about 20 minutes, so ship a binary | anecdotal, search summary |
| [llama.cpp CUDA builds](https://github.com/ai-dock/llama.cpp-cuda) | ai-dock | not known | Community Linux binaries | anecdotal, search summary; verify |
| [Ollama runtime dataset](https://www.kaggle.com/datasets/ahmedhazemhassan/octomath-ollama-utils) | ahmedhazemhassan | not known | Copy binary from input folder, then start | anecdotal, search summary |
| [Offline install pattern](https://www.kaggle.com/discussions/getting-started/510689) | Kaggle forum | n/a | Download with internet on, attach as dataset | anecdotal |
| [LeowBrandon SGLang set-up](https://github.com/LeowBrandon/Generalist-Gaming-Agent) | LeowBrandon | MIT | Separate Python 3.12 environment, because the base image has 3.13 | anecdotal |

Schema warning: llama.cpp had reported failures with Qwen3.5 thinking tags and schemas (issues [21600](https://github.com/ggml-org/llama.cpp/issues/21600), [20178](https://github.com/ggml-org/llama.cpp/issues/20178), [20182](https://github.com/ggml-org/llama.cpp/issues/20182); anecdotal, fix status not checked). Test on the exact build.

The project's own figures, on an RTX 5090 and not a T4: a 4B model about 130 ms at 640 px and 300 ms at 1600 px; a 27B about 0.9 s and 19.5 GB (measured, local, from `PLAN.md`).

## Practice games and test tools

| Source | Stars, last commit | Licence | Why it matters | How sure |
|---|---|---|---|---|
| [LittleJSArcade](https://github.com/KilledByAPixel/LittleJSArcade) | 24, 11-26 | MIT | 65 self-contained games, many with demo modes | README read |
| [LittleJS](https://github.com/KilledByAPixel/LittleJS) | 4,453, 12-27 | MIT | The engine | README read |
| [QuickGameBench](https://github.com/gstar-2026-team-project/QuickGameBench) | not known | CC BY 4.0 | Live-clock games | summary of full text + repo page |
| [2048](https://github.com/gabrielecirulli/2048) | 13,557, 2024-10 | MIT | Keyboard puzzle | secondhand |
| [t-rex-runner](https://github.com/wayou/t-rex-runner) | 2,204, 2022-06 | BSD-3-Clause | Endless runner | secondhand |
| [straker gists](https://gist.github.com/straker) | n/a | check each; only Pong said to be CC0 | Pong, Breakout, Snake, Tetris | secondhand |
| [js13kGames/games](https://github.com/js13kGames/games) | 46, 10-26 | no repo licence | Many canvas games; do not redistribute by default | secondhand |
| [awesome-open-source-games](https://github.com/michelpereira/awesome-open-source-games) | 3,520, 12-28 | CC0 (the list only) | Game list | secondhand |
| [bobeff/open-source-games](https://github.com/bobeff/open-source-games) | 19,227, 02-25 | CC0 (the list only) | Game list | secondhand |
| [awesome-jsgames](https://github.com/proyecto26/awesome-jsgames) | 1,016, 10-25 | CC0 (the list only) | Game list | secondhand |
| [leereilly/games](https://github.com/leereilly/games) | 25,044, archived | none | Game list | secondhand |
| [GameWorld games](https://github.com/gameworld-project/GameWorld) | see above | non-commercial research | 34 games with state-based scoring | README read |
| [convergence-ai/webgames](https://github.com/convergence-ai/webgames) | 67, 2025-06 | Apache-2.0 | Checkable web challenges | README read (licence) |
| [MiniWoB++](https://github.com/Farama-Foundation/MiniWoB-plusplus) | 411, 12-28 | MIT | Small click and drag tasks with rewards | secondhand |
| [Playwright Clock API](https://playwright.dev/python/docs/clock) | part of Playwright | not noted | Deterministic canvas tests with no extra dependency | README read (docs) |
| [timeweb](https://github.com/tungs/timeweb) and [timecut](https://github.com/tungs/timecut) | 32 and 657, 2023 and 2022 | BSD-3-Clause | Virtual time and frame-exact recording | secondhand |

## Gaps and conflicts

### Conflicts between sources

| Topic | Conflict |
|---|---|
| Score noise | Kaggle's Data tab reportedly says movement is 0.001 to 0.01. Measured SD is about 0.02. An early pooled SD of 0.0085 rested on 5 degrees of freedom |
| Same code, different score | A copy of the 0.429 notebook scored 0.358. The same turn-mode code gave 0.319 and 0.389. One checkpoint gave 0.406 and 0.371 (all second) |
| Hardware | Older material assumes a P100. The accelerator list seen on 12-28 has none. A blog and a pull request suggest it was retired on 09-15 |
| Rerun time | The rule is 9 h total (search summary). A forum source says a rerun takes 6 to 7 h |
| Executable world models (2605.05138) | v1 says 32.58% and 7 games solved. A later summary says 58.12% and 15. Twin and OPINE cite about 63.8 |
| Graph explorer | Abstract: median 30 of 52 levels. README: 12 of 25 private levels officially, median 17 after a bug fix |
| GameWorld figures | Game2Player reports 53.1% with a 9B, Player-1 38.79% with a 35B. Protocols likely differ |
| QuickGameBench split | The summary says 10 games trained and 14 held out of an earlier check, which does not fit a 20-game set. Check the split |
| T4 text speed | Two articles by different set-ups give very different single-request rates |
| Licences | UI-Venus-1.5 (Apache tag vs research only), Holo2 (CC BY-NC vs Apache), Moondream 3.1 (Moondream License vs Apache), GameVerse (MIT vs not checked), tonghuikang (repo none, games MIT) |
| Scale of scores | Human means 1 on Kaggle. Do not compare with paper scales that use other references |

### Gaps

- No work was found that matches the whole contest setting. No controlled "minutes of play, no training" comparison on live pixel games was found.
- No paper measures working out which key does what in live browser games against a baseline.
- No paper reports a same-metric seen-to-unseen drop for a zero-shot agent on browser games. No slow-plus-fast study was found on unseen games, zero-shot, with a live clock.
- No ScreenSpot-like test exists on canvas or HTML5 game screens. Game fonts and prompts like "swipe left to start" are untested. We should label a few dozen of our own screenshots.
- No T4 image timing, load time from Kaggle input, or JSON-schema overhead was found for current models. No CPU image timing for Qwen3.5 0.8B or 2B. A short Kaggle run would settle it.
- Whether games and model share one machine in the scored run is unknown.
- No Kaggle notebook or thread body was read. Versions, licences and current scores need a browser check. No code for the 0.588 leader was found.
- The official rules were not read directly: external code, model licences, winner licence and private sharing. Copying a competitor's contest code, even MIT, may interact with sharing rules.
- Nothing public describes the hidden games beyond 32 games in 10 or more genres. The organisers' paper was still "arXiv soon".
- No code was found for Game-TARS, JoyTwin, ViCoR or Lumine. A few searches do not prove absence.
- Not opened: AceAction-5M ([2611.04241](https://arxiv.org/pdf/2611.04241)), 3A-VLA ([2602.02212](https://arxiv.org/pdf/2602.02212)), PRISM ([2612.01586](https://arxiv.org/pdf/2612.01586)), WISE ([2606.12852](https://arxiv.org/pdf/2606.12852)), coordinate overlay work ([2509.11548](https://arxiv.org/html/2509.11548v2), secondhand), ARC resource lists ([arc.markbarney.net](https://arc.markbarney.net/home), [arcagibook](https://arcagibook.com/arc-agi-3/)).
- Not researched: ALE generalisation studies, Crafter and Lux write-ups, ONNX Runtime for vision models, Hugging Face Spaces, GitLab.
- A summary of an "NVIDIA team" ARC write-up (96 games in parallel, about 2,000 synthetic games) is a search snippet and not confirmed to be NVARC3.
