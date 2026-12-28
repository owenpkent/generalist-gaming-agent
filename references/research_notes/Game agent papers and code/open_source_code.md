# Open-source code for VLM and LLM game-playing agents (as seen 2026-12-28)

How to read the entries. Stars, "last commit" (head of the default branch), licence id and main language come from the GitHub API on 2026-12-28. Sureness: "code read" = I read lines of source; "README read" = I read README or licence text (often keyword excerpts, not the whole file), sometimes with the file list; "secondhand" = only repo metadata, file list, a paper page or a search summary. Nothing was cloned, saved or run. No page or README I read contained instructions aimed at me (several repos carry AGENTS.md or CLAUDE.md files, which I did not open).

## Catalogue: which repositories, and what is reusable

### Takeaway
The closest reusable material for a 5 Hz, offline, screenshot-only browser agent is: GameWorld (Apache-2.0 browser harness with pause and speed control of page time), GameScaling (Apache-2.0 open weights that emit 200 ms keyboard and mouse chunks), MOSS-ZETA (200 ms cadence with a slow Brain, but no licence), SIGame (LLM writes pixel-reading policies, no licence), and a crop of MIT-licensed public repos built for this very Kaggle contest.

### Cited Findings

#### (a0) Public repos built for this contest (most directly comparable; all scores self-reported)
| Repo | Stars / last commit / licence / language | Reusable part | Sureness |
|---|---|---|---|
| [cyber-winner/generalist-gaming-agent](https://github.com/cyber-winner/generalist-gaming-agent) | 1 / 12-28 / MIT / Python | Two tiers: fast VLM actor (Qwen3.8-Flash-Next, 56 tokens, 0-999 coordinate DSL: tap, hold, click, move, drag, sequence) plus async "coach" that may write a Python blob controller. `src/gga_agent/core_engine.py`, `o1/` (menu probing), `perception.py`, `dsl.py`, `kaggle/submission_runner.py` (offline SGLang). README says rank #68 public LB at 0.400 (v82) and a 0.5097 10-game holdout peak (v94), two different measures. | README read |
| [shawny1b0609/generalist-gaming-agent](https://github.com/shawny1b0609/generalist-gaming-agent) | 0 / 12-22 / MIT / Python | "Lattice": grid inference from repeated shapes, predict-a-move-then-check, pointer probing for faint targets, drag geometry. `agent/`, `METHOD.md`, `RESULTS.md`. Public score 0.400, rank 325 of 3,314 on 12-22 per [RESULTS.md](https://github.com/shawny1b0609/generalist-gaming-agent/blob/HEAD/RESULTS.md). Has NOTICE.md and licences/ folder: check third-party parts. | README read |
| [XDE10/generalist-gaming-agent](https://github.com/XDE10/generalist-gaming-agent) | 0 / 12-28 / no licence / Python | Chinese README maps modules: `player/opening.py` (menu clicks), `actions.py`, `history.py`, `live.py` (controller compile, run, rollback), `turns.py` (settle detection, board reading), `vision.py`, `tracking.py`, `sandbox.py`. Built on others' public Kaggle notebooks. Read for ideas only. | README read |
| [LeowBrandon/Generalist-Gaming-Agent](https://github.com/LeowBrandon/Generalist-Gaming-Agent) | 0 / 12-07 / MIT / Python | Tri-tier agent with a 5 Hz CPU reflex, a local lockstep evaluation harness (`eval/`, `src/`), and a survey of public Kaggle notebooks. Its headline 0.8726 vs 0.6333 is on 6 local games it chose, not the leaderboard; treat as unverified marketing-style text. | README read |
| [RaySpaniare/pixel-pilot](https://github.com/RaySpaniare/pixel-pilot) | 0 / 12-26 / MIT (stated in README) / Python | Single-file CPU-only agent (`agent.py`): short key experiments, screen motion, local contrast; median 2.60 ms, max 11.75 ms over six calls on two tiny fixtures; no official-harness score. | README read |
| [Fanwu-long/spatial-gga](https://github.com/Fanwu-long/spatial-gga) | 1 / 12-18 / no licence / Python | Non-blocking action scheduler, frame-stall and game-reset detection, offline protocol twin. Scores are on its own toy simulators only. | README read |
| Others seen, not read: [panethan810-create](https://github.com/panethan810-create/generalist-gaming-agent) (no licence, actor-coach logs), [Dan4Life](https://github.com/Dan4Life/generalist-gaming-agent) (no licence, notes), [tonghuikang](https://github.com/tonghuikang/generalist-gaming-agents) (no licence), plus about 20 zero-star repos named "generalist-gaming-agent" | 0 stars | Unknown | secondhand |

#### (a) Agent frameworks and benchmark harnesses
| Repo | Stars / last commit / licence / language | Reusable part; offline or API | Sureness |
|---|---|---|---|
| [gameworld-project/GameWorld](https://github.com/gameworld-project/GameWorld) | 333 / 12-07 / Apache-2.0 (harness); games non-commercial research only / Python | 34 browser games, 170 tasks. `env/browser_scripts/dynamic_speed_control.js` (rescales and pauses Date and performance.now, pauses web animations), `deterministic_random.js` (seeded, default seed 42), `env/browser_manager.py`, `env/action_executor.py`, `runtime/env.py` (`pause_during_inference`), `agents/harness/` (memory, prompting, semantic controls), `agents/mm_agents/` (adapters for Qwen3-VL, Qwen3.5, UI-TARS, hosted models). Local vLLM or hosted. Branch `fine-control-400-steps-202608` holds a finer protocol. | code read (excerpts) |
| [THUSI-Lab/GameDojo](https://github.com/THUSI-Lab/GameDojo) | 32 / 12-18 / **non-commercial research only** / Python | 120 boss encounters in 20 environments, real-time and paused modes, `environments/run_model.py` (noop and chat policies, OpenAI-compatible endpoint). [LICENSE](https://github.com/THUSI-Lab/GameDojo/blob/HEAD/LICENSE) | README read |
| [lmgame-org/GamingAgent](https://github.com/lmgame-org/GamingAgent) | 1,016 / 2025-09-12 / MIT / Python | `gamingagent/modules/` (perception, memory, reasoning, core), `gamingagent/envs/` (2048, Sokoban, Candy Crush, Tetris, Doom, retro), `computer_use/`, `lmgame-bench/`. README instructions use hosted API keys. | README read |
| [balrog-ai/BALROG](https://github.com/balrog-ai/BALROG) | 280 / 04-09 / MIT / Python | `balrog/agents/` (naive, chain_of_thought, few_shot, robust_*), `evaluator.py`; grid and text games, not mouse. Local vLLM or hosted. | README read |
| [alexzhang13/videogamebench](https://github.com/alexzhang13/videogamebench) | 381 / 2025-05-30 / MIT per [LICENSE text](https://github.com/alexzhang13/videogamebench/blob/HEAD/LICENSE) (API shows "other") / Python | `src/emulators/dos/browser_controller.py` (Playwright plus JS-DOS), `src/llm/vgagent.py`, keyboard and mouse click helpers, real-time mode. LiteLLM, so local Ollama works; ROMs and DOS games are not yours to redistribute. | README read |
| [joshhhhhan/VISTA](https://github.com/joshhhhhan/VISTA) | 674 / 11-05 / MIT / Python | Visual harness: `src/vista/core/` (episode, tools, player), `benchmarks/gameworld/`, `benchmarks/arc3/`, `benchmarks/aigamestore/`. Drives hosted coding agents (Claude Code, Codex): **not offline**. | README read |
| [arcprize/ARC-AGI-3-Agents](https://github.com/arcprize/ARC-AGI-3-Agents) | 341 / 08-03 / MIT / Python | `agents/` template loop for ARC-AGI-3 (grid games, not real time). Toolkit: [arcprize/ARC-AGI](https://github.com/arcprize/ARC-AGI), 93 / 11-12 / MIT. | secondhand |
| [ryanbbrown/Retrodict](https://github.com/ryanbbrown/Retrodict) | 53 / 08-11 / no licence / Python | Playbook memory that survives context resets, escalation when stuck, Python tool over the frame log. Hosted frontier model. | README read |
| [Mininglamp-AI/polyphony-arc-3](https://github.com/Mininglamp-AI/polyphony-arc-3) | 7 / 07-06 / MIT per [LICENSE](https://github.com/Mininglamp-AI/polyphony-arc-3/blob/HEAD/LICENSE) / Python | `arc_hs/`: agent grows a state / engine / planner / verifier system; runs on local vLLM Qwen3.6-27B. | README read |
| [dolphin-in-a-coma/arc-agi-3-just-explore](https://github.com/dolphin-in-a-coma/arc-agi-3-just-explore) | 22 / 01-07 / MIT / Python | No-LLM state-graph explorer `graph_explorer.py`, masks status bars, ranks clickable regions. | README read |
| [astroseger/arc-3-agents-baseline1](https://github.com/astroseger/arc-3-agents-baseline1) | 51 / 10-28 / MIT / Python | Executable world model baseline; repo is mostly README and papers. | secondhand |
| [MineDojo/NitroGen](https://github.com/MineDojo/NitroGen) | 2,284 / 01-25 / **NVIDIA non-commercial** / Python | Pixel to gamepad policy (500M DiT); `scripts/serve.py`, `play.py`, `nitrogen/game_env.py` (Windows games). Gamepad, not mouse. Offline. | README read |
| [THUSI-Lab/GameScaling](https://github.com/THUSI-Lab/GameScaling) | 665 / 12-18 / Apache-2.0 (code and [weights](https://huggingface.co/THUSI-Lab/GameScaling-9B-S3)) / Python | Qwen3.5 0.8B/2B/9B/27B continued pre-training on keyboard and mouse play; each call returns 200 ms (6 x 33 ms key steps plus one mouse move). `gamescaling/action.py`, `policy.py`, `prompt.py`, `scripts/serve_vllm.sh`, `evaluation/` (includes GameWorld). Offline. No training code. | README read |
| [RainBowLuoCS/Gamer](https://github.com/RainBowLuoCS/Gamer) | 1,707 / 11-16 / Apache-2.0 / none listed | Streaming VLA with sparse thinking and memory; repo holds readme, assets, `streaming-vllm/` whose release box is unchecked. | README read |
| [elefant-ai/open-p2p](https://github.com/elefant-ai/open-p2p) | 228 / 01-30 / MIT / Python | 150M to 1.2B image-plus-text to keyboard-and-mouse policies; `elefant/`. Real-time play needs Windows with Recap. Offline. | README read |
| [openai/Video-Pre-Training](https://github.com/openai/Video-Pre-Training) | 1,770 / 2025-09-03 / MIT / Python | Minecraft only; action head ideas. | secondhand |
| [BAAI-Agents/Cradle](https://github.com/BAAI-Agents/Cradle) | 2,620 / 2024-11-07 / MIT / Python | `cradle/` information gathering, self-reflection, task inference, skill curation, memory. Needs OpenAI or Claude API. | README read |
| [simular-ai/Agent-S](https://github.com/simular-ai/Agent-S) | 13,365 / 12-26 / Apache-2.0 / Swift | `gui_agents/` computer-use stack; newer desktop app offers local Ollama. Step latency is seconds-scale design, not 5 Hz. | README read |
| [bytedance/UI-TARS](https://github.com/bytedance/UI-TARS) | 11,714 / 2025-09-05 / Apache-2.0 / Python, **archived** | `codes/ui_tars/action_parser.py` and `prompt.py`: parse model text into pyautogui actions, coordinate conversion (`README_coordinates.md`). | README read |
| [bytedance/UI-TARS-desktop](https://github.com/bytedance/UI-TARS-desktop) | 39,597 / 10-09 / Apache-2.0 / TypeScript, **archived** | Operators for local computer and browser (`packages/`, `multimodal/`); local or hosted model. | README read |
| [microsoft/fara](https://github.com/microsoft/fara) | 6,265 / 07-22 / MIT / Python | Fara1.5 4B/9B/27B browser-use models with weights on Hugging Face; web tasks, not games. | README read |
| [showlab/ShowUI](https://github.com/showlab/ShowUI) | 1,941 / 04-24 / Apache-2.0 / Python | 2B GUI action model, vLLM notebook. | secondhand |
| [trycua/cua](https://github.com/trycua/cua) (37,298 / 12-28 / MIT / Rust), [browser-use/browser-use](https://github.com/browser-use/browser-use) (124,589 / 12-26 / MIT), [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) (41,607 / 12-28 / Apache-2.0), [web-infra-dev/midscene](https://github.com/web-infra-dev/midscene) (16,106 / 12-28 / MIT), [e2b-dev/open-computer-use](https://github.com/e2b-dev/open-computer-use) (2,433 / 10-23 / Apache-2.0), [X-PLUG/MobileAgent](https://github.com/X-PLUG/MobileAgent) (9,474 / 12-14 / MIT), [TencentQQGYLab/AppAgent](https://github.com/TencentQQGYLab/AppAgent) (6,938 / 2025-03-19 / MIT), [xlang-ai/OSWorld](https://github.com/xlang-ai/OSWorld) (3,345 / 12-27 / Apache-2.0), [showlab/computer_use_ootb](https://github.com/showlab/computer_use_ootb) (1,977 / 2025-05-21 / Apache-2.0) | as listed | General computer or browser control; low value for 5 Hz canvas play. | secondhand |
| [SerpentAI/SerpentAI](https://github.com/SerpentAI/SerpentAI) | 6,984 / 2020-05-22 / MIT / Python, archived | Old frame grabbing, sprite and OCR helpers for desktop games. | secondhand |
| [PufferAI/PufferLib](https://github.com/PufferAI/PufferLib) (7,155 / 12-09 / MIT / C), [Farama-Foundation/Stable-Retro](https://github.com/Farama-Foundation/Stable-Retro) (1,043 / 12-28 / MIT / C++) | as listed | RL tooling; Stable-Retro needs ROMs. | secondhand |

#### (b) Slow planner plus fast actor, skill libraries, reflection, memory
| Repo | Stars / last commit / licence / language | Reusable part | Sureness |
|---|---|---|---|
| [OpenMOSS/MOSS-ZETA](https://github.com/OpenMOSS/MOSS-ZETA) | 131 / 12-01 / **no licence** / Python and JS | GTA V agent: fast Policy on a shared 200 ms schedule plus external Brain; dual prefill routes. `harness/src/` (`fixedCadenceExecutor.js`, `brainScheduler.js`, `asyncPolicyOcr.js`, `actionParser.js`), `cadence/src/`, `infra/`. Ideas only. [paper](https://arxiv.org/abs/2611.36517) | README read |
| [19PINE-AI/latent-bridge-games](https://github.com/19PINE-AI/latent-bridge-games) | 5 / 06-29 / MIT / Python | Qwen3-VL-8B-Thinking (slow) to MiniCPM-o 4.5 (fast) via text bridge (T) or learned latent bridge (L); `src/`, `scripts/`, 8 Atari games. | README read |
| [kikoncuo/jevfire](https://github.com/kikoncuo/jevfire) | 78 / 12-19 / MIT / JavaScript and Python | Not a planner: fills finite-choice action fields in parallel from one vLLM prefix by scoring single-token labels. `jevfire/core.py`, `examples/racing_agent.py`, `screen_decision.py`. Directly relevant to the 200 ms budget. | README read |
| [TencentQQGYLab/AppAgent](https://github.com/TencentQQGYLab/AppAgent), [BAAI-Agents/Cradle](https://github.com/BAAI-Agents/Cradle), [MineDojo/Voyager](https://github.com/MineDojo/Voyager) (7,402 / 2023-07-27 / MIT / JavaScript) | as listed | Explore-then-document, skill curation, code skill library. All need hosted LLM APIs as shipped ([Voyager: GPT-4](https://github.com/MineDojo/Voyager)). | README read (Cradle, Voyager), secondhand (AppAgent) |
| [OS-Copilot/OS-Copilot](https://github.com/OS-Copilot/OS-Copilot) | 1,800 / 2024-09-09 / MIT / Python | Self-improving skill generation. | secondhand |
| [THUSI-Lab/GameVerse](https://github.com/THUSI-Lab/GameVerse) | 54 / 10-07 / MIT / Python | Reflection from watched video. | secondhand |
| [krafton-ai/Orak](https://github.com/krafton-ai/Orak) | 176 / 2025-06-17 / MIT / Python | Modular agent (memory, reflection, planning) over MCP across 12 games. | secondhand |
| [ahnjaewoo/FlashAdventure](https://github.com/ahnjaewoo/FlashAdventure) | 30 / 04-26 / MIT / Python | `game_agent/`, `evaluator/`: mouse-only adventure games. | secondhand |
| [ipsss2/GameSense](https://github.com/ipsss2/GameSense) | 13 / 2025-11-06 / no licence / Python | `action_manager/`, `memory/`; scripts for boss fights. | secondhand |
| [sethkarten/pokechamp](https://github.com/sethkarten/pokechamp) | 191 / 2025-10-27 / MIT per [LICENSE](https://github.com/sethkarten/pokechamp/blob/HEAD/LICENSE) / Python | LLM inside minimax search; game-specific. | README read |
| [davidhershey/ClaudePlaysPokemonStarter](https://github.com/davidhershey/ClaudePlaysPokemonStarter) (212 / 2025-04-03 / no licence), [cicero225/llm_pokemon_scaffold](https://github.com/cicero225/llm_pokemon_scaffold) (34 / 2025-05-02 / **GPL-3.0**) | as listed | Summarise-history memory scaffolds, hosted API. | secondhand |
| [git-disl/awesome-LLM-game-agent-papers](https://github.com/git-disl/awesome-LLM-game-agent-papers) (987 / 12-07 / no licence), [THUSI-Lab/Awesome-LFMs-Play-Games](https://github.com/THUSI-Lab/Awesome-LFMs-Play-Games) (64 / 12-18) | as listed | Paper and code lists for further mining. | secondhand |

#### (c) LLM writes controllers or programs
| Repo | Stars / last commit / licence / language | Reusable part | Sureness |
|---|---|---|---|
| [TabibitoQZP/SIGame](https://github.com/TabibitoQZP/SIGame) | 2 / 11-19 / **no licence** / Python | "Code as policy": coding agent writes a Python policy, plays one minute on GameWorld with the game running, revises from screenshots and trace; also a 2B real-time controller ([ModelScope weights](https://modelscope.cn/models/TabibitoQZP/Qwen3.5-2B-RTC32-RL-STEP229)). `src/`, `docker/`, `examples/`. Developer model uses a Claude Code compatible endpoint. Ideas only. | README read |
| [AutoPILOT project page](https://autopilot-harness.github.io/) | no repo, page says "Code coming soon" | Each model call may issue a primitive, open-loop macro, or closed-loop controller. The page links one recorded controller file (`assets/praxis-controller.py`, licence not stated, not downloaded). | README read (page) |
| [kikoncuo/jevfire](https://github.com/kikoncuo/jevfire) | see (b) | Mario demo pairs a small local model with an explicit physics guard. | README read |
| [cyber-winner](https://github.com/cyber-winner/generalist-gaming-agent), [XDE10](https://github.com/XDE10/generalist-gaming-agent) | see (a0) | Contest-shaped controller synthesis, trial, keep/rollback and sandboxing. | README read |

#### (d) Small non-learning helpers (and small detectors)
| Repo | Stars / last commit / licence / language | Use | Sureness |
|---|---|---|---|
| [opencv/opencv](https://github.com/opencv/opencv) | 92,239 / 12-25 / Apache-2.0 / C++ | Template matching, frame differencing, contours, optical flow. | secondhand (well known) |
| [roboflow/supervision](https://github.com/roboflow/supervision) | 52,347 / 12-28 / MIT / Python | Box utilities and object tracking. | secondhand |
| [RapidAI/RapidOCR](https://github.com/RapidAI/RapidOCR) | 8,945 / 12-23 / Apache-2.0 / Python | ONNX OCR, light to bundle offline (check weight terms). | secondhand |
| [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) (95,100 / 12-03), [tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract) (78,145 / 12-25), [JaidedAI/EasyOCR](https://github.com/JaidedAI/EasyOCR) (30,255 / 11-13) | all Apache-2.0 | Score and text reading. | secondhand |
| [microsoft/OmniParser](https://github.com/microsoft/OmniParser) | 25,719 / 11-25 / CC-BY-4.0 repo; since 2026/7 detector and caption weights MIT, older Ultralytics detectors AGPL | UI element detection. | README read |
| [IDEA-Research/GroundingDINO](https://github.com/IDEA-Research/GroundingDINO) (10,816 / 2024-08-12), [facebookresearch/sam2](https://github.com/facebookresearch/sam2) (20,439 / 2024-12-16), [Megvii-BaseDetection/YOLOX](https://github.com/Megvii-BaseDetection/YOLOX) (10,767 / 2025-06-08) | all Apache-2.0 | Open-vocabulary detection, masks, fast detector. | secondhand |
| [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) | 64,603 / 12-28 / **AGPL-3.0** | Detector; avoid. | secondhand |
| [facebookresearch/co-tracker](https://github.com/facebookresearch/co-tracker) | 5,254 / 2025-01-21 / **CC BY-NC 4.0** ([licence](https://github.com/facebookresearch/co-tracker/blob/HEAD/LICENSE.md)) | Point tracking; avoid. | README read (licence) |
| [Playwright Clock API](https://playwright.dev/python/docs/clock) | part of Playwright | `page.clock.install/pauseAt/runFor/fastForward` control Date, timers, requestAnimationFrame, performance: deterministic canvas game tests with no extra dependency. | README read (docs) |
| [tungs/timeweb](https://github.com/tungs/timeweb) (32 / 2023-05-01), [tungs/timecut](https://github.com/tungs/timecut) (657 / 2022-09-21) | BSD-3-Clause | Virtual time override and frame-exact recording. | secondhand |
| [convergence-ai/webgames](https://github.com/convergence-ai/webgames) | 67 / 2025-06-02 / Apache-2.0 ([licence](https://github.com/convergence-ai/webgames/blob/HEAD/LICENSE)) / TypeScript | Verifiable web challenges. | README read (licence) |
| [Farama-Foundation/MiniWoB-plusplus](https://github.com/Farama-Foundation/MiniWoB-plusplus) | 411 / 12-28 / MIT / HTML | Tiny click and drag tasks with rewards: pointing tests. | secondhand |

#### (e) Open-licence HTML5 and browser games
| Source | Stars / last commit / licence | Note | Sureness |
|---|---|---|---|
| [KilledByAPixel/LittleJSArcade](https://github.com/KilledByAPixel/LittleJSArcade) | 24 / 11-26 / MIT | 65 entries under `games/`; each a self-contained file (missile defence, pool, survivors, etc.), many with attract-mode demos. Best single practice source found. Engine [LittleJS](https://github.com/KilledByAPixel/LittleJS) 4,453 / 12-27 / MIT. | README read |
| [gabrielecirulli/2048](https://github.com/gabrielecirulli/2048) | 13,557 / 2024-10-24 / MIT | Keyboard puzzle. | secondhand |
| [wayou/t-rex-runner](https://github.com/wayou/t-rex-runner) | 2,204 / 2022-06-08 / BSD-3-Clause | Endless runner from Chromium. | secondhand |
| [straker gists](https://gist.github.com/straker) | n/a | Basic Pong, Breakout, Snake, Tetris; a search summary says only the Pong gist states CC0. Check each. | secondhand |
| [js13kGames/games](https://github.com/js13kGames/games) | 46 / 10-26 / no repo licence | Very many small canvas games, but licences are per entry or absent; do not redistribute by default. | secondhand |
| [michelpereira/awesome-open-source-games](https://github.com/michelpereira/awesome-open-source-games) (3,520 / 12-28 / CC0), [bobeff/open-source-games](https://github.com/bobeff/open-source-games) (19,227 / 02-25 / CC0), [proyecto26/awesome-jsgames](https://github.com/proyecto26/awesome-jsgames) (1,016 / 10-25 / CC0), [leereilly/games](https://github.com/leereilly/games) (25,044 / archived / no licence) | lists | The CC0 covers the list, not the listed games. | secondhand |
| [GameWorld games](https://github.com/gameworld-project/GameWorld) | non-commercial research | 34 ready games with state-based scoring; third-party snapshots. | README read |

### Inferences
- For this contest's shape (real time, mouse and keyboard, offline), the most transferable code is the time-control script in GameWorld, the 200 ms action format and weights in GameScaling, the cadence executor design in MOSS-ZETA (read only), jevfire's parallel single-token action scoring, and the MIT contest repos' menu probing and controller rollback.
- Grid-game work (ARC-AGI-3) transfers mainly as exploration, memory and world-model ideas, not as real-time code.

### Gaps
- No code found for Game-TARS ([paper](https://arxiv.org/abs/2510.23691)), JoyTwin ([paper](https://arxiv.org/pdf/2612.07498)), ViCoR ([paper](https://arxiv.org/pdf/2611.18723)) or Lumine. No repo was located for the COMPASS system named in a search summary either. Absence in a few searches is not proof.
- [From Watching to Playing: code world model](https://arxiv.org/abs/2611.35702): PDF text was unreadable, so code availability is unknown.
- Kaggle's public notebooks (the `/code` tab) were not read; several repos above derive from them (Pennyroyal serving stack, QwenFN, a 0.429 notebook).
- Hugging Face Spaces and GitLab were not searched systematically.
- No focused search was done for template-matching or score-reading libraries specific to games.

## Which repos run fully offline with local open-weight models, and which need a hosted API?

### Takeaway
Offline-capable options exist for every layer (policy weights, harness, OCR, controller code), while the best-known agent frameworks (Cradle, Voyager, VISTA, GamingAgent as documented) are built around hosted APIs.

### Cited Findings
- Offline by design: contest repos [cyber-winner](https://github.com/cyber-winner/generalist-gaming-agent) (SGLang server inside the Kaggle runner), [pixel-pilot](https://github.com/RaySpaniare/pixel-pilot) (CPU only, no weights), [shawny1b0609](https://github.com/shawny1b0609/generalist-gaming-agent) (local 27B and 125B models).
- Offline weights plus code: [GameScaling](https://github.com/THUSI-Lab/GameScaling) (vLLM; 0.8B to 9B fit one GPU, 27B uses tensor parallel 2), [open-p2p](https://github.com/elefant-ai/open-p2p), [NitroGen](https://github.com/MineDojo/NitroGen), [latent-bridge](https://github.com/19PINE-AI/latent-bridge-games), [jevfire](https://github.com/kikoncuo/jevfire), [fara](https://github.com/microsoft/fara), [SIGame RTC-2B controller](https://github.com/TabibitoQZP/SIGame).
- Local or hosted by configuration: [GameWorld](https://github.com/gameworld-project/GameWorld) (vLLM), [BALROG](https://github.com/balrog-ai/BALROG) (vLLM), [videogamebench](https://github.com/alexzhang13/videogamebench) (Ollama via LiteLLM), [GameDojo](https://github.com/THUSI-Lab/GameDojo) (OpenAI-compatible endpoint), [polyphony-arc-3](https://github.com/Mininglamp-AI/polyphony-arc-3) (local vLLM by default), [Agent-S](https://github.com/simular-ai/Agent-S) (Ollama option).
- Hosted API as shipped: [Cradle](https://github.com/BAAI-Agents/Cradle), [Voyager](https://github.com/MineDojo/Voyager), [VISTA](https://github.com/joshhhhhan/VISTA), [GamingAgent](https://github.com/lmgame-org/GamingAgent), SIGame's code-writing developer agent ([repo](https://github.com/TabibitoQZP/SIGame)).
- The ARC-AGI-3 exploration solver asks for an ARC API key to run against the official environments ([repo](https://github.com/dolphin-in-a-coma/arc-agi-3-just-explore)).

### Inferences
- "Hosted" frameworks can usually be repointed at an OpenAI-compatible local server, but their prompts assume frontier-model quality and seconds per step.
- A 27B model needing two GPUs for GameScaling may not fit a single-GPU contest machine at bf16; quantisation would be needed and is untested.

### Gaps
- Whether GameScaling-27B fits and meets 200 ms on the contest GPU is not reported anywhere I read.

## Which licences forbid reuse in a contest submission or in a public MIT-style repo?

### Takeaway
Avoid NitroGen (non-commercial), GameDojo (non-commercial research), GameWorld's games (non-commercial research), CoTracker (CC BY-NC), AGPL/GPL code, and every repo with no licence, including MOSS-ZETA and SIGame.

### Cited Findings
- NitroGen code and derivatives: "only may be used ... non-commercially", meaning non-commercial research only; redistribution must keep the NVIDIA licence ([LICENSE](https://github.com/MineDojo/NitroGen/blob/HEAD/LICENSE)). The weights are under the NVIDIA non-commercial licence too ([model card](https://huggingface.co/nvidia/NitroGen)).
- GameDojo: non-commercial scientific research only; commercial use needs written permission ([LICENSE](https://github.com/THUSI-Lab/GameDojo/blob/HEAD/LICENSE)).
- GameWorld: harness and task specs Apache-2.0; "Third-party game snapshots, the external game library, and media assets ... are for non-commercial research only"; the trajectory dataset has its own non-commercial terms ([README](https://github.com/gameworld-project/GameWorld)).
- CoTracker: CC BY-NC 4.0 ([licence](https://github.com/facebookresearch/co-tracker/blob/HEAD/LICENSE.md)).
- Copyleft: [ultralytics](https://github.com/ultralytics/ultralytics) AGPL-3.0; [llm_pokemon_scaffold](https://github.com/cicero225/llm_pokemon_scaffold) GPL-3.0; older OmniParser icon detectors AGPL ([README](https://github.com/microsoft/OmniParser)).
- No licence detected: [MOSS-ZETA](https://github.com/OpenMOSS/MOSS-ZETA), [SIGame](https://github.com/TabibitoQZP/SIGame), [Retrodict](https://github.com/ryanbbrown/Retrodict), [GameSense](https://github.com/ipsss2/GameSense), [XDE10](https://github.com/XDE10/generalist-gaming-agent), [spatial-gga](https://github.com/Fanwu-long/spatial-gga), [ClaudePlaysPokemonStarter](https://github.com/davidhershey/ClaudePlaysPokemonStarter), [js13kGames/games](https://github.com/js13kGames/games).
- Attribution only: OmniParser repository is CC-BY-4.0 ([repo](https://github.com/microsoft/OmniParser)).

### Inferences
- A public repo with no licence grants no reuse rights by default: read for ideas, do not copy code.
- MIT, Apache-2.0 and BSD code can go into an MIT-style repo if their notices are kept (Apache-2.0 also wants NOTICE content and change marks).
- A prize contest is arguably not "non-commercial research", so non-commercial material should be kept out of a submission.
- Copying contest code from a competitor, even MIT-licensed, may interact with Kaggle's sharing and winner-licence rules; check them first.

### Gaps
- I could not read the official competition rules (external code, model licences, winner licence, private sharing). Search returned only [secondary summaries](https://digg.com/ai/wrbyjvha).
- Licences of model weights for Gamer, open-p2p, RapidOCR, GroundingDINO and SAM2 were not checked separately from code.

## Which repos report real numbers (scores, latency), and where?

### Takeaway
The firmest numbers are GameWorld's leaderboards (paused and real-time) and ARC-AGI-3 scorecards; latency numbers for real-time play are scarce and contest-repo scores are self-reported.

### Cited Findings
- GameWorld paper, 100-action paused protocol: best generalist Gemini-3-Flash-Preview 21.2% success (SR), 41.9% progress (PG); best computer-use Seed-1.8 20.0% / 39.8%; human novice 55.3% / 64.1%; expert 77.1% / 82.6% ([paper](https://arxiv.org/html/2604.07429)).
- GameWorld-RT (game keeps running): Qwen3-VL-30B 2.4 s/step (computer-use) and 3.4 s (generalist), about 15.6% SR / 33% PG; Qwen3-VL-235B 6.2 to 6.4 s/step, about 17% SR ([paper](https://arxiv.org/html/2604.07429)).
- GameWorld fine-control 400-step leaderboard, computer-use SR / PG: GPT-6.1-Terra 55.29 / 72.53; Qwen3.8-Flash-Next 36.86 / 61.48; Gemini-3.8-Flash 36.47 / 60.11; Qwen3.8-27B 29.22 / 54.64; Qwen3.5-9B 14.51 / 35.09 ([branch README](https://github.com/gameworld-project/gameworld/tree/fine-control-400-steps-202608)). Paused-style protocol; no seconds per step given.
- GameWorld README states VISTA raised GameWorld success from 40.0% to 63.3% with GPT-5.6 Sol ([README](https://github.com/gameworld-project/GameWorld)).
- AutoPILOT on its AFK-Bench (120 browser games, GPT-6.1 Sol): 68.6% real-time success vs 38.3% for VISTA; drop from paused to real time 4.5 vs 17.8 points; removing controllers lowers hostile-game success 62.5% to 50.8% ([page](https://autopilot-harness.github.io/)).
- SIGame paper: code-as-policy 47.80% mean progress vs 30.90% for the trained 2B controller on 170 GameWorld tasks, at most eight one-minute executions ([abstract](https://arxiv.org/abs/2611.24590)).
- Latent bridge, MsPacman (n=3): slow only 113 ± 24, fast only 256 ± 24, text bridge 408 ± 88, latent bridge 628 ± 341; slow model about 1.5 to 4 s per decision against a 15 Hz loop ([README](https://github.com/19PINE-AI/latent-bridge-games)). Small n, large variance.
- jevfire: 71.26 ms mean inference per action, Qwen3.5 0.8B on Apple M4 Max with a physics guard; 28 decisions in 497 ms with Qwen3.8-27B on RTX PRO 6000, vLLM 0.29.0 ([README](https://github.com/kikoncuo/jevfire)).
- Retrodict: 99.86% mean RHAE on all 25 public ARC-AGI-3 games, [official scorecard](https://arcprize.org/scorecards/9c403765-db5b-40b1-beab-6fa3f40119b0), about $654 ([repo](https://github.com/ryanbbrown/Retrodict)). VISTA links scorecards of 99 and 100 ([README](https://github.com/joshhhhhan/VISTA)). Public games only.
- arc-agi-3-just-explore: 12 of 25 private levels officially (3rd), median 17 after a bug fix ([README](https://github.com/dolphin-in-a-coma/arc-agi-3-just-explore)).
- Contest: [shawny1b0609 RESULTS](https://github.com/shawny1b0609/generalist-gaming-agent/blob/HEAD/RESULTS.md) lists public scores by version (0.036 for an adapted 35B, 0.181 for 35B plus controller, 0.376 for a 125B model with four fast routines, 0.400 best); [cyber-winner](https://github.com/cyber-winner/generalist-gaming-agent) reports 0.400 public.
- Contest mechanics as described by one competitor (not verified by me): 32 games, 10 minutes each, 20 FPS, decision every 4 frames, game does not pause, one agent instance across all games ([LeowBrandon README](https://github.com/LeowBrandon/Generalist-Gaming-Agent)).

### Inferences
- In the shawny1b0609 series the jump from 35B (0.181) to 125B with fast routines (0.376) suggests model size plus fast controllers matter; it is confounded and single-run, as that repo itself says.
- Seconds-per-step VLM actors (GameWorld-RT) cannot reach 5 decisions a second without very short outputs, action chunking, or controllers running between model calls.

### Gaps
- No real-time latency table was found for GameScaling, open-p2p or MOSS-ZETA in what I read (MOSS-ZETA's paper was not opened; GameScaling's numbers are on its project page, not read).
- AutoPILOT's per-category table was empty in the fetched page.
- GamingAgent / lmgame-bench and BALROG leaderboard numbers were not re-read today.
