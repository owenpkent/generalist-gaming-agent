# Learning during play: predictive coding networks (PCNs) and the cheaper alternatives

Researched 2026-12-28. Theme: can a PCN learn something useful online, from one stream of frames, in a few minutes,
and what would it have to beat.

How sure:
- **read**: I fetched the paper or page and saw it. Most HTML fetches went through a small summarising model, and long
  pages were only partly covered. **read (PDF pages)** means I looked at the pages themselves.
- **abstract only**: only the abstract was seen.
- **secondhand**: from a search result summary or another paper's account.
- **my estimate**: my own working, shown.

## Short answer

- No paper found shows a PCN learning from a single correlated frame stream, within a few thousand frames, something
  an agent could use. This is a gap in what I searched, not proof that none exists.
- The measured online advantage of PCNs is mostly from tiny fully connected networks on shuffled image datasets.
- Speed is not the first obstacle for a small PCN. Data and the missing reward are.

## 1. Online, batch size 1, non-i.i.d. learning with PCNs

### Song et al. 2024, prospective configuration (Nature Neuroscience)

Source for this block: [author manuscript PDF](https://www.bndu.ox.ac.uk/sites/default/files/uploads/PMC7615830.pdf),
**read (PDF pages 5 to 10 and 17 to 20)**. Preprint: [bioRxiv v2](https://www.biorxiv.org/content/10.1101/2022.05.17.492325v2.full), **read in part**.

- Main supervised network (Fig. 4a to h): fully connected, four layers, 32 hidden units, sigmoid, FashionMNIST
  (28x28 grey), 10 outputs.
- Default batch size is 32, not 1. The batch size 1 result is Fig. 4c (lowest test error): "notable advantage". The
  text gives no number for it; it is in the figure, which I did not read off.
- Online here still means many passes over a shuffled 60,000 image set: 64 epochs. It is not a single pass over a
  correlated stream.
- Continual learning: two 5-class tasks alternating, 4 iterations each, 84 iterations total, shared 5 outputs.
  Prospective configuration forgets less and relearns faster. No number in the text.
- Concept drift: half the output meanings reshuffled every 64 epochs, 3,000 epochs, both rules start from a backprop
  pretrained model. Described as the particularly large gap. No number in the text.
- Small data: better with fewer examples per class (Fig. 4h). No number in the text.
- CNN, CIFAR-10: batch 200, Adam, weight decay 0.01, 80 epochs, 16 inference iterations with a weight update at
  every one (backprop also given 16 updates per batch). "Notable advantages". Not an online test.
- Reinforcement learning: Q-learning on three classic control tasks, two hidden layers of 64. "Notable advantage",
  put down to RL being sensitive to erratic weight changes. Not pixels.
- Inference: step 0.1, up to 128 iterations with early stop, typically about 60 for the small networks.
- Learning rates were searched separately per rule and per setup. A game gives no chance to do that.

### Has anyone outside the proposing groups reproduced it?

- One small GitHub study reproduces only the CIFAR-10 CNN result (batch 200): PC led by 2.48 +/- 0.30 points, against
  the published 2.47 +/- 0.18. But the gap depended on the output layer: with the same ReLU head for both, backprop
  led by 0.42; with a linear head for both, PC led by 2.70. Time to result: backprop about 68% in 34 s, 16-step PC
  about 70% in 506 s. Three seeds, not peer reviewed, no date.
  [repo](https://github.com/kings-ty/prospective-configuration-study), **read**
- I found no outside reproduction of the batch size 1, continual learning or drift results, at any scale.

### Theory and other measurements

- Alonso, Millidge, Krichmar, Neftci 2022: PC style learning ("inference learning") approximates implicit SGD;
  simulations converge faster with small mini-batches and match backprop with large ones.
  [arXiv 2206.00164](https://arxiv.org/abs/2206.00164), **abstract only**
- Alonso, Krichmar, Neftci 2023: inference learning is computationally costly and can settle in poor minima without
  memory hungry optimisers such as Adam; they propose a cheaper optimiser.
  [arXiv 2305.13562](https://arxiv.org/abs/2305.13562), **abstract only**
- Innocenti, Singh, Buckley 2023: PC behaves like an adaptive trust region method, predicted to escape saddles faster.
  [arXiv 2305.18188](https://arxiv.org/abs/2305.18188), **abstract only**
- Oliviers, Lominadze, Bogacz 2026 ("Understanding sample efficiency in predictive coding", same lab as Song):
  at batch size 1, default PC beats default backprop across widths (mostly linear networks). Rescaling, which helps
  in batch training, gives effectively nothing online. PC's alignment advantage also depends on initialisation and
  falls with depth under Kaiming initialisation. CIFAR autoencoder reconstruction error 2 to 2.6 times lower than
  backprop (3 seeds). Nonlinear runs used 10,000 inference steps.
  [arXiv 2605.11911](https://arxiv.org/html/2605.11911), **read in part**
- Baskakovs et al. 2026 (precision weighted PCNs as hierarchical Gaussian filters): no inference iterations; claim
  better online learning, data efficiency and drift than backprop on FashionMNIST.
  [arXiv 2605.20293](https://arxiv.org/abs/2605.20293), **abstract only**

### Ororbia's neural generative coding, lifelong learning

- Sequential Neural Coding Network (NeurIPS 2022): local updates plus a second "task selecting" system; less
  forgetting than standard networks and several rehearsal methods on Split MNIST and Split Fashion MNIST. The
  problem is class-incremental image classification, not a frame stream, and it is the proposing group's own result.
  [arXiv 1905.10696](https://arxiv.org/abs/1905.10696), **abstract only**

### Temporal predictive coding

- Millidge, Tang et al. 2024: temporal PC roughly matches a Kalman filter in predicting linear systems, without
  tracking its own uncertainty, with local updates; learns motion sensitive filters from natural movies.
  [PLOS Comp Biol copy](https://mrcbndu.ox.ac.uk/sites/default/files/uploads/PMC11008833.pdf), **secondhand** (search summary)
- Tang, Barron, Bogacz 2023: temporal PC as sequence memory, close to an asymmetric Hopfield network with whitening.
  [arXiv 2305.11982](https://arxiv.org/abs/2305.11982), **abstract only**
- These are small, mostly linear filtering and memory results. None is shown on game frames.

### Streaming and test-time work, 2025 to 2026

- PCN-TA (IROS 2025 workshop): keeps latent states from the previous frame instead of restarting. CNN on 128x128
  grey COIL-20 sequences, 124 filters. 50 inference steps do as well as or better than a fresh PCN with 100. About
  10% fewer weight updates than backprop. No wall clock time, accuracy only in a figure, and the text and caption
  disagree on whether it passes backprop.
  [arXiv 2510.25993](https://arxiv.org/html/2510.25993v1), **read**
- DeltaNet-PC (2026): test-time sequence memory written by recursive least squares, no weight steps. About memory
  benchmarks, not perception. [arXiv 2610.15185](https://arxiv.org/html/2610.15185v1), **read in part**
- Atmuri and Bhogarajula 2026: local learning system with a predictive coding part; much less forgetting on a byte
  level text benchmark but a large accuracy gap to a Transformer, and no gain on Split MNIST. Batch 64.
  [arXiv 2607.26523](https://arxiv.org/html/2607.26523), **read**
- Nalagatla and Grandhe 2025: PC generative replay forgets 15.3% less than backprop replay.
  [arXiv 2512.00619](https://arxiv.org/abs/2512.00619), **secondhand**

## 2. Budget: can it run inside 200 ms?

### Inference iterations used in practice

- Benchmark paper (Pinchetti et al., ICLR 2025) search ranges: VGG-5 4 to 8, VGG-7 8 to 12, VGG-9 9 to 18,
  ResNet-18 6 to 24. [arXiv 2407.01163](https://arxiv.org/html/2407.01163v2), **read in part**
- ePC paper: standard PC used T = 8, 10, 12 for VGG-5, 7, 9; its error based variant used T = 5. Batch 256 on CIFAR.
  [arXiv 2505.20137](https://arxiv.org/html/2505.20137v4), **read in part**
- Cardoni and Leroux used T = 4 for all CNNs, 13 for the MLP, with latents started from a forward pass.
  [arXiv 2509.20269](https://arxiv.org/pdf/2509.20269), **read (PDF pages)**
- Small sigmoid MLPs run to convergence: about 60 (Song, above). Deep nonlinear networks run to true equilibrium:
  thousands or more (10,000 in Oliviers; over 100,000 for deep MLPs in the ePC paper).
- So T = 8 to 20 is the realistic working range for a small CNN with forward initialisation. **my estimate**

### Published timings

- A100, seconds per epoch, batch 128, backprop against PC: VGG-5 CIFAR-100 1.61 against 5.33; VGG-7 Tiny ImageNet
  7.59 against 54.6; AlexNet CIFAR-10 1.04 against 3.86.
  [arXiv 2407.01163](https://arxiv.org/html/2407.01163v2), **read in part**
- Per weight update, **my estimate** (50,000 / 128 = 390 batches; 100,000 / 128 = 781): VGG-5 about 14 ms (backprop
  4 ms); VGG-7 at 64x64 about 70 ms (backprop 10 ms). So one VGG-5 update fits about 14 times into 200 ms and a VGG-7
  one about 3 times, on an idle A100, at batch 128.
- GTX 1080 Ti, CIFAR-10, batch 128: VGG-5 4.34 s per epoch with PC (T = 4) against 9.48 with backprop, so about
  11 ms per PC update (**my estimate** from their table). Note this paper finds PC twice as fast as backprop on CNNs,
  the opposite of the benchmark paper. [arXiv 2509.20269](https://arxiv.org/pdf/2509.20269), **read (PDF pages)**
- No published timing at batch size 1 found.

### A small PCN for our case, all **my estimate**

- Example: 64x64x3 input, four 3x3 stride 2 conv layers with 32, 64, 128, 128 channels.
- Multiply-adds per layer: 32x32x32x9x3 = 0.9M; 16x16x64x9x32 = 4.7M; 8x8x128x9x64 = 4.7M; 4x4x128x9x128 = 2.4M.
  Total about 12.7M for one forward pass.
- One inference iteration is roughly a prediction pass plus a transposed pass: about 25M. T = 20: about 510M, plus
  about 13M for the weight update.
- On 4 CPU cores at an assumed 25 to 100 billion multiply-adds a second for small convolutions: about 5 to 21 ms an
  update, before framework overhead. So roughly one to a few dozen updates per 200 ms if nothing else wants the cores.
  Our games do want them (8 cores for full speed), so plan on one update per decision, not more.
- On a GPU at batch 1 the arithmetic is trivial and launch overhead dominates: about 2 ops x 4 layers x T launches.
  I would guess 4 to 20 ms for T = 20. Not measured.
- A 84x84 input costs about 1.7 times more (84 squared over 64 squared).
- Conclusion: a small PCN can take one update per decision in real time. That gives 1,500 to 5,000 updates a game,
  the same count a backprop network of equal size would get for a fraction of the compute.

## 3. The backprop alternatives: the bar to beat

### Streaming deep RL, no replay buffer

- Elsayed, Lupu, Vasan, Mahmood 2024: naive streaming methods stay near random on 58 Atari games; "stream-x" (layer
  norm, sparse initialisation, observation and reward scaling, eligibility traces, bounded updates) often approaches
  batch RL. Stream-Q learned Pong from pixels on an ESP32-S3 microcontroller.
  [arXiv 2410.14606](https://arxiv.org/abs/2410.14606), **abstract and HTML read in part**
- Atari network: three conv layers (32, 64, 64), then 256 and 128, 84x84x4 input. Runs are 50M agent steps (200M
  frames). [HTML](https://arxiv.org/html/2410.14606), **read in part**. Our 1,500 to 5,000 decisions are 0.003% to
  0.01% of that (**my estimate**).
- 2026 follow-ups: adding self-predictive representations speeds early learning, still with 40M to 100M Atari frames
  ([arXiv 2602.09396](https://arxiv.org/html/2602.09396), **read in part**); "Intentional updates" chooses step
  sizes by intended outcome, 200M frames ([arXiv 2604.19033](https://arxiv.org/html/2604.19033v1), **read in part**).
- All of these need a reward. Our agent is not given the score, so only the stability tricks and self-supervised
  prediction carry over.

### Data efficient Atari agents

- Atari 100k means 100k agent steps, about 2 hours of play.
  [DIAMOND HTML](https://arxiv.org/html/2405.12399v2), **read in part**. Our budget is 1.5% to 5% of it
  (**my estimate**: 1,500 / 100,000 and 5,000 / 100,000).
- BBF: interquartile mean 1.045 (human level is 1.0) at 100k; about 6 hours on one GPU; at replay ratio 2 it is
  already ahead of most methods by 20k or 50k steps, no values given.
  [arXiv 2305.19452](https://arxiv.org/html/2305.19452v3), **read**
- DIAMOND: mean human normalised score 1.46 at 100k; about 2.9 days per game on an RTX 4090, about 12 GB.
  [arXiv 2405.12399](https://arxiv.org/html/2405.12399v2), **read in part**
- IRIS: about 3.5 days per game with two games sharing an A100. [arXiv 2209.00588](https://arxiv.org/pdf/2209.00588),
  **secondhand**
- DreamerV3: 5 h 20 min for 400k steps of Breakout on an RTX 3090, as reported by another paper.
  [MuDreamer](https://arxiv.org/pdf/2405.15083), **secondhand**
- EfficientZero V2: beats DreamerV3 on 50 of 66 limited data tasks.
  [arXiv 2403.00564](https://arxiv.org/pdf/2403.00564), **secondhand**. Training time not found.
- Reading: a few thousand real frames with reward do not buy a competent policy by any method here, and they train
  many updates per step offline from replay, which a live game does not allow.

### Test-time training on single streams

- Online test-time training on video (Wang, Sun et al., JMLR 2025): one gradient step per frame over a window of 16
  recent frames beats the fixed model and also an offline variant with more data. 4.1 s per frame against 1.8 s
  without it, on an A100, large segmentation models.
  [arXiv 2307.05014](https://arxiv.org/html/2307.05014v3), **read**
- Reading: a short sliding window plus a pretrained network is the proven shape for single stream adaptation.

### Learning inside one episode of an unseen game, 2026

**"How Many Exposures Does a World Model Need?"** (Onoda et al.), [arXiv 2611.12324](https://arxiv.org/html/2611.12324),
**read in part** (first 100,000 characters and a second section; the end was not read).

- Domain: ARC-AGI-3 grid games. 64x64 cells in 16 colours, turn based, discrete actions.
- Model WARC: vision transformer, 35.3M parameters, 10 blocks, width 512, 8 heads. Input is the last three frames
  and actions as 1,024 tokens. Predicts the next frame.
- Pretraining: human recordings of 16 or 17 other games per fold, 90k to 123k transitions, augmented 51 times,
  13 to 20 hours on six GPUs.
- At test time: all parameters are updated, Muon plus AdamW, learning rate 3e-4, **20 gradient steps after every
  transition**, batch 8 from the 10 newest and 20 sampled older transitions, with rotation augmentation. All runs on
  RTX PRO 6000 GPUs.
- Result: change prediction accuracy after 10 exposures 53.1% against 17.5% frozen; after 100, 73.8% against 18.4%.
  With a fixed graph explorer, action efficiency score 0.455 against 0.181 frozen and 0.149 explorer alone, first
  1,000 actions.
- Updating every 5 transitions at the same compute lost little (73.8 to 72.6 at 100 exposures).
- Time per step is not reported in what I read.
- Would it fit a real-time pixel game? **my estimate**, rough: per block and token about 4x512x512 (attention
  projections) + 8x512x512 (MLP) + 2x1024x512 (attention) = 4.2M multiply-adds; x 1,024 tokens x 10 blocks = 43
  billion forward; training about 3 times that = 129 billion per sample; x 8 samples x 20 steps = about 21 trillion
  multiply-adds, or 41 TFLOP, per decision. At an assumed 200 to 500 TFLOP/s that is about 0.1 to 0.2 s on an idle
  top GPU, so it does not fit beside a large vision model at 5 decisions a second. Fewer steps, or training in the
  background every few frames, might. Also: it was built and measured on clean colour grids with exact cell changes,
  not on moving pixel scenes.
- This is backprop, not PC. It is the strongest evidence found that learning during play helps, and it says the gain
  comes from **pretraining on other games plus adaptation**: frozen and from-scratch are far weaker.

Other:
- The ARC-AGI-3 preview winner, StochasticGoose, trains a 4-layer CNN from scratch during play to predict which
  actions change the frame, from a deduplicated buffer, reset each level.
  [solution repo](https://github.com/DriesSmit/ARC3-solution), **read** (speed and batch size not stated); the first
  place claim is **secondhand**. This is the closest cheap precedent for our "does this key do anything" signal.
- PAIRS adapts only a small action adapter on a frozen world model, by trying branches from a restored state, which
  our live game does not allow. [arXiv 2612.06903](https://arxiv.org/abs/2612.06903), **abstract only**
- I found no 2026 paper on learning from scratch during one real-time pixel game of a few minutes.

## 4. Non-learning signals

For "what moves", "what I control" and "is this new", classical methods are a strong bar. In an Atari detection
comparison, a plain background difference baseline (threshold the difference from a per pixel background image,
labelled "optical flow" there) scored F 64 to 99 on eight games, about 88 on average (my average), while the learned
detector SPACE averaged about 38 without motion help and about 85 once trained with a motion signal
([MOC, arXiv 2211.09771](https://arxiv.org/html/2211.09771v3), **read in part**; the two averages may cover different
game sets, so compare with care). Controllability can be found by checking what moves with each key: contingency
awareness was defined on Atari by Bellemare et al. 2012
([AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/8321/8180), **secondhand**), and learned attentive dynamics
versions often find the character, with no localisation accuracy reported in the abstract
([arXiv 1811.01483](https://arxiv.org/abs/1811.01483), **abstract only**). Scrolling and moving cameras break plain
differencing (my judgement, the MOC Riverraid score of 64 is consistent with it). I found no measured comparison for
detecting that a game has ended.

## 5. Hybrid: backprop pretraining, then PC or local updates in play

- Yes, one paper does the basic form. Cardoni and Leroux 2025: train with backprop, then adapt with PC to shifted
  inputs (upside down, rotated 20 degrees, added noise), MNIST and CIFAR-10.
  [arXiv 2509.20269](https://arxiv.org/pdf/2509.20269), **read (PDF pages)**
  - It works because a PCN's forward pass equals an ordinary network's at test time, so weights carry over.
  - Supervised with true labels, batch 128, 100 epochs on CIFAR. **Not** online, not a stream, not unsupervised.
  - VGG-5 inverted images: PC adaptation 87.7%, backprop adaptation 87.2%, backprop from scratch 88.2%. VGG-7: PC
    slightly worse. VGG-9: PC adaptation clearly worse than backprop.
  - The authors name unsupervised adaptation as future work.
- Song's concept drift experiment also starts both rules from a backprop pretrained model (tiny MLP, supervised).
- I found no paper that pretrains on many games, or on video, and then adapts with PC during a single stream.

## What this means for us (judgement)

- A PCN is not needed for any signal we listed, and nothing measured says it would learn one faster than the same
  size of backprop network at this budget.
- If learning in play is wanted, the cheap test ladder is: (1) frame differencing per key; (2) a tiny backprop
  network with a sliding window predicting "did the frame change, and where" from frame and key; (3) only if (2)
  earns its place, swap the learning rule for PC and compare on the same recorded stream. Step 3 is a clean,
  offline, fair comparison and would be a new measurement, which suits a project to show.

## Searched and not found

- Outside reproduction of the PC online, continual or drift advantage, at any scale.
- PCN online learning on game frames or any correlated video stream with useful downstream results.
- PCN timings at batch size 1.
- A paper pretraining on many games then adapting by PC.
- A 2026 paper on from-scratch learning within one real-time pixel game.
