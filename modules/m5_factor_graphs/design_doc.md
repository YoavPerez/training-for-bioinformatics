# Design doc: LiDAR odometry + factor-graph back-end

**Author:** reference solution · **Reviewer(s):** mentor · **Status:** approved · **Commit:** (filled at merge)

## Context
Modules 1–4 provide transforms, an ESKF, deskewing and point-to-plane ICP. This component turns consecutive scans into odometry and fuses it with GNSS and IMU in a batch factor graph (GTSAM), producing the trajectory evaluated in module 6.

## Goals
- Scan-to-map LiDAR odometry with a local voxelized map.
- Pose graph with odometry, GNSS position and IMU preintegration factors.
- Run a KITTI raw drive end to end; beat odometry-only drift on drives longer than ~1 km.

## Non-goals
- Real-time operation, incremental smoothing (iSAM2), loop closure (module 6), deskewing inside odometry (ablation in module 6).

## State and factors
State per keyframe i (one keyframe per scan): pose `T_world_imu_i` (world = local ENU); with IMU factors also velocity `v_world_i` and IMU bias `b_i`.

| Factor / measurement | Connects | Noise model | Source |
|---|---|---|---|
| Prior | X0 | σ_rot 0.01 rad, σ_trans 0.1 m | first OXTS pose |
| Odometry (Between) | X(i−1), X(i) | σ_rot 0.002 rad, σ_trans 0.05 m | LiDAR odometry, mapped to the IMU frame with `T_imu_lidar` |
| GNSS (GPSFactor) | X(i) | per fix from gnss.csv | simulated GNSS, matched to keyframes within 50 ms |
| IMU (ImuFactor) | X(i−1), V(i−1), X(i), V(i), B(i−1) | continuous densities (acc 0.05, gyro 0.005) | imu.csv samples clamped to [t(i−1), t(i)] |
| Bias random walk (Between) | B(i−1), B(i) | rw density × √Δt | — |
| Weak priors | V(first), B(first) | σ_v 10 m/s, σ_b 0.1 | — |

## Data flow
velodyne .bin → range filter (3 m) → voxel 0.5 m → ICP against local map (constant-velocity guess, rotation re-orthonormalized) → `T_lidar0_lidark` → body frame → initial values and odometry factors; gnss.csv / imu.csv → factors; Levenberg-Marquardt → optimized.tum. Batch, single-threaded.

## Failure modes
| Failure | Detection | Handling |
|---|---|---|
| ICP diverges (degenerate geometry) | RMSE jump, non-converged flag | constant-velocity fallback (future work); GNSS factors bound the damage |
| Rotation drifts off SO(3) through chained products | orthonormality check in tests | re-project on SO(3) after prediction and after ICP |
| GNSS outlier / multipath | large whitened residual | robust kernel on GNSS (future work) |
| Missing IMU samples between keyframes | segment with < 2 samples | skip the IMU factor for that interval |

## Evaluation plan
ATE (RMSE, median, p95, bootstrap CI) against gt.tum on the CI sample and two full drives (0027, 0018). Compare odometry, +GNSS, +GNSS+IMU and the module 2 ESKF. Acceptance: tests in `tests/` and a drift ≤ 1 % of path for odometry on full drives.

## Open questions
- Keyframe policy (every scan vs distance-based) for long drives.
