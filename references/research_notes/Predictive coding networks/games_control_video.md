# PCNs and active inference used to act: games, control, video prediction

Researched 2026-12-28 by web search and page fetches. Theme only: scaling, cost, libraries and test-time learning are covered by others.

How sure:
- **read (text)**: I saw the paper's own words.
- **read**: I fetched the page, but saw it through the fetch tool's summary of it. Check the numbers before quoting them outside.
- **abstract only**: only the abstract or listing.
- **secondhand**: search snippet, review aggregator or vendor claim. Not opened.
- **my judgment**: my own inference or arithmetic, not a source.

## Short answer

- I found no predictive coding network (local learning, energy-based) that learned a video game from pixels. (my judgment from the searches below; a search cannot prove absence)
- Active inference agents have acted from pixels, mostly on small or custom tasks. The ones closest to games are not PCNs.
- For our main use (which thing do I control, what is surprising, has the game ended) nothing I found needs a PCN.

## 1. Agents that played games or controlled things

| Work | Is it a PCN? | From pixels? | Task | Experience | Result |
|---|---|---|---|---|---|
| ANGC (Ororbia, Mali, AAAI 2022) | yes (neural generative coding) | no, state vectors | cartpole, mountain car, lunar lander, robot arm | 1,000 episodes, 10 trials | competitive with or better than DQN, ICM, RND (curves only) |
| ActPC (Ororbia, Mali 2022) | yes | not stated in abstract | simulated robot arm: lifting, pick and place | not seen | matches or beats several backprop RL methods |
| Active predictive coding (Rao et al.) | hypernetworks plus RL, not a local-rule PCN as far as the abstract says | images for vision tasks | MNIST-type sets and a planning problem, no video game | not seen | n/a |
| Van der Himst, Lanillos 2020 | no, deep active inference | yes (POMDP version) | CartPole | 5,000 episodes x 10 trials | comparable to DQN |
| Car Racing dAIF (2021) | no | yes | Car Racing | up to 1,000 episodes x 1,000 steps, plus 10,000 human steps for the VAE | 494 +/- 241 vs DQN 515 +/- 162 |
| Fountas et al. 2020 | no | yes | dSprites, Animal-AI | 2M learning iterations | better than DQN and A2C, comparable to PPO2 |
| Friston et al. 2024, renormalising models | no, discrete state space | yes | home-made Pong and Breakout | 1,024 and 2,048 selected frames out of random play (21,280 for Pong) | Pong: never misses; Breakout: misses sometimes |
| AXIOM 2025 | no, mixture models | yes | 10 Gameworld games | 10,000 steps | matches or beats BBF and DreamerV3 on most (see 4) |

- ANGC: tested on low-dimensional observations; pixels named as future work. https://ar5iv.labs.arxiv.org/html/2107.07046 (read). Code covers mountain car: https://www.github.com/ago109/active-neural-generative-coding (secondhand)
- ActPC: https://arxiv.org/abs/2209.09174 (abstract only)
- Active predictive coding: https://arxiv.org/abs/2210.13461 (abstract only). I saw no game or navigation experiment.
- Van der Himst and Lanillos: https://arxiv.org/html/2009.03622 (read)
- Car Racing: https://arxiv.org/html/2109.04155 (read). Both fall well short of the 900 that counts as solved.
- Fountas: https://arxiv.org/pdf/2006.04176 (read (text), section 4.4). Authors say the comparison is an illustration, not a thorough benchmark. Training the Animal-AI agent took hours to days on a GTX 1660 Super.
- Friston et al.: https://arxiv.org/abs/2407.20292 (read (text), game section). Important catch: **reward was used to pick the training frames** (only stretches ending in a hit, with no misses). The ball and paddle live on a 12x9 grid of 32x32 blocks. No DQN or PPO comparison in that section. Needs a score signal and a tiny, clean world.
- Tschantz et al., "Reinforcement learning through active inference": https://arxiv.org/abs/2002.12636 (abstract only; environments not named there). "Scaling active inference": https://arxiv.org/abs/1911.10601 (abstract only). Neither abstract mentions games.
- Çatal et al., deep active inference: https://arxiv.org/abs/2001.11841 (abstract only; tasks not named in what I saw)
- pymdp is for discrete state spaces (POMDPs), so it does not read pixels by itself: https://arxiv.org/abs/2201.03904 (abstract only). I did not check RxInfer.
- Atari, Doom, MiniGrid: I found no active inference or PCN agent with a head-to-head against DQN, PPO or Dreamer on any of them. (my judgment from searches)
- A PCN version of DQN on Atari: searched, found none.

