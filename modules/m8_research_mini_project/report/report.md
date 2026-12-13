# Tech report: Does deskewing reduce LiDAR odometry error on KITTI raw scans?

**Author:** reference example · **Date:** 2026-10-02 · **Reviewer:** mentor

> Example of the expected format, deliberately small (one short sequence). A real mini-project uses at least two full drives.

## Question
Does motion compensation (deskewing) of KITTI raw velodyne scans, using the previous odometry step as the motion estimate, reduce the absolute trajectory error of scan-to-map LiDAR odometry?

## Hypothesis
KITTI raw scans are not motion-compensated (CT-ICP, Sec. V). At ~10 m/s a 0.1 s sweep spans ~1 m, so uncorrected scans should bias registration. We expect a lower ATE with deskewing, by an amount larger than the run-to-run noise. We also expect the gain to depend on the sweep-timing assumption in `run_pipeline` (sweep starts behind the car, clockwise rotation, reference time mid-sweep).

## Setup
- **Commit:** `e9e7e7114e` (trainee repo `main`, with `solutions/` overlaid by `tools/with_solutions.py`)
- **Config:** default `LidarOdometryConfig`
- **Flags and prepare options (incl. seed):** `run_pipeline --no-gnss` (baseline) vs `run_pipeline --no-gnss --deskew`; `prepare` defaults, seed 0
- **Dataset and version:** KITTI raw `2011_09_26_drive_0002_sync`, 77 frames (CI sample from `data/download.py --sample`)
- **Hardware / runtime environment:** dev container, single thread
- **Metrics:** ATE per pose after SE(3) alignment (evo, 50 ms association); RMSE, median, p95; bootstrap 95 % CI of the mean; paired per-pose difference with bootstrap CI
- **Baseline:** identical pipeline without deskewing

## Results

![ATE distributions](ate_distribution.png)

| Variant | ATE RMSE [m] | median [m] | p95 [m] | max [m] | mean, 95 % CI [m] |
|---|---|---|---|---|---|
| deskew off | 0.091 | 0.082 | 0.143 | 0.183 | [0.072, 0.090] |
| deskew on | 0.064 | 0.040 | 0.134 | 0.227 | [0.043, 0.060] |

Paired per-pose difference (off − on): mean 0.030 m, 95 % CI [0.018, 0.041] m. The CIs of the two means do not overlap.

The improvement is concentrated in the median; the tails (p95, max) barely change, and the maximum error is slightly higher with deskewing.

## Limitations
- One short (77 frames, ~80 m) and almost straight sequence. Per-pose errors are autocorrelated, so the bootstrap CI over poses is optimistic; independent sequences are needed for a real claim.
- The pipeline is deterministic and the odometry-only runs do not depend on the `prepare` seed, so there is no run-to-run variance to report.
- The sweep-timing convention was assumed, not measured. A wrong convention would show up as no gain or a loss; testing the mirrored convention is the obvious next ablation.
- Ground truth is the OXTS GNSS/INS solution, accurate to a few centimetres, which is close to the size of the effect.

## Conclusion
On this sequence, deskewing reduced the odometry ATE RMSE by about 30 % (0.091 → 0.064 m), and the paired difference is clearly non-zero. Confidence is low to moderate because of the single short sequence. Next step: repeat on drives 0027 and 0018 (sequences with turns, where the effect should be larger) and run the mirrored sweep convention as a control.
