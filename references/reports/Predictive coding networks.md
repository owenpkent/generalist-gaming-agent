# Predictive coding networks for the gaming agent: a feasibility study

Written 2026-12-28, after Owen asked whether predictive coding networks could be used in the agent. The notes behind
each section are in [research_notes/Predictive coding networks/](../research_notes/Predictive%20coding%20networks/).

## 1. The question and the answer

**Question.** Could a predictive coding network be a useful part of an agent that plays 32 unseen browser games from
the screen, in real time, for 10 minutes each, by 2027-03-01?

**Answer. Not as a part of the agent.** Four reasons, each taken up below:

- **No precedent.** The search found no predictive coding network that has learned a video game from pixels, and none
  that learned anything useful from one stream of frames in a few thousand steps.
- **The advantage it is known for is thin.** Faster learning one example at a time, and less forgetting, were measured
  on very small networks by the group that proposed the method. No reproduction from outside was found.
- **A game is too short.** 10 minutes is 3,000 decisions. A small network could take one update per decision, but so
  could a backprop network of the same size, for less compute, and no result says the first learns more from them.
- **The signals have cheaper sources.** What the player controls, what is new and whether the game has ended can be
  had from pressing a key and comparing pictures, which the agent does already.

**One use is feasible:** a comparison offline, on frames recorded from our own games, of a predictive coding network
against a backprop network of the same size (section 9). It would not change the agent. As far as the search shows,
nobody has published that measurement.

## 2. The setting

What the contest fixes ([PLAN.md](../../PLAN.md)):

