# A world model such as Cosmos3-Nano: not as it stands

Searched 2026-12-28, after Owen asked "what about using a world model like Cosmos3-Nano".

> **Status.** One helper, one search pass, six questions fixed before the search, then an attack by a second helper
> (section 9: 7 attacks landed, all corrected here). Vendor figures are quoted as the vendor's. Nothing was downloaded
> or run. Good for: deciding whether to spend a day trying it (no). Not good for:
> any claim about how Cosmos3-Nano behaves on a game, since nobody has published that and we have not tried.
> The method is the one written down for the [behavior-based robotics pass](../research_notes/Behavior-based%20robotics/00_question_and_method.md).

## 1. The question and the answer

**Question.** Could a ready-made world model, Cosmos3-Nano in particular, be a useful part of an agent that plays 32
unseen browser games from the screen in real time, with no score given to it?

**Answer. No, not as released.**

- **It cannot be told which key was pressed.** Its action inputs are robot arms, vehicles, hands and camera motion.
  Keyboard and mouse are not among them.
- **It is far too slow to look ahead.** About 3.7 s for a short robot rollout and 46 to 182 s for a general video
  clip, against a decision every 200 ms.
- **Nothing shows it understands a 2D game.** Its own report never mentions games.
- **Even a perfect prediction leaves a step undone.** With no score, something still has to say which predicted
  future is good. Stand-ins exist (go for what is new), and one study measures a gain from them on unseen games that
  wait for each move. In real time, none was found.

Its reading half (text answers about pictures and video) can be loaded and is fast. By its vendor's own table it is
level with an 8B Qwen model on general tests and worse at reading text, and ahead of it at pointing. Our readers, at
4B and 27B, both failed our pointing test, so that one point is worth a line in section 6.

## 2. What Cosmos3-Nano is

