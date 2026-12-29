# Predictive coding networks: state of the art, cost, software

Researched 2026-12-28. Theme: how well PCNs work, what they cost, what software exists.

## How to read the tags

- [read]: I fetched the page and saw it. Caveat: pages went through a fetch tool that
  summarises them, and long papers were often covered only in their first 100,000
  characters. Check a number against the paper before relying on it heavily.
- [abstract only]: I fetched only the abstract page.
- [secondhand]: a search summary or another person's account.
- "My arithmetic" or "my inference" marks anything no page states.

PCN here means energy-based predictive coding with local weight updates (Rao and Ballard,
Whittington and Bogacz). It is not contrastive predictive coding (CPC), which is a
self-supervised loss trained with ordinary backprop.

## Short answer

- Small image classification: PCNs roughly match backprop up to about 5 to 7 layers.
- Deeper convolutional and residual nets: plain PC falls apart; 2025 to 2026 fixes recover
  much of the gap, mostly on CIFAR and Tiny ImageNet, mostly reported by their authors.
- Full ImageNet: one result, a 10-layer net, about 1 point behind in top-5, 12 times slower
  to train.
- Training on a GPU is slower than backprop in every measured case found.
- No pretrained PCN vision encoder found.

## 1. Scale and accuracy

### PCX benchmark (Pinchetti et al., ICLR 2025)

Source: https://arxiv.org/html/2407.01163v2 [read]. Top-1 test accuracy, %. "Best PC" is the
best of the paper's PC variants in that row.

| Net, data | Best PC | Plain PC (cross-entropy) | Best backprop |
|---|---|---|---|
| MLP, MNIST | 98.45 | 98.11 | 98.29 |
| VGG-5, CIFAR-10 | 89.47 | 86.61 | 89.43 |
| VGG-5, CIFAR-100 | 67.19 | 60.00 | 66.28 |
| VGG-7, CIFAR-100 | 64.76 | 56.80 | 65.36 |
| VGG-9, Tiny ImageNet | 41.59 | 39.64 | 45.66 |
| ResNet-18, CIFAR-10 | 70.44 | 43.19 | 93.21 |
| ResNet-18, Tiny ImageNet | 15.95 | 9.52 | 58.00 |

- PC gets worse with depth (VGG5 > VGG7 > VGG9 > ResNet), the reverse of backprop.
  https://arxiv.org/html/2407.01163v2 [read]
- The authors call scalability the most important open problem and report large energy
  imbalances between layers. https://arxiv.org/html/2407.01163v2 [read]

### Deeper and larger, 2025 to 2026

- ImageNet at full 224x224: Kerjan, Hoier, Scellier (June 2026) train a 10-layer
  convolutional PCN (VGG10). Top-5 error 13.23% vs backprop 12.20%; top-1 33.81% vs 32.35%.
  The training rule is equilibrium propagation (centered), not the usual PC rule, with a new
  settling scheme. https://arxiv.org/html/2606.03584 [read]
  - I found no other PCN trained on full ImageNet with reported accuracy.
- Qi, Forasassi, Lukasiewicz, Salvatori (v3, Oct 2025): precision spiking, forward updates,
  batch-norm freezing. CIFAR-10 VGG10: PC variant 93.27 vs backprop 92.68. CIFAR-10
  ResNet-18: 91.96 vs 93.13. Tiny ImageNet ResNet-18: 57.83 vs 58.18. Plain PC and iPC stay
  at about 16% and 22% on CIFAR-10 ResNet-18.
  https://arxiv.org/html/2506.23800v3 [read]
- ePC (Goemaere et al., v5 June 2026): optimises errors instead of states. ResNet-18
  CIFAR-10 92.17 vs backprop 92.36. VGG-9 CIFAR-10 cross-entropy 86.81 vs 89.76.
  https://arxiv.org/html/2505.20137 [read]
- muPC (Innocenti, Achour, Buckley, NeurIPS 2025): up to 128-layer residual fully connected
  nets, MNIST about 98%, Fashion-MNIST about 89%. No convolutions, simple data only.
  https://arxiv.org/html/2505.13124v1 [read]
- Error Highways (Mohammadi, Ororbia, June 2026): 128-layer MLP (width 128). MNIST 95.8 vs
  backprop 95.0; Fashion-MNIST 82.1 vs 85.6; plain PC about 12%.
  https://arxiv.org/html/2606.22744 [read]