## 2. Video and next-frame prediction

- PredNet (Lotter, Kreiman, Cox 2016/2017): predicts next frames of rendered objects and car camera video. https://arxiv.org/abs/1605.08104 (abstract only). Trained with backprop (my judgment), so "predictive coding" here means the wiring, not the learning rule.
- Critique (Rane et al. 2019): PredNet copies the previous frame when motion cues are absent, and extrapolation falls to copy-last-frame after about two steps. Tested sizes 32x48 to 128x192. Moving MNIST MAE: copy 8e-05, PredNet 7.6e-05. It does not fully follow predictive coding principles. https://arxiv.org/html/1906.11902 (read)
- For games this matters: menus, waiting screens and static backgrounds are exactly the low-motion case. (my judgment)
- PreCNet (2020): predictive-coding-inspired video predictor, state of the art on a car-camera benchmark at the time; better with 2M BDD100k training images. https://arxiv.org/abs/2004.14878 (abstract only)
- Temporal predictive coding (Millidge, Tang, Osanlouy, Harper, Bogacz, PLOS Comp Bio 2024): local-rule networks reach accuracy similar to a Kalman filter (without tracking posterior variance), and learn motion-sensitive filters from natural movies. https://www.bndu.ox.ac.uk/papers/predictive-coding-networks-temporal-prediction (secondhand). Full page was behind a browser check, so resolution and training size are **not established**.
- Dynamic predictive coding (Jiang, Rao 2024): two-level model trained on natural video, studied as a model of cortex. https://pmc.ncbi.nlm.nih.gov/articles/PMC10880975 (secondhand; page blocked). Resolution and training size not established.
- Temporal PC with real-time recurrent learning (Potter, Rhodes 2026): matches backprop through time on language, translation and drone tasks. No video experiment in the abstract. https://arxiv.org/abs/2602.18131 (abstract only)
- Predictive Brain Networks (2026): hierarchical recurrent local-rule model with next-frame prediction, aimed at brain alignment. https://arxiv.org/abs/2610.37327 (abstract only)
- A personal project claims live webcam next-frame prediction with a predictive coding hierarchy learning online: https://github.com/froid1911/cortical-mirror (secondhand; no speed figures seen)
- For comparison, backprop action-conditional prediction on Atari (Oh et al. 2015) gave usable predictions about 100 steps ahead in some games, trained offline. https://arxiv.org/abs/1507.08750 (abstract only)
- Not found: any local-rule PCN used online to predict game frames, or any real-time speed figure for one.

## 3. Prediction error as a signal

### What I control

- Bellemare, Veness, Bowling 2012 (contingency awareness, 51 Atari games, 46 held out). No PCN. Logistic regression predicts whether each pixel changes colour under each action; a pixel is "contingent" if the answer differs between actions. https://cdn.aaai.org/ojs/8321/8321-13-11849-1-2-20201228.pdf (read (text))
  - Data: a 2 minute human trajectory per game plus random continuations; change models learned from 2,000,000 samples, then predictors from 200,000. So **not** a few-thousand-frame result.
  - Table 1 means, offline (using save/load of the emulator) vs online: accuracy 0.969 vs 0.919, precision 0.396 vs 0.217, recall 0.573 vs 0.356. Minimum precision and recall across games are near 0.
  - Offline version "correctly identified" the region around the avatar in all games with avatars; one threshold did not suit all games for the online one.
