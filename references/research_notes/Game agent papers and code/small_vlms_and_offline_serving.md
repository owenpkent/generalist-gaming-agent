# Small open-weight vision-language models and offline serving on Kaggle (researched 2026-12-28)

Reading the tags: [official] = vendor card, docs or competition page; [measured] = third party with stated hardware;
[anecdotal] = blog, repo README or issue without a full method. "(search summary)" means only a search tool's
summary of the page was seen, not the page itself: check before relying on it.

**Read first: the hardware in the brief is out of date.**
- On 2026-12-28 the competition notebook's accelerator list was: None, GPU T4 x2, TPU v5e-8, GPU RTX Pro 6000. No P100. [official, seen first hand] [experiments/submitting.md](../../../experiments/submitting.md)
- RTX Pro 6000 (96 GB) is what public entrants target. [anecdotal] [LeowBrandon repo](https://github.com/LeowBrandon/Generalist-Gaming-Agent)
- Kaggle appears to have retired the P100 on 2026-09-15; current torch builds lack sm_60 kernels. [anecdotal, search summary] [DEV guide](https://dev.to/furkangozukara/free-gpu-for-comfyui-on-kaggle-2026-rules-setup-speeds-3jk4), [docker-python PR 1560](https://github.com/Kaggle/docker-python/pull/1560)
- Limits: startup 15 min or less, 90 s or less per decision, 9 h total, internet off. [official as relayed, search summary] [competition page](https://www.kaggle.com/competitions/generalist-gaming-agent)

## Which models fit in 16 GB and 2 x 16 GB, at what quantisation, and how fast?

### Takeaway
Everything up to about 12B at 4-bit fits easily on one T4 (Qwen3.5 4B/9B and Gemma 4 E4B/12B are the obvious set, all Apache 2.0); 27B needs both T4s at 4-bit. No published seconds-per-screenshot figure on a T4 was found for any 2026 model.

### Cited Findings

#### Model cards, one block each (name, owner, date, licence, sizes, fit)

- **Qwen3.5 0.8B / 2B / 4B / 9B**, Alibaba Qwen, 2026-03-02 (card cites February 2026), Apache 2.0, natively multimodal. [official] [4B card](https://huggingface.co/Qwen/Qwen3.5-4B); date [anecdotal] [Unsloth post](https://x.com/UnslothAI/status/2028463220063871426?lang=en)
  - 4B GGUF: Q4_K_M 2.74 GB, Q8_0 4.48 GB, BF16 8.42 GB, mmproj F16 672 MB. [official file list, third-party conversion] [unsloth 4B](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/tree/main)
  - 9B GGUF: Q4_K_M 5.68 GB, Q6_K 7.46 GB, Q8_0 9.53 GB, BF16 17.9 GB, mmproj F16 918 MB. [same] [unsloth 9B](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/main)
  - Fit: best-documented default. 4B and 9B think by default (turn off); 2B does not. [4B card](https://huggingface.co/Qwen/Qwen3.5-4B), [2B card](https://huggingface.co/Qwen/Qwen3.5-2B)
- **Qwen3.8-27B**, Alibaba, August 2026, Apache 2.0, 27B, vision and video. [official] [card](https://huggingface.co/Qwen/Qwen3.8-27B)
  - Fit: strong computer-use scores; not one T4; 2 x T4 at 4-bit by size (inference), or the RTX Pro 6000. No smaller 3.8 size on the card.
- **Qwen3.8-Flash-Next**, used by one entrant as W4A16 on the RTX Pro 6000 with SGLang (about 220 ms per actor decision, self-reported). Not a T4 candidate as used there. [anecdotal] [repo](https://github.com/LeowBrandon/Generalist-Gaming-Agent)
- **Qwen4-35B-A3B**, Alibaba, early December 2026, first open Qwen4; no official Qwen4 4B/9B/27B yet. [anecdotal, search summary] [betterclaw](https://www.betterclaw.io/blog/qwen-4-vs-qwen-3-8), [neonrev](https://www.neonrev.com/news/qwen-4-9b)
  - Fit: 2 x T4 only, at about Q6 with part of it in host RAM; text speeds measured, no vision timings. [anecdotal] [kaggle-experiments](https://github.com/donpimponnousacondom-afk/kaggle-experiments)
- **Qwen3-VL 2B/4B/8B** (30B-A3B, 32B, 235B also), Alibaba, September 2025, Apache 2.0; qwen3-vl:2b is about 1.9 GB in Ollama. [anecdotal, search summary] [guide](https://www.promptquorum.com/local-llms/run-qwen-vl-locally-2026)
  - Fit: superseded by Qwen3.5 at the same sizes; still the most common base in grounding papers.
- **Qwen2.5-VL 3B/7B**, January 2025; 7B Apache 2.0; 3B is under the Qwen Research License (non-commercial). [anecdotal, search summary] [aiwiki](https://aiwiki.ai/wiki/qwen2_5_vl)
  - Fit: the only family with a T4 per-image timing found (below). Older.
- **Gemma 4 E2B / E4B / 12B / 26B A4B / 31B**, Google DeepMind, 2026 (exact date not on the card), Apache 2.0. Effective parameters: E2B 2.3B (5.1B with embeddings), E4B 4.5B (8B), 12B 11.95B (encoder-free). Selectable image budgets 70/140/280/560/1120 tokens. Pointing listed as a capability. [official] [model card](https://gemma.ai/models/gemma-4/model-card/)
  - E4B official QAT Q4_0: 5.15 GB + mmproj 992 MB. [official] [E4B GGUF](https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf/tree/main)
  - 12B official QAT Q4_0: 6.98 GB + mmproj 175 MB. [official] [12B GGUF](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/tree/main)
  - Fit: fixed token budget gives predictable latency; 12B at 7.2 GB is very practical on one T4.
- **Gemma 3 / PaliGemma 2 (3B/10B/28B)**, Google, Gemma Terms of Use (custom). [anecdotal, search summary] [roboflow](https://roboflow.com/blog/best-small-vision-language-models)
  - Fit: superseded by Gemma 4 (Gemma 3); PaliGemma 2 is a base for fine-tuning more than an instruction follower (inference).
- **MiniCPM-V 4.6 (1.3B)**, OpenBMB, 2026-05-11, Apache 2.0, SigLIP2-400M + Qwen3.5-0.8B; official GGUF; community Q4_K_M with projector about 1.6 GB. [anecdotal, search summary] [rits](https://rits.shanghai.nyu.edu/ai/minicpm-v-4-6-a-1-3b-multimodal-model-built-for-phones/), [GGUF repo](https://huggingface.co/openbmb/MiniCPM-V-4.6-gguf)
  - Fit: CPU candidate.
- **MiniCPM-V 4.7 (1B and 35B-A3B)**, OpenBMB, late 2026 (date not found), reported Apache 2.0, merged in llama.cpp (PR 29416). [anecdotal, search summary] [deploy guide](https://openbmb.cn/docs/en/guides/minicpm-v/minicpm-v-4.7/deploy), [GitHub](https://github.com/OpenBMB/MiniCPM-o)
  - Fit: 1B is a new CPU candidate; verify on the card.
- **LFM2.5-VL 1.6B (and 3B)**, Liquid AI, licence LFM 1.0 (custom; commercial use limited to firms under a revenue cap), 1.6B = LFM2.5-1.2B + SigLIP2 400M, GGUF exists. [official] [card](https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B); cap [anecdotal] [sumus](https://sumus.ai/blog/lfm3)
  - A newer LFM3-VL-2B is reported (LFM Open License 1.0), llama.cpp support status inconsistent. [anecdotal, search summary] [sumus](https://sumus.ai/blog/lfm3)
  - Fit: very fast CPU candidate, weak OCR (OCRBench v2 41.4, official).
- **SmolVLM2 256M/500M/2.2B**, Hugging Face, 2025, Apache 2.0. [anecdotal, search summary] [roboflow](https://roboflow.com/blog/best-small-vision-language-models)
  - Fit: CPU fallback only.
- **InternVL3.5 4B** (and other sizes), OpenGVLab, 2025 (sources disagree on the month), weights Apache 2.0, repo MIT; community GGUF BF16 8.83 GB down to Q2_K 1.80 GB. [anecdotal, search summary] [card](https://huggingface.co/OpenGVLab/InternVL3_5-4B), [bartowski](https://huggingface.co/bartowski/OpenGVLab_InternVL3_5-4B-GGUF)
  - Fit: viable, older.
- **Phi-4-reasoning-vision-15B**, Microsoft, 2026-03-04, MIT, up to 3,600 visual tokens, 16k context. Microsoft recommends vLLM in bf16 (a T4 has no bf16). [official] [card](https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B)
  - Fit: GUI-capable (ScreenSpot v2 88.2) but heavy; 4-bit needed on one T4 (inference).
- **Molmo 3 4B/8B**, Ai2, 2026-12-03, Apache 2.0 (stated research and education use; some training data is non-commercial), pointing head; Ai2 recommends 16 GB for 4B, 24 GB for 8B; reported float32 only, no GGUF. [anecdotal, search summary] [unite.ai](https://unite.ai/ai2-releases-open-weight-molmo-3-for-3d-vision-and-spatial-reasoning), [orcarouter](https://www.orcarouter.ai/blog/molmo-3-vs-minicpm-v-4-7)
  - Fit: the pointing specialist to watch; serving on T4 unproven.
- **Moondream 2** (about 1.9B, Apache 2.0); **Moondream 3 preview** (2025-09, BSL 1.1 with commercial limits). [anecdotal, search summary] [roboflow](https://blog.roboflow.com/local-vision-language-models/)
  - Fit: small, has pointing (from background knowledge, not re-checked); licence favours Moondream 2.
- **Florence-2 0.23B/0.77B**, Microsoft, MIT. [anecdotal, search summary] [roboflow](https://roboflow.com/blog/best-small-vision-language-models)
  - Fit: OCR and detection by task prompts, not free-form action choice (inference).
- **Pixtral 12B**, Mistral, 2024, Apache 2.0. [anecdotal, search summary] [roboflow](https://roboflow.com/blog/best-small-vision-language-models). Fit: superseded.
- **LLaVA-OneVision-2.5 (4B-Instruct)**, EvolvingLMMs-Lab, Apache 2.0. [anecdotal, search summary] [GitHub](https://github.com/EvolvingLMMs-Lab/LLaVA-OneVision-2.5). Fit: no reason to prefer it here.

#### Speeds reported

- One T4, Gemma 4 E2B 4-bit, text only: five CUDA engines 97.8 to 113.5 tok/s single request; vLLM with a drafter 193; llama.cpp drafter gain 1.18x; memory about 12.8 GB (vLLM) vs 2.8 GB (llama.cpp). [measured] [six engines](https://dev.to/gde/six-serving-engines-on-one-tesla-t4-gemma-4-e2b-on-a-turing-gpu-3a6i)
- One T4, vLLM 0.29.0, Gemma 4 E2B, text: QAT 72.3 tok/s vs bf16-checkpoint (run as float16) 40.4; TTFT about 300 ms at 512 tokens, about 7.2 s at 4096 tokens; load 99 s (QAT) vs 157 s. [measured] [QAT article](https://dev.to/gde/gemma-4-on-a-tesla-t4-qat-weights-decode-179x-faster-than-bf16-2fi4). Note the two articles' single-stream rates differ widely (different setups).
- One T4, Transformers (UVLM, Colab, 4-bit available; table does not state precision per row): Qwen2.5-VL-3B 0.73 s/image, 7B 2.17 s/image (single-number answers, 50-token cap, street photos). 3B crashed intermittently on T4 (FP16 overflow, authors' explanation). [measured] [UVLM paper](https://arxiv.org/pdf/2603.13893)
- Not T4, image TTFT for scale: Intel Arc B390, llama.cpp, Qwen3.5-2B at 1024x1024 (1024 image tokens) 983 ms OpenVINO / 2735 ms Vulkan; Gemma 4 E2B (441 tokens) 256 / 1385 ms; decode 42 to 72 tok/s. [measured] [PR 461](https://github.com/ravi9/llama.cpp/pull/461)
- CPU, 4 vCPU Xeon 8573C, VisionPsy2-850M q4_k_m, llama.cpp: 6.3 s per screenshot (494 prompt tokens), 15.8 s with a 1024 image-token floor. [measured] [vlm-cpu-timing](https://github.com/charlie-morrison/vlm-cpu-timing)
- llama.cpp gives the CPU vision projector 4 threads unless set; on a 12-core machine that was about 3x slower than all cores (matters less with 4 cores). [anecdotal] [issue 1409](https://github.com/querymt/querymt/issues/1409)
- This project's own numbers (RTX 5090, not T4): a 4B model about 130 ms at 640 px and 300 ms at 1600 px; a 27B about 0.9 s and 19.5 GB. [measured, local] [PLAN.md](../../../PLAN.md)

### Inferences
- Weight plus projector: Qwen3.5-4B Q4 about 3.4 GB, Q8 about 5.2 GB; 9B Q4 about 6.6 GB, Q8 about 10.5 GB; Gemma 4 E4B about 6.1 GB; 12B about 7.2 GB. All fit one T4 with room for context. 9B BF16 (17.9 GB) does not.
- At roughly 40 to 110 tok/s on a T4 for a 2B-class model, 50 to 200 tokens costs about 0.5 to 5 s of decoding; a 9B will be slower. A short schema-bound answer (50 tokens) should fit "every few seconds" on one T4.
- With two T4s, one GPU per model instance (or vision/strategy split) avoids llama.cpp's sequential layer split.
- On CPU only (4 cores), only the 0.8B to 2B class is plausible, at several seconds to tens of seconds per screenshot, and it competes with the browser and the agent for the same cores.

### Gaps
- No T4 image-encode time, TTFT or end-to-end figure for Qwen3.5, Gemma 4, MiniCPM-V, LFM or InternVL. Must be measured on Kaggle.
- No CPU figure for Qwen3.5 0.8B/2B with images.
- AWQ and bitsandbytes on-disk sizes were not collected. GGUF sizes for Qwen3.5 0.8B/2B, MiniCPM-V, LFM, Gemma 4 E2B were not fetched.
- Parameter counts and release dates for several older families were not verified on their cards.

## Which serving stack is fastest per answer on a T4, and which support a JSON schema?

### Takeaway
For one request at a time on a T4, llama.cpp (llama-server + mmproj) is close to the other engines on decode, uses far less memory and is the simplest to ship offline; vLLM is faster only with drafters or concurrency. llama.cpp, vLLM and Ollama all take a JSON schema, and all have known friction with thinking templates.

### Cited Findings
- Single-request decode on one T4 is within about 16% across five engines (97.8 to 113.5 tok/s; LiteRT-LM 44.6); vLLM leads under load. SGLang needed a patch and its drafter slowed it. [measured] [six engines](https://dev.to/gde/six-serving-engines-on-one-tesla-t4-gemma-4-e2b-on-a-turing-gpu-3a6i)
- **vLLM:** minimum compute capability 7.5 (T4 qualifies); Python 3.11 to 3.14; current prebuilt wheels are CUDA 13.0, and 0.32.0 was the last with CUDA 12.9. [official] [install docs](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/)
  - T4 needs `--dtype float16`; a Gemma 4 attention-tile clamp had to be patched into vLLM 0.29.0, and 7.8 GB of host RAM needed swap to load (Kaggle has more RAM). [measured] [QAT article](https://dev.to/gde/gemma-4-on-a-tesla-t4-qat-weights-decode-179x-faster-than-bf16-2fi4)
  - Structured output via xgrammar (default) or guidance; some schema features unsupported. [official, search summary] [docs](https://docs.vllm.ai/en/latest/features/structured_outputs/)
  - A third-party kit claims a validated dual-T4 Kaggle set-up (cp312, torch 2.10+cu128, vLLM 0.18.1); the page returned 404 when fetched. [anecdotal, search summary] [kaggle-vllm](https://github.com/kaggle-vllm/kaggle-vllm)
- **llama.cpp:** images need a separate mmproj file; `--image-max-tokens` caps tokens for dynamic-resolution models. [official] [CLI README](https://github.com/ggml-org/llama.cpp/blob/master/tools/cli/README.md)
  - Gemma 4 projectors need the image tokens to fit one ubatch (1120 tokens needs ubatch at least 1120). [anecdotal] [note](https://dev.to/someoddcodeguy/a-quick-note-on-gemma-4-image-settings-in-llamacpp-39ng)
  - Two GPUs default to layer split (they work in turn); `--mmproj-device` / `MTMD_BACKEND_DEVICE` picks the projector's device. [official docs plus discussion, search summary] [multi-gpu.md](https://github.com/ggml-org/llama.cpp/blob/master/docs/multi-gpu.md), [discussion 24842](https://github.com/ggml-org/llama.cpp/discussions/24842)
  - JSON schema with Qwen3.5: a template `<think>` tag caused a 400 error with thinking on or off ([issue 21600](https://github.com/ggml-org/llama.cpp/issues/21600)); enum schema failed with an mmproj set-up ([issue 20178](https://github.com/ggml-org/llama.cpp/issues/20178)); `enable_thinking: false` ignored from a preset file but honoured on the command line ([issue 20182](https://github.com/ggml-org/llama.cpp/issues/20182)). [anecdotal, search summary; fix status not checked]
- **llama-cpp-python:** the maintained multimodal route is the JamePeng fork (Qwen35ChatHandler, `mmproj_path`); upstream PyPI is reported to lag. [anecdotal, search summary] [fork](https://github.com/JamePeng/llama-cpp-python), [wrapper README](https://github.com/KLL535/ComfyUI_Simple_Qwen3-VL-gguf)
- **Ollama:** accepts a JSON schema in `format`, including for vision models. [official] [docs](https://docs.ollama.com/capabilities/structured-outputs). For qwen3.5 the schema was ignored with thinking disabled (0.17.6). [anecdotal] [issue 14645](https://github.com/ollama/ollama/issues/14645). Schema field descriptions are not shown to the model. [anecdotal] [makandra](https://makandracards.com/makandra/626409-ollama-structured-input-output)
- **Transformers:** Qwen3.5 card lists SGLang, vLLM, KTransformers and `transformers serve`; thinking off is `chat_template_kwargs: {"enable_thinking": false}`. [official] [card](https://huggingface.co/Qwen/Qwen3.5-4B). bitsandbytes keeps 4-bit weights but computes in 16 or 32 bit, so on a T4 it is float16 or float32. [official, search summary] [HF blog](https://huggingface.co/blog/zh/4bit-transformers-bitsandbytes)
- **OpenVINO (CPU):** an official OpenVINO VLM path exists; the official benchmark page lists Qwen3.5 0.8B and 9B for text input. [official, search summary] [blog](https://huggingface.co/blog/openvino-vlm), [benchmarks](https://docs.openvino.ai/2026/about-openvino/performance-benchmarks/generative-ai-performance.html). OpenVINO 2026.5 lists MiniCPM-V 4.7-1B and LFM3-VL-2B. [anecdotal, search summary] [post](https://www.edge-ai-vision.com/2026/12/openvino-2026-5-more-models-faster-pipelines-better-serving/)

### Inferences
- Start with llama-server on one T4: small footprint, GGUF is one file plus projector, no torch version coupling, and it also runs CPU-only. Test the exact schema plus thinking-off on the exact build before relying on it; keep a tolerant parser.
- vLLM is worth the extra packaging only if batching many games or using drafters; its startup and T4 patches are a risk against the 15-minute limit.

### Gaps
- No head-to-head of stacks with image input on a T4.
- No ONNX Runtime VLM figure was researched in any depth.
- No measured JSON-schema overhead with images on T4.

## What do people report about running these inside Kaggle notebooks with internet off?

### Takeaway
The pattern is: build or download with internet on, save as a Kaggle Dataset or Model, attach, copy binaries to a writable folder, start a local server. No trustworthy offline load-time figure for a VLM on Kaggle T4s was found.

### Cited Findings
- Usual workflow: a helper notebook with internet on downloads wheels and weights; its output is attached to the offline submission notebook; install with pip from the folder. [anecdotal] [Kaggle discussion](https://www.kaggle.com/discussions/getting-started/510689)
- Ollama: an AIMO 3 dataset bundles runtime plus model; the notebook copies the binary from `/kaggle/input` to a writable directory, then starts the server. [anecdotal, search summary] [dataset](https://www.kaggle.com/datasets/ahmedhazemhassan/octomath-ollama-utils)
- llama.cpp: compiling with CUDA on Kaggle takes about 20 minutes per session, so ship a prebuilt binary. [anecdotal, search summary] [llama-server-t4](https://github.com/yuvarajamaniraj/llama-server-t4). Official releases are reported to have no Linux CUDA binary; community builds exist. [anecdotal, search summary; verify] [ai-dock/llama.cpp-cuda](https://github.com/ai-dock/llama.cpp-cuda)
- Public offline llama.cpp demo on T4 x2. [anecdotal] [notebook](https://www.kaggle.com/code/richolson/llama-cpp-offline-demo)
- About 7 minutes from start to first request on Kaggle 2 x T4 for a large model, including download. [anecdotal, search summary] [colab-inference](https://github.com/MinhBe/colab-inference)
- Entrant in this competition: SGLang wheelhouse, model and drafter as three attached datasets; SGLang in an isolated Python 3.12 venv because the base image has Python 3.13; `HF_HUB_OFFLINE`, `TRANSFORMERS_OFFLINE`, `UV_OFFLINE` set; RTX Pro 6000. [anecdotal] [repo](https://github.com/LeowBrandon/Generalist-Gaming-Agent)
- The project's own offline run used Python 3.13.18. [measured, local] [experiments/log.md](../../../experiments/log.md)
- One report of a session stuck about an hour "adding data" for a 13.5 GB dataset. [anecdotal, search summary] [discussion](https://www.kaggle.com/discussions/product-feedback/749141)

### Inferences
- Wheels must match Python 3.13 (or ship a separate interpreter); a static llama-server binary sidesteps this.
- A 3 to 8 GB GGUF should load well inside 15 minutes; do a warm-up request at start so the first real call is not slow.

### Gaps
- No measured load time of a VLM from `/kaggle/input` on T4 x2.
- Whether the scored run draws the games on the same machine as the model (CPU contention) is unknown, as noted in submitting.md.

## How much quality is lost at 4-bit for vision tasks, where measured?

### Takeaway
For OCR, GGUF Q4 is often indistinguishable from BF16 in the few small tests; other 4-bit methods on a 2B model lost a few points on general benchmarks. Nothing rigorous covers Qwen3.5 or Gemma 4 small on screen tasks.

### Cited Findings
- Gemma 4 31B, OCRBench 200 items, GGUF: Q4_K_M 171/200, Q8_0 and BF16 169/200, not significant; batch size confound. [anecdotal] [PR 325](https://github.com/MaxusAI/ollama/pull/325)
- GLM-OCR, 80 images: character accuracy BF16 0.907, Q4_K_M 0.909. [anecdotal] [card](https://huggingface.co/ProtonKicker/glm-ocr-gguf-quantizations)
- Qwen2-VL-2B: RTN, GPTQ, AWQ 4-bit lost about 4 to 5 points of average accuracy vs BF16; OCR less affected. [measured, search summary] [arXiv 2601.22709](https://arxiv.org/pdf/2601.22709)
- 4-bit can shift VLM safety behaviour, differing by language vs vision side (not central here). [measured, search summary] [arXiv 2612.17862](https://arxiv.org/html/2612.17862)

### Inferences
- Prefer QAT Q4_0 (Gemma 4) or Q4_K_M/Q6_K with an F16 projector, then check on the project's own saved frames against Q8.
- Image resolution and token budget will likely matter more than Q4 vs Q8. The project already saw pointing move 30 px between full size and 640 px ([PLAN.md](../../../PLAN.md)).

### Gaps
- No Q4 vs BF16 data for grounding or pointing on any candidate.

## Measured quality on tasks close to ours (reading text, describing a screen, choosing an action, pointing)

### Takeaway
On vendor benchmarks Qwen3.5 is the strongest small family for OCR and GUI grounding; no benchmark covers game screens with these small models, and the project's own tests found 4B and 27B pointing too weak to build on.

### Cited Findings
- [official] Qwen3.5 (non-thinking for 2B/0.8B): OCRBench 0.8B 79.1, 2B 85.4, 4B 85.0, 9B 89.2; ScreenSpot Pro 46.5 / 54.5 / 60.3 / 65.2; RefCOCO 4B 88.1, 9B 89.7; CountBench 96.3 / 97.2. [2B card](https://huggingface.co/Qwen/Qwen3.5-2B), [4B card](https://huggingface.co/Qwen/Qwen3.5-4B)
- [official] Gemma 4 OmniDocBench 1.5 (edit distance, lower is better, so not comparable with Qwen's higher-is-better figures): E2B 0.290, E4B 0.181, 12B 0.164; MMMU Pro 44.2 / 52.6 / 69.1. [card](https://gemma.ai/models/gemma-4/model-card/)
- [official] Phi-4-reasoning-vision-15B: OCRBench 76, ScreenSpot v2 88.2 (Qwen3-VL-8B-Thinking 93.3 in the same table). [card](https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B)
- [measured, preprint] Qwen3-VL-4B ScreenSpot-Pro 56.74. [GroundingPI](https://arxiv.org/pdf/2609.39601)
- [measured, preprint] A Qwen3.5-4B fine-tune for mobile GUI grounding; the base is reported at 93.08 ScreenSpot-v2 overall at 1,280 image tokens and 93.40 at 4,000. [Manina](https://arxiv.org/pdf/2612.00985)
- [anecdotal, vendor blog] BrowserVLM 0.54B: ScreenSpot v2 79.1, Pro 36.4. [BrowserOS](https://www.browseros.com/blog/browservlm/)
- [measured] VisionPsy2-850M on one made-up page on CPU: read all 12 button labels, but its bounding box missed the target and it did not answer "none" for a missing button. [repo](https://github.com/charlie-morrison/vlm-cpu-timing)

### Inferences
- Asking the model to read, describe and pick a named skill is better supported by evidence than asking it for pixel coordinates.
- If pointing is wanted, number candidate objects found by classic vision and ask which number; or test MolmoPoint-style models offline first.

### Gaps
- No game-screen or "choose an action from a screenshot" benchmark for these small models was found.

## Licences: which models may be used in a submission and redistributed as a Kaggle dataset?

### Takeaway
Apache 2.0 or MIT models (Qwen3.5, Qwen3.8-27B, Gemma 4, MiniCPM-V, Phi-4, InternVL3.5 weights, SmolVLM2, Florence-2, Moondream 2) are the clean choice; avoid Qwen2.5-VL-3B, Moondream 3 and LFM unless their terms are read and accepted.

### Cited Findings
- Competition allows freely and publicly available pretrained models; a winning submission and its source must be MIT, with no obligation to relicense incompatible pretrained models or data used. [official as relayed, search summary; read the page before relying] [rules](https://www.kaggle.com/competitions/generalist-gaming-agent/rules)
- Apache 2.0: [Qwen3.5](https://huggingface.co/Qwen/Qwen3.5-4B) [official], [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) [official], [Gemma 4](https://gemma.ai/models/gemma-4/model-card/) [official]. MIT: [Phi-4-reasoning-vision](https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B) [official].
- Gemma Terms (Gemma 3 and, per its own terms list, related older models): redistribution allowed with a copy of the terms, a Notice file, change notices and passed-on use restrictions. [official, search summary] [terms](https://ai.google.dev/gemma/terms)
- LFM 1.0: custom, commercial use restricted. [official card names it] [card](https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B)
- Qwen2.5-VL-3B non-commercial [anecdotal] [aiwiki](https://aiwiki.ai/wiki/qwen2_5_vl); Moondream 3 BSL 1.1 [anecdotal] [roboflow](https://blog.roboflow.com/local-vision-language-models/).

### Inferences
- When uploading Apache or MIT weights as a Kaggle dataset, include the LICENSE and any NOTICE file and label quantised files as modified.
- Attaching an existing Kaggle Models entry, where one exists, avoids redistributing anything.

### Gaps
- Licences of several families come from secondary sources (marked above); check each card for the exact checkpoint chosen.
- Whether the licences of Molmo 3's training data matter for prize eligibility was not determined.

## Suggested first measurement (not a key question; for the report writer)

### Takeaway
Because no T4 image timings exist, the decision needs one short Kaggle run: llama-server on one T4 with Qwen3.5-4B Q4_K_M, Qwen3.5-9B Q4_K_M, Gemma 4 E4B and 12B QAT, on saved frames at two image-token budgets, logging load time, TTFT, total time, schema validity and reading accuracy.

### Cited Findings
- The project already has tools for timing and marking local models (`scripts/time_model.py`, `read_test.py`, `point_test.py`). [AGENTS.md](../../../AGENTS.md)

### Inferences
- The same run on "None" (CPU) with a 0.8B to 2B model settles whether the CPU path is worth keeping.

### Gaps
- Kaggle GPU quota cost of this run was not estimated.
