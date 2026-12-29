# Checked numbers

Checked on 2026-12-28 against the primary pages. Quotes are copied from the page text (HTML or PDF downloaded
to a scratch folder), except claim 10, whose site refused a direct download, so its quotes come through the
summarising fetch tool.

Result: 40 checks, 38 confirmed, 2 differ. The question in 1c is answered separately: the GPU is stated, the
batch size for the timings is not.

## 1. PCX benchmark

URL: https://arxiv.org/html/2407.01163v2

### 1a. Accuracy table: confirmed

Table 1 columns: PC-CE, PC-SE, PN, NN, CN, iPC, BP-CE, BP-SE.

| Row | PC-CE | PC-SE | PN | NN | CN | iPC | BP-CE | BP-SE |
|---|---|---|---|---|---|---|---|---|
| VGG-5 CIFAR-10 | 86.61 | 87.98 | 88.42 | 88.83 | 89.47 | 85.51 | 88.11 | 89.43 |
| ResNet-18 CIFAR-10 | 43.19 | 53.74 | 62.45 | 62.33 | 55.29 | 70.44 | 92.83 | 93.21 |
| ResNet-18 Tiny ImageNet (Top-1) | 09.52 | 14.19 | 15.79 | 15.95 | 04.40 | 06.19 | 58.00 | 55.30 |

Note: the best PC figure comes from a different PC variant in each row (CN, iPC, NN), and the backprop figure
from whichever loss did best.

### 1b. Timing table: confirmed

Table 4, "Comparison of the training times of BP against PC on different architectures and datasets."

| Epoch time (seconds) | BP | PC (ours) | PC (Song) |
|---|---|---|---|
| MLP - FashionMNIST | 1.82 | 1.94 | 5.94 |
| AlexNet - CIFAR-10 | 1.04 | 3.86 | 17.93 |
| VGG-5 - CIFAR-100 | 1.61 | 5.33 | 13.49 |
| VGG-7 - Tiny ImageNet | 7.59 | 54.60 | 137.58 |

### 1c. GPU and batch size of the timings

GPU, A100: "Tab. 4 reports the measured time per epoch, averaged over 5 trials, using a A100 GPU."

GTX TITAN X belongs to a different experiment, the scaling study of Fig. 8: "training it on batches of 32
elements [...] for T=8 steps. [...] Results were obtained on a GTX TITAN X".

Batch size of the Table 4 timings: not seen. No sentence about Table 4 states it. The hyperparameter search
table for the accuracy runs (Table 7) says "Batch Size | 128", but the page does not say the timings used it.

### 1d. Inference steps T searched (Table 7): confirmed

- "T (MLP and VGG-5) | [4,5,6,7,8]"
- "T (VGG-7) | [8,9,10,11,12]"
- "T (VGG-9) | [9,10,12,15,18]"
- "T (ResNet-18) | [6,10,12,18,24]"

These are search ranges. The chosen values were not looked for beyond this table.

## 2. Song et al. 2024

URL: https://www.bndu.ox.ac.uk/sites/default/files/uploads/PMC7615830.pdf (Nature Neuroscience author
manuscript).

- 2a. Four layers, 32 hidden units, FashionMNIST: **confirmed**. "The neural network was composed of four
  layers and 32 hidden neurons in each hidden layer." Said of the experiments in Fig. 4a-h. Other figures use
  other sizes (for example 15 layers in Fig. 3f).
- 2b. 64 epochs: **confirmed**. "The neural network was trained for 64 epochs, thus yielding 64 test errors."
- 2c. Learning rates per rule: **confirmed**. "the best learning rate optimized independently for each rule
  under the setup".
- 2d. Competing interests: **confirmed**, three authors. "Y.S., B.M. and R.B. are shareholders in Fractile,
  Ltd., which designs artificial intelligence accelerator hardware."

