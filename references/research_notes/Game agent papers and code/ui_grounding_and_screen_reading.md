# UI grounding and screen reading for a screenshot-only game agent (notes of 2026-12-28)

How to read the confidence tags. **[card]** = model card, abstract, repo or project page opened through a
fetch tool that summarises the page. **[2nd]** = secondhand: a search-result summary, an aggregator or a blog.
**[mem]** = from background knowledge, not re-checked today. Nothing below was read in full. "SSPro" =
ScreenSpot-Pro (%), "SSv2" = ScreenSpot-v2 (%). Numbers come from different protocols (zoom, resolution,
thinking mode) and are not strictly comparable. No fetched page contained instructions to the researcher.

## 1. Which open-weight grounding models fit in 16 GB (or CPU), with licence, size and ScreenSpot accuracy?

### Takeaway
Many 2B to 9B open models fit one T4. The best permissive candidates are UI-Venus-1.5-2B (57.7 SSPro, Apache
tag), MAI-UI-2B (57.4, Apache), GUI-Owl-1.5 2B/4B (MIT), Qwen3.5 2B/4B/9B (Apache, 54.5 / 60.3 / 65.2) and
Holo3.1 0.8B/4B/9B (Apache). The 8B to 9B class reaches 61 to 73 SSPro.

### Cited Findings

