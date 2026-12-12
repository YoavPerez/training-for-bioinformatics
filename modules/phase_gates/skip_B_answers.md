# Skip test B — answers

## Module 2 — State estimation fundamentals
**SB-01.** Fused variance 1/(1/4 + 1) = 0.8; gain K = 4/(4 + 1) = 0.8. Matrix form: K = P Hᵀ (H P Hᵀ + R)⁻¹. See: labbe_kalman — 06-Multivariate-Kalman-Filters
**SB-02.** The update is the exact minimizer of the prior + measurement cost, i.e. one GN step. EKF: one step at one linearization; iterated EKF: several; smoother: re-linearizes past states too. See: barfoot_ser — "Nonlinear Non-Gaussian Estimation"
**SB-03.** The error is minimal (3 DoF) and small, so it stays near-linear; the quaternion has a norm constraint. Inject: add the error to the nominal state; reset: zero the error, adjust P. See: sola_eskf — Sections 5.1 and 6.2–6.3
**SB-04.** White noise: σ² Δt per step on the integrated quantity; bias random walk: σ_b² Δt. Δt² makes the filter overconfident (NEES ≫ dim); no Δt makes it depend on the rate. See: kalibr_imu_noise — "Additive White Noise"
**SB-05.** NEES (with ground truth) or NIS on the innovations should average the dimension. Overconfident: errors often outside 3σ, NEES ≫ dimension. See: labbe_kalman — 08-Designing-Kalman-Filters
**SB-06.** Linear at first (velocity error), then quadratic or faster: tilt errors project gravity into horizontal acceleration and biases integrate twice. See: sola_eskf — Section 5.3

## Module 3 — Sensors in depth
**SB-07.** −½: white noise averages down; flat: bias instability; +½: bias random walk. Motion is real signal that does not average out; need static data, hours long. See: kalibr_imu_noise — "From the Allan standard deviation (AD)"
**SB-08.** 0.3 °/√h = 0.3 · (π/180) / 60 rad/√s ≈ 8.7 × 10⁻⁵ rad/s/√Hz. See: kalibr_imu_noise — "From the Datasheet of the IMU"
**SB-09.** Multipath and non-line-of-sight signals: biased and non-Gaussian, so σ is optimistic. Gate them (innovation χ² test) or use a robust kernel. See: navipedia_multipath — whole page
**SB-10.** 3° per sweep ≈ 0.052 rad → about 2.6 m at 50 m. Deskewing needs a time per point and the motion over the sweep (IMU or a motion model). See: stachniss_lidar_odometry_5min — whole video
**SB-11.** Smearing or doubled walls, worst in fast turns. Estimate it by sweeping the offset for the sharpest map / lowest ICP residual, or by correlating gyro rate with LiDAR-odometry rate. See: stachniss_lidar_odometry_5min — whole video