- Meta-PCN (Ha et al., ICLR 2026): claims to beat backprop in most tested configurations on
  CIFAR-10/100 and TinyImageNet.
  https://proceedings.iclr.cc/paper_files/paper/2026/hash/319e084cd710c3db50a9f9dd7a02a9a8-Abstract-Conference.html
  [abstract only]. A third-party page says no code is linked [secondhand]:
  https://en.papernotes.org/ICLR2026/others/stable_and_scalable_deep_predictive_coding_networks_with_meta-prediction_errors/
- Circular PC (arXiv 2611.27610, Nov 2026): looped net trained with equilibrium propagation.
  CIFAR-10 93.54, CIFAR-100 72.38, ImageNet32 39.31. No backprop baseline for vision on the
  part read. https://arxiv.org/html/2611.27610v1 [read]
- Infinite width and depth limits (Innocenti, Achour, Bogacz, 2026): when fully settled and
  width is much larger than depth, PC gives the same gradients as backprop; tested
  empirically on CNNs and transformers. Deepest models needed up to 100k inference steps;
  runs were only 100 training steps. https://arxiv.org/html/2602.07697v2 [read]
  - My inference: in that regime PC offers no different learning behaviour, only more cost.

### iPC, prospective configuration, survey

- Incremental PC (Salvatori et al.): update weights during inference; claims better
  stability and efficiency than standard PC.
  https://arxiv.org/abs/2212.00720 [abstract only]. In PCX it is not reliably better than
  other PC variants and is weak on VGG-7 and VGG-9.
  https://arxiv.org/html/2407.01163v2 [read]
- Prospective configuration (Song et al., Nature Neuroscience 2024): see section 3.
  https://www.bndu.ox.ac.uk/sites/default/files/uploads/PMC7615830.pdf [read, pages 1 to 12]
- Survey (Salvatori, Mali, Buckley, Lukasiewicz, Rao, Friston, Ororbia; v3 Oct 2025).
  https://arxiv.org/abs/2308.07870 [abstract only]

### Transformers, language, sequences

- A 124M GPT-2 distilled into an ePC form (hobby-scale repo, not peer reviewed): knowledge
  distillation from a pretrained teacher, not training from scratch. 35.7 h on an A100.
  https://huggingface.co/mestto/gpt2-epc-124m [read]
- Temporal PC plus real-time recurrent learning nearly matches backprop through time on
  byte-level language modelling, translation and a drone task.
  https://arxiv.org/abs/2602.18131 [abstract only]
- DeltaNet-PC (Morrill, Zemel, Oct 2026): PC memory module, fixed memory, no accuracy
  advantage claimed over backprop. https://arxiv.org/html/2610.15185 [read]
- I found no PC language model trained from scratch at GPT scale in 2026. [search only]

## 2. Cost

### Why it costs more

- One weight update needs T inference iterations over all layers, then a local update.
- An error moves one layer per iteration, so T must be at least about the depth.
  https://arxiv.org/html/2304.02658 [read]
- Zahid, Guo, Fountas: the PC variants that reproduce backprop are provably no faster than
  backprop, even with full parallelism within a step.
  https://arxiv.org/html/2304.02658 [read]. Published in Neural Computation 2023:
  https://direct.mit.edu/neco/article/35/12/1881/117833/ [secondhand, search listing]
- In state-based PC the error signal is attenuated at every step, so it decays
  exponentially with depth and can fall below float precision.
  https://arxiv.org/html/2505.20137 [read]

### Measured wall clock (seconds per epoch)

| Setting | Backprop | PC | Ratio (my arithmetic) | Source |
|---|---|---|---|---|
| MLP, FashionMNIST | 1.82 | 1.94 (PCX) | 1.1x | PCX |
| AlexNet, CIFAR-10 | 1.04 | 3.86 | 3.7x | PCX |
| VGG-5, CIFAR-100 | 1.61 | 5.33 | 3.3x | PCX |
| VGG-7, Tiny ImageNet | 7.59 | 54.60 | 7.2x | PCX |
| VGG10, CIFAR-10 | 1.90 | 5.08 (iPC 7.00) | 2.7x | Qi et al. |
| ResNet-18, CIFAR-10 | 2.78 | 14.92 (iPC 22.14) | 5.4x | Qi et al. |

- PCX: https://arxiv.org/html/2407.01163v2 [read]. Its appendix timings were on a GTX TITAN X;
  I did not confirm that covers this table. The same table shows an older reference PC
  implementation another 2.5 to 5 times slower than PCX.
