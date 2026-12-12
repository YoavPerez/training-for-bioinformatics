# Module 6b — Self-check

Answer every question in writing **before** opening the answers file. The questions ask you to *use* the ideas (predict, derive, diagnose, explain a result), not to recall the resources. Answer in your own words, with a sketch or an equation where it helps. Then score yourself:

| Score (per section) | What to do |
|---|---|
| ≥ 80 % | Proceed. |
| 50–79 % | Revisit the pointers listed for the questions you missed, then re-answer them. |
| < 50 % | Revisit the pointers and talk to your mentor before moving on. |

## Self-check 1 — Readiness

**M6B-R01.** Nobody labels which KITTI scans show the same place. Where do the training labels come from in this module, and why is that called weak supervision?

**M6B-R02.** What does the triplet loss ask of the embedding, and what does the margin do?

**M6B-R03.** Late in training most randomly drawn triplets contribute nothing. Why, and what does hard-negative mining change?

**M6B-R04.** Which network operations keep a circular shift of the input's columns a circular shift of the features (equivariance), and which operation turns that into invariance?

**M6B-R05.** You can get heading invariance by design (the architecture) or by data augmentation (training on randomly rolled descriptors). Give one advantage of each.

**M6B-R06.** You split the scans of one drive randomly into 80 % train and 20 % test. Why is the test score not trustworthy, and in which category of the leakage taxonomy does this fall?

**M6B-R07.** Your training loss falls steadily but the test recall does not improve. Give two possible explanations and the first thing you would check for each.

**M6B-R08.** Why do you train with several seeds and report the spread, and how is a training seed different from a second drive as a replicate?

**M6B-R09.** Before tuning anything, you (a) compute recall@1 of a trivial baseline and (b) try to drive the loss on a single batch close to zero. What does each result tell you, and what do you suspect if (b) fails?

**M6B-R10.** *(deep dive)* Your learned descriptor beats Scan Context on drive 0027. Name two reasons you might still ship Scan Context in a product.

## Self-check 2 — Apply

**M6B-A01.** What recall@1 did the untrained network (`--epochs 0`) reach, compared with Scan Context? What does that tell you about your architecture and about the evaluation?

**M6B-A02.** What recall@1 did the leaky split give, against the drive split? Which number goes in a report, and why?

**M6B-A03.** On drive 0027, was the difference between your network and Scan Context larger than the spread across seeds? What would you need before claiming that one is better in general?

**M6B-A04.** Describe one query that only Scan Context got right and one that only your network got right. What was special about each scene?

**M6B-A05.** *(deep dive)* What did your ablation show, and how did it compare with your prediction?

## Explain to your mentor
- Prove, on the whiteboard, that your network's output does not change when the input columns are rolled.
- Present your results as if to the team: question, data split, baselines, result with spread across seeds, failure cases, and what you would try next.
