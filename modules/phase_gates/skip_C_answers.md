# Skip test C — answers

## Module 4 — Point clouds and registration
**SC-01.** Nearest target point q and normal n per source point; r = nᵀ(T p − q); J row = [(p × n)ᵀ, nᵀ]; solve the 6×6 JᵀJ δ = −Jᵀr; T ← Exp(δ) T; repeat until δ is small. See: stachniss_icp_3 — whole lecture
**SC-02.** Tunnels, corridors, long flat walls, open fields: motion along the surface leaves residuals unchanged. JᵀJ has a near-zero eigenvalue; its eigenvector is the unobservable direction. See: stachniss_icp_3 — whole lecture
**SC-03.** The cutoff drops matches beyond a distance (too tight shrinks the basin, too loose admits outliers); a kernel keeps all matches but down-weights large residuals smoothly. See: kiss_icp_paper — "Adaptive Threshold for Data Association"
**SC-04.** Same pairs and initial guesses, same downsampling, same convergence criteria and timed steps (normals, KD-tree build); report distributions over repeated runs. See: small_gicp — README "Benchmark"

## Module 4b — Camera geometry and visual odometry
**SC-05.** u = 700 · 0.2 + 600 = 740, v = 700 · 0.1 + 180 = 250. The depth: every point on the ray gives the same pixel. See: stachniss_pcv_camera — "Calibration Matrix"
**SC-06.** Features, descriptor matching (ratio test), E with RANSAC (rejects wrong matches), decompose into four (R, t), cheirality (points in front of both cameras) picks one; t has no scale. See: vo_tutorial_part1 — "Motion Estimation"
**SC-07.** Texture and cheap long-range bearing, no metric scale. Stereo adds metric depth z = f·b/d, but its error grows as z², so it fades beyond a few tens of metres. See: vo_tutorial_part1 — "VO Versus V-SLAM"
**SC-08.** The sum of squared reprojection errors over poses and points. The error is unchanged by a global transform and scale (gauge), so fix one camera and the scale. See: stachniss_pcv_ba2 — "BA Without Control Points"

## Module 5 — Odometry to SLAM with factor graphs
**SC-09.** Poses X₁₋₃, velocities V, biases B. Prior on X₁ (V₁, B₁); odometry between Xᵢ, Xᵢ₊₁; GNSS unary on Xᵢ; IMU on (Xᵢ, Vᵢ, Xᵢ₊₁, Vᵢ₊₁, Bᵢ); bias random walk between Bᵢ, Bᵢ₊₁. See: gtsam_imufactor — whole page
**SC-10.** It re-linearizes past states and uses all measurements jointly; cost: more computation and memory, growing unless you use a window or incremental solver. See: dellaert_kaess — Ch. 2
**SC-11.** It summarizes the IMU samples between keyframes into one relative-motion factor that need not be re-integrated when the linearization point changes. See: forster_preintegration — Section VI

## Module 6 — Loop closure, maps, evaluation
**SC-12.** Retrieval: finds candidates cheaply (misses → no loop); verification: rejects look-alike places; robust factor: limits damage from a wrong loop that slips through. See: stachniss_robust_ls — whole lecture
**SC-13.** Their influence function goes back towards zero for large residuals, so a gross outlier gets almost no weight; Huber's influence stays constant, so it keeps pulling. See: gtsam_robust_noise — whole post
**SC-14.** ATE: global consistency; RPE: local drift over a fixed distance. Align to remove the arbitrary reference frame; do not align when the absolute frame matters (GNSS-fused ENU). See: evo_metrics_wiki — "Alignment"
**SC-15.** Spread (CIs) per drive, several drives (the unit of replication), and for simulated GNSS several seeds; claim only what the intervals support. See: evo_metrics_wiki — "evo_ape" statistics

## Module 6b — Learned place recognition
**SC-16.** Positives: scans within a few metres; negatives: far away (weak labels from positions). Same-place pairs must be closer than different-place pairs by a margin; easy triplets give zero loss. See: facenet_paper — Sections 3.1 and 3.2
**SC-17.** Circular padding along the columns and no stride there keep a column roll a roll of the features (equivariance); pooling over all columns removes it (invariance). See: cs231n_cnn — convolution and pooling layers
**SC-18.** Train on one drive, test on the other: never a random split of scans (near-duplicate leakage). Report recall@1 next to Scan Context on the same queries, over several seeds. See: leakage_paper — Section 2.4
