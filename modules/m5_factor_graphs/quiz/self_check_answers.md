# Module 5 — Self-check answers

Answers and pointers only. If you missed one, read the pointer, not just the answer.

## Self-check 1 — Readiness
**M5-R01.** Variables x1, x2, x3. Factors: prior(x1), odom(x1, x2), odom(x2, x3), GNSS(x2). Each factor is a probabilistic constraint (a residual with a noise model) on the variables it connects. See: gtsam_intro — Section 1 "Factor Graphs"
**M5-R02.** A front-end failure: the front-end produced the constraint. It can reject it (fitness or degeneracy checks); the back-end can limit the damage with a robust kernel or a covariance that reflects the degeneracy. See: dellaert_kaess — Ch. 1
**M5-R03.** Without it the problem is invariant to a global transform (gauge freedom), so the system is singular. See: gtsam_intro — Section 4 "PoseSLAM"
**M5-R04.** Avoids re-integrating raw IMU samples whenever the linearization point changes. See: forster_preintegration — Section VI
**M5-R05.** Velocities at both keyframes and the IMU bias: integrating accelerations needs the start velocity, and the raw measurements are biased. See: gtsam_imufactor — whole page
**M5-R06.** A filter for the real-time estimate: constant cost per step. A smoother after the drive: it re-linearizes past states using all the data, so it is more accurate and consistent. See: dellaert_kaess — Ch. 2
**M5-R07.** More, denser and older structure to match against, so less drift and fewer degenerate cases. See: kiss_icp_paper — Step 3
**M5-R08.** Each factor touches few variables; sparse solvers make large problems tractable. See: dellaert_kaess — Ch. 3 "Exploiting Sparsity"
**M5-R09.** Marginalizing a variable leaves one dense factor on all its neighbours (fill-in), so the remaining graph gets denser near the window edge. See: dellaert_kaess — Section 4.3 "The Concept of Fill-in", Ch. 5.3
**M5-R10.** It re-linearizes and iterates over the states in the window; the EKF linearizes once. It gives up re-linearizing older states and closing loops outside the window. See: barfoot_ser — Section 4.3.4 "Sliding-Window Filters"

## Self-check 2 — Apply
**M5-A01.** Depends on your run; compare differences with the bootstrap CIs. See: evo_metrics_wiki — "evo_ape"
**M5-A02.** Odometry starts at the INS pose, so its error is only small drift; 8 noisy fixes (σ_v 3 m) pull and tilt the graph. Varies with the seed. See: navipedia_measurements — error budget
**M5-A03.** E.g. from the ICP residual / benchmark error distributions of module 4. See: gtsam_intro — Section 2 "Modeling Robot Motion"
**M5-A04.** Report seconds and keyframes; batch LM grows with problem size. See: dellaert_kaess — Ch. 5 "Incremental Smoothing and Mapping"
**M5-A05.** Depends on your run. See: lio_sam — `src/mapOptmization.cpp` (degeneracy handling)
