# Module 6b — Self-check answers

Answers and pointers only. If you missed one, read the pointer, not just the answer.

## Self-check 1 — Readiness
**M6B-R01.** From the GNSS/INS positions: scans a few metres apart are positives, scans far apart negatives. The labels are noisy and indirect (position, not view), hence weak. See: netvlad_paper — Section 4 "Learning from Time Machine data"
**M6B-R02.** Same-place pairs closer than different-place pairs by at least the margin; the margin stops the trivial solution and sets how far apart places must be. See: facenet_paper — Section 3.1 "Triplet Loss"
**M6B-R03.** They already satisfy the margin, so their loss and gradient are zero. Hard-negative mining picks triplets that violate it, so every step learns something. See: facenet_paper — Section 3.2 "Triplet Selection"
**M6B-R04.** Convolutions with circular padding along the columns and no stride there, and pointwise layers (ReLU, BatchNorm); pooling over all columns (max or mean) gives invariance. See: cs231n_cnn — convolution and pooling layers
**M6B-R05.** Design: exact invariance, no data or capacity spent learning it. Augmentation: works for any architecture and for transformations that are hard to build in. See: cs231n_cnn — pooling layer
**M6B-R06.** Neighbouring scans are near duplicates, so the test scans have near copies in training: nonindependence of train and test (L3.2), close to duplicates (L1.4). See: leakage_paper — Section 2.4
**M6B-R07.** Overfitting (train/val gap: check the loss on held-out data) or a train/test mismatch, e.g. a bug in the evaluation or the labels (check a baseline). See: karpathy_recipe — "Overfit" and "Set up the end-to-end training/evaluation skeleton"
**M6B-R08.** Training is random (initialization, batches), so one run can be lucky. Seeds are like technical replicates; drives are like biological ones and test generalization. See: statistics_done_wrong — "Pseudoreplication: choose your data wisely"
**M6B-R09.** (a) What "good" means and that the evaluation works; (b) that model and loss can learn. If (b) fails: wrong triplets, a loss sign, detached tensors, learning rate. See: karpathy_recipe — steps 2 and 3
**M6B-R10.** No training data or retraining needed, predictable behaviour in new environments, cheap to run, easy to debug. Learned models can fail silently under distribution shift. See: d2l_book — 3.6 "Environment and Distribution Shift"

## Self-check 2 — Apply
**M6B-A01.** Depends on your run. A random but invariant network already orders places somewhat; it is a floor that a trained model must beat clearly. See: karpathy_recipe — "get dumb baselines"
**M6B-A02.** The leaky split is much higher; report the drive split, because only it measures recognition of unseen places. See: leakage_paper — Section 2.4
**M6B-A03.** Depends on your run. A general claim needs more test drives (the unit of replication) and a difference larger than the seed spread. See: statistics_done_wrong — "Pseudoreplication: choose your data wisely"
**M6B-A04.** Depends on your run; typical: open roads with little structure, dynamic objects, or a revisit from the opposite lane. See: overlaptransformer_paper — Introduction
**M6B-A05.** Depends on your ablation; compare with your prediction and the seed spread. See: karpathy_recipe — "Regularize" and "Tune"