| Fact | Consequence for a network that learns |
|---|---|
| 32 games, 28 of them never seen, no game named to the agent (D6) | Nothing can be trained on the game being played before it starts |
| One decision every 200 ms, the game never pauses | Any learning step shares those 200 ms with seeing and acting |
| 10 minutes a game (the organisers' figure) | 3,000 decisions a game, all from one stream, each frame like the one before |
| The agent is not given the score | Nothing to reinforce. Only prediction of the screen can be learned |
| One agent plays all 32 games in a row | About 96,000 decisions in all, across different games, if anything is carried over |
| One 96 GB GPU, no internet, 9 hours | The vision model takes most of the GPU. Every library must be carried in |

What the agent does now. Its sight is [sight.py](../../gga_agent/sight.py): 63 lines of numpy on pictures shrunk to
160 pixels wide, which finds what moved and what moved along with a key. The skills of brain 2 are built on that, and
a local vision model reads the controls text (brain 4, D38) or the score (brain 3, D28). No part of the agent learns
weights, before or during play (D8).

So the place a predictive coding network could take is narrow: a small network that watches the frames and the keys
during play, learns to predict the next frame, and hands the skills a better answer than differencing does to one of
three questions. What do I control? What here is new? Has the game ended?

## 3. What a predictive coding network is

This section is background from general knowledge of the field. The papers named in it were not fetched for it.

- **The idea.** Every layer of the network predicts the activity of the layer below it. The difference between the
  prediction and the actual activity is that layer's prediction error. The network works to make all the errors small
  (Rao and Ballard 1999).
- **Two steps instead of a backward pass.** With the data held fixed at one end:
  1. *Inference.* The activities of the hidden layers are adjusted, a little at a time for T steps, to reduce the
     errors. Each unit needs only its own error and the error of the layer it predicts.
  2. *Learning.* Each weight then changes by the error on one side of it times the activity on the other. Nothing
     travels back through the whole network.
- **Why people want it.** The learning rule is local, which suits brains and special hardware. Under some conditions
  the updates equal those of backprop (Whittington and Bogacz 2017). Where they differ, the claim is that the
  activities first move to where they should be after learning and the weights follow, so that one update disturbs
  what was learned before less than a backprop update does ("prospective configuration", Song et al. 2024).
- **Why it costs more.** One weight update needs T passes of inference, and an error moves about one layer per pass,
  so T grows with depth. On a GPU, which runs backprop very well, the local rule saves nothing.
- **Two directions.** A network built to classify predicts in one ordinary forward pass once trained, so the cost
  falls on learning. A network built to generate (to predict pixels from causes) must also iterate to see, each time.
- **Variants met in the search:** incremental (weights change at every inference step), error-based (ePC, which gives
  up the local rule for speed), temporal (predicts the next state, like a Kalman filter), and neural generative coding
  (Ororbia's family, used for the control agents in section 5.4).

What it is not:

| Name | Why it is a different thing |
|---|---|
| Contrastive predictive coding (CPC, and CURL or ATC in reinforcement learning) | An ordinary loss trained with backprop. Shares only the words |
| PredNet | A frame predictor wired like predictive coding and trained with backprop |
| Active inference | A theory of how to act. Its agents are often built from other machinery: AXIOM uses mixture models |
| Equilibrium propagation | A close cousin with its own learning rule. The one full ImageNet result uses it |

## 4. How the search was done, and how far to trust it

- **Three helpers,** one theme each, on the open web: how well such networks work and what they cost; their use to
  act, in games and control; learning during play and what it would have to beat.
- **No paper was read in full.** Most pages were seen through a fetch tool that summarises them, and long papers only
  in part. Every line in the notes says how it was seen: read, abstract only, or secondhand.
- **Arithmetic by a helper is marked** "estimate" here. None of it was measured.
- **"Not found" means the searches did not find it.** It is not proof that it does not exist.
- **The contest's forum could not be opened** by the helpers.
- **A fourth helper then checked the numbers this document leans on** against the text of the pages: 40 checks, 38
  held and 2 differed. Both are corrected here, and what was checked is in
  [checked_numbers.md](../research_notes/Predictive%20coding%20networks/checked_numbers.md). One source [9] could be
  checked only through the summarising tool.
- A number from this document still goes into a decision only after its source has been read.

## 5. What is known

### 5.1 Size and accuracy

Test accuracy in percent, from the largest benchmark of these networks (PCX, Pinchetti et al., ICLR 2025 [1]):

| Network, data | Best predictive coding | Plain predictive coding | Best backprop |
|---|---|---|---|
| VGG-5, CIFAR-10 | 89.47 | 86.61 | 89.43 |
| VGG-7, CIFAR-100 | 64.76 | 56.80 | 65.36 |
| VGG-9, Tiny ImageNet | 41.59 | 39.64 | 45.66 |
| ResNet-18, CIFAR-10 | 70.44 | 43.19 | 93.21 |
| ResNet-18, Tiny ImageNet | 15.95 | 9.52 | 58.00 |

- **Up to 5 to 7 layers it about matches backprop.** Beyond that it gets worse with depth, the reverse of backprop.
  The benchmark's authors call this the most important open problem.
- **"Best" is a different variant in each row,** so no one form of predictive coding does this well throughout.
- **Fixes from 2025 and 2026 close most of the gap,** by their own authors' accounts: ResNet-18 on CIFAR-10 at 91.96
  against 93.13 [2], and at 92.17 against 92.36 with the error-based form [3]. In [2], plain predictive coding on the
  same network stays at 15.63%.
- **Full ImageNet: one result.** A 10 layer network, top-5 error 13.23% against 12.20%, trained by equilibrium
  propagation in about 18 days against 36 hours [4].
- **No pretrained weights.** A search of Hugging Face found no predictive coding vision network to start from.
- **For us:** depth is not the issue, since a network that must learn in 3,000 updates is small. What matters is that
  there is nothing ready-made, and nothing in accuracy to gain.

### 5.2 Cost

Seconds per epoch on a GPU, as published:

| Setting | Backprop | Predictive coding | Times slower | Source |
|---|---|---|---|---|
| Small fully connected, FashionMNIST | 1.82 | 1.94 | 1.1 | [1] |
| AlexNet, CIFAR-10 | 1.04 | 3.86 | 3.7 | [1] |
| VGG-5, CIFAR-100 | 1.61 | 5.33 | 3.3 | [1] |
| VGG-7, Tiny ImageNet | 7.59 | 54.60 | 7.2 | [1] |
| ResNet-18, CIFAR-10, plain (reaches 15.63%) | 2.78 | 14.92 | 5.4 | [2] |
| ResNet-18, CIFAR-10, the variant that reaches 91.96% | 2.78 | 22.14 | 8.0 | [2] |

- **Hardware:** an A100 for [1], an H100 for [2]. The batch size behind the timings in [1] is not stated.
- **Inference steps per update:** 4 to 24 for classifiers in the benchmark [1], 60 in a convolutional generative
  network [5], thousands when a deep network is run to full rest.
- **The variants that reproduce backprop cannot be faster than it,** even with every layer computed at once [6].
- **Ways to cut the cost give something up:** the error-based form needs far fewer steps and loses the local rule [3];
  a one-step form is fast and loses much accuracy on deep networks.
- **One paper finds the opposite:** predictive coding twice as fast as backprop on a VGG-5, with 4 steps [7].
- **Not found:** any timing at batch size 1, which is our case.

### 5.3 The claimed advantages, and who checked them

| Claim | Evidence | Checked from outside? |
|---|---|---|
| Learns faster one example at a time | A fully connected network of 4 layers and 32 hidden units on FashionMNIST. The size of the gain is in a figure, not in the text [8] | No reproduction found |
| Forgets less | Two tasks of 5 classes, taken in turns [8] | An independent benchmark found no advantage: the gain came from replay [9] |
| Copes with a changing world | Output meanings reshuffled every 64 epochs, tiny network [8] | None found |
| Learns from little data | A figure [8] | None found |
| Better on a convolutional network | CIFAR-10, batch 200, about 2.5 points ahead [8] | A small study reproduced the gap, and found backprop ahead by 0.42 once both had the same output layer [10] |

- **"Online" in the main paper is not our case.** It means 64 passes over a shuffled set of 60,000 pictures, with the
  learning rate searched separately for each rule. A game gives one pass over frames that each look like the last,
  and no chance to search for a learning rate.
- **Three of its authors hold shares in a chip company,** by the paper's own statement.
- **A 2023 note by one of the field's own authors** calls the small-batch and forgetting advantages preliminary [11].

### 5.4 Acting: games and control

| Work | A predictive coding network? | From pixels? | Task | Experience |
|---|---|---|---|---|
| ANGC (Ororbia and Mali 2022) [12] | yes | no, small state vectors | cartpole, mountain car, lunar lander, robot arm | 1,000 episodes |
| Deep active inference, Car Racing (2021) [13] | no | yes | one driving game | up to 1,000 episodes, and 10,000 human steps |
| Fountas et al. 2020 [14] | no | yes | dSprites, Animal-AI | 2,000,000 learning steps |
| Friston et al. 2024 [15] | no | yes | home-made Pong and Breakout | 1,024 and 2,048 frames, picked by reward |
| AXIOM (2025) [16] | no, mixture models | yes | 10 games made by its authors | 10,000 steps |

- **No predictive coding network was found playing from pixels.** The one well-known control agent of that kind names
  pixels as future work.
- **AXIOM is the nearest claim to our setting, and does not fit as published:**
  - It uses the reward, in its model and in its planning. Our agent has none.
  - It learns in 10,000 steps, which is about 33 minutes at 5 decisions a second.
  - On an A100 it takes 18 ms to update and 252 to 534 ms to plan each step.
  - Its games were built with its assumptions in mind (plain shapes of one colour, one player, smooth paths), and its
    own limits section leaves Atari for later work.
  - Its code is under a licence for academic and nonprofit research only.
  - No reproduction or follow-up from 2026 was found.
- **No entrant in this contest was found using either method,** with the forum unread.

### 5.5 Predicting frames

- **PredNet copies the last frame when little moves,** and falls back to copying within about two steps of looking
  ahead [17]. Menus, waiting screens and still backgrounds are that case.
- **Temporal predictive coding** about matches a Kalman filter on small linear systems, and learns motion filters from
  natural film. Its size and speed on video were not established: the pages were blocked.
- **Not found:** any network with the local rule predicting game frames, online or not, or a speed figure for one.

### 5.6 Learning during play: what a few thousand frames buy

- **With a reward, and far more frames:** the Atari agents that learn from little data use 100,000 steps and many
  updates per step from a replay store. Ours is 3% of that per game, with no reward and no time to replay.
- **Streaming reinforcement learning** now works without a replay store, over tens of millions of frames, and it
  needs the reward [18].
- **The strongest evidence that learning in play helps is backprop with pretraining.** A 35.3M parameter network,
  trained beforehand on other games, takes 20 gradient steps after every move. Its accuracy on the cells that change,
  averaged over the first 100 exposures, is 73.8% against 18.4% frozen, on turn-based grid games [19]. Time per step was not seen; a helper's rough
  estimate is 0.1 to 0.2 s on an idle top GPU, so it would not fit beside a large vision model at our pace.
- **The cheap precedent:** the winner of the ARC-AGI-3 preview trains a 4 layer convolutional network from nothing
  during play to predict which actions change the frame [20]. Turn-based, backprop.
- **Mixing the two,** backprop beforehand and predictive coding updates after, exists only in its basic form:
  supervised, batch 128, MNIST and CIFAR, and behind backprop on the deeper networks [7].

### 5.7 The signals without a network

- **What moves:** on eight Atari games a plain background difference scored about 88 (average F), against 39 for a
  learned detector without motion help and 85 with it, over the same eight games [21].
- **What I control:** the learned method of record used 2,000,000 samples and, learning online, reached precision
  0.217 and recall 0.356 [22]. Pressing a key and comparing with what moves anyway is the few-thousand-frame method.
  It fails when the whole picture scrolls.
- **What is new:** curiosity from prediction error is drawn to anything on the screen that the agent can set off [23].
- **Has the game ended:** no work was found that tells this from prediction error. A jump in surprise cannot tell a
  game over from a new level, an explosion or a menu. The body already asks a plainer question: does this look like a
  screen we started from (D14)?

## 6. Feasibility, use by use

| Use | Verdict | The deciding fact |
|---|---|---|
| 1. Learns during play, from nothing, and its error tells the agent what it controls, what is new, or that the game ended | No | Section 5.3: the advantage is unproven at any size like ours. Section 5.7: each signal has a cheaper source |
| 2. A whole agent by active inference, after AXIOM | No | Needs the reward, 33 minutes a game, half a second to plan, and a licence we cannot use |
| 3. The training rule for a model trained beforehand (the plan in D26) | No | Section 5.2: 1.1 to 7 times slower, no gain in accuracy, no weights to start from |
| 4. Trained beforehand with backprop, adjusted in play by predictive coding updates | Not shown | One paper, supervised, no stream, no games. It rests on use 3's training being done first, which D8 holds back |
| 5. An offline comparison on recorded frames of our own games | Feasible | Touches nothing in the agent. See section 9 |

Use 1 is the one most worth a second look, because it is the only one that would give the agent something it lacks: a
model of what moves by itself, which is what differencing cannot tell apart when the picture scrolls. But a small
backprop network gives the same thing, and that has to be shown useful first. The order is therefore: differencing
(built), then a small learned predictor of any kind, and only then the question of which rule trains it.

## 7. The time budget, worked through

All of this is a helper's estimate. Nothing was timed.

- **The network:** 64 by 64 colour frames, four convolution layers of 32, 64, 128 and 128 channels. One forward pass
  is about 12.7 million multiply-adds.
- **One update at 20 inference steps:** about 510 million. On four cores that is 5 to 21 ms, before any overhead from
  the library. On a GPU at batch size 1 the arithmetic is nothing and the cost is starting each small operation: a
  guess of 4 to 20 ms.
- **So one update per decision fits** in the 200 ms, with room. That makes 3,000 updates a game.
- **Published figures agree in scale:** a VGG-5 update comes to about 14 ms from the benchmark's epoch times, against
  4 ms for backprop [1], if its timings used the batch of 128 that its accuracy runs did. The paper does not say.
- **What this shows:** speed does not rule it out. The same sum for a backprop network of the same size is a tenth of
  the work, so the predictive coding network has to learn more per update to be worth it, and that is the unproven part.

## 8. What it would cost to put in the agent

- **A new dependency in the submission.** The maintained libraries are JAX (section 12), which has no CUDA on native
  Windows, so it would run in WSL here. No offline install was tried. A plain PyTorch loop is small enough to write
  ourselves.
- **A share of the GPU or the cores,** which the vision model and the games already use (D22).
- **A layer that must earn its place** (working rule 5) against a base with no learning at all.
- **Thresholds on a surprise signal.** Each one fires wrongly on a new level, an explosion or a menu, and each would
  need its own tripped test (AGENTS.md).
- **Carry-over between games.** A network that keeps its weights from the last game brings that game's habits into
  the next, and one that forgets them starts each game blind. Either choice has to be made on purpose and tested.
- **Time.** The first submission is due by Jan 11 and brain 4 is unfinished.

## 9. The experiment that is feasible

An offline comparison. It does not change the agent and does not rank versions (D11).

| Part | Choice |
|---|---|
| Frames | Recorded from our own games with `play_ours.sh GAME MINUTES --record DIR`, one stream a game, in the order played |
| Question put to each learner | Given the frame and the key, where does the picture change? |
| Learner A | A small convolutional network trained by backprop, one update a frame |
| Learner B | The same network trained by predictive coding, one update a frame |
| No learning | The differencing in `sight.py` |
| Marked | After 500, 1,500 and 3,000 frames, on the frames that follow, never on frames already used |
| Written first | The prediction and what counts as better, in [experiments/log.md](../../experiments/log.md), as for any comparison |
| Also recorded | Time per update for each learner, at batch size 1, on the cores and on the GPU. Nobody has published it |

- **What it could show:** whether the advantage claimed at batch size 1 appears on a stream of game frames. Either
  answer is new, by this search.
- **What it could not show:** that the agent would score higher. For that a learner must first beat differencing, and
  then be compared on games with new seeds.
- **My prediction, for the record:** the two learners end close together, and neither beats differencing on our four
  games, where little scrolls. If so, the question is closed cheaply.
- **Cost:** two to three days, my estimate. Our four games are few and plain, so a null result there says little
  about games that scroll.

## 10. What would change the answer

- A result from outside the proposing groups in which a predictive coding network learns from one correlated stream
  faster than a backprop network of the same size.
- Our own experiment (section 9) showing it.
- Weights trained on many games that adapt by predictive coding updates. None was found.
- A game length far beyond 10 minutes, or a score handed to the agent. Neither is the contest.

## 11. Where the sources disagree

| Point | The disagreement |
|---|---|
| Cost against backprop | The benchmark has predictive coding 3.3 times slower on VGG-5 [1]. Another paper has it twice as fast, with 4 steps on an older GPU [7] |
| The CIFAR-10 result of Song et al. | Reproduced at about 2.5 points, then reversed to 0.42 for backprop with the same output layer on both [10]. Three seeds, not reviewed |
| Forgetting | Less of it, says the main paper [8]. No inherent advantage, says an independent benchmark [9] |
| AXIOM | Its headline has it ahead of BBF and DreamerV3. Its table has it behind on two games and level on two, on games built around its assumptions [16] |

## 12. Software

Checked on GitHub on 2026-12-28 by a helper. None was installed.

| Library | Built on | Licence | Last commit | Convolutions | Note |
|---|---|---|---|---|---|
| [PCX](https://github.com/liukidar/pcx) | JAX | Apache-2.0 | 2026-10-26 | yes | The benchmark's own. The PyPI wheel pins an old JAX |
| [ngc-learn](https://github.com/NACLab/ngc-learn) | JAX | BSD-3 | 2026-12-23 | yes | Wants Python 3.12 and a recent JAX |
| [JPC](https://github.com/thebuckleylab/jpc) | JAX, Equinox | MIT | 2026-10-21 | through Equinox | `pip install jpc` fetches an unrelated package |
| [pcn-torch](https://github.com/emv-dev/pcn-torch) | PyTorch | MIT | 2026-12-26 | not seen | Small, 4 stars |
| [Torch2PC](https://github.com/RobertRosenbaum/Torch2PC) | PyTorch | none stated | 2024-02-13 | yes | No licence, so not usable in a public MIT repo |
| [AXIOM](https://github.com/VersesTech/axiom) | JAX | academic research only | not noted | not a PCN | Keep out of the repo and the submission |

None offers a pipeline for video. For the experiment in section 9, a loop written by us in PyTorch avoids all of them.

## 13. Not established

- Any timing of a predictive coding network at batch size 1.
- Memory use against backprop, like for like.
- Whether the 2026 fixes for depth hold outside their authors' tests.
- The size and speed of temporal predictive coding on video.
- What the contest's forum says about any of this.
- How well any method finds the controlled thing in under a few thousand frames, measured across many games.

## 14. Sources

How each was seen is in the notes. Links are to the pages the helpers used.

1. Pinchetti et al., "Benchmarking Predictive Coding Networks Made Simple" (PCX), ICLR 2025. [arXiv 2407.01163](https://arxiv.org/html/2407.01163v2)
2. Qi, Forasassi, Lukasiewicz, Salvatori, 2025. [arXiv 2506.23800](https://arxiv.org/html/2506.23800v3)
3. Goemaere et al., error-based predictive coding (ePC), 2025 to 2026. [arXiv 2505.20137](https://arxiv.org/html/2505.20137)
4. Kerjan, Hoier, Scellier, 2026. [arXiv 2606.03584](https://arxiv.org/html/2606.03584)
5. Convolutional neural generative coding. [arXiv 2211.12047](https://arxiv.org/html/2211.12047)
6. Zahid, Guo, Fountas, "Predictive coding as a neuromorphic alternative to backpropagation: a critical evaluation", Neural Computation 2023. [arXiv 2304.02658](https://arxiv.org/html/2304.02658)
7. Cardoni and Leroux, 2025. [arXiv 2509.20269](https://arxiv.org/pdf/2509.20269)
8. Song et al., "Inferring neural activity before plasticity", Nature Neuroscience 2024. [author copy](https://www.bndu.ox.ac.uk/sites/default/files/uploads/PMC7615830.pdf)
9. Independent review and benchmark of local learning, Analytics, 2026. [MDPI](https://www.mdpi.com/2813-2203/5/4/53)
10. A reproduction study of [8], not reviewed. [GitHub](https://github.com/kings-ty/prospective-configuration-study)
11. Millidge, "Thoughts on the future of predictive coding", 2023. [blog](https://www.beren.io/2023-03-30-Thoughts-on-future-of-PC/)
12. Ororbia and Mali, "Backprop-free reinforcement learning with active neural generative coding", AAAI 2022. [arXiv 2107.07046](https://ar5iv.labs.arxiv.org/html/2107.07046)
13. Deep active inference on Car Racing, 2021. [arXiv 2109.04155](https://arxiv.org/html/2109.04155)
14. Fountas et al., "Deep active inference agents using Monte-Carlo methods", 2020. [arXiv 2006.04176](https://arxiv.org/pdf/2006.04176)
15. Friston et al., renormalising generative models, 2024. [arXiv 2407.20292](https://arxiv.org/abs/2407.20292)
16. AXIOM, VERSES, 2025. [arXiv 2505.24784](https://arxiv.org/html/2505.24784v1), [licence](https://raw.githubusercontent.com/VersesTech/axiom/main/LICENSE)
17. Rane et al., a critique of PredNet, 2019. [arXiv 1906.11902](https://arxiv.org/html/1906.11902)
18. Elsayed, Vasan, Mahmood, "Streaming Deep Reinforcement Learning Finally Works", 2024. [arXiv 2410.14606](https://arxiv.org/abs/2410.14606)
19. Onoda et al., "How Many Exposures Does a World Model Need?", 2026. [arXiv 2611.12324](https://arxiv.org/html/2611.12324)
20. StochasticGoose, ARC-AGI-3 preview. [code](https://github.com/DriesSmit/ARC3-solution)
21. MOC, object detection on Atari with motion. [arXiv 2211.09771](https://arxiv.org/html/2211.09771v3)
22. Bellemare, Veness, Bowling, "Investigating Contingency Awareness Using Atari 2600 Games", AAAI 2012. [PDF](https://cdn.aaai.org/ojs/8321/8321-13-11849-1-2-20201228.pdf)
23. Burda et al., "Large-Scale Study of Curiosity-Driven Learning", 2018. [arXiv 1808.04355](https://ar5iv.labs.arxiv.org/html/1808.04355)

## 15. The notes behind this

- [checked_numbers.md](../research_notes/Predictive%20coding%20networks/checked_numbers.md): the check of this
  document's numbers against the pages, with the quotes.
- [state_cost_software.md](../research_notes/Predictive%20coding%20networks/state_cost_software.md): size, cost,
  critiques, and the full table of libraries.
- [games_control_video.md](../research_notes/Predictive%20coding%20networks/games_control_video.md): agents that act,
  frame prediction, prediction error as a signal, AXIOM in detail.
- [online_learning_during_play.md](../research_notes/Predictive%20coding%20networks/online_learning_during_play.md):
  what was measured online, the time budget, and the backprop work to beat.
