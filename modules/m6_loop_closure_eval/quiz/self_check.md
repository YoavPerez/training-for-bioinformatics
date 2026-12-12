# Module 6 — Self-check

Answer every question in writing **before** opening the answers file. The questions ask you to *use* the ideas (predict, derive, diagnose, explain a result), not to recall the resources. Answer in your own words, with a sketch or an equation where it helps. Then score yourself:

| Score (per section) | What to do |
|---|---|
| ≥ 80 % | Proceed. |
| 50–79 % | Revisit the pointers listed for the questions you missed, then re-answer them. |
| < 50 % | Revisit the pointers and talk to your mentor before moving on. |

## Self-check 1 — Readiness

**M6-R01.** A Scan Context cell stores the maximum point height in its ring × sector bin. A truck parked during the first visit is gone at the revisit. Which cells change, and why does the descriptor often still match?

**M6-R02.** How does Scan Context achieve invariance to the sensor's heading at a revisit?

**M6-R03.** Why do loop candidates need geometric verification before they enter the graph?

**M6-R04.** Huber vs Cauchy (or Geman-McClure): which one can effectively ignore a grossly wrong constraint, and why?

**M6-R05.** Two odometry runs have the same RPE over 100 m, but one has ATE 2 m and the other 20 m. How is that possible, and which metric would you report to someone building a map?

**M6-R06.** Why is a trajectory aligned (SE(3) or Sim(3)) before computing ATE, and when must you not align?

**M6-R07.** Why does the KITTI benchmark report drift as an average percentage over many 100–800 m segments rather than as one end-to-end error?

**M6-R08.** You have 3 runs per configuration. Why is a single mean ATE not enough to claim configuration A beats B?

**M6-R09.** Scan Context first retrieves candidates with a cheap key and only then aligns full descriptors. Which bioinformatics search strategy has the same two-phase structure, and what does each phase buy?

**M6-R10.** *(deep dive)* A point map and an occupancy map (OctoMap) of the same street: what does the occupancy map store that the point map does not, and what does that give you for a car that has since driven away?

**M6-R11.** *(deep dive)* A TSDF voxel next to a wall gets two measurements: one puts the surface 2 cm in front of the voxel, a noisier one from farther away puts it 6 cm behind. What does the voxel store after both, and why is a weighted average the right way to merge them?

**M6-R12.** *(deep dive)* Scan Context is hand-crafted. What does a learned descriptor such as PointNetVLAD need before you can use it, that Scan Context does not?

## Self-check 2 — Apply

**M6-A01.** Which kernel did you choose for `addLoop`, and what did the false-loop experiment show for each kernel you tried?

**M6-A02.** How many loops did your pipeline detect and accept on drive 0027, and how many candidates did verification reject? Pick one rejected candidate: was rejecting it right, and how do you know?

**M6-A03.** In your ablation, which component changed ATE the most, and was the difference outside the CIs?

**M6-A04.** Did deskewing help on drive 0027? What does that tell you about the sweep assumption in `run_pipeline`?

**M6-A05.** Name one failure case you found and the evidence for its cause.

## Explain to your mentor
- Walk through your evaluation report as if presenting it to the team: question, setup, results with uncertainty, failure cases.
- Show the false-loop experiment and explain the shape of the kernels' influence functions.