- Qi et al.: https://arxiv.org/html/2506.23800v3 [read]
- ImageNet VGG10 on one A100: EP about 18 days vs backprop about 36 h (about 12x, my
  arithmetic). 10 nudge iterations per phase, two phases.
  https://arxiv.org/html/2606.03584 [read]
- Independent review benchmark reports about 5x overhead for its local rule.
  https://www.mdpi.com/2813-2203/5/4/53 [read]

### Iteration counts seen

- PCX best settings: T from 4 to 24 for classifiers, 20 for autoencoders, 1000 to 10000 for
  Monte Carlo PC, and up to 100000 recall steps for associative memory.
  https://arxiv.org/html/2407.01163v2 [read]
- Convolutional NGC: T = 60. https://arxiv.org/html/2211.12047 [read]
- Error Highways: 20 steps at depth 4, 384 at depth 128.
  https://arxiv.org/html/2606.22744 [read]
- Prediction time is separate from training time: a discriminative PCN predicts with one
  feedforward pass. https://arxiv.org/html/2606.03584 [read] and
  https://www.bndu.ox.ac.uk/sites/default/files/uploads/PMC7615830.pdf [read]
  - My inference: the 200 ms decision budget mainly limits online learning, and generative
    or associative uses (which iterate at test time), not a feedforward encoder.

### Memory

- I found no like-for-like GPU memory measurement of PCN vs backprop.
- Millidge's opinion: PC on GPUs will stay slower than backprop and needs at least as much
  memory transfer. https://www.beren.io/2023-03-30-Thoughts-on-future-of-PC/ [read, opinion]

### Ways to narrow the gap, and what they give up

- ePC: over 100x to 1000x fewer steps than state-based PC to the same equilibrium; uses
  reverse-mode autodiff, so it loses locality and neuromorphic suitability; 5 to 20% more
  time per step. No wall clock against backprop on the part read.
  https://arxiv.org/html/2505.20137 [read]
- Better initialisation (Pinchetti et al., Jan 2026): up to 5x fewer sequential matrix
  multiplications; needs class labels (or added Hopfield layers); small data only.
  https://arxiv.org/html/2601.20895 [read]
- Direct Kolen-Pollack PC: one inference step, 41 to 81% less time than PC variants, up to
  2.6x faster than backprop only on MLPs across four H100s; large accuracy loss on deep
  nets (ResNet-18 CIFAR-100 39.35 vs 71.89).
  https://arxiv.org/html/2602.15571 [read]
- Carrying latent states across video frames (PCN-TA): 50 iterations instead of 100 on
  COIL-20. One small dataset, no wall clock, and the text contradicts a figure caption.
  https://arxiv.org/html/2510.25993 [read]
- Hybrid (amortised) PC: a feedforward guess then a few refinement steps.
  https://arxiv.org/html/2204.02169v2 [secondhand, search summary]
- Sparse PC with a learned encoder. https://arxiv.org/abs/2606.27802 [abstract only]
- Hardware proposals claim speed-ups on custom digital substrates, not GPUs.
  https://arxiv.org/abs/2603.18066 [abstract only]

## 3. Claimed advantages, size, and who reproduced them

| Claim | Evidence | Who | Independent check |
|---|---|---|---|
| Better at batch size 1 / small batches | Faster drop in test error; size only shown in figures | Song et al.; Alonso, Millidge, Krichmar, Neftci | Partly: Alonso's group overlaps the Oxford circle. No tuned-baseline replication found |
| Less forgetting | Two alternating 5-class FashionMNIST tasks | Song et al. | An independent benchmark finds no inherent advantage |
| Small data | Better with fewer examples (figure) | Song et al. | None found |
| Changing environments (concept drift) | "Particularly large" gap (figure) | Song et al. | None found |
| Robustness | Mixed, task specific | several | No consistent verdict |
| Arbitrary graphs | PC graphs, small baselines | Salvatori et al. | None found |
| Associative memory | Beats Hopfield nets and backprop autoencoders | Salvatori et al. | PCX (same circle) includes it; I did not check its result |

Details:

- Prospective configuration claims advantages over backprop in online learning, continual
  learning, concept drift, small data and RL, plus a CIFAR-10 CNN. Results are on small
  networks; a 15-layer test is the deepest mentioned in the pages read. Each rule's learning
  rate was tuned separately. Three authors declare shares in Fractile, an AI chip company.
  https://www.bndu.ox.ac.uk/sites/default/files/uploads/PMC7615830.pdf [read]
- Why: PC's update interferes less between weights; advantage largest in deep, narrow,
  pretrained or badly conditioned nets. Theory is linear only; same group.
  https://arxiv.org/html/2605.11911 [read]
