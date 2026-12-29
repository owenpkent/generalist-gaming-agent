# World models and Cosmos3-Nano: research notes

Searched 2026-12-28. Tags as in
[the behaviour-based method file](../Behavior-based%20robotics/00_question_and_method.md): **[TEXT]** the page's own
words or table rows seen (raw file fetched and searched), **[SUMMARY]** seen only through a fetch tool's summary,
**[SECONDHAND]** a search result or another's account, **[MEMORY]** my recollection, not fetched. "My inference" and
"my arithmetic" mark steps that are mine and on no page.

**Corrections after the attack, 2026-12-28** (see [adversary_report.md](adversary_report.md)). These notes are left as
written below, and are wrong in these places:

- W2: Nano's video timings are for 189 frames, not 121 (121 is Edge's). So about 23 s of work per second of 480p
  video in plain PyTorch, not 36 s.
- W2: the live distilled variant also takes camera paths, not only a robot's actions.
- W6: a measured gain with no reward exists, on unseen turn-based grid games (arXiv 2611.12324). "Not found" holds
  only for real time.
- W5: Nano is ahead of its 8B base on the average, on video and on pointing, not on pointing alone.

## The clauses, fixed before the search

Clauses, with possible answers fixed now: YES-MEASURED (a number on a fetched page), YES-STATED (the vendor says so, no number), NO (a page rules it out), NOT FOUND.
W1. Fit: memory needed for Nano and for Edge at their usual precision and when quantised; do they fit a 32 GB card; do they fit the 96 GB card beside a 20 GB or a 62 GB language model; can they be run fully offline from downloaded weights; what software stack (diffusers, NIM container, custom repo) and does it need anything a Kaggle notebook cannot have.
W2. Speed: how long to generate one second of video, and to predict the next few frames, on what GPU, at what resolution and number of diffusion steps; any distilled or few-step or "interactive" or streaming mode and its frame rate; how long the reasoner takes to answer a question about a clip. The test: can anything useful come back inside 200 ms, or inside a few seconds beside the play?
W3. Actions: exactly which action inputs and outputs are supported (robot end-effector poses, joint angles, driving trajectories, camera motion, text). Is KEYBOARD or MOUSE input supported anywhere? If not, what does NVIDIA say post-training on a new action space needs in data (hours of video with actions) and compute (GPU-hours)? Get the numbers from the technical report or the post-training guides.
W4. Domain: what data was it trained on (real-world robot, driving, egocentric video, synthetic)? Is there ANY evidence, from NVIDIA or anyone else, of it predicting or understanding 2D video games, pixel art, browser games or user interfaces? Search for third-party tests since May 2026 (Cosmos 3 game, Cosmos3 Minecraft, Cosmos3 gameplay, Cosmos 3 benchmark independent, Cosmos3 fine-tune games).
W5. As a reader instead of a predictor: what does the reasoner variant (or Nano's understanding side) score on video or image understanding benchmarks against open vision-language models such as Qwen; anything on reading text on screen, pointing or UI grounding; is it better or worse suited than a 27B Qwen for "read the score, read the controls, say what kind of game this is"?
W6. Precedent for the USE: world models that an agent consults while playing a game in real time, especially unseen games and especially without a reward. Cover briefly, with what each needs: Genie 3 (DeepMind 2025) and any Genie 4; DIAMOND; GameNGen; Oasis; Matrix-Game; Dreamer 4 (2025); any open keyboard-and-mouse conditioned game world model released 2025 to 2026 with weights (search: open world model keyboard mouse weights, interactive game world model open source 2026, "world model" browser games agent); and these three from our own reference list, fetch them: "When a Verified World Model Still Loses" (arXiv 2607.14169), "From Watching to Playing (PlaySmith)" (arXiv 2611.35702), and the GitHub repo RRYagan/gga (a contest entrant said to use a latent world model with planning and to have no score). The key question for each: with no reward given, what told the planner which predicted future was GOOD? If a paper planned with a world model and no reward, say exactly what it used instead.

The control, applied to every claim of usefulness: would "copy the last frame" or plain frame differencing give the
agent the same information for this purpose? And: a prediction is not a decision. For each proposed use, name the step
that is still missing after the world model has done its part.

## Short answer

| Clause | Answer | In one line |
|---|---|---|
| W1 fit | **YES-MEASURED** | Nano runs on 96 GB with room for a 20 GB model; on 32 GB only offloaded or quantised |
| W2 speed | **YES-MEASURED** for "a few seconds"; **NO** at 200 ms for the released base generator | One robot-only distilled variant streams at 20.6 frames/s on an RTX PRO 6000 |
| W3 keyboard or mouse | **NO** | Only the listed robot, vehicle, hand and camera action spaces. GPU-hours to add one: **NOT FOUND** |
| W4 games or UI | **NOT FOUND** for the released model | The technical report never mentions games. One third-party paper retrained it for Minecraft |
| W5 reader | **YES-MEASURED** against Qwen3-VL (vendor's numbers); **NOT FOUND** against Qwen3.5 27B or on UI | Nano's reader is level with Qwen3-VL-8B and below Qwen3-VL-32B |
| W6 precedent | **NOT FOUND** for a measured world model used in real time on unseen games without reward | Every working case had a reward, a goal from experts, or a proxy with no reported score |

Judgement (my inference): the Cosmos3 generator is not useful to this agent as it stands. It cannot be told which key
was pressed, has no published evidence on games, takes seconds for each guess, and would still leave open which guess
is good. The reader half is usable, but shows no reason to replace the 27B model.

## What Cosmos3-Nano is

| Fact | Value | Source and tag |
|---|---|---|
| Parameters | "Nano is a 16B-parameter model built upon a dense 8B-parameter transformer" (two towers, so both figures are right) | [report](https://arxiv.org/html/2606.02800) [TEXT] |
| Variants | Edge 4B, Nano 16B, Super 64B | same [TEXT] |
| Base | Nano "adapts the Qwen3-VL 8B" architecture and starts from its weights; Edge is trained from scratch | same [TEXT] |
| Architecture | Mixture of Transformers: an autoregressive tower for text, a diffusion tower for images, video, audio, actions | [model card](https://huggingface.co/nvidia/Cosmos3-Nano) [TEXT] |
| Licence | OpenMDW-1.1 | model card [SUMMARY]; Sim-Bimanual card [TEXT] |
| Release | 2026-05-31 | model card [SUMMARY] |
| Download | transformer 30.35 GB, sound tokenizer 1.99, VAE 1.41, vision encoder 1.15; 15.75B parameters in safetensors; not gated | Hugging Face API [TEXT] |
| Inputs | text, images, video, action trajectories (JSON) | model card [TEXT] |
| Outputs | text, images, video, audio, actions | model card [SUMMARY] |
| Memory | 58 GiB in BF16, 31 GiB with CPU offload | [cosmos-framework README](https://github.com/NVIDIA/cosmos-framework) [TEXT] |
| Precision | "Only BF16 precision is tested" (card), yet NVIDIA also publishes FP8 checkpoints | model card [TEXT], [GitHub](https://github.com/nvidia/Cosmos) [SUMMARY] |
| Speed | see W2 | [benchmarks](https://github.com/nvidia/Cosmos/tree/main/docs/reference) [TEXT] |

## W1. Fit: YES-MEASURED

Memory:

- NVIDIA states: "With CPU offloading, the Nano Generator in BF16 needs **31 GiB of GPU memory instead of 58 GiB**."
  [TEXT]
- [Unsloth](https://unsloth.ai/docs/models/cosmos-3), measured on an RTX PRO 6000 (96 GB), peak whole-GPU use [TEXT]:

| Model and mode | Job | Peak |
|---|---|---|
| Edge, resident | 832x480, 121 frames | 14.0 GiB |
| Edge, streamed INT8 | same | 7.6 GiB |
| Nano, resident | 832x480, 93 frames | 36.4 GiB |
| Nano, resident | 1280x720, 189 frames | 44.8 GiB |
| Nano, streamed INT8 | 832x480, 49 frames | 9.0 GiB |
| Nano, streamed INT8, text encoder streamed too | 49 frames | 8.4 GiB |

- Unsloth also: pre-quantised Nano-FP8 is "about 20 GB", Edge-FP8 "about 6 GB". [TEXT]

Does it fit (my inference from the numbers above; nothing was run):

- **32 GB card, alone:** Edge yes. Nano yes when offloaded or quantised. Resident BF16 (36 to 58 GiB) no.
- **32 GB card, beside the 19.5 GB Qwen:** about 12 GB is left. Only the streamed INT8 modes (Nano 9.0 GiB, Edge 7.6)
  fit on paper. Those were measured on a 96 GB card with weights held in system memory. Not tested on 32 GB.
- **96 GB card, beside 20 GB:** yes, even at 58 GiB.
- **96 GB card, beside 62 GB:** not at 58 GiB. At 31 GiB it is about 33 GB, total about 95 of 96, which is no margin.
  Streamed INT8 or FP8 would be needed.

Offline and software:

- Weights are not gated. [TEXT] So they can be uploaded as a Kaggle dataset or model (my inference).
- The default safety filter is a **separate gated repository**, `nvidia/Cosmos-1.0-Guardrail`: "request access ... and
  accept its access conditions". Guardrails are "on by default". [TEXT] It must be fetched in advance, or turned off
  (the Diffusers example passes `enable_safety_checker=True`, so there is a switch [TEXT]; that `False` works is my
  inference). Whether a gated filter counts as "free and open to all" is a question for the contest rules.
- Stacks: Diffusers (`Cosmos3OmniPipeline`, installed from git main), vLLM 0.21.0 or 0.19.1, vLLM-Omni, SGLang,
  NVIDIA's cosmos-framework (Python 3.13), or the NIM container. [TEXT]
- Kaggle notebooks cannot run Docker, so the NIM and Docker images are out [MEMORY]. The pip route looks possible if
  all wheels are brought along; not tested.
- Reload time after first load: "about 8 seconds" (Unsloth). [SUMMARY]

## W2. Speed

One GPU, batch 1. NVIDIA's figures are [TEXT] from the
[benchmark pages](https://github.com/nvidia/Cosmos/tree/main/docs/reference). NVIDIA states its video runs make
**121 output frames** (4 to 5 s of video). Step counts are not given in the tables.

| Job | GPU | 256p | 480p | 720p |
|---|---|---|---|---|
| Nano image-to-video, PyTorch | RTX PRO 6000 | 14.08 s | 182.14 s | 788.80 s |
| Nano image-to-video, PyTorch | B200 | 4.60 s | 33.08 s | 113.90 s |
| Nano forward dynamics, robot | RTX PRO 6000 | 3.74 s | 3.73 s | 3.72 s |
| Nano forward dynamics, AV or camera | RTX PRO 6000 | about 16.8 s | same | same |
| Nano Policy-DROID (actions out), vLLM-Omni | RTX PRO 6000 | | 3.82 s | |
| Edge image-to-video, PyTorch | RTX PRO 6000 | 4.25 s | 21.92 s | |
| Edge forward dynamics, robot, SGLang | RTX PRO 6000 | 0.31 s | 1.05 s | |
| Edge forward dynamics, AV, SGLang | RTX PRO 6000 | 0.69 s | 4.39 s | |

- Unsloth, same GPU, 35 steps for Nano and 20 for Edge: Nano 832x480 93 frames 49.8 s; 49 frames 23.8 s; Edge 53
  frames 6.8 s. [TEXT]
- Per second of video (my arithmetic, 24 frames a second): Unsloth's Nano figures are about 12 s of work per second of
  480p video; NVIDIA's PyTorch row is about 36 s.

Few-step and streaming:

- Super has 4-step distilled text-to-image and image-to-video, "17-25x faster". Not for Nano. [SUMMARY]
- [Cosmos Simulation](https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/) (report November 2026): Nano
  post-trained, made causal and distilled to 4 denoising steps. NVIDIA states: Sim-Bimanual **48.1 FPS, 166 ms
  latency, 480p, one GB300**; Sim-Transfer 15.85 FPS on one GB200; Sim-Auto 16.7 FPS on 16 GB200. [TEXT]
- [Sim-Bimanual card](https://huggingface.co/nvidia/Cosmos3-Nano-Sim-Bimanual): **20.6 frames/s on an RTX PRO 6000**
  at 480p, single GPU, vLLM-Omni. Supported embodiment: AgiBot. [TEXT] With 8 frames a chunk that is about 0.39 s a
  chunk (my arithmetic).

Reasoner (text answers about video), vLLM, concurrency 1, video at 1 FPS, 50 tokens in [TEXT]:

| Model, GPU | Tokens out | Request latency |
|---|---|---|
| Nano, RTX PRO 6000 | 1 | 187.59 ms (316.90 ms at 2 FPS video) |
| Nano, RTX PRO 6000 | 100 | 1402.12 ms (first token 186.46 ms) |
| Edge, RTX PRO 6000 Server | 100 | 503.44 ms (first token 138.74 ms) |

The test:

- **Inside 200 ms:** only a one-token answer from the reader, barely, before capture and overhead, on an otherwise idle
  card. No generator configuration on the released base checkpoints does it.
- **Inside a few seconds beside the play:** yes for the reader, and for short action-conditioned rollouts (robot,
  0.3 to 4 s). Whether sharing the card with the 27B model keeps these times is not established.

## W3. Actions: NO for keyboard and mouse

- Supported, as input (forward dynamics) and output (inverse dynamics, policy): camera motion 9D, autonomous vehicle
  9D, egocentric head and hands 57D, Franka arm 10D, two Frankas 20D, AgiBot 29D, UR 10D, Google robot 10D,
  WidowX 10D, UMI 9D or 10D. [TEXT]
- "Input action is only supported for compatible embodiments". [TEXT] Keyboard and mouse are in neither the model
  cards nor the report; a search of the whole report for "keyboard" and "mouse" found nothing. [TEXT]
- Text is the other control: a prompt such as "the character moves left" can steer a video. No page measures how well
  that follows a key press. (My inference that it is possible at all.)
- Camera motion might stand in for keys in a first-person 3D game. Untested, and no help for 2D. (My inference.)

What adding an action space takes:

- Base action training used **61.3 K hours**, 8.4 M episodes: egocentric 41.3 K, vehicles 10.0 K, robots 5.4 K,
  camera 4.6 K. [TEXT]
- DROID policy post-training used a dataset of "76k trajectories, 350 hours"; inference was deployed on two RTX PRO
  6000. [TEXT]
- Sim-Bimanual: four stages of 35,000, 8,000, 4,000 and 1,380 iterations, one clip per GPU per step. [TEXT] The skill
  file launches with `torchrun ... --nproc-per-node=8`. [TEXT]
- NVIDIA's [cookbook](https://github.com/nvidia/Cosmos/blob/main/COOKBOOK.md) budgets: forward-dynamics
  post-training "M" (one GPU over 96 GB, or 2 to 8); action policy "L" or "XL" (9 to 64, or more); autoregressive
  bimanual simulation "M"; a Cosmos3-Edge **reasoner** fine-tune "S" (one GPU). [TEXT]
- The Sim report found rank-16 LoRA worse than full fine-tuning for its teacher. [SECONDHAND]
- **GPU-hours and a minimum number of data hours: NOT FOUND.**
- For us (my inference): action training is beyond a budgeted 32 GB card, and one model per control scheme learned
  from games we have would not cover unseen games without very wide data.

## W4. Domain: NOT FOUND

Training data:

- About 1.3B data points in 393 dataset entries, 2024 to 2026: among them YouTube video (340M), Coyo700M, private
  egocentric, HOI, dashcam and robot data, synthetic images and captions. [SUMMARY] Action samples "8M" (Nano card).
  [TEXT]
- Post-training images include "text-rendering images". [TEXT]
- Some YouTube video is probably game footage. No page says so or says how much. (My inference.)

Evidence on games and interfaces:

- A search of the whole technical report for game, gameplay, keyboard, mouse, Minecraft, GUI, pixel art: **no
  match** (the one "user interface" is the prompt upsampler's). None of its reasoner benchmarks is a UI or GUI
  benchmark. [TEXT]
- [Mirror, "Self-Improving Video-to-Action Models"](https://arxiv.org/html/2610.24177v1) is the one third-party use
  found. It takes Cosmos3 and pre-trains the video planner on **2,946 hours of Minecraft video**, then finetunes
  further [TEXT]; 14B after adaptation [SUMMARY]. It shows the backbone can learn a 3D game with much data of that
  game. It shows nothing about the released model on an unseen 2D game.
- [Upshot](https://arxiv.org/abs/2612.09260) reports that game world models under-respond to actions (a punch lands,
  the health bar barely moves). Not about Cosmos. [SUMMARY]
- No independent test of Cosmos 3 on games, browser games or interfaces turned up in three searches.

## W5. As a reader

NVIDIA's Table 10, Nano against same-base models [TEXT]:

| Benchmark | Nano | Qwen3-VL-8B | Qwen3-VL-32B |
|---|---|---|---|
| General average (19 benchmarks) | 69.6 | 68.9 | 72.8 |
| OCRBench-v2 (text in images) | 60.1 | 64.1 | 65.9 |
| DocVQA | 94.2 | 95.6 | 96.0 |
| MVBench (video) | 73.2 | 69.1 | 72.6 |
| VANTAGE 2D pointing | 74.8 | 68.6 | 75.6 |
| VANTAGE 2D grounding | 75.6 | 73.3 | 72.4 |

- Qwen3.5 27B is not in the table. Screen reading, UI grounding and game genre: not measured.
- Suitability (my inference): Nano's reader is an 8B Qwen3-VL tuned toward driving, robots and warehouses. It is
  slightly worse than its base at reading text, and reading text is our job. A 27B Qwen3.5 is very likely stronger
  [MEMORY]. Its gain would be memory and speed (1.4 s for 100 tokens against about 0.9 s for our current answers, on
  different GPUs and prompts, so not comparable). Only a test on our own frames (`scripts/read_test.py`,
  `point_test.py`) would settle it.
- Loading the reader alone takes about half the weights, roughly 16 to 17 GB in BF16 (my arithmetic from 15.75B
  total; no page states it).

## W6. Precedent for the use

The question for each: what told it which future was good?

| Work | What it is and needs | What judged a future |
|---|---|---|
| [Genie 3](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/) | Text to a navigable world, 720p, 24 frames/s; limited preview, no weights [TEXT] | Nothing in the model. SIMA was given goals in words; "Genie 3 is not aware of the agent's goal" [TEXT] |
| [Genie 4](https://the-decoder.com/google-deepminds-genie-4-puts-a-modern-spin-on-agent-designs-that-predate-llms/) (October 2026) | Research preview for selected testers [SUMMARY] | A Gemini planner breaks a given goal into steps and checks frames. No reward described [SUMMARY] |
| [DIAMOND](https://arxiv.org/html/2405.12399) | Diffusion world model per Atari game, about 2 hours of play in that game; open code and weights [TEXT] | A **reward and termination model** learned from the game's rewards [TEXT] |
| [GameNGen](https://arxiv.org/abs/2408.14837) | A neural DOOM, 20 frames/s on a TPU, one game [TEXT] | Not a planner. An RL agent played the real game to make the data [TEXT] |
| [Oasis](https://huggingface.co/Etched/oasis-500m) | Neural Minecraft from keyboard and mouse; the weights page asks for access (HTTP 401) [TEXT]; rest [MEMORY] | Nothing: it is for a human player [MEMORY] |
| [Matrix-Game 2.0](https://github.com/SkyworkAI/Matrix-Game) | Keyboard and mouse, 25 FPS, needs 24 GB; MIT [TEXT] | Nothing: it only renders |
| Matrix-Game 3.0 | 5B model, 40 FPS at 720p claimed; Apache 2.0 [TEXT] | Nothing |
| Matrix-Game 4.0 (October 2026) | Runs on an RTX 5090, but needs a **game engine** under it that supplies frames [TEXT] | Nothing. No use to us |
| [Dreamer 4](https://arxiv.org/html/2509.24527) | Minecraft diamonds from offline data, without environment interaction [TEXT] | A **task-conditioned reward model** trained on scalar rewards [TEXT] |
| [Mirror](https://arxiv.org/html/2610.24177v1) | Above. "does not require rewards" [TEXT] | **Imitation of a video planner's plan**, the planner trained on that game's human play, with a text prompt from a hand-written subgoal chooser [TEXT] |
| [When a Verified World Model Still Loses](https://arxiv.org/abs/2607.14169) | LLM writes a game's rules as code, tree search plans on it; small board and card games [TEXT] | The game's **utility on terminal states**, part of the code model [TEXT] |
| [PlaySmith](https://arxiv.org/abs/2611.35702) | A vision model writes observer, predictor and controller as code from recordings and the **declared rules**; eight 2D browser games; per step about 0.3 s against 4.5 s [SUMMARY] | A written scoring function in the controller, built toward the declared objective. "Score and terminal signals are supplied" [TEXT] |
| [RRYagan/gga](https://github.com/RRYagan/gga) | Trained latent world model (LeWM) with a CEM planner and a slow vision model; 10.6 ms on an RTX 3060 [SUMMARY] | **No score.** In its code [TEXT]: novelty of the predicted state; a "survival" head whose targets come from stalls (no frame change), sudden flashes and episode ends; penalties for repeating; a made-up goal (the current frame shifted sideways) near walls. README: "Local scores are `null`" |

So, with no reward: planners used **proxies** (novelty, still screen, flash) or **someone else's knowledge** (rules in
words, a planner trained on experts). No page shows the proxies raising a score.

## The control applied

| Claimed use | Would copy-last-frame or frame differencing do as well? | Step still missing |
|---|---|---|
| Predict the next frames | For the next 200 ms most of a 2D screen does not change, so copy-last-frame is a strong guess. No Cosmos-on-games comparison against it exists | Say which future is good |
| "What does this key do?" | Pressing it and differencing the real frames answers exactly, in one step, where the model needs seconds and cannot be told the key | Nothing gained unless pressing is dangerous |
| "Which thing do I control?" | Already done by moving and differencing (`sight.py`) | None for the model to fill |
| Avoid death by looking ahead | Extrapolating a blob's velocity from two frames may do as well for straight motion. Not compared | Action input for keys, a detector of death, and a result in under 200 ms |
| Explore toward novelty | Novelty of real frames already received needs no model; a predicted novelty adds only the choice before acting | A measure that novelty means progress |
| Read score, controls, genre | Differencing cannot read, so the control does not apply. The 27B model already reads | Something that acts on the reading (in 42 games the slow layer changed nothing in the score) |

## Uses that could be feasible

1. **Nano or Edge reasoner as a smaller, faster reader.** Feasible to load. Not a world-model use. Missing: proof on
   our frames that it reads as well, and an action that depends on the reading.
2. **A small predictor learned or written during the game** (PlaySmith's code, or a tiny latent model as in gga), not
   Cosmos. Missing: a definition of good without a score, and evidence it beats velocity extrapolation.
3. **Camera-motion rollouts from Edge in first-person games** as a slow "what is ahead" look. Feasible only on paper
   (0.31 to 4.4 s). Missing: that camera motion matches our keys, that it predicts a stylised game, and the judge.

## Where sources disagree

- **8B or 16B:** both; 16B in two towers, built on an 8B transformer.
- **Memory:** 58 or 31 GiB (NVIDIA framework), 36.4 GiB (Unsloth resident, 93 frames). Different stacks and jobs.
  A rental guide estimates about 34 GB at FP16 [SECONDHAND].
- **Speed:** NVIDIA's PyTorch 182 s for 121 frames at 480p against Unsloth's 118.8 s for 189 frames on the same GPU.
  Steps and stack differ.
- **UMI action size:** 9D (Nano card) against 10D (Edge card, `models.md`).
- **Action training samples:** 8M (Nano card) against 7M (Edge card).
- **Precision:** "Only BF16 precision is tested" against published FP8 checkpoints and NIM's FP8 default.
- **Genie 4 planner:** sources name different Gemini models [SECONDHAND].

## Search log

Fetched and read as raw text [TEXT]: the technical report's HTML (arXiv 2606.02800); Cosmos3-Nano, Edge and
Sim-Bimanual cards; `nvidia/Cosmos` README, `models.md`, `COOKBOOK.md`, benchmark index and the Nano, Edge and FP8
generator pages; cosmos-framework README and two post-training skill files; the simulation page and its report (PDF
converted to text); Hugging Face API listing for Nano; Unsloth page; PlaySmith, Verified World Model, Mirror, DIAMOND
and Dreamer 4 (HTML); GameNGen (abstract); Genie 3 blog; Matrix-Game READMEs; gga README, planner, sampler and agent
code.

Through summaries only: GitHub `nvidia/Cosmos` (first pass), build.nvidia reasoner card, arXiv abstracts 2607.14169,
2611.35702, 2612.09260, the Decoder article on Genie 4.

Web searches: "Cosmos 3 Nano VRAM inference time quantized 32GB"; "Cosmos3 game video gameplay Minecraft test ...";
"open-source interactive game world model 2026 keyboard mouse weights ..."; "Cosmos 3 ... independent evaluation ...
video games OR user interface OR ... Atari"; "Genie 4 DeepMind 2026 ..."; "Cosmos3 fine-tuned video game world model
LoRA ...".

Failures:

- Technical report PDF over the fetch tool's 10 MB limit; used the arXiv HTML.
- build.nvidia `cosmos3-nano-reasoner` model card: page shell only, no content.
- Benchmark pages first tried at the wrong path (404); found under `inference_benchmarks/`.
- A forward-dynamics skill file path (404); `open-oasis` README (404); Oasis weights page (401).
- The fetch tool would not quote arXiv abstracts in full.
- Not fetched: build.nvidia `cosmos3-nano` model card, NVIDIA's developer blog. A NIM prerequisites page was
  downloaded and not used.

## Not established

- Any behaviour of any Cosmos3 model on a 2D game, pixel art or a browser UI. Nothing was downloaded or run.
- Memory or speed on an RTX 5090; speed when sharing a card with the 27B or a 125B model.
- Steps and frame counts behind NVIDIA's action benchmark rows.
- GPU-hours and minimum data for post-training on a new action space.
- Reasoner memory on its own.
- Whether Cosmos3 reads our games' text better or worse than Qwen3.5 27B.
- Whether the gated guardrail is acceptable under the contest's rule on outside models.
- Whether gga's proxies raise any score.
- That the contest card is an RTX PRO 6000 [MEMORY]; many timings above assume that class of GPU.
