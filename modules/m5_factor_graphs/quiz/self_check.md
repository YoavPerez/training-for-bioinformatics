# Module 5 — Self-check

Answer every question in writing **before** opening the answers file. The questions ask you to *use* the ideas (predict, derive, diagnose, explain a result), not to recall the resources. Answer in your own words, with a sketch or an equation where it helps. Then score yourself:

| Score (per section) | What to do |
|---|---|
| ≥ 80 % | Proceed. |
| 50–79 % | Revisit the pointers listed for the questions you missed, then re-answer them. |
| < 50 % | Revisit the pointers and talk to your mentor before moving on. |

## Self-check 1 — Readiness

**M5-R01.** Sketch the factor graph for three poses with LiDAR odometry between neighbours, a GNSS fix on pose 2 and a prior on pose 1. Which nodes are variables, which are factors, and what does each factor say?

**M5-R02.** Your graph optimizes to a twisted trajectory, and you find that one odometry constraint came from ICP converging to a wrong pose. Is that a front-end or a back-end failure, and what could each part do about it?

**M5-R03.** Why does a pose graph need at least one prior (or equivalent) factor?

**M5-R04.** What problem does IMU preintegration solve when keyframes are re-linearized?

**M5-R05.** An IMU factor connects more variables than the two poses. Which ones, and why can't the IMU constrain the poses without them?

**M5-R06.** You need a pose estimate at 100 Hz on the vehicle computer, and a globally consistent map after the drive. Would you use a filter or a smoother for each, and why?

**M5-R07.** Scan-to-scan vs scan-to-map odometry: what does the local map buy you?

**M5-R08.** Why does the information matrix of a SLAM problem stay sparse, and why does that matter?

**M5-R09.** *(deep dive)* A fixed-lag smoother marginalizes out the poses that fall out of its window. What does that do to the sparsity of the remaining problem, and why?

**M5-R10.** *(deep dive)* Why does a sliding-window smoother usually beat an EKF on the same data, and what does it give up compared with full batch smoothing?

## Self-check 2 — Apply

**M5-A01.** On your full drive (and the second one, if you did the deep dive), how did odometry-only, +GNSS, +GNSS+IMU and the ESKF rank by ATE RMSE? Were the differences larger than the confidence intervals?

**M5-A02.** On the short CI sample, adding GNSS can make the result worse than odometry alone, especially without alignment. Why?

**M5-A03.** Which noise values did you choose for the odometry factor, and how did you justify them?

**M5-A04.** How long does `optimize()` take on your longest drive, and how does it scale with the number of keyframes?

**M5-A05.** Which design-doc failure mode did you actually hit, and how did you detect it?

## Explain to your mentor
- Draw your factor graph for three keyframes with every factor type, and say which variables each one touches.
- Walk through the frame conversion from LiDAR odometry to the body-frame graph state.
