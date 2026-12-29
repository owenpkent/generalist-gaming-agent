# Adversary report: "A world model such as Cosmos3-Nano: not as it stands"

Run 2026-12-28. Target: [the report](../../reports/World%20models%20and%20Cosmos3-Nano.md), with
[its notes](cosmos3_nano_and_world_models.md).

## Scope and method

- Facts fetched again by another route: Hugging Face raw model cards and API, the arXiv PDF (converted with
  `pdftotext`, Table 10 also rendered as a picture and read), GitHub raw files and API, the Unsloth page as
  markdown, the OpenMDW licence page.
- "Not found" claims searched again with other words (web search, Hugging Face Hub name search, GitHub issues).
- Repository files read only. Nothing run: no agent, tests, games or model servers. Downloads went to a temporary
  folder outside the repo.
- Verdicts: LANDED (the claim is wrong or misleading and must change), GLANCED (holds in part, or needs a caveat),
  MISSED (survived this attack, which is not proof).

**Bottom line.** "Not as released" for the action predictor survived: no keyboard or mouse input was found anywhere.
Several statements around it did not: a wrong frame count, a false sentence about the reader's scores, a robot-only
claim about the live variant, and a missed measured result that answers section 5.

## Attacks, most severe first

### A1. The video timings are labelled with the wrong model's frame count. LANDED, HIGH

- **Claim:** "Nano, picture to 121 frames of video, 480p | 182 s" and "Nano, the same at 256p | 14 s". Section 8:
  "182 s for 121 frames (NVIDIA) against 119 s for 189 frames (third party) on the same card".
- **Did:** raw files under `github.com/NVIDIA/cosmos/docs/reference/inference_benchmarks/`.
- **Found:** `benchmark_methodology.md`: "Nano and Super primary video workloads use 189 frames at 24 FPS. The
  historical Edge PyTorch and vLLM-Omni video sweep uses 121 frames." The 121 comes from
  `cosmos3-edge-generator.md`. The times 182.14 and 14.08 are correct.
- **Effect:** the disagreement row is partly an artefact: both sources ran 189 frames (steps and software still
  differ). The notes' arithmetic "about 36 s" per second of video should be about 23 s (182 / (189 / 24)), and
  "4 to 5 s of video" is 7.9 s.
- **Fix:** write 189 frames in the W2 table and section 8; correct the notes' W2 paragraph and arithmetic.

### A2. There is a measured world model that helps on unseen games with no reward. LANDED, HIGH

- **Claims:** section 5: "Without a score, no prediction answers that." W6: "Every working case had a reward, the
  rules, or experts to copy. The one with none of them used stand-ins, and shows no result."
- **Did:** searched ARC-AGI-3 and latent-action work; fetched [arXiv 2611.12324](https://arxiv.org/pdf/2611.12324)
  (Onoda and others, "How Many Exposures Does a World Model Need?", v3, 21 December 2026).
- **Found:** a small world model, pretrained on other ARC-AGI-3 games, updated after each move in a game it has not
  seen, "ranks the untried actions by the novelty of their predicted outcomes". "Tab. 3 shows that WARC-Agent triples
  the RHAE of Graph, from 0.17 to 0.52. Frozen WARC raises it only to 0.21". Paired 95% interval for the gain over
  frozen: "+0.31 [0.09, 0.57] in RHAE and of +14.0 [2.0, 29.0] points in level-1 clears". 20 games, 10 seeds.
- **Limits of the counterexample:** turn-based 64 by 64 colour grids; counted in actions, not seconds; time per move
  not reported; absolute scores very low (0 to 100 scale). So section 1's words "used in real time" still hold.
- **Also:** the repo already records StochasticGoose (learns during play which actions change the screen, on unseen
  games) in [the behaviour-based notes](../Behavior-based%20robotics/hybrid_layers_and_learning.md). "Did the screen
  change", "is this a state I have not seen", and "did the body see us back at a start screen"
  ([body.py](../../../gga_agent/body.py), D6 and D14) are all score-free goals a predictor could serve. Section 4's
  "a way to know death" is partly in hand.
- **Fix:** replace the section 5 sentence with: "Without a score a predictor can still serve stand-in goals (a change
  on screen, a screen not seen before, not being sent back to a start screen). One measured gain exists on unseen
  turn-based grid games (arXiv 2611.12324); none in real time on browser games was found, and it is not shown that
  these stand-ins raise this contest's scores." Add the row to W6, narrow W6's answer to "in real time: not found;
  turn-based: yes, measured", and drop "shows no result" as a statement about all cases.

