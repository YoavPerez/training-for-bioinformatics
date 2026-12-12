# Module 6b: Learned place recognition
**Effort:** basic ~3.5 days (~1.4 weeks at half time; training runs on a CPU: minutes per seed) · deep dive ~4 days · **Phase:** C — Mapping core

## Goal
Train, evaluate and honestly compare your first neural network on SLAM data: a place-recognition descriptor learned from your own Scan Context images, with labels that come from the GNSS/INS trajectory instead of a person, against the hand-crafted Scan Context of module 6. Along the way, learn the workflow every deep-learning researcher needs: tensors and autograd, a training loop, metric learning, invariance by design, data splits that do not leak, and training seeds treated as replicates.

**Builds on:** Scan Context, revisits and evaluation with uncertainty (module 6), hand-crafted features and matching (module 4b), and the train/test thinking you know from statistics. **Used by:** applied-project track B (forest place recognition) and mini-project question 10 (a module 8 deep-dive option).

---

## Segment 1 — Learn

### Basic reading
- [PyTorch — Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) — docs — all parts, from "Quickstart" to "Save & Load Model". Run the code; this is the only PyTorch you need here.
- [CS231n — Convolutional Neural Networks](https://cs231n.github.io/convolutional-networks/) — docs — the convolutional layer (parameter sharing) and the pooling layer
- [Karpathy — A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/) — blog — whole post. The assignment follows its steps 1–3.
- [FaceNet](https://arxiv.org/abs/1503.03832) — paper — Section 3.1 "Triplet Loss" and 3.2 "Triplet Selection"
- [NetVLAD](https://arxiv.org/abs/1511.07247) — paper — Section 4 "Learning from Time Machine data" (labels from GPS: the idea you use here); skim Section 3 "Deep architecture for place recognition"
- [Kapoor & Narayanan — Leakage and the Reproducibility Crisis in ML-based Science](https://arxiv.org/abs/2207.07048) — paper — Section 1 "Overview" and Section 2.4 "Towards a solution: A taxonomy of data leakage"
- [Statistics Done Wrong](https://www.statisticsdonewrong.com/) — free online book — chapter "Pseudoreplication: choose your data wisely" (seeds vs drives as replicates; you meet the whole book again in module 8)
- [OverlapTransformer](https://arxiv.org/abs/2203.03397) and [PointNetVLAD](https://arxiv.org/abs/1804.03492) — papers — abstract and introduction of each: what published learned LiDAR place recognition looks like

### Deep-dive reading
- [Dive into Deep Learning](https://d2l.ai/) — free online book — Ch. 4 "Multilayer Perceptrons" (4.1, 4.3 "Backpropagation", 4.5 "Generalization in Deep Learning"); Ch. 6 "Convolutional Neural Networks" (6.1 "From Fully Connected Layers to Convolutions", 6.5 "Pooling"); 9.5 "Adam and AdamW"; 3.6 "Environment and Distribution Shift"
- [CS231n — Neural Networks Part 3: Learning and Evaluation](https://cs231n.github.io/neural-networks-3/) — docs — sanity checks before learning, and reading the loss curves

Optional: [DiSCO](https://arxiv.org/abs/2010.10949), Sections III-A and III-B (a different route to rotation invariance, through the Fourier transform); [SuperPoint](https://arxiv.org/abs/1712.07629) and [LightGlue](https://arxiv.org/abs/2306.13643), abstract and introduction (learned image features, the camera-side counterpart).

## Segment 2 — Self-check 1: Readiness
Answer the Readiness part of [`quiz/self_check.md`](quiz/self_check.md) before coding, then grade yourself.

## Segment 3 — Build

PyTorch (CPU build) is in the dev image. Everything here trains on a laptop CPU in minutes; no GPU is needed.

### Basic
1. **The learning pieces.** Implement `mine_triplets`, `triplet_loss`, `PlaceNet` and `train_place_net` in [`pipeline/python/slampipe/learned.py`](../../pipeline/python/slampipe/learned.py). `PlaceNet` is yours to design. The tests require that its output does not change when the input's columns are rolled (the same place seen with another heading), and that it stays under 1 M parameters. In the PR, explain in three sentences why your design has that property. `retrieve_top1` and `recall_at_1` are provided: read them, because they define what a correct match is.
2. **Data.** Run the provided `scan_context_dump` tool (it calls your module 6 `makeScanContext`) on drives 0018 and 0027, and use the `prepare` output folders of both drives (0027 from module 6; prepare 0018 now if you have not, see `data/README.md`; any seed: only `gt.tum` and `lidar_times.csv` are read; below they are called `outputs/prep_0018` and `outputs/prep_0027`):
   ```bash
   build/pipeline/apps/scan_context_dump data/kitti/2011_09_30/2011_09_30_drive_0018_sync outputs/sc_0018
   build/pipeline/apps/scan_context_dump data/kitti/2011_09_30/2011_09_30_drive_0027_sync outputs/sc_0027
   ```
   Each dump takes a few minutes per drive (longer on a Windows-mounted folder: file reading dominates). Before you train anything, look at the data (Karpathy step 1): plot the descriptors of one revisit pair on 0027 (two scans less than 5 m apart, more than 30 s apart in time) and of one pair 100 m apart, as images. Write down what you would use to tell them apart.
3. **Baselines first** (Karpathy step 2). Complete [`starter/place_recognition.py`](starter/place_recognition.py). It reports, on the revisits of drive 0027, the recall@1 of your Scan Context (from `sc_top1.csv`) and of your network. *Predict first:* the recall@1 of an untrained network (`--epochs 0`, random weights) compared with Scan Context. Then run it with `--epochs 0` and explain the result.
4. **A leaky split, on purpose.** *Predict first:* will a random 80/20 split of drive 0027's scans (`--leaky`) give a higher or lower recall@1 than training on drive 0018 and testing on 0027? Run both with 3 seeds. Name the leakage type in the Kapoor & Narayanan taxonomy, and say which of the two numbers you would report, and why.
5. **The result.** Train on 0018 and test on 0027 with seeds 0, 1 and 2 (`--train outputs/sc_0018 outputs/prep_0018 --test outputs/sc_0027 outputs/prep_0027`). Report the learned and Scan Context recall@1, with the spread across seeds. Open `outcomes.png`: for one query that only Scan Context got right and one that only your network got right, plot query and match descriptors and explain the failure.

### Deep dive
Optional. Do it after the basic program, or now if you are ahead; your mentor helps you pick the deep dives that fit your applied-project track. Deep dives are independent of each other: each needs only the basic tier.
**Needs:** the basic tier of modules 4b, 6 and 6b.
1. **One ablation.** Choose one: no heading invariance (flatten instead of your invariant step, then test on descriptors with randomly rolled columns), the triplet margin, the positive radius, hard-negative mining (FaceNet 3.2), or the Scan Context side: the paper's fast two-phase search (`scan_context_dump --candidates 10`) instead of the exhaustive default. *Predict first*, then report it (3 seeds for a training change).
2. **More failure cases.** Two more: a second query that only Scan Context got right and a second that only your network got right.
3. **Learned image features.** Read the SuperPoint and LightGlue introductions and write half a page on how you would replace ORB in your module 4b `mono_vo`, and what you would measure to decide if it helped.

### PyTorch focus: reproducible training
- [PyTorch — Save & Load Model](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) — docs — the last part of "Learn the Basics"

Task: training with the same seed must give the same losses (a test checks it). Save the model of your main result (seed 0) as a `state_dict` together with what produced it (commit, drives, `prepare` seed, training arguments), reload it in a fresh process and reproduce its recall@1 exactly. Give the parameter count and the training time per seed in the PR.

### Deliverables
- [ ] `learned.py` and `place_recognition.py` merged through PR review, with your invariance argument
- [ ] Descriptor images (revisit pair, far pair) with your notes
- [ ] Results table: untrained network, leaky split and drive split (3 seeds each), with Scan Context on the same queries, and your predictions
- [ ] Outcome plot and two explained failure cases
- [ ] Deep dive: ablation with prediction (3 seeds for a training change); two more failure cases; the learned-features note
- [ ] Saved and reloaded checkpoint reproducing the main result

### Acceptance criteria
- Tests in `tests/` pass in CI (`python tools/module_tests.py m6b`).
- The reported result uses the drive split; the leaky number appears only as the leakage demonstration.
- Learned-vs-Scan-Context conclusions state the spread across seeds and the number of queries, and only claim a difference larger than both allow.
- Every number is tied to a commit, the training arguments, the drives and the seeds.

## Segment 4 — Self-check 2: Apply
Answer the Apply part of [`quiz/self_check.md`](quiz/self_check.md) using your results, and prepare the "Explain to your mentor" prompts.

## Segment 5 — Review
Tick [`CHECKLIST.md`](CHECKLIST.md), open a PR and request review.

## Where to look if stuck
- Tensors, `nn.Module`, autograd, the optimization loop: PyTorch "Learn the Basics" (Build Model, Autograd, Optimization).
- Which layers keep a column roll a column roll, and which remove it: CS231n "Convolutional Neural Networks" (convolution and pooling) and `padding_mode` in the `torch.nn.Conv2d` documentation. Check your argument with `torch.roll` on a random input before training.
- Training much slower than ~10 minutes per seed: count the multiply-adds per sample of each layer. Along which axis can you pool or stride without breaking the invariance?
- Loss stuck at the margin, or falling to zero while recall stays low: CS231n "Learning and Evaluation" (sanity checks) and Karpathy steps 2–3: overfit a single batch first.
- Positives and negatives from positions: NetVLAD Section 4; FaceNet Section 3.2 for why most random triplets are easy.
- A result that looks too good: Kapoor & Narayanan, Section 2.4.
- Seeds, spread and what counts as a replicate: your module 6 ablation (seeds vs drives) and the GLOSSARY row on replicates.
- Stuck for ~2 hours? Write down what you tried and ask your mentor.