Warning: the bioRxiv preprint (https://www.biorxiv.org/content/10.1101/2022.05.17.492325v2.full) says "The
authors declare no competing interests." Cite the published version for 2d.

## 3. AXIOM

URL: https://arxiv.org/html/2505.24784v1

- 3a. 10,000 steps per game: **confirmed**. "AXIOM and BBF train a single environment to 10k steps in about
  30min".
- 3b. Model update and planning time on an A100: **confirmed**. Table 2 row "AXIOM | 0.3 - 1.6 | 18 ± 3 | 252 -
  534" and "measured on a single A100 GPU". The planning range is "for 64 to 512 planning rollouts".
- 3c. Reward in the model, planning uses predicted reward: **confirmed**. The rMM is used "to predict the next
  reward"; "The expected per-timestep utility [...] log p(r|O, π) is evaluated using the learned model and slot
  latents at the time of planning".
- 3d. Limitations: **confirmed**. "the core priors are themselves engineered rather than discovered
  autonomously" and "more complex domains like Atari or Minecraft".
- 3e. Scores at 10k steps (Table 1, cumulative reward, AXIOM / BBF / DreamerV3): **confirmed**. "Cross | -68±36
  | -48±07 | -27±08" and "Drive | -49±04 | -37±06 | -45±06".
- 3f. Licence: **confirmed**. "VERSES Academic / Nonprofit Research License"; "so long as you are a bona fide
  academic or nonprofit researcher"; "solely for educational or academic research purposes, and no other
  purpose". URL: https://raw.githubusercontent.com/VersesTech/axiom/main/LICENSE

## 4. Onoda et al.

URL: https://arxiv.org/html/2611.12324

- 4a. 35.3M parameters: **confirmed**. "WARC has 35.3M parameters".
- 4b. 20 gradient steps after every transition: **confirmed**. "After every valid transition, the model takes
  20 gradient steps."
- 4c. 73.8 vs 18.4 (100 exposures) and 53.1 vs 17.5 (10): **differs**. The numbers are right but they are not
  accuracy after that many exposures. They are learning curve area (LCA@100 and LCA@10), which is the mean of
  the accuracy over exposures 0 through k: "LCAm@k is the mean of its learning curve over exposures 0 through
  k". Table 1 rows: "WARC | 53.1 | 73.8", "Frozen WARC | 17.5 | 18.4" (columns LCA@10, LCA@100). Accuracy is
  "the share of its changed cells that the model predicts correctly". Write it as "mean change-prediction
  accuracy over the first 100 (or 10) exposures".
- 4d. ARC-AGI-3 turn-based grid games: **confirmed**. "Each ARC-AGI-3 game is a turn-based environment"; "a
  64×64 grid of cells in 16 colors".
- 4e. Pretraining on other games: **confirmed**. "prior knowledge from pretraining on other games";
  "pretraining and evaluation use disjoint games".

## 5. MOC (Delfosse et al.)

URL: https://arxiv.org/html/2211.09771v3

The baseline is one method that is both: "Our simple optical flow approach consists in comparing an initially
computed background [...] to each frame", with "The background (i.e. mode image)".

Per-game F-scores (baseline from Table 5, SPACE columns from Table 11, "F1 on relevant objects"):

| Game | Optical flow | SPACE | SPACE+MOC without object continuity | SPACE+MOC |
|---|---|---|---|---|
| Air Raid | 85.4 | 51.3 | 89.7 | 91.5 |
| Boxing | 92.9 | 58.8 | 91.8 | 92.1 |
| Carnival | 94.6 | 51.6 | 93.1 | 93.0 |
| Ms. Pacman | 98.7 | 0.5 | 91.4 | 91.5 |
| Pong | 98.8 | 0.2 | 97.6 | 92.8 |
| Riverraid | 63.9 | 65.0 | 68.6 | 69.1 |
| Space Invaders | 90.8 | 86.5 | 86.3 | 87.2 |
| Tennis | 80.6 | 0.0 | 62.7 | 62.6 |
| Mean (computed here) | 88.2 | 39.2 | 85.2 | 85.0 |

- 5a. Baseline about 88: **confirmed** (mean 88.2).
- 5b. SPACE alone about 38: **differs** slightly. The paper's text says "an average improvement from 38% to
  85%", but the mean of its Table 11 rows is 39.2.
- 5c. SPACE with motion about 85: **confirmed** (85.0 with motion and object continuity, 85.2 with motion only).
- 5d. Same games: **confirmed**. All three cover the same eight games.

## 6. Bellemare, Veness, Bowling 2012

URL: https://cdn.aaai.org/ojs/8321/8321-13-11849-1-2-20201228.pdf

- 6a. 2,000,000 samples: **confirmed**. "Pixel-level change models were learned from 2,000,000 samples drawn at
  five-frame intervals."
- 6b. Table 1: **confirmed**. Columns Accuracy, Precision, Recall, each Offline then Online: "Mean 0.969 0.919
  0.396 0.217 0.573 0.356".

## 7. Qi et al.

URL: https://arxiv.org/html/2506.23800v3

- 7a. ResNet-18 CIFAR-10, 91.96 vs 93.13: **confirmed**. Table 2: BP 93.13; "iPC + Spiking Updates" 91.96. The
  variant is incremental PC (iPC) with spiking updates. Plain PC in the same column is 15.63.
- 7b. Seconds per epoch 2.78 vs 14.92: **confirmed**. Table 7 row "ResNet18 (T = 18) | 2.78 | 14.92 | 15.17 |
  22.14 | 22.14" with columns BP, PC, PC+S+F, iPC, iPC+S. On an H100. Note: 14.92 is plain PC. The variant
  that scores 91.96 (iPC+S) takes 22.14 s, so do not pair 91.96 with 14.92.

## 8. Kerjan, Høier, Scellier

URL: https://arxiv.org/html/2606.03584

- 8a. Top-5 error 13.23% vs 12.20%: **confirmed**. "VGG10 + EP + centered scheme | 33.81 | 13.23"; "VGG10 + BP
  (baseline) | 32.35 | 12.20".
- 8b. About 18 days vs 36 hours on one A100: **confirmed**. "The simulations were carried on Nvidia A100 GPUs.
  The VGG10 experiments on ImageNet using EP took 18 days (resp. 10 days) for the centered scheme (resp.
  backward scheme and random scheme) to complete on a single GPU. The BP experiment took 36 hours".
- 8c. Trained by equilibrium propagation: **confirmed**. "we develop an EP-based training" method (title:
  "Training a Predictive Coding Network on ImageNet using Equilibrium Propagation").

## 9. Cardoni and Leroux

URL: https://arxiv.org/pdf/2509.20269

- 9a. Timing: **confirmed**. "measured on a GeForce GTX 1080 Ti GPU"; Table 1 row "CIFAR10 VGG5 9.48 ± 0.28
  4.34 ± 1.48" (BP, PC). T=4: "the number of PC inference steps [...] was kept at 4 for all CNN models."
- 9b. Supervised, batch 128: **confirmed**. "the domain adaptation procedure was completely supervised in this
  work"; Table 7 "Batch size 128", covering "training from scratch and domain adapting".

## 10. Analytics 2026, 5(4), 53

URL: https://www.mdpi.com/2813-2203/5/4/53

Title: "Backpropagation-Free Continual Learning: A Unified Energy-Based Framework, Reproducible Benchmark, and
Open Challenges". Author: Cesar Hernando Valencia Niño (single author).

- 10a. 99.9% to 0%: **confirmed**. "its accuracy on the first task collapses from 99.9 % to 0 % after a single
  new task" (Split-MNIST, class-incremental).
- 10b. 90.3% vs 86.7%: **confirmed**. "backpropagation with the same generative replay reaches a comparable or
  slightly higher accuracy than LEL (90.3 % vs. 86.7 % class-incremental)."
- 10c. About 5x overhead: **confirmed**. "The measured overhead is about 5 × rather than the asymptotic T = 15
  ×".
- 10d. Title and author: **confirmed** (above).

## 11. Rane et al.

URL: https://arxiv.org/html/1906.11902

- 11a. Copies the previous frame: **confirmed**, with a condition. "The model performs previous-frame-copy if
  there are no cues for motion in the previous two frames."
- 11b. Extrapolation degrades within about two steps: **confirmed**. "After two-time steps, the model resorts
  to last-frame-copying."

## 12. ANGC (Ororbia and Mali)

URL: https://ar5iv.labs.arxiv.org/html/2107.07046

- 12a. Tasks: **confirmed**. "three control problems [...] and one simulation in robotic control": cartpole,
  mountain car, lunar lander, robot reaching.
- 12b. Low-dimensional state, not pixels: **confirmed**. State vectors are 4-D (cartpole), 2-D (mountain car),
  8-D (lunar lander), 4-D (robot arm; target position given as pixel coordinates, not images).
- 12c. 1,000 episodes: **confirmed** for the main figures ("over the first 1000 episodes"). The appendix has
  "Expanded results (2000 episodes)".

## Reference list

Venue is given only where a page seen here states it.

1. Pinchetti, Luca; Qi, Chang; Lokshyn, Oleh; et al. "Benchmarking Predictive Coding Networks -- Made Simple".
   2024. arXiv:2407.01163.
2. Song, Yuhang; Millidge, Beren; Salvatori, Tommaso; et al. "Inferring neural activity before plasticity as a
   foundation for learning beyond backpropagation". Nature Neuroscience 27(2): 348-358, 2024.
3. Heins, Conor; Van de Maele, Toon; Tschantz, Alexander; et al. "AXIOM: Learning to Play Games in Minutes
   with Expanding Object-Centric Models". 2025. arXiv:2505.24784.
4. Onoda, Ku; Kawano, Haruto; Takashiro, Shota; et al. "How Many Exposures Does a World Model Need? Learning
   Mechanics in Unseen Games at Test Time". 2026. arXiv:2611.12324.
5. Delfosse, Quentin; Stammer, Wolfgang; Rothenbächer, Thomas; et al. "Boosting Object Representation Learning
   via Motion and Object Continuity". ECML PKDD 2023. arXiv:2211.09771.
6. Bellemare, Marc G.; Veness, Joel; Bowling, Michael. "Investigating Contingency Awareness Using Atari 2600
   Games". AAAI 2012.
7. Qi, Chang; Forasassi, Matteo; Lukasiewicz, Thomas; et al. "Towards the Training of Deeper Predictive Coding
   Neural Networks". 2025. arXiv:2506.23800.
8. Kerjan, Tugdual; Høier, Rasmus; Scellier, Benjamin. "Training a Predictive Coding Network on ImageNet using
   Equilibrium Propagation". 2026. arXiv:2606.03584.
9. Cardoni, Matteo; Leroux, Sam. "Predictive Coding-based Deep Neural Network Fine-tuning for Computationally
   Efficient Domain Adaptation". 2025. arXiv:2509.20269.
10. Valencia Niño, Cesar Hernando. "Backpropagation-Free Continual Learning: A Unified Energy-Based Framework,
    Reproducible Benchmark, and Open Challenges". Analytics 5(4): 53, 2026.
11. Rane, Roshan; Szügyi, Edit; Saxena, Vageesh; et al. "PredNet and Predictive Coding: A Critical Review".
    ICMR 2020. arXiv:1906.11902.
12. Ororbia, Alexander; Mali, Ankur. "Backprop-Free Reinforcement Learning with Active Neural Generative
    Coding". 2021. arXiv:2107.07046.
