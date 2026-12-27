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

## Organisers' site

`site/` holds the pages and raw leaderboard data from [generalistgaming.org](https://generalistgaming.org/),
leaderboard dated 2026-11-21:

- Each game runs 10 minutes and scores from 0 (doing nothing) to 1 (the optimal score in that time).
- This is not Kaggle's scale: there, a human baseline scores 1.
- A human player scores 0.701 here. The best listed model scores 0.332 (GPT-6.2 Astra, medium reasoning).
- The agent gets a short description of each game and keeps its memory from one game to the next.
- Their paper, "Evaluating Real-Time Generalist Gaming Agents Across a Massive Number of Games", was
  listed as "arXiv soon", so it is not here yet.
