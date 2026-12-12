# Module 4 — Self-check

Answer every question in writing **before** opening the answers file. The questions ask you to *use* the ideas (predict, derive, diagnose, explain a result), not to recall the resources. Answer in your own words, with a sketch or an equation where it helps. Then score yourself:

| Score (per section) | What to do |
|---|---|
| ≥ 80 % | Proceed. |
| 50–79 % | Revisit the pointers listed for the questions you missed, then re-answer them. |
| < 50 % | Revisit the pointers and talk to your mentor before moving on. |

## Self-check 1 — Readiness

**M4-R01.** If you knew the correct correspondences between two point sets, why could you get the best rigid transform in one step? What is that step, and why does ICP iterate anyway?

**M4-R02.** ICP started 5 m off converges to a wrong pose. Which of its two alternating steps produces the error, and why do more iterations not fix it?

**M4-R03.** Write the point-to-plane residual for a source point p (after transform) matched to target point q with normal n.

**M4-R04.** Why can point-to-plane ICP slide along a long flat wall or in a tunnel? How would you see it in the 6×6 system you solve?

**M4-R05.** What does a maximum correspondence distance trade off?

**M4-R06.** What is the effect of a Huber (or other robust) kernel on the normal equations?

**M4-R07.** Your odometry matches each scan against a local map that grows every frame and drops old points. Would you index that map with a KD-tree or a voxel hash map, and what do you give up?

**M4-R08.** *(deep dive)* How does a sampling profiler like `perf record` decide where time is spent?

**M4-R09.** ICP alternates correspondence search and transform estimation. Compare it with iterative read alignment/refinement you know from bioinformatics: what plays the role of the scoring function, and what plays the role of the alignment?

**M4-R10.** ICP only converges from a nearby initial guess. Where does that guess come from in LiDAR odometry (module 5) and in loop closure (module 6), and what would you need if you had no guess at all?

## Self-check 2 — Apply

**M4-A01.** What were the median and 90th-percentile translation errors of your ICP, compared with Open3D and small_gicp? Is the difference larger than the pair-to-pair spread, and what in the setup could make the comparison unfair?

**M4-A02.** Up to what initial translation error did your ICP converge reliably (success rate ≥ 90 %)? What limits it?

**M4-A03.** *(deep dive)* Which function was the top hotspot in your profile, and by how much did your optimization change the runtime distribution?

**M4-A04.** Repeated left-multiplication of `T` by small updates can slowly turn `T.linear()` into a non-rotation. How would you detect it in a test, and how do you prevent it?

**M4-A05.** Pick one pair where your ICP did clearly worse than small_gicp. What is special about the scene?

## Explain to your mentor
- Derive the 6×6 system for one point-to-plane correspondence on the whiteboard.
- Show your convergence-basin plot and explain the shape of each curve.
- *(deep dive)* Explain why your optimization did not change accuracy, with evidence.
