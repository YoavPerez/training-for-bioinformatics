# Skip test C — Mapping core (modules 4, 4b, 5, 6, 6b)

Take this **before** starting module 4, only if you think you already know the material. Closed-book, 85 minutes. Score each module section separately with `skip_C_answers.md`; the rules are in [`README.md`](README.md#skip-tests). Answer in your own words, with a sketch or an equation where it helps.

## Module 4 — Point clouds and registration

**SC-01.** Your point-to-plane ICP iteration solves a 6×6 system. Where does each row of the Jacobian come from, why is the system 6×6 however many points you use, and how is its solution applied to the pose?

**SC-02.** In which environments does point-to-plane ICP become degenerate, and how can you detect it from the linear system you solve?

**SC-03.** A hard maximum correspondence distance and a robust kernel both fight outliers. How do they differ, and what does each trade off?

**SC-04.** Your ICP is "2× faster than library X". Name three things that must be the same in both runs before that claim means anything.

## Module 4b — Camera geometry and visual odometry

**SC-05.** A point is at (2, 1, 10) m in the camera frame; fx = fy = 700 px, cx = 600, cy = 180. Which pixel does it project to, and what about the point is lost?

**SC-06.** Your monocular VO reports a confident pose between two frames where the car stood still and a bus drove past. Walk through the pipeline (matching, RANSAC on E, decomposition, cheirality): where does it go wrong, and which check would catch it?

**SC-07.** Compared with a LiDAR, what does one camera give and not give for odometry? Your monocular VO and your ICP disagree on one step: which of the two do you trust for the rotation and which for the translation, and why?

**SC-08.** You run RANSAC with 5-point samples on matches with 30 % outliers, for a fixed 50 iterations. Estimate the probability that no sample is all-inlier. What changes with 8-point samples?

## Module 5 — Odometry to SLAM with factor graphs

**SC-09.** Describe the factor graph for three keyframes with LiDAR odometry, GNSS and IMU: which variables, which factors, and what each factor touches.

**SC-10.** Why does a smoother (factor graph) usually beat an EKF on the same data, and what does it cost?

**SC-11.** Without preintegration, what would the back-end have to do with the 100 IMU samples between two keyframes every time it re-linearizes, and why does that get expensive in a smoother? What does preintegration store instead?

## Module 6 — Loop closure, maps, evaluation

**SC-12.** A loop closure goes through candidate retrieval, geometric verification and a robust factor. What failure does each stage guard against?

**SC-13.** Why does a Cauchy (or Geman-McClure) kernel reject a grossly wrong loop that a Huber kernel only dampens?

**SC-14.** On the same drive, pipeline A has ATE 3 m and RPE (100 m) 1 %; pipeline B has ATE 1 m and RPE 3 %. What does each do well and badly? Why do you align before ATE, and when must you not?

**SC-15.** Configuration A has mean ATE 1.9 m and B 2.1 m, three runs each on one drive. What would you need before claiming A is better?

## Module 6b — Learned place recognition

**SC-16.** You train a place-recognition network with the triplet loss and labels from GNSS/INS positions. Explain where the positives and negatives come from, what the loss optimizes, and why most random triplets stop helping.

**SC-17.** How do you make a CNN on Scan Context images give the same output for the same place seen with a different heading? Argue why it works.

**SC-18.** You have two KITTI drives. How do you split data for training and testing a place-recognition network, what do you report, and how many training runs?