- Small mini-batch speed-up for inference learning, parity at large batches.
  https://arxiv.org/abs/2206.00164 [abstract only]
- Millidge calls the low-batch and continual advantages preliminary (2023).
  https://www.beren.io/2023-03-30-Thoughts-on-future-of-PC/ [read]
- Against forgetting: independent single-author review and benchmark (Analytics, Nov 2026).
  Plain local learning (close to discriminative PC) falls from 99.9% to 0% on task 1 after
  one new task; backprop with the same generative replay gets 90.3% vs 86.7%; the gain comes
  from replay, not the local rule. https://www.mdpi.com/2813-2203/5/4/53 [read]
- For, weakly: PC as a replay generator beats a VAE (forgetting 2.1 vs 5.8 on Split-MNIST,
  12.4 vs 24.9 on Split-CIFAR-100). Its own headline percentages do not match its tables.
  PC is only the generator, not the classifier.
  https://arxiv.org/html/2512.00619 [read]
- Robustness: preprocessing defence claims large gains on MNIST and CIFAR-10
  https://arxiv.org/html/2411.00222v1 [secondhand]; Predify adds PC dynamics to CNNs and
  reports modest gains https://arxiv.org/pdf/2106.02749 [secondhand]; graph PC under attack
  https://arxiv.org/abs/2212.04656 [secondhand]
- Arbitrary graphs: https://arxiv.org/abs/2201.13180 [abstract only]
- Associative memory: https://arxiv.org/abs/2109.08063 [secondhand, search summary]
- Out-of-distribution reconstruction: convolutional NGC beats backprop autoencoders
  (trained on SVHN, tested on CIFAR-10, CINIC-10), 32x32 only, proposing group.
  https://arxiv.org/html/2211.12047 [read]
- Sequences: temporal PC as sequential memory. https://arxiv.org/abs/2305.11982
  [abstract only]
- Bidirectional PC (one circuit for recognition and generation).
  https://arxiv.org/abs/2505.23415 [abstract only]

## 4. Critiques and negative results

- No time-complexity advantage for backprop-equivalent variants (Zahid et al.).
  https://arxiv.org/html/2304.02658 [read]
- Under a fixed-prediction assumption with step size 1, PC is algorithmically backprop.
  Rosenbaum, independent of the Oxford group. https://arxiv.org/abs/2106.13082
  [abstract only for the paper; the step-size detail is secondhand from a search summary]
- Depth collapse with skip connections (ResNet-18). https://arxiv.org/html/2407.01163v2 [read]
- Exponential signal decay in digital simulation. https://arxiv.org/html/2505.20137 [read]
- Error decays about one order of magnitude per layer toward the input.
  https://www.mdpi.com/2813-2203/5/4/53 [read]
- Energy imbalance and exploding or vanishing prediction errors.
  https://proceedings.iclr.cc/paper_files/paper/2026/hash/319e084cd710c3db50a9f9dd7a02a9a8-Abstract-Conference.html
  [abstract only]
- Inference landscape grows ill-conditioned with depth and training; muPC does not fix that.
  https://arxiv.org/html/2505.13124v1 [read]
- Networks as commonly trained are unstable in width and depth.
  https://arxiv.org/html/2602.07697v2 [read]
- Innocenti's thesis suggests local algorithms may only scale in practice on non-digital
  hardware. https://arxiv.org/html/2510.23323v2 [read, first part only]

## 5. Software

GitHub numbers from the GitHub API on 2026-12-28 [read]. "Wheel" means on PyPI as a wheel.

| Library | Framework | Licence | Last commit | Stars | Wheel | Conv | Video or sequence |
|---|---|---|---|---|---|---|---|
| PCX (liukidar/pcx) | JAX | Apache-2.0 | 2026-10-26 | 114 | pcx 0.6.3 (2025-03-26) | Conv2d, ConvTranspose, pooling | no recurrent layer seen |
| JPC (thebuckleylab/jpc) | JAX, Equinox | MIT | 2026-10-21 | 95 | none | via Equinox layers (my inference) | no; transformer only in a paper's experiment folder |
| ngc-learn (NACLab) | JAX | BSD-3 | 2026-12-23 | 217 | ngclearn 3.2.4 (2026-11-07) | yes, Hebbian and STDP conv synapses | spiking and dynamical components; no video pipeline seen |
| pcn-torch (emv-dev) | PyTorch | MIT | 2026-12-26 | 4 | pcn-torch 1.1.0 (2026-02-27) | not seen (dense layer sizes) | not seen |
| PRECO (bjornvz) | PyTorch | MIT | 2026-03-13 | 20 | not found | not verified | not seen |
| Torch2PC (RobertRosenbaum) | PyTorch | none declared | 2024-02-13 | 30 | none | yes (nn.Sequential with Conv2d) | TorchSeq2PC.py for Sequential only |
| pypc (infer-actively) | PyTorch | MIT | 2021-01-02 | 74 | none | not verified | no |
| error_based_PC (cgoemaere) | PyTorch notebooks | Apache-2.0 | 2026-06-08 | 12 | none | used for VGG and ResNet | no |
| Prospective-Configuration (YuhangSong) | Python | AGPL-3.0 | 2024-01-12 | 173 | none | paper code | paper code |
| Predify (miladmozafari) | PyTorch | GPL-3.0 | pushed 2026-01-16 | 35 | not checked | wraps CNNs; trained-weight PC dynamics | no |