- Choi et al. 2019 (attentive inverse dynamics, small backprop model). Predicts the action from two frames; attention lands on the agent, on average 1 to 2 cells off on a 9x9 grid. Trained over millions of environment steps; no frame count for convergence is given. https://ar5iv.labs.arxiv.org/html/1811.01483 (read)
- Zhong et al. 2020: action-conditioned video prediction separates the controlled object; helps Double DQN on Atari. https://arxiv.org/abs/2002.09136 (abstract only). It also notes that action-related pixel changes are not always the controlled object. (secondhand)
- Oh et al. 2015 says Atari frames mix directly and indirectly controlled objects. https://arxiv.org/abs/1507.08750 (abstract only)
- StochasticGoose (ARC-AGI-3 preview, 1st): small CNN learns online which actions will change the frame. https://arcprize.org/blog/arc-agi-3-preview-30-day-learnings (read). Turn-based grid games, not real time; 255,964 actions over the run (secondhand).
- My judgment: within a few thousand frames, the thing known to be cheap and reliable is an intervention: press a key, difference the frames, compare with what moves when nothing is pressed, repeat a few times. That is what the current agent does. I found no paper showing a PCN, or a freshly trained network, beating it at that budget. It fails under scrolling cameras and busy backgrounds, where a model of "what moves anyway" would help, and a small backprop model or block-wise motion estimate can supply that.

### Novelty and curiosity

- ICM: features learned by predicting the action (inverse dynamics), 42x42 grey input. With 40% of the view replaced by white noise it still solved the sparse VizDoom task, while pixel-prediction curiosity suffered badly. https://ar5iv.labs.arxiv.org/html/1705.05363 (read)
- Burda et al. 2018, 54 environments: random features often did as well as learned ones; inverse dynamics features transferred better. A TV that changes channel on the agent's action drastically slows learning. https://ar5iv.labs.arxiv.org/html/1808.04355 (read)
- Note: a TV the agent can trigger also defeats inverse-dynamics features.
- RND: prediction error against a fixed random network, strong on Montezuma's Revenge. https://arxiv.org/abs/1810.12894 (abstract only). These are large-budget RL results, not few-thousand-frame ones.

### Has the game ended

- I found no paper that detects game over from prediction error, with or without a PCN, without reward or a done signal. (searched once or twice; not exhaustive)
- Related: a 2025 Minecraft paper segments videos by prediction error of a pretrained action model. https://arxiv.org/html/2503.10684v2 (secondhand). Not a game-over detector, and needs pretraining.
- VideoGameBench ends runs when the screen stays identical for over 100 steps: https://arxiv.org/pdf/2505.18134 (secondhand).
- My judgment: a surprise spike cannot tell game over from a level change, explosion, pause or menu. Better cues need no network: screen stops responding to keys, a large sudden change followed by stillness, return to a screen seen at the start, and the local vision model reading the words.

### Which need a PCN

None of the three. Frame differencing covers "did my key do something". A small backprop model covers "predict what changes without me". A PCN would be a third way to train that small model, with no result I found showing it does better here. (my judgment)

### CPC note

CURL, ATC and similar are contrastive representation learning for RL, a different thing from predictive coding networks. Not researched.

## 4. AXIOM in detail

AXIOM is active inference with **mixture models** (slot, identity, recurrent and transition mixtures), with variational updates and no gradients. It is **not** a predictive coding network. Paper: https://arxiv.org/abs/2505.24784 (only v1 listed, 30 May 2025, no venue listed) (read). Text: https://arxiv.org/html/2505.24784v1