| Fact | Value | Seen how |
|---|---|---|
| Maker, release | NVIDIA, 2026-05-31 | [model card](https://huggingface.co/nvidia/Cosmos3-Nano), summary |
| Size | 16B parameters in two towers, "built upon a dense 8B-parameter transformer". Family: Edge 4B, Nano 16B, Super 64B | [technical report](https://arxiv.org/html/2606.02800), text |
| Design | One tower writes text, the other makes pictures, video, sound and actions by diffusion. It starts from Qwen3-VL 8B | report and model card, text |
| Takes | text, pictures, video, action paths | model card, text |
| Gives | text, pictures, video, sound, actions | model card, summary |
| Licence | OpenMDW-1.1. Weights are not gated. The default safety filter is a separate download that asks for access | model card and repository, text |
| Download | about 35 GB | Hugging Face listing, text |
| Memory | 58 GiB at full precision, 31 GiB with part held off the GPU (NVIDIA). 36 to 45 GiB measured by a third party, 9 GiB in a streamed 8-bit mode | [framework README](https://github.com/NVIDIA/cosmos-framework), [Unsloth](https://unsloth.ai/docs/models/cosmos-3), text |

## 3. The six questions

Answers were fixed in advance as: yes, measured (a number on a fetched page); yes, stated (the vendor says so); no (a
page rules it out); not found.

| # | Question | Answer |
|---|---|---|
| W1 | Does it fit our machines? | **Yes on paper,** from measured figures for the model alone, on the 96 GB card beside a 20 GB model. On the 32 GB card beside our reader only in the 8-bit streamed mode, on paper |
| W2 | Can anything useful come back in 200 ms, or in a few seconds? | **No** at 200 ms for the generator. **Yes, measured,** in a few seconds for short robot rollouts and for the reader |
| W3 | Does it take keyboard or mouse actions? | **No** |
| W4 | Any evidence on 2D games or interfaces? | **Not found** |
| W5 | Is its reader better than ours? | **Not found** against our 27B model. Against an 8B Qwen, by the vendor's table: level in general, worse at text, better at pointing and video |
| W6 | Has a world model been used on unseen games with no reward, with a measured gain? | **Yes, measured,** on games that wait for each move. In real time: **not found** |

### W1. Fit

- **96 GB card:** fits beside a 20 GB model even at 58 GiB. Beside a 62 GB model only in a reduced mode.
- **32 GB card here:** about 12 GB is left beside our reader. Only the streamed 8-bit modes are smaller than that
  (Nano 9.0 GiB, Edge 7.6), and those were measured on a 96 GB card. Not tried on 32 GB.
- **Offline:** the weights can be carried in. The container route is taken to be out on Kaggle (a helper's memory, not checked), so it would be a pip install
  with every wheel brought along. Not tried.

### W2. Speed

NVIDIA's own benchmark pages, one RTX PRO 6000, one job at a time:

| Job | Time |
|---|---|
| Nano, picture to 189 frames of video (7.9 s of it), 480p | 182 s in plain PyTorch, 46 s in NVIDIA's fastest listed software |
| Nano, the same at 256p | 14 s, and 5 s |
| Nano, robot rollout from actions | 3.7 s |
| Edge, robot rollout from actions | 0.3 to 1.1 s |
| Nano reader, a one-token answer | 188 ms |
| Nano reader, a 100-token answer | 1.4 s |

- **One variant does run live:** a version retrained and distilled for a two-armed robot gives 20.6 frames a second
  on that card, in chunks of about 0.4 s. It takes that robot's actions and camera paths, and can be driven by a
  joystick. Not keys, and nothing on 2D.
- **For us:** in 3.7 s a game takes 18 decisions. A look ahead that arrives after the moment has passed is advice
  about a screen that is gone.

### W3. Actions

- **Supported:** camera motion, a vehicle, head and hands, and seven named robot arms.
- **Keyboard and mouse:** in neither the model cards nor the report. A search of the whole report for "keyboard" and
  "mouse" found nothing.
- **Teaching it a new action space:** NVIDIA's base action training used 61,300 hours of recordings. Its guide
  budgets one large GPU or several for a retraining of this kind. The hours of data and of GPU time needed for a new
  space were not found.
- **For us:** it would mean recording keys and frames from many games and retraining a 16B model, for games we have,
  to be used on games we have not. D8 holds back much smaller training than that.

### W4. Games

- **The report never mentions games,** gameplay, Minecraft, pixel art or interfaces, and none of its tests of the
  reader is a test on interfaces.
- **One outside use on a game:** a paper retrained the model on 2,946 hours of Minecraft video
  ([Mirror](https://arxiv.org/html/2610.24177v1)). That shows it can learn one 3D game from a great deal of that game.
- **The same paper names a fault that matters for our screens:** the part of Cosmos 3 that packs pictures "does not
  preserve small, high-precision details such as text and the cursor, which matter for computer-use tasks".
- **No independent test** of Cosmos 3 on games or interfaces turned up, in the first search or in the attack.

### W5. As a reader

NVIDIA's own table:

| Test | Nano | Qwen3-VL 8B | Qwen3-VL 32B |
|---|---|---|---|
| Average of 19 tests | 69.6 | 68.9 | 72.8 |
| Reading text in pictures (OCRBench-v2) | 60.1 | 64.1 | 65.9 |
| Video (MVBench) | 73.2 | 69.1 | 72.6 |
| Pointing in 2D (VANTAGE) | 74.8 | 68.6 | 75.6 |

- **Reading text,** which is what our reader does now (the score, the controls): Nano is behind the model it was
  built from.
- **Pointing and video:** Nano is ahead of that 8B model, and at video ahead of the 32B. It is further ahead on
  NVIDIA's groups of robot, driving and warehouse tests. The pointing test is NVIDIA's own. None is a test on games or
  interfaces.
- **Why pointing matters here:** our 4B and 27B readers both failed our pointing test, so "where to point" was never
  built (D30, D33, D34). D33 found the 27B model aims well and picks the wrong thing, and says a larger model is not
  the next step.
- It was not compared with a 27B Qwen3.5 anywhere. Only our own test would settle it (section 6).

### W6. What told the planner which future was good

| Work | What judged a predicted future |
|---|---|
| [DIAMOND](https://arxiv.org/html/2405.12399), a world model per Atari game | A reward model learned from the game's rewards |
| [Dreamer 4](https://arxiv.org/html/2509.24527), Minecraft | A reward model trained on rewards, for a named task |
| [Mirror](https://arxiv.org/html/2610.24177v1), Minecraft on Cosmos 3 | Copying a planner trained on people playing that game |
| [PlaySmith](https://arxiv.org/abs/2611.35702), eight browser games | The declared rules, with score and ending signals supplied |
| [When a Verified World Model Still Loses](https://arxiv.org/abs/2607.14169), board and card games | The game's own value of an ended game, part of the written rules |
| Genie 3 and 4, with an agent inside | A goal given in words, checked by a separate model |
| Matrix-Game, Oasis, GameNGen | Nothing. They draw a world for a person to act in |
| [How Many Exposures Does a World Model Need?](https://arxiv.org/pdf/2611.12324), ARC-AGI-3 grid games | **No score.** Untried actions are ranked by how new their predicted outcome is |
| [RRYagan/gga](https://github.com/RRYagan/gga), an entrant in this contest | No score. Newness of the predicted state, and a "survival" guess taught from still screens, flashes and endings. Its own notes list as a failure that the model's inner space was "meaningless", so the planner "can't select actions". It reports no score |

- **Most working cases had a reward, the rules, or experts to copy.**
- **One did not, and it is measured.** A small model trained beforehand on other grid games, and adjusted after every
  move, made a hand-written explorer about three times as efficient on games it had not seen, by going for what it
  predicted to be new. With the model frozen the gain nearly vanished. 20 games, 10 seeds.
- **Its limits for us:** the games wait for each move, show a 64 by 64 grid of plain colours, and are counted in moves
  and not seconds. The time per move is not reported, and the scores stay very low.

## 4. The control: would something plain do as well?

| Use | The plain way | What is still missing after the model |
|---|---|---|
| Predict the next frames | Copying the last frame is a strong guess over 200 ms on a 2D screen. No one has compared | Which future is good |
| "What does this key do?" | Press it and compare the real frames. Exact, and one step | Nothing to gain unless pressing is dangerous |
| "What do I control?" | Done already, in [sight.py](../../gga_agent/sight.py) | Nothing |
| Avoid death by looking ahead | Carry a moving thing's speed forward from two frames. Not compared | Key actions and an answer in 200 ms. A way to know death is partly in hand: the body sees a return to a start screen (D14) |
| Go toward what is new | Newness of frames already seen needs no model | That new means progress |
| Read the score, the controls, the kind of game | Our reader does it | Something that acts on the reading. Brain 3's slow layer showed no difference in 42 games (D32). Brain 4's use of the reading is not yet compared (D38) |

## 5. The step that stays missing

A world model answers "what happens if". The agent's open question is "which of these do I want". Without a score a
predictor can still serve stand-in aims: a change on the screen, a screen not seen before, not being sent back to a
start screen. One measured gain from such an aim exists, on unseen grid games that wait for each move (section 3,
W6). None was found in real time on browser games, and it is not shown that these stand-ins go with this contest's
scores. A large model that draws the future makes the gap easier to miss, because the pictures look like progress.
The same gap stood behind the predictive coding question ([report](Predictive%20coding%20networks.md)), and it is
the real open problem of this agent, whichever model is put around it.

## 6. What could be feasible, and what each lacks

| Use | Feasible? | Lacks |
|---|---|---|
| The Nano or Edge reader, tried at pointing on our own recorded frames | A 9 GB (Edge) or 35 GB (Nano) download, a time window on the GPU, and a small adapter: `scripts/point_test.py` speaks to an Ollama server and NVIDIA serves this reader another way. Not a world-model use | A pass. D33 found that the 27B model fails by picking the wrong thing, which an 8B reader is unlikely to cure, so the expected result is a fail. The prediction and the rule go in the log first |
| A small predictor written or learned during the game (as PlaySmith's code, or the entrant's small latent model), not Cosmos | Fits the time and the card | A meaning for "good" with no score, and a win over carrying speed forward |
| Camera-motion rollouts in first-person games, from Edge (0.3 to 4.4 s) or the live distilled variant (20.6 frames a second, a robot's view) | On paper only | That our keys match camera motion, that it predicts a drawn game, room on the card, and a judge |

## 7. What would change the answer

- A released world model that takes keyboard and mouse, with weights, that runs near 5 frames a second on a share of
  one card. Matrix-Game 2.0 is of that kind and open: it takes a first picture and keys, and asks for 24 GB. Its tests found
  are on 3D and first-person scenes, with none on a 2D first picture.
- A model that works out its own actions from video with no labels ("latent actions"), shown on unseen 2D games. Not
  examined here.
- A measured case of look-ahead helping on unseen games with a stand-in for the score.
- A game length or a set of rules that gave the agent the score.

## 8. Where the sources disagree

| Point | The disagreement |
|---|---|
| 8B or 16B | Both: 16B in two towers on an 8B base |
| Memory | 58 or 31 GiB (NVIDIA) against 36 GiB (third party). Different software and jobs |
| Speed | 182 s (NVIDIA, plain PyTorch) against 119 s (third party) for the same 189 frames on the same card. Steps and software differ |
| The gain on unseen grid games | Two helpers read the same paper differently: efficiency 0.149 to 0.455 (frozen 0.181) in one reading, 0.17 to 0.52 (frozen 0.21) in the other, which quotes its Table 3. Both are about three times |
| Precision | "Only BF16 precision is tested", yet 8-bit files are published |

## 9. The attack

A second helper was told to find what is wrong with this report: to fetch each figure again by another route, and to
try to break each "not found". Its report is
[adversary_report.md](../research_notes/World%20models%20and%20Cosmos3-Nano/adversary_report.md).

| Attack | Landed? | What changed here |
|---|---|---|
| The video timings carried the wrong frame count (121 for 189) | Landed | Section 3 W2 and section 8 corrected |
| "Without a score, no prediction answers that": a measured gain with no reward exists | Landed | Sections 1, 3 W6 and 5 rewritten. The claim now stands only for real time |
| "Pointing is the one row where it is ahead": three rows are | Landed | Section 3 W5 rewritten |
| The live variant takes camera paths too, not only a robot's actions | Landed | Sections 3 W2 and 6 |
| The reader was set aside without saying that our own readers fail at pointing | Landed | Sections 1, 3 W5 and 6 |
| "Measured" for a fit that was worked out, not measured | Landed | Section 3, W1 |
| The Genie row said nothing judged its futures | Landed | Section 3, W6 |
| Six smaller points of wording | Glanced | Taken in: the software range behind "minutes", the fault with small text, Matrix-Game, the Kaggle container, the entrant's own failure note, D32 and D38 |
| No keyboard or mouse anywhere; the licence; sizes and dates; memory; reader speed; the table's figures | Missed | Survived this attack |

The answer in section 1 survived on its deciding point: nowhere in the cards, the code, the guides or the community
copies is there a keyboard or mouse input.

## 10. Not established

- How Cosmos 3 behaves on any 2D game, in prediction or in reading. Nobody has published it and we did not run it.
- Memory and speed on the 5090, or when sharing a card with another model.
- The GPU hours to teach it a new action space.
- Whether a safety filter behind an access request counts as "free and open to all" under the contest rules.
- That Kaggle notebooks cannot run containers is from a helper's memory, not checked.
- Models that work out their own actions from video were not examined.

## 11. The notes behind this

[cosmos3_nano_and_world_models.md](../research_notes/World%20models%20and%20Cosmos3-Nano/cosmos3_nano_and_world_models.md):
the six questions as fixed, every figure with its page and how it was seen, the search log with its failures. Its
frame counts for the video timings are wrong where this report is now right (see section 9).
[adversary_report.md](../research_notes/World%20models%20and%20Cosmos3-Nano/adversary_report.md): the attack.