### A3. The reader summary is false in one sentence and partial in another. LANDED, HIGH

- **Claims:** "pointing is the one row where it is ahead of its base" and "by its vendor's own table it is level with
  an 8B Qwen model and reads text slightly worse".
- **Did:** rendered Table 10 (page 51 of the PDF).
- **Found:** the report's own four rows show Nano ahead of Qwen3-VL 8B on three: average 69.6 against 68.9, MVBench
  73.2 against 69.1, pointing 74.8 against 68.6. MVBench also beats the 32B (72.6). "Level" is true only of the
  general group. The other three group averages, Nano / 8B / 32B: Robotics 55.1 / 48.5 / 52.6; Smart Infrastructure
  61.0 / 52.7 / 56.1; Driving 76.0 / 46.4 / 40.7.
- **In the report's favour:** those three groups are physical-world tasks, several of them NVIDIA's own benchmarks
  (VANTAGE, the pointing row, is NVIDIA's). OCRBench-v2 (60.1 against 64.1) and DocVQA (94.2 against 95.6) are worse.
- **Fix:** delete "the one row" sentence. Write: "On the 19 general tests it is level with its 8B base (69.6 against
  68.9) and worse at reading text; it is ahead on video, pointing and the physical-world groups, several of them
  NVIDIA's own tests. None is a game or interface test."

### A4. The live variant does not take only the robot's actions. LANDED, MED