- Input: full 210x160 RGB, one token per pixel (colour plus position), grouped into up to 32 slots by a Gaussian mixture. BBF and DreamerV3 got 84x84 and 96x96. (read)
- Game types: single-colour simple shapes, one controllable player, objects on smooth paths, sparse interactions; 2 to 5 discrete actions. The authors made the games, with those priors in mind. (read)
- **Uses the reward.** Reward is part of the recurrent mixture model and planning maximises predicted reward plus information gain; model reduction merges clusters by their effect on predicted reward. (read (text)) We give the agent no score, so the utility half has nothing to work with. (my judgment)
- Learning: 10,000 steps, 10 seeds. (read) At 5 decisions per second that is 2,000 s, about 33 minutes, several times our few minutes. (my judgment)
- Compute per step on one A100: model update 18 +/- 3 ms; planning 252 to 534 ms for 64 to 512 rollouts. (read) As published it does not fit a 200 ms decision; fewer rollouts would cost score. (my judgment)
- Scores, cumulative reward at 10k (AXIOM / BBF / DreamerV3): Explode 180/101/35, Fruits 182/86/60, Gold 190/-26/-21, Hunt 206/4/6, Impact 189/122/168; but Cross -68/-48/-27, Drive -49/-37/-45, Aviate tie with BBF, Jump tie with DreamerV3. No random-agent column seen. (read)
- Tuning: the interaction radius can be tuned per game. (read) 
- Perturbation: copes with a shape change; a colour change creates new identities and needs re-learning, unless someone tells the model colour is unreliable. (read (text))
- Not built for other games: limitations say the core priors are hand-engineered, and complex domains such as Atari or Minecraft are future work. (read)
- Licence: VERSES Academic Research License. Educational or academic research only, academic or nonprofit researchers only; companies must ask. https://raw.githubusercontent.com/VersesTech/axiom/main/LICENSE (read). My judgment: do not put its code in a public repo or a prize submission without asking VERSES. Gameworld repo licence not checked: https://github.com/VersesTech/gameworld
- Code: https://github.com/VersesTech/axiom (Python 3.11, JAX-style GPU extra, 3 commits) (read)
- Critique: an **automated** review says the headline overstates Table 1, the benchmark favours AXIOM's priors, input resolution differs, no significance tests, and some ablated variants score higher than the full model. https://pith.science/paper/2505.24784 (read; not peer reviewed)
- A vendor-commissioned validation report exists (not opened): https://www.verses.ai/hubfs/images/blog/2025-05%20Gameworld/Soothsayer%20VERSES%20Axiom%20Technical%20Validation%20Report.pdf (secondhand)
- 2026: I found **no** replication, peer-reviewed critique or follow-up of AXIOM.

## 5. Entrants: Kaggle Generalist Gaming Agent and ARC-AGI-3

- Kaggle discussion pages load only a title for the fetch tool, so **I could not read the competition's forum or notebooks**. https://www.kaggle.com/competitions/generalist-gaming-agent/discussion (tried) and .../discussion/766900 (tried). I did not use the signed-in browser.
- Searches surfaced no Generalist Gaming Agent entrant using predictive coding or active inference. (secondhand)
- One public repo describes a latent world model (LeWorldModel with planning) plus a slower vision-language planner. Not predictive coding. Seen only in a search snippet; repo not identified with certainty. (secondhand)
- https://github.com/alvaschul/generalist-gaming-agent : scripted input baseline, no prediction error, no PCN. (read)
- ARC-AGI-3: one paper uses expected free energy for exploration, F3-AGI (single author), tested on its own 5-game, 15-level suite, not the official benchmark. https://arxiv.org/abs/2611.13325 (abstract only)
- "Explore Before You Solve" mentions active inference only as related work and uses expected entropy reduction. https://arxiv.org/html/2605.25931 (read)
- A top ARC Prize 2026 write-up (public 75.56 on ARC-AGI-3) is an LLM coding agent; no active inference or predictive coding in its abstract. https://arxiv.org/abs/2612.07885 (abstract only)

## What I could not establish

- Whether any PCN has played a game from pixels outside what searches surface.
- Resolution, training size and speed for temporal and dynamic predictive coding on video.
- Wall-clock cost of a PCN next-frame predictor on a 5090 (for the cost researcher).
- How well any method finds the controlled object in under a few thousand frames, measured, across many games.
- Kaggle forum and notebook contents.
- Frame counts for ANGC and ActPC; RxInfer's use in games.