Sources: https://github.com/liukidar/pcx , https://github.com/thebuckleylab/jpc ,
https://github.com/NACLab/ngc-learn , https://github.com/emv-dev/pcn-torch ,
https://github.com/bjornvz/PRECO , https://github.com/RobertRosenbaum/Torch2PC ,
https://github.com/infer-actively/pypc , https://github.com/cgoemaere/error_based_PC ,
https://github.com/YuhangSong/Prospective-Configuration ,
https://github.com/miladmozafari/predify [all read]

Traps and notes:

- "pcax" is the old name; github.com/liukidar/pcax redirects to pcx. [read]
- PCX needs Python 3.11+. It has no CUDA on native Windows (JAX ships none), so GPU work
  needs WSL2 or Linux. https://github.com/liukidar/pcx [read]
- The PyPI pcx 0.6.3 wheel pins jax<0.5.0; the repo's main branch has no upper pin. A recent
  GPU may need the main branch. https://pypi.org/pypi/pcx/json [read]; whether jax 0.4.x
  runs on an RTX 5090 I did not check.
- "pip install jpc" installs an unrelated GPL JSON-RPC package. JPC installs from source and
  pins jax 0.4.38 to 0.5.2. https://pypi.org/pypi/jpc/json ,
  https://github.com/thebuckleylab/jpc [read]
- The PyPI "pypc" is also unrelated (2015). https://pypi.org/pypi/pypc/json [read]
- ngc-learn's README says current versions need Python 3.12+, NumPy 2.5.2+, JAX 0.11.1+
  (PyPI metadata says Python 3.10+). That may clash with a Kaggle image.
  https://github.com/NACLab/ngc-learn , https://pypi.org/pypi/ngclearn/json [read]
- Offline: pcx, ngclearn, ngcsimlib and pcn-torch have pure-Python wheels, so they can ship
  with downloaded dependency wheels. JPC needs a wheel built from source first. The rest are
  plain source to vendor. (My inference; no offline install was tried.)
- pcn-torch needs only torch, numpy, rich. https://pypi.org/pypi/pcn-torch/json [read]
- A PC inference loop is small to write in plain PyTorch (my inference), so none of these is
  a hard dependency.

## 6. Pretrained weights

- No pretrained PCN vision encoder found, as expected.
- Hugging Face model search for "predictive-coding", "predify", "prednet", "PCN" on
  2026-12-28 showed no PCN vision encoder. PredNet checkpoints exist (dronefreak/OpenSTL-*),
  but PredNet is trained with backprop, so it is not a PCN in the sense used here.
  https://huggingface.co/api/models?search=prednet [read]
- One PC-form language model: https://huggingface.co/mestto/gpt2-epc-124m . The card says no
  licence has been granted. [read]
- Predify wraps already pretrained backprop CNNs; I did not check which of its own weights
  it ships. https://github.com/miladmozafari/predify [repo metadata read]
- This is a search result, not proof of absence.

## What I could not establish

- A like-for-like GPU memory comparison.
- Per-update latency at batch size 1 on a modern GPU (all timings are per epoch, mostly
  batched). This needs our own measurement.
- Any independent, tuned-baseline replication of the online, small-data or continual
  learning advantages.
- Any PCN trained online from a single video stream at useful resolution.
- The figure-only effect sizes in Song et al.
- Code for Meta-PCN.
- Whether 2026 fixes (ePC, Meta-PCN, Error Highways) hold up outside their authors' tests.

## Note on untrusted content

- No fetched page asked for any action. One PubMed Central page returned a browser check
  instead of the article; I used the Oxford unit's copy of the PDF instead.