- **Claim:** "20.6 frames a second on that card. It takes that robot's actions and nothing else."
- **Did:** [raw card](https://huggingface.co/nvidia/Cosmos3-Nano-Sim-Bimanual/raw/main/README.md).
- **Found:** "It supports interleaved camera navigation and robot manipulation within a single action sequence in
  both open-loop and closed-loop settings". Inputs: "Image, robot actions, camera trajectories, text". Control "by a
  human-operated joystick" is named. The card has a camera navigation benchmark.
- **Effect:** camera motion, the report's own stand-in for first-person keys, runs on the live distilled model, not
  only as Edge rollouts "on paper" (section 6). Still no keyboard or mouse, nothing on 2D, and 20.6 frames/s in chunks
  is about 0.4 s a chunk (the notes' arithmetic). Fit beside the reader on 32 GB not established.
- **Fix:** "It takes that robot's actions and camera paths, not keys." Update the third row of section 6.

### A5. The reader is set aside without mentioning the job our reader fails: pointing. LANDED, MED

- **Claims:** "Our reader's jobs are reading the score and the controls." Section 6: the reader lacks "Proof on our
  frames that it reads as well".
- **Did:** read D30, D33, D34 in [DECISIONS.md](../../../DECISIONS.md), `scripts/point_test.py`,
  `scripts/time_model.py`, Hugging Face file sizes.
- **Found:** D30, D33 and D34 record that neither `qwen3.5:4b` nor `qwen3.5:27b` passed our pointing bar, so pointing
  is not built. Section 1 and W5 do not say so.
- **Against recommending the test strongly:** D33: "a still larger model is not the next step" (the 27B aims well and
  picks the wrong thing). Nano's reader is an 8B; a pass is unlikely. D34 warns against trying until something passes.
- **What the test would need:**
  - Scripts exist: `scripts/point_test.py`, `read_test.py`, `play_ours.sh`, `model_server.sh`.
  - Interface mismatch: `point_test.py` calls `ask` from `time_model.py`, which posts Ollama's `/api/chat`.
    NVIDIA serves the reasoner through vLLM (OpenAI-style API,
    `--hf-overrides '{"architectures": ["Cosmos3ReasonerForConditionalGeneration"]}'`) or Transformers (Nano
    `Cosmos3OmniForConditionalGeneration`, "loads only the Reasoner tower"). So a small adapter or `--api` option is
    needed. `model_server.sh` installs Ollama only.
  - Sizes: Edge repo 9.2 GB (3.86B parameters in all); Nano repo 35.0 GB (15.75B). A community GGUF of the Nano
    reader is 5.0 GB plus a 1.16 GB vision file
    ([Hob-forge](https://huggingface.co/Hob-forge/Cosmos3-Nano-GGUF); unofficial, 4-bit, not tried; whether Ollama
    loads it is unchecked). A fail at 4-bit would not settle full precision.
  - Memory: alone on the 32 GB card both should fit; Nano reader at BF16 about 16 to 18 GB (estimate, not measured).
  - Pictures: `runs/point_test_4_20261228/` (seeds a to f) is on this machine and would do for a screening look. D30
    asks for new seeds and both sizes before building.
  - Rules: prediction and deciding rule in `experiments/log.md` first; a GPU time window from Owen; download needs his
    yes, as for other downloads.
  - Edge's point grid convention (ours assumes 0 to 1000) is unchecked; its language model is trained from scratch.
- **Fix:** in W5 and section 6 add: "Our 4B and 27B readers both failed our pointing test (D30, D33, D34). Nano's
  pointing score is higher than its base's on NVIDIA's own benchmark. Testing it on our frames is possible for a
  5 to 35 GB download and a small adapter; we expect it to fail." Leave the choice to Owen.

### A6. W1 is marked "measured" where it is inferred. LANDED, LOW

- **Claim:** "Yes, measured, on the 96 GB card beside a 20 GB model."
- **Found:** notes, W1: "Does it fit (my inference from the numbers above; nothing was run)". Nobody measured two
  models on one card.
- **Fix:** "Yes on paper, from measured single-model figures."

### A7. The Genie row contradicts the notes. LANDED, LOW

- **Claim:** "Genie 3 and 4, Matrix-Game, Oasis, GameNGen | Nothing."
- **Found:** notes, W6, Genie 4: "A Gemini planner breaks a given goal into steps and checks frames" [SUMMARY]; Genie 3:
  SIMA "was given goals in words".
- **Fix:** split the row: for the Genie agents, "a goal given in words, checked by a separate model".

### B1. "Nothing shows it understands a 2D game." GLANCED, MED

- **Did:** web search for independent evaluations (GUI, ScreenSpot, Atari, video games); Hugging Face Hub searches;
  read [Mirror](https://arxiv.org/pdf/2610.24177) again.
- **Found:** no evaluation on 2D games or interfaces. But Mirror says two things about the released parts that the
  report leaves out. On the reader it used to caption Minecraft: "the roughly 8B-parameter VLM of Cosmos3-Nano
  (NVIDIA, 2026), which lacks Minecraft-specific domain knowledge". On the picture encoder Cosmos 3 works in: "The VAE
  does not preserve small, high-precision details such as text and the cursor, which matter for computer-use tasks."
- **Fix:** add the second sentence to W4. It is a concrete reason against predicting 2D screens with small text.

### B2. "Minutes for a general video clip" rests on the slowest listed engine. GLANCED, LOW

- **Found:** the same i2v table, RTX PRO 6000, 480p: PyTorch 182.14 s, vLLM-Omni 107.77, TensorRT-LLM 105.03, NIM
  (FP8, container) 46.43. At 256p NIM is 4.90 s.
- **Fix:** "46 to 182 s at 480p depending on software; 5 to 14 s at 256p (189 frames)". The verdict does not change.

### B3. Keyboard world models dismissed unread. GLANCED, LOW

- **Claim:** Matrix-Game 2.0 and 3.0 "are built to draw a world for a player, not to predict a game they have not
  seen. Not looked at further."
- **Found:** Matrix-Game 2.0 takes a first picture (`--img_path`) and asks for "at least 24 GB memory (A100, and H100
  are tested)", so it is not a small share of a 32 GB card. Searches found benchmarks on 3D and first-person scenes,
  none on 2D first frames. Latent-action models ([AdaWorld](https://arxiv.org/abs/2503.18938), which adapts from a few
  action and video pairs; Genie's earlier line) are a second route to "our keys" that the report does not mention; no
  use on unseen 2D browser games was found, and open weights were not checked.
- **Fix:** replace the reason with "takes a first picture and keys; no measurement on 2D games found; 24 GB", and list
  latent actions under section 9 as not examined.

### B4. Kaggle statements. GLANCED, LOW

- **Claim:** "The container route is out on Kaggle" (W1, stated flatly; section 9 says it is from memory).
- **Found:** not checkable here (Kaggle pages need a browser). The 96 GB card is better supported than the notes say:
  [experiments/submitting.md](../../../experiments/submitting.md) lists "GPU RTX Pro 6000" from the notebook itself, so
  the notes' [MEMORY] tag on it can be replaced. A web search summary of the competition page gives RTX Pro 6000,
  9 hours, internet off [SECONDHAND].
- **Fix:** write "(not checked)" after the container sentence.

### D1. The contestant's row is incomplete. GLANCED, LOW

- **Found:** `RRYagan/gga` (branch `master`) README: "Local scores are `null`", as quoted. The survival targets are
  "heuristic proxies (motion/validity/flash/stall)", as the report says. The planner also has a goal term and repeat
  penalties. Its own ADR 0009 (status "Proposed") lists as a failure: "JEPA/LeWM trained on synthetic data" so "latent
  space meaningless" so "CEM can't select actions".
- **Fix:** add the ADR sentence; it is the one outcome the entrant reports about the model.

### D2. "In 42 games the slow layer changed nothing in the score." GLANCED, LOW

- **Found:** D32 is about brain 3, which read the score only; D38 (same day) has brain 4 acting on the reading of the
  controls, not yet compared.
- **Fix:** "Brain 3's slow layer showed no difference in 42 games (D32); brain 4's use of the reading is untested."

## Checks that passed (survived this attack)

| Claim | What was seen |
|---|---|
| 16B "built upon a dense 8B-parameter transformer"; Edge 4B, Super 64B | PDF section 2.5, word for word |
| Release 2026-05-31 | Card: "Hugging Face 05/31/2026" |
| Licence OpenMDW-1.1 | Permission "to deal in the Model Materials without restriction"; keep licence and notices if redistributing (this would apply to weights uploaded as a Kaggle dataset); rights end on suing over patent or copyright; no limits on outputs. Nothing found that blocks a public MIT-licensed entry. The repo's own code stays MIT. Contest rules on the gated guardrail not checked |
| 58 GiB, 31 GiB offloaded | cosmos-framework README, same sentence |
| 36.4 to 44.8 GiB; 9.0 GiB streamed INT8; Edge 7.6 | Unsloth rows (9.0 is at 49 frames) |
| Download about 35 GB, not gated | API: 34.99 GB, `gated: False` |
| 3.7 s robot rollout; Edge 0.3 to 1.1 s; camera 0.3 to 4.4 s for Edge | Benchmark rows 3.74, 0.31, 1.05, 0.69, 4.41 |
| Reader 188 ms for one token, 1.4 s for 100 | 187.59 ms, 1402.12 ms, concurrency 1 |
| 20.6 frames/s on an RTX PRO 6000 | Sim-Bimanual card table |
| Table 10, the four rows | All twelve numbers match the rendered page |
| Action spaces; keyboard and mouse nowhere | Card list matches. No keyboard, mouse, WASD or gamepad input in cards, repo README, cookbook or model list. The only "mouse" hit is the Edge example prompt "mouse arrangement" (the computer object, a robot task). Hub: 13 name searches (game, minecraft, keyboard, wasd, gamepad, doom, csgo, gta, atari, mouse, gui, gaming) returned 0; none of 630 "cosmos3" models listed looked like a game fine-tune by name. One GitHub hit (NVIDIA/cosmos PR 288) is an unrelated Three.js game |
| Base action training 61,300 hours | "8.4M episodes and 61.3K hours" |
| Mirror builds on Cosmos 3, 2,946 hours of Minecraft | "14B-parameter Cosmos3-Nano"; "2,946 hours of videos from the VPT dataset" (2,916 h used after filtering). It reports no score of the unmodified generator on games |
| W6 judges: DIAMOND, Dreamer 4, PlaySmith, Verified World Model | Reward/termination model; task-conditioned reward model from scalar rewards; "Score and terminal signals are supplied equally"; utility on terminal states |
| No recommendation breaks a rule in AGENTS.md | None asks for game names, hidden state or a score in `gga_agent/`, or for a run without a window |

## Summary by severity

| # | Attack | Verdict | Severity |
|---|---|---|---|
| A1 | Nano timings labelled 121 frames; they are 189 | LANDED | HIGH |
| A2 | Measured world model on unseen games without reward exists (turn-based); "no prediction answers that" | LANDED | HIGH |
| A3 | "Pointing is the one row ahead of base" is false; "level with 8B" covers one group of four | LANDED | HIGH |
| A4 | Live variant also takes camera paths | LANDED | MED |
| A5 | Pointing failure of our reader and the cheap test are not mentioned | LANDED | MED |
| B1 | Mirror's remarks on the Nano reader and picture encoder left out | GLANCED | MED |
| A6 | "Yes, measured" is an inference | LANDED | LOW |
| A7 | Genie row "Nothing" contradicts the notes | LANDED | LOW |
| B2 | "Minutes" from the slowest engine | GLANCED | LOW |
| B3 | Keyboard and latent-action world models not examined | GLANCED | LOW |
| B4 | Container claim from memory stated flatly | GLANCED | LOW |
| D1 | gga row omits the entrant's own failure note | GLANCED | LOW |
| D2 | D32 sentence is out of date | GLANCED | LOW |

## Search and fetch log

Fetched (raw): Hugging Face README for Cosmos3-Nano, Edge, Sim-Bimanual, WorldReforge, ThunderWorld, two community
GGUF builds; HF API model listings and searches; `NVIDIA/cosmos` README, COOKBOOK, models.md, five benchmark pages,
methodology, one forward-dynamics and one Transformers skill file; cosmos-framework README; Unsloth page;
openmdw.ai/license/1-1; arXiv PDFs 2606.02800, 2610.24177, 2611.35702, 2607.14169, 2405.12399, 2509.24527,
2611.12324 (2607.26712 abstract through a summary; 2612.13841 fetched, not used); `RRYagan/gga` README, planner,
controller, sampler, training script, ADRs 0003 and 0009, failure analysis; Matrix-Game 2 README; NVIDIA GitHub
issues search and issue 288.

Web searches: Cosmos 3 game keyboard fine-tune; Cosmos 3 GUI, ScreenSpot, Atari, video game evaluations; latent
action models on unseen games; reward-free world model planning on Atari; the Kaggle contest hardware; ARC-AGI-3
frame-change winner; ARC-AGI-3 world model agents; open world models on 2D first frames; DINO-WM, V-JEPA 2-AC,
Plan2Explore on games; AdaWorld and latent actions.

Failures and gaps:

- HF `Cosmos3-Nano/raw/main/LICENSE`: 404 (the licence is a link only). `gga` on branch `main`: 404, found on `master`.
- GitHub issues search rate-limited on the last query (cosmos-framework, "minecraft"). Discussions tabs on GitHub and
  Hugging Face were not read.
- Hub search matches names, not card text.
- The Cosmos Simulation research page was not fetched again; its camera claim was checked through the HF card.
- Kaggle's pages, rules and container policy not read first hand.
- Plan2Explore and DINO-WM: nothing on unseen games found by search; the papers were not re-read.
- No model, script or game was run, so nothing here says how Cosmos 3 behaves.
