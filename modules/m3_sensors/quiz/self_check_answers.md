# Module 3 — Self-check answers

Answers and pointers only. If you missed one, read the pointer, not just the answer.

## Self-check 1 — Readiness
**M3-R01.** Averaging n ∝ τ independent samples divides σ by √n: slope −½. A random walk grows as √τ: slope +½. Flat: bias instability. See: kalibr_imu_noise — "From the Allan standard deviation (AD)"
**M3-R02.** At τ = 1 s, σ = N. If the data start later, extend the fitted −½ line back to τ = 1 s, or compute N = σ(τ)·√τ at any τ in the white-noise region. (Likewise σ = K·√(τ/3) for the +½ line, which gives K at τ = 3 s.) See: kalibr_imu_noise — "From the Allan standard deviation (AD)"
**M3-R03.** N: rad/s/√Hz (= rad/√s); K: rad/s²/√Hz. 0.15 °/√h = 0.15 · (π/180) / 60 rad/√s ≈ 4.4 × 10⁻⁵ rad/s/√Hz (√h = 60 √s). See: kalibr_imu_noise — "The Noise Model Parameters in Kalibr"
**M3-R04.** Multipath and NLOS reflections. Atmospheric errors are smooth over km and minutes, so they do not jump; multipath stays correlated in one geometry. See: navipedia_multipath — whole page
**M3-R05.** It lost its fixed carrier-phase ambiguities and ran a float solution until it re-fixed. RTK needs a nearby base station's corrections and fixed ambiguities. See: navipedia_rtk — whole page
**M3-R06.** PPP: precise orbit and clock products, no local base, works post-processed. RTK needs a nearby base. PPP costs a long convergence time (tens of minutes). See: navipedia_ppp — whole page
**M3-R07.** 3° ≈ 0.052 rad → about 2 m at 40 m. See: stachniss_lidar_odometry_5min — motion distortion
**M3-R08.** `T_ref_i = inverse(T_world_sensor(t_ref)) * T_world_sensor(t_i)`, then `p_ref = T_ref_i * p_i`. See: modern_robotics — Ch. 3.3.1
**M3-R09.** Long averaging times are needed to see the random-walk region; motion would add signal. See: kalibr_imu_noise — "How to Obtain the Parameters for your IMU"
**M3-R10.** Deskewing scans that are already compensated distorts them twice, and comparing methods across the two versions is unfair (KITTI raw: not compensated; odometry benchmark: compensated). Check the docs, or a turn. See: ct_icp_paper — Section V
**M3-R11.** Linearly: about 1.7 cm per metre of range (0.017 rad). Driving straight, scans are consistent with each other; it shows when the car turns or revisits from another heading. See: kitti_ijrr — Section IV-C

## Self-check 2 — Apply
**M3-A01.** Depends on the unit; compare in the same units (rad/s/√Hz, not °/h, not °/√s), and check which axis and rate the reference used. See: kalibr_imu_noise — "From the Datasheet of the IMU"
**M3-A02.** It grows with time from the reference time and with range. With t_ref at the sweep start (the skewed sample): at the end of the sweep, next to the seam. See: kiss_icp_paper — Step 1 "Motion Prediction and Scan Deskewing"
**M3-A03.** Depends on your sweep; roughly symmetric for constant motion. See: kiss_icp_paper — Step 1
**M3-A04.** Larger; by how much depends on the grade of both units. Compare your MILUV N with the OXTS datasheet value in the same units. See: kalibr_imu_noise — "From the Datasheet of the IMU"
**M3-A05.** Hardware time sync (e.g. PPS from GNSS or PTP) rather than host receive time. See: esa_gnss_book — time systems section (GNSS time)
**M3-A06.** No: gyro z is almost flat from 0.1 s to 10 s (not slope −½), so an (N, K) fit is misleading there; read N only where the slope is −½ or add terms. See: kalibr_imu_noise — "From the Allan standard deviation (AD)"
**M3-A07.** White noise ×3 raises the RMSE but stays mostly inside 3σ, because the filter's R uses the reported σ. The bias random walk is not modelled: errors are correlated, do not average out, and leave 3σ. See: kalibr_imu_noise — "Bias"