#### A. GUI grounding models, newest first
- **UI-Venus-2** (inclusionAI/Ant), 2026-08, report arXiv 2609.00028. 9B (base Qwen3.5-9B) and 27B. SSPro 73.0 / 74.1. **Weight licence "pending final confirmation"** on the card, so not usable yet as licensed. Why: best small SSPro found; use temperature 0, reasoning off for pointing. [card] [9B card](https://huggingface.co/inclusionAI/UI-Venus-2-9B), [repo](https://github.com/inclusionAI/UI-Venus), [report](https://arxiv.org/pdf/2609.00028)
- **Manina-4B-HD-1.0** (Henry Yuan), 2026-12-01, arXiv 2612.00985. 4B, Qwen3.5-4B fine-tune, 1,280 visual tokens, single pass. SSv2 94.2 to 94.3, mobile 96.8. "Open research weights"; weight licence not stated (paper CC BY 4.0). Why: low token budget suits latency; mobile-focused. [card] [arXiv](https://arxiv.org/abs/2612.00985), [weights](https://huggingface.co/manina-ai/Manina-4B-HD-1.0)
- **ReadPoint** (Geewook Kim, NAVER), 2026-11-28, arXiv 2611.38866. 0.8B and 2B adapters. Reads coordinate-digit probabilities in one pass: 2.4 to 2.8x faster on Qwen3.5 at equal accuracy, plus a yes/no "can I point precisely" self-check; fine-tuned gains 1.9 to 4.4 points. **CC BY-NC 4.0**; full code "coming soon". Why: speed and a confidence signal on a T4 (its notebook runs on a free T4). [card] [arXiv](https://arxiv.org/abs/2611.38866), [GitHub](https://github.com/naver-ai/ReadPoint)
- **skydive-grounder** (GitHub user a2783187493-boop), 2026-12-22. Inference recipe, not a model: full pass, 0.40x0.40 crop around the point, keep the zoom answer if its logprob is not much worse, retry refusals. UI-Venus-1.5-2B goes 58.8 to 67.68 SSPro (SSv2 93.95); 0.8B Holo-3.1 fine-tune reaches 61.23. Code MIT, bases Apache-2.0. **Self-reported, thresholds tuned on the test split, unreplicated.** At longest side 1920: 2B single 46.8, 0.8B single 40.7, 0.8B with gated zoom 51.8 (about 2.4 s/item, hardware unstated). Why: the side-1920 rows are closest to a 1600x1000 game. [card] [GitHub](https://github.com/a2783187493-boop/skydive-grounder)
- **BrowserVLM** (BrowserOS), 2026-08-17. 0.54B decoder, about 0.94B with vision tower; MolmoPoint-style pointing tokens. SSv2 79.1, SSPro 36.4. **Weights "coming soon", licence not stated.** Why: would be the CPU candidate if released; not usable today on this evidence. [card] [blog](https://www.browseros.com/blog/browservlm/)
- **Holo3.1** (H Company), 2026-06. 0.8B, 4B, 9B, 35B-A3B. Apache-2.0. Grounding numbers only in an image table (not captured). Community quantisations exist. Why: permissive action models at CPU-friendly sizes. [card] [4B card](https://huggingface.co/Hcompany/Holo-3.1-4B), [models page](https://hcompany.ai/research/models)
- **Ferret-UI Lite** (Apple), 2025-09, arXiv 2509.26539. 3B. SSv2 91.6, SSPro 53.3. No released weights or licence found. Why: evidence for 3B ceiling only. [2nd] [arXiv](https://arxiv.org/abs/2509.26539)
- **MolmoPoint-GUI-8B** (Ai2), 2026-03, arXiv 2603.28069. SSPro 61.1, OSWorld-G 70.0; pointing tokens, not text coordinates; needs `trust_remote_code`, transformers 4.57.1. Apache-2.0, "research and educational use", trained partly on non-commercial data. Why: strong fully open pointer for screenshots. [card] [HF](https://huggingface.co/allenai/MolmoPoint-GUI-8B/blob/main/README.md), [arXiv](https://arxiv.org/abs/2603.28069)
- **KV-Ground-4B** (Vocaela), about 2026-03. 4B, Qwen3-VL base. SSPro 63.2, SSv2 94.6 (self-reported). **CC BY-NC-SA 4.0.** Why: best 4B figure seen, but non-commercial and share-alike. [card] [HF](https://huggingface.co/vocaela/KV-Ground-4B-BaseQw3vl)
- **UI-Venus-1.5** (inclusionAI), 2026-02, arXiv 2602.09082. 2B / 8B / 30B-A3B: SSPro 57.7 / 68.4 / 69.6. 2B card: apache-2.0, F16. **Conflict:** project README says "research and educational purposes only". Why: best-evidenced 2B grounder. [card] [2B](https://huggingface.co/inclusionAI/UI-Venus-1.5-2B), [repo](https://github.com/inclusionAI/UI-Venus)
- **GUI-Owl-1.5** (Alibaba mPLUG), 2026-02, arXiv 2602.16855. 2B, 4B, 8B, 32B, Qwen3-VL base. 2B card: MIT, BF16; 4B page tagged MIT. Aggregator: 8B with a serving/zoom method 68.9, 32B 71.0. Single-pass 2B/4B SSPro not captured. Why: permissive, small. [card] [2B](https://huggingface.co/mPLUG/GUI-Owl-1.5-2B-Instruct), [leaderboard 2nd](https://www.sota2.com/research/sota/gui-grounding-on-screenspot-pro)
- **MAI-UI** (Alibaba Tongyi), weights 2025-12-29, arXiv 2512.22047. 2B / 8B: SSPro 57.4 / 65.8; 2B SSv2 92.5. Apache-2.0. Why: permissive 2B with published numbers. [2nd] [2B](https://huggingface.co/Tongyi-MAI/MAI-UI-2B), [blog](https://tongyi-mai.github.io/MAI-UI-blog/), [arXiv](https://arxiv.org/html/2512.22047v1)
- **Other 2026 rows on the aggregator** (licences not checked): Step-GUI-4B 60.0, Holo2-8B 58.9, UI-TARS-1.5-7B 61.6, GTA1-7B 50.1, OpenCUA-7B 50.0, Molmo2-GUI-8B 52.3, InfiGUI-G1-7B 51.9. [2nd] [sota2](https://www.sota2.com/research/sota/gui-grounding-on-screenspot-pro)
- **Holo2** (H Company), 2025-11, 4B/8B/30B-A3B. **Licence conflict:** H Company models page lists Holo2 4B/8B/30B as CC BY-NC 4.0; a search summary of the launch post says 4B and 8B are Apache-2.0. Holo1.5 is listed CC BY-NC 4.0. Check the card. [card] [models page](https://hcompany.ai/research/models)
- **UI-TARS** (Qin et al., ByteDance), 2025-01, arXiv 2501.12326. 2B and 7B; 7B-DPO is Apache-2.0, 8B params BF16; repo Apache-2.0. SSPro: 2B 27.7, 7B 35.7 (1.0); 1.5-7B 61.6; SSv2 2B 84.7, 7B 91.6. Why: has a prompt for actions, not only clicks. [card/2nd] [HF](https://huggingface.co/bytedance-research/UI-TARS-7B-DPO), [GitHub](https://github.com/bytedance/UI-TARS), [comparison](https://www.browseros.com/blog/browservlm/)
- **UGround** (Gou et al., OSU), 2024-10, arXiv 2410.05243. V1-2B: Apache-2.0, SS (v1) 77.7; 7B 86.3. Output `(x, y)` in [0,1000); card shows vLLM `--dtype float16`. SSPro about 16.5 for 7B. Why: simplest pure "describe it, get a point" model; dated. [card] [HF](https://huggingface.co/osunlp/UGround-V1-2B)
- **OS-Atlas** (Wu et al.), 2024-10, arXiv 2410.23218. Base 4B and 7B, Apache-2.0, 0 to 1000 points or boxes; SS 68.0 / 81.0; 7B SSPro 18.9. [card] [HF](https://huggingface.co/OS-Copilot/OS-Atlas-Base-4B), [table](https://huggingface.co/osunlp/UGround-V1-2B)
- **ShowUI-2B** (Lin et al., NUS), 2024-11, arXiv 2411.17465. MIT, Qwen2-VL-2B base, [x, y] in 0 to 1; SS 75.1 but **SSPro 7.7**. Why: shows how old 2B models collapse on high resolution. [card] [HF](https://huggingface.co/showlab/ShowUI-2B)
- **Aria-UI**, 2024-12, arXiv 2412.16256. 25B MoE (3.9B active), Apache-2.0, about 50 GB in BF16 (estimate): does not fit one 16 GB card. SS 81.1. [card] [HF](https://huggingface.co/Aria-UI/Aria-UI-base)
- **CogAgent-9B-20241220** (Hong et al., Tsinghua/Zhipu), paper 2023-12, arXiv 2312.08914. About 14B params, custom "Model License", agent-style output with boxes; SS 47.4 (original). Why: superseded. [card] [HF](https://huggingface.co/zai-org/cogagent-9b-20241220)
- **SeeClick** (Cheng et al.), 2024-01, arXiv 2401.10935. Qwen-VL based, SS 53.4; started the GUI-grounding pretraining line. [card/2nd] [arXiv](https://arxiv.org/pdf/2401.10935)
- **TinyClick** (Pawlowski et al.), 2024-10, arXiv 2410.11871. 0.27B on Florence-2-Base; ScreenSpot 73.8 (arXiv) or 73 (other version); vanilla Florence-2 about 4.6. Weights licence not checked. Why: CPU-sized clicker, proof that fine-tuning a tiny model works. [2nd] [arXiv](https://arxiv.org/html/2410.11871v1)
- **GUI-Actor** (Microsoft), 2025-06, arXiv 2506.03143. 3B/7B coordinate-free grounding; 7B SSPro 44.6. [2nd] [project](https://microsoft.github.io/GUI-Actor/)

#### B. General VLMs with pointing or boxes
- **Qwen3.5** 0.8B/2B/4B/9B (Alibaba), 2026-03-02, Apache-2.0. SSPro 46.5 / 54.5 / 60.3 / 65.2 (0.8B and 2B non-thinking, from a search summary of the card table [2nd]; 4B and 9B [card]). OCRBench 85.0 for 4B. 4B needs recent transformers or vLLM. [card] [4B](https://huggingface.co/Qwen/Qwen3.5-4B), [0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- **Qwen3-VL** 2B/4B/8B, 2025, report arXiv 2511.21631. SSPro 48.5 / 59.5 / about 54.6 (the 4B above 8B ordering is as reported). Official GGUF for 4B (LLM FP16/Q8/Q4, vision FP16/Q8). [2nd] [report](https://arxiv.org/pdf/2511.21631), [GGUF](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF)
- **LFM2.5-VL-3B** (Liquid AI), 2026-08-12. 3B, under 3.3 GB memory, SSv2 80.7 (same card: Qwen3.5-4B 78.5, 2B 66.5, Gemma4 E4B 50.9, E2B 31.1). Boxes [xmin,ymin,xmax,ymax] on 0 to 1000. Licence "lfm1.0" (custom, revenue condition per third parties). GGUF exists. Why: built for CPU/edge; also a 450M sibling. [card] [HF](https://huggingface.co/LiquidAI/LFM2.5-VL-3B)
- **Gemma 4** E2B/E4B/12B/26B-A4B/31B (Google), 2026. Apache-2.0. E4B 4.5B effective (8B with embeddings). `box_2d` = [y1,x1,y2,x2] on a 1000 grid. Why: easy JSON boxes but weak SSv2 at E4B (50.9, Liquid's measurement). [card] [E4B](https://huggingface.co/google/gemma-4-E4B-it), [vision guide](https://gemma.ai/get-started/capabilities/image/)
- **Molmo3** 4B/8B (Ai2), 2026-12 (reported Dec 3). Apache-2.0, research/educational, some NC training data; about 20 GB fp32 download for 4B; pointing head; PixMo-Points2 F1 86.4 / 86.8. **Card says it does not target computer use.** [card] [HF](https://huggingface.co/allenai/Molmo3-4B)
- **MolmoWeb 2** 4B/9B/27B (Ai2), about 2026-12-03, Qwen3.5-based web agents, reported Apache-2.0. Direct card fetch failed (401). Why: newest open web-clicking agents at 4B. [2nd] [news](https://wisevoter.com/world/2026/12/03/ai2-releases-open-molmoweb-2-web-agents), [summary](https://www.jansverre.net/en/molmoweb-2-open-visual-web-agent/)
- **Moondream 3 Preview / 3.1** (9B MoE, 2B active). Preview: Business Source License 1.1 (no third-party hosting service); 3.1: "Moondream License"; one aggregator says Apache (conflict). One comparison page gives ScreenSpot 80.4 for the preview. [2nd] [3.1 card](https://moondream.ai/models/moondream_3-1_9B_A2B)
- **Rex-Omni** (IDEA), 2025-10-15. 3B, detection, pointing, OCR boxes, GUI grounding and pointing; AWQ version. **IDEA License 1.0** plus Qwen research licence. PointerBench average 36.9 (rank among specialists at 3B). Why: one model for both OCR boxes and pointing. [card] [GitHub](https://github.com/IDEA-Research/Rex-Omni)
- **Florence-2** (Xiao et al., Microsoft), 2023-11, arXiv 2311.06242. Sub-1B; MIT [mem]; poor on GUI without fine-tuning (about 4.6 ScreenSpot). [2nd] [arXiv](https://arxiv.org/abs/2311.06242)
- **PaliGemma 2:** no ScreenSpot number found (a PaliGemma, v1, WaveUI fine-tune trails TinyClick by about 10 points). [2nd] [TinyClick](https://arxiv.org/html/2410.11871v1)

#### C. Screen parsers, detectors, OCR
- **OmniParser v2** (Microsoft), paper 2024-08 (arXiv 2408.00203). `icon_detect` YOLOv8 **AGPL-3.0**; `icon_detect_v3` YOLOv9-E **MIT** (2026-07 per a search summary of the README); Florence-2 captioner MIT. 0.6 s/frame A100, 0.8 s RTX 4090. ScreenSpot 73.0. Why: boxes plus OCR give set-of-marks for any VLM; trained on web/phone UI. [card] [HF](https://huggingface.co/microsoft/OmniParser-v2.0), [GitHub](https://github.com/microsoft/omniparser)
- **ScreenParser / ScreenVLM** (IBM Research, ETH Zurich, Microsoft), 2026-02/05, arXiv 2602.14276. ScreenParser: YOLO11-L at 1280 px, 55 classes, card says Apache-2.0 (YOLO11 training code from Ultralytics is AGPL [mem]: check). ScreenVLM: 316M, PageIoU 0.606 vs 0.294 for Qwen3-VL-8B. Web screenshots only. [card] [detector](https://huggingface.co/docling-project/ScreenParser), [VLM](https://huggingface.co/docling-project/ScreenVLM), [arXiv](https://arxiv.org/html/2602.14276v2)
- **PP-OCRv6** (Baidu PaddlePaddle), 2026-06, arXiv 2606.13108. Tiny 1.5M / small 7.7M / medium 34.5M params end to end. Detection Hmean 80.6 / 84.1 / 86.2; recognition 73.5 / 81.3 / 83.2 (in-house benchmark; Qwen3-VL-235B 74.9). CPU (Xeon, OpenVINO) 0.20 / 0.59 / 1.40 s per image. Apache-2.0 per a third-party guide. Why: cheap CPU reader of "Press W" with boxes to click. [card] [arXiv](https://arxiv.org/html/2606.13108), [guide 2nd](https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/paddleocr-text-detection-video)
- **RapidOCR** (RapidAI). Apache-2.0 code and converted ONNX models, `pip install rapidocr onnxruntime`, CPU. Why: runs PaddleOCR models without the Paddle stack. [card] [GitHub](https://github.com/RapidAI/RapidOCR)
- **OCRia-nano-1**, 2026-11, arXiv 2611.38018, 8.1M params, CPU document parsing; not examined. [2nd] [arXiv](https://arxiv.org/pdf/2611.38018)

### Inferences
- Download size is rarely shown. Estimate: BF16/F16 weights are about 2 bytes per parameter (2B about 4 to 5 GB, 4B about 8 to 10 GB, 9B about 18 to 20 GB). So 9B models do **not** fit one 16 GB T4 in half precision with vision activations; they need 8-bit/4-bit, or a split over two T4s. 4B and below fit comfortably.
- T4 has no native bfloat16 [mem]; load in float16. A vLLM forum answer says Qwen3.5's attention kernel accepts only fp16/bf16 ([forum](https://discuss.vllm.ai/t/float32-qwen3-5-4b-load/2858), [2nd]). P100 is older still and recent torch/vLLM builds may not support it [mem]: test it before planning around it.
- Practical shortlist: (a) PP-OCRv6 small via ONNX on CPU for all visible text; (b) a 2B to 4B grounder (UI-Venus-1.5-2B, MAI-UI-2B, GUI-Owl-1.5-4B or Qwen3.5-4B) for non-text targets; (c) crop-and-reask when unsure.

### Gaps
- Single-pass SSPro for GUI-Owl-1.5 2B/4B, any grounding figure for Holo3.1, and MolmoWeb 2 grounding figures were not captured.
- No measured T4, P100 or CPU latency for any grounding model. One CPU data point: Qwen3-VL-2B GGUF, median 33.8 s per question, 2.8 GB peak, small personal test ([PR, 2nd](https://github.com/Villelita/Kira-AI-Assistant/pull/12)).
- Licences of several aggregator-only rows not checked. Kaggle contest rules on model licences were out of scope.

## 2. How accurate are small general VLMs (under about 10B) at pointing, and which prompting or output format works best?

### Takeaway
Current small Qwens are far better than 2024 models (46 to 65 SSPro) but depend on using each family's native coordinate frame. Zoom-and-reask and set-of-marks give the largest gains without training; a small LoRA on pointing data gives large gains with training.

### Cited Findings
- Format per family: Qwen (3.5) emits JSON with `point_2d`; Qwen3-VL/Qwen3.8 style is 0 to 1000 [2nd/card] ([Hindsbo](https://arxiv.org/html/2612.06627), [PointerBench](https://arxiv.org/html/2610.31274)). UGround, OS-Atlas, Aria-UI, LFM2.5: 0 to 1000. ShowUI: 0 to 1. Gemma 4: `box_2d` [y1,x1,y2,x2] on 1000, prompt such as "detect person and cat", "output only ```json" ([guide](https://gemma.ai/get-started/capabilities/image/)). Molmo3, MolmoPoint, BrowserVLM: special pointing tokens. Rex-Omni: [x0,y0].
- **Wrong frame destroys scores:** on PointerBench, Gemini 3.7 Flash went 3.1% to 78.1% and Qwen3.8 Max 2.8% to 55.4% when 0 to 1000 outputs were converted; Qwen3.5-9B's official 1.6% is in that frontier table. [card] [PointerBench, Sacco et al., 2026-10, arXiv 2610.31274](https://arxiv.org/html/2610.31274)
- PointerBench specialists at 1024x768, native prompts (average of Sheets/Text/Pro): UI-Venus-2-9B 54.5, MAI-UI-8B 51.3, Qwen3-VL-8B-Instruct 42.9, UI-TARS-1.5-7B 40.6, Jedi-3B 37.1, Rex-Omni-3B 36.9, MAI-UI-2B 35.8, UGround-2B 27.2. Text targets (carets, characters) top out at 34.0 for specialists. [card] [same](https://arxiv.org/html/2610.31274)
- **Low-Cost Post-Training for Faster Pointing** (Hindsbo, Lei et al., Armada), 2026-12-03, arXiv 2612.06627. Released Qwen3.5-2B / 9B score 57.2 / 74.4 on PointArena (natural images, not GUI). A LoRA on about 50k points gives 71.0 / 80.2 with JSON. Two coordinate tokens cut per-point time from 64.5 to 4.8 ms (2B, H100). Asking for a bare list does not stop labels. Pointing-only training wipes other skills unless "self-replay" data is added. [card] [arXiv](https://arxiv.org/html/2612.06627)
- **Zoom/crop:** skydive: 58.8 to 66.0 SSPro zoom-only and 67.7 with arbitration (2B); zoom did not help on SSv2 ([repo](https://github.com/a2783187493-boop/skydive-grounder)). **GUI-Lens** (2026-08, arXiv 2608.03270) coarse-to-fine cropping: +10.3 points at 1.27x latency (GPT-5.5, 300 SSPro items); small models not reported in the part read ([arXiv](https://arxiv.org/html/2608.03270)). **MolmoPoint** 64-crop test-time scaling adds only 60.2 to 61.1 ([sota2](https://www.sota2.com/research/sota/gui-grounding-on-screenspot-pro)).
- **Set-of-marks:** GUI-Primitives (2026-08, arXiv 2608.21832): marks recover 35 to 57 points (GPT-5 30 to 87); chain-of-thought and steering no significant gain. [2nd] [arXiv](https://arxiv.org/pdf/2608.21832v1). GPTNT (a game task, arXiv 2606.28514): GPT 80.4 with marks vs 4.5 with coordinates; Gemini 83.9 vs 68.6. [2nd] [arXiv](https://arxiv.org/pdf/2606.28514). Critique: marks cannot select a target the detector missed (GUI-Lens). The original method is Set-of-Mark prompting (Yang et al., 2023, arXiv 2310.11441) [mem].
- **NodeSnap** (Testi, Favarelli, De Crescenzo), 2026-12-16, arXiv 2612.32392, CC BY 4.0: snap a small model's point to candidate elements with a 6.5M head (Holo1.5-3B, Qwen2.5-VL-3B): +14.2 / 6.8 / 8.0 points element accuracy. Needs a DOM, so only the "snap point to detected box" idea transfers to canvas games. [card] [arXiv](https://arxiv.org/abs/2612.32392)
- **Refusal and clickability:** ClickWise (Park et al., 2026-12-07, arXiv 2612.11116): GUI-specialised models refuse at most 2% of blocked or disabled targets; asking the model to judge its own click ("Ground-then-Judge") raises the combined score 56.1 to 75.7. [card] [arXiv](https://arxiv.org/abs/2612.11116)
- **Hidden targets:** IGG (Kim, Son, Oh, 2026-10-23, arXiv 2610.32536, reported EMNLP 2026): best open VLM 31.6% vs GPT-5.5 79.4, humans 94.6; failure is in performing the reveal (scroll, hover, wait), not in recognising. [card] [arXiv](https://arxiv.org/abs/2610.32536)
- **Text elements** (VenusBench-GD, 2025-12, arXiv 2512.16501): find-by-visible-text accuracy Qwen3-VL-8B 73.5, 4B 69.8, UI-Venus-Ground-7B 64.3, GTA1-7B 63.7, Holo1.5-7B 63.0, OpenCUA-7B 62.2. [card] [arXiv](https://arxiv.org/html/2512.16501)
- **Quantisation:** a draft llama.cpp issue on Qwen3-VL reports transformers 31/58 vs GGUF bf16 24, Q8 23, Q4 19, blaming noisy vision embeddings more than quantisation; higher input resolution partly compensates. [2nd] [issue 29251](https://github.com/ggml-org/llama.cpp/issues/29251). GHOST-Q (arXiv 2609.29999) studies grounding loss under INT8/NF4; not examined.

### Inferences
- For 1600x1000 input, ask for one point in the model's native frame, feed near-native resolution, decode greedily, and convert by width/height. Verify the frame for each model on a screenshot with known targets before judging accuracy.
- For instructions and labelled menu buttons, OCR boxes plus string matching is likely more reliable and far cheaper than pointing; the VLM is needed for unlabelled icons and game objects.
- For moving game objects a VLM at seconds per call is too slow; use it to name what to track, then track with pixel methods.
- A LoRA trained on rendered game screens (buttons drawn on canvas, with known coordinates) is a plausible, cheap improvement given the Hindsbo result.

### Gaps
- No study found comparing marks against coordinates specifically for sub-10B models.
- No pointing-accuracy measurement on moving or game objects for any small model.

## 3. Does desktop/web grounding carry over to game screens? Measured evidence?

### Takeaway
No game-specific grounding benchmark and no desktop-to-game transfer study was found. The indirect evidence is mixed: a specialised grounder rarely misclicks in one puzzle game, while VLMs do poorly on complex game UI.

### Cited Findings
- **VLATIM** point-and-click puzzle game (2026-05, arXiv 2605.11223): UI-TARS-1.5-7B "rarely misclicks"; numeric grounding-stage scores Qwen3-VL-235B 28.5, Qwen2.5-VL-7B 25.5, UI-TARS-1.5-7B 18.9 (UI-TARS emits points, so box IoU could not score it; do not read 18.9 as click accuracy). Planning was the bigger failure. [card] [arXiv](https://arxiv.org/html/2605.11223)
- **VideoGameQA-Bench** (Taesiri et al., 2025-05, arXiv 2505.15952): UI unit testing best 53.0 visual / 40.0 UI (Gemini-2.5-Pro); open models 24B and up score 12 to 27 on the UI task; progress bars, minimaps and large tables are hard. [card] [arXiv](https://arxiv.org/html/2505.15952)
- **VideoGameBench** (Zhang et al., 2025-05, arXiv 2505.18134) click mini-task: Claude 3.7 Sonnet and Gemini 2.5 Pro 100%, GPT-4o 30%, Gemini 2.0 Flash 0%; dragging hard for nearly all. [2nd] [arXiv](https://arxiv.org/html/2505.18134v3), [code](https://github.com/alexzhang13/videogamebench)
- **GameVerse** (2026-03, arXiv 2603.06656): only models with strong localisation (e.g. Qwen3-VL-32B) could click a game's start button; all failed on in-scene evidence objects. [2nd] [arXiv](https://arxiv.org/pdf/2603.06656)
- **HunyuanOCR** report (Tencent, 2025-11, arXiv 2511.19575) includes a game-screenshot OCR category (its own score 73.5) and claims end-to-end VLMs beat pipelines; vendor benchmark. [2nd] [arXiv](https://arxiv.org/pdf/2511.19575)
- **OCR under degradation:** Hawkeye (arXiv 2610.41254): classic OCR competitive with VLMs on sharp frames, degrades much faster on blurred ones. [2nd] [arXiv](https://arxiv.org/pdf/2610.41254). Video OCR study (arXiv 2502.06445): VLMs often beat EasyOCR/RapidOCR, both sensitive to stylised or occluded text. [2nd] [arXiv](https://arxiv.org/abs/2502.06445)
- Related game-agent benchmarks, not grounding measures: OmniGameArena (arXiv 2606.09826), StarBench (arXiv 2510.18483). [2nd] [OmniGameArena](https://arxiv.org/pdf/2606.09826)

### Inferences
- Large centred menu buttons with words ("PLAY", "START") are probably the easy case: OCR or any recent grounder. Risk concentrates in stylised or animated fonts, icon-only buttons and in-scene objects.
- The team should measure this itself: a few dozen labelled screenshots from games with known element positions, scored as click-inside-box for OCR alone, OCR plus 2B grounder, and 4B VLM. This is cheaper and more reliable than any published number.

### Gaps
- No ScreenSpot-like test on canvas or HTML5 game UI, no measurement of PP-OCRv6 on game fonts, and no result on reading "Swipe left to start" style prompts.

## 4. Which have code and weights usable offline, and what are the licence limits?

### Takeaway
Offline use is possible for every downloadable model here; the limits are licences. Cleanest: MIT/Apache-2.0 (MAI-UI, GUI-Owl-1.5, Qwen3.5, Holo3.1, Gemma 4, UGround, OS-Atlas, ShowUI, PP-OCR/RapidOCR, OmniParser v3 detector plus captioner).

### Cited Findings
- **Permissive:** MIT: GUI-Owl-1.5 ([2B](https://huggingface.co/mPLUG/GUI-Owl-1.5-2B-Instruct)), ShowUI ([card](https://huggingface.co/showlab/ShowUI-2B)), OmniParser `icon_detect_v3` and `icon_caption` ([card](https://huggingface.co/microsoft/OmniParser-v2.0)). Apache-2.0: MAI-UI ([2B](https://huggingface.co/Tongyi-MAI/MAI-UI-2B)), Qwen3.5 ([4B](https://huggingface.co/Qwen/Qwen3.5-4B)), Holo3.1 ([4B](https://huggingface.co/Hcompany/Holo-3.1-4B)), Gemma 4 ([E4B](https://huggingface.co/google/gemma-4-E4B-it)), UGround ([2B](https://huggingface.co/osunlp/UGround-V1-2B)), OS-Atlas ([4B](https://huggingface.co/OS-Copilot/OS-Atlas-Base-4B)), RapidOCR ([repo](https://github.com/RapidAI/RapidOCR)).
- **Unclear or conflicting:** UI-Venus-1.5 (Apache tag vs "research and educational only" README), UI-Venus-2 (weights licence pending) ([repo](https://github.com/inclusionAI/UI-Venus), [2-9B](https://huggingface.co/inclusionAI/UI-Venus-2-9B)); Holo2 (see section 1); Manina (not stated); Moondream 3.1.
- **Research-flavoured Apache:** Molmo3, MolmoPoint-GUI: Apache-2.0 but "research and educational use" guidance and non-commercial training data ([Molmo3](https://huggingface.co/allenai/Molmo3-4B), [MolmoPoint](https://huggingface.co/allenai/MolmoPoint-GUI-8B/blob/main/README.md)).
- **Restricted:** CC BY-NC(-SA): ReadPoint, KV-Ground, Holo1.5 (and Holo2 per H Company's page). AGPL-3.0: OmniParser `icon_detect`. Custom: LFM open licence, IDEA License 1.0 (Rex-Omni), CogAgent Model License, Moondream BSL. Research-only: Holo4 27B.
- **No weights found or not yet released:** BrowserVLM, Ferret-UI Lite.

### Inferences
- A public repo and a contest entry favour sticking to the MIT/Apache list; non-commercial and AGPL items are safest used only as offline comparisons.
- Offline loading needs weights attached as a Kaggle dataset/model and libraries pinned to what each card requires (e.g. MolmoPoint: transformers 4.57.1 with remote code; Qwen3.5: very recent transformers/vLLM).

### Gaps
- LICENSE files themselves were not opened; tags and summaries only. Gemma 4 and LFM terms should be read before use.
- MAI-UI, MolmoWeb 2 and UI-TARS-1.5 cards could not all be fetched directly (HTTP 401 on guessed addresses).

### Reference items not covered above
- **ScreenSpot-Pro** (Li et al.), 2025-04, arXiv 2504.07981: 1,581 instructions, 23 professional desktop applications, high resolution. The main yardstick here. [2nd] [arXiv](https://arxiv.org/abs/2504.07981), [board](https://gui-agent.github.io/grounding-leaderboard/)
- **Ferret-UI** (You et al., Apple), 2024-04, arXiv 2404.05719; **Ferret-UI 2**, arXiv 2410.18967 (ScreenSpot 54.0). [2nd] [arXiv](https://arxiv.org/abs/2404.05719v1)
- **Phi-Ground**, 2025-07, arXiv 2507.23779; **GroundGUI**, arXiv 2610.19100 (586K-screenshot dataset); **UI-E2I-Synth**, arXiv 2504.11257 (training data recipes, relevant if fine-tuning). Not examined beyond search summaries. [2nd] [Phi-Ground](https://arxiv.org/pdf/2507.23779), [GroundGUI](https://arxiv.org/pdf/2610.19100), [UI-E2I-Synth](https://arxiv.org/pdf/2504.11257)
