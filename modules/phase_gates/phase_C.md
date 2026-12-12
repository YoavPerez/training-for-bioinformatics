# Phase gate C — Mapping core (modules 4, 4b, 5, 6, 6b)

Closed-book, 55 minutes. Score yourself with `phase_C_answers.md`. The questions ask you to *use* the ideas (predict, derive, diagnose, explain a result), not to recall the resources. Answer in your own words, with a sketch or an equation where it helps.

**PC-01.** Derive the Jacobian row of a point-to-plane residual with respect to a left rotation perturbation w.

**PC-02.** Why does point-to-plane ICP usually converge in fewer iterations than point-to-point?

**PC-03.** Your ICP converges with a low RMSE but the pose is 1 m off in a tunnel. Explain.

**PC-04.** Why can repeated `T = dT * T` updates corrupt a pose, and what is a cheap fix?

**PC-05.** What do the poses of a pose graph look like before optimization, and where does the initial guess come from?

**PC-06.** Which variables would be unobservable if you removed the prior on the first pose?

**PC-07.** Why does the odometry factor's noise have to be consistent with the actual odometry error, and what happens otherwise?

**PC-08.** Your loop detector returns a match with distance 0.12 between scans 200 m apart. What do you do before adding it to the graph?

**PC-09.** Explain why a Cauchy kernel rejects a false loop that a Huber kernel only dampens.

**PC-10.** RPE at 100 m vs ATE: which one is more comparable across sequences of different length, and why?

**PC-11.** Your ablation shows loop closure reducing ATE from 2.1 m to 1.9 m with overlapping CIs. How do you report it?

**PC-12.** Bridge: instead of matching one scan's descriptor, you could match a sequence of 20 consecutive descriptors against the map's sequence. In read-alignment terms, what does that buy you, and what does it cost?

**PC-13.** On your LiDAR overlay, points sit a few pixels off the edges they belong to. How do you tell an extrinsic *rotation* error from a *translation* error by looking at near and far objects?

**PC-14.** Each two-view step of monocular VO has its own unknown scale. What keeps the scale consistent from step to step in a camera-only system, and what would a LiDAR or an IMU provide instead?

**PC-15.** A colleague reports 98 % recall@1 for a learned place-recognition network, trained and tested on a random split of the scans of one drive. What do you ask before believing it?

**PC-16.** Scan Context, a learned descriptor and your loop-closure back-end: if the learned descriptor gives more correct candidates but also a few more wrong ones, which parts of the pipeline from modules 6 and 6b decide whether the map gets better?
