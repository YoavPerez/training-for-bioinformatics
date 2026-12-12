# Skip test C — answers

## Module 4 — Point clouds and registration
**SC-01.** Row of r = nᵀ(Tp − q): [(p × n)ᵀ, nᵀ]. JᵀJ sums 6×6 outer products, sized by the pose's 6 parameters. Apply T ← Exp(δ)T, then re-associate. See: stachniss_icp_3 — whole lecture
**SC-02.** Tunnels, corridors, long flat walls, open fields: motion along the surface leaves residuals unchanged. JᵀJ has a near-zero eigenvalue; its eigenvector is the unobservable direction. See: stachniss_icp_3 — whole lecture
**SC-03.** The cutoff drops matches beyond a distance (too tight shrinks the basin, too loose admits outliers); a kernel keeps all matches but down-weights large residuals smoothly. See: kiss_icp_paper — "Adaptive Threshold for Data Association"
**SC-04.** Same pairs and initial guesses, same downsampling, same convergence criteria and timed steps (normals, KD-tree build); report distributions over repeated runs. See: small_gicp — README "Benchmark"

## Module 4b — Camera geometry and visual odometry
**SC-05.** u = 700 · 0.2 + 600 = 740, v = 700 · 0.1 + 180 = 250. The depth: every point on the ray gives the same pixel. See: stachniss_pcv_camera — "Calibration Matrix"
**SC-06.** Bus matches fit one rigid motion and can win RANSAC; with t = 0, E is degenerate. Catch it: small inlier parallax means no motion; inliers in one region; check the IMU. See: vo_tutorial_part1 — "Motion Estimation"
**SC-07.** Camera: texture, precise bearings, cheap range, no metric scale. Translation: trust ICP (VO gives only a direction). Rotation: check both against the gyro; on KITTI ICP usually wins. See: vo_tutorial_part1 — "VO Versus V-SLAM"
**SC-08.** 5 points: 0.7⁵ ≈ 0.17, all 50 fail with ≈ 10⁻⁴. 8 points: 0.7⁸ ≈ 0.058, all fail with ≈ 0.05, one run in twenty. See: stachniss_pcv_ransac — "How to Choose the Parameters?"

## Module 5 — Odometry to SLAM with factor graphs
**SC-09.** Poses X₁₋₃, velocities V, biases B. Prior on X₁ (V₁, B₁); odometry between Xᵢ, Xᵢ₊₁; GNSS unary on Xᵢ; IMU on (Xᵢ, Vᵢ, Xᵢ₊₁, Vᵢ₊₁, Bᵢ); bias random walk between Bᵢ, Bᵢ₊₁. See: gtsam_imufactor — whole page
**SC-10.** It re-linearizes past states and uses all measurements jointly; cost: more computation and memory, growing unless you use a window or incremental solver. See: dellaert_kaess — Ch. 2
**SC-11.** Re-integrate every sample from each new linearization point, per keyframe pair and iteration. It stores ΔR, Δv, Δp independent of the start state, plus bias Jacobians. See: forster_preintegration — Section VI

## Module 6 — Loop closure, maps, evaluation
**SC-12.** Retrieval: finds candidates cheaply (misses → no loop); verification: rejects look-alike places; robust factor: limits damage from a wrong loop that slips through. See: stachniss_robust_ls — whole lecture
**SC-13.** Their influence function goes back towards zero for large residuals, so a gross outlier gets almost no weight; Huber's influence stays constant, so it keeps pulling. See: gtsam_robust_noise — whole post
**SC-14.** A: good local odometry, global drift; B: globally anchored, locally noisy. Align to remove the arbitrary frame; not when the absolute frame matters (GNSS ENU). See: evo_metrics_wiki — "Alignment"
**SC-15.** Spread (CIs) per drive, several drives (the unit of replication), and for simulated GNSS several seeds; claim only what the intervals support. See: evo_metrics_wiki — "evo_ape" statistics

## Module 6b — Learned place recognition
**SC-16.** Positives: scans within a few metres; negatives: far away (weak labels from positions). Same-place pairs must be closer than different-place pairs by a margin; easy triplets give zero loss. See: facenet_paper — Sections 3.1 and 3.2
**SC-17.** Circular padding along the columns and no stride there keep a column roll a roll of the features (equivariance); pooling over all columns removes it (invariance). See: cs231n_cnn — convolution and pooling layers
**SC-18.** Train on one drive, test on the other: never a random split of scans (near-duplicate leakage). Report recall@1 next to Scan Context on the same queries, over several seeds. See: leakage_paper — Section 2.4
