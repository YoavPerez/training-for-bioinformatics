# Module 3 — Self-check

Answer every question in writing **before** opening the answers file. The questions ask you to *use* the ideas (predict, derive, diagnose, explain a result), not to recall the resources. Answer in your own words, with a sketch or an equation where it helps. Then score yourself:

| Score (per section) | What to do |
|---|---|
| ≥ 80 % | Proceed. |
| 50–79 % | Revisit the pointers listed for the questions you missed, then re-answer them. |
| < 50 % | Revisit the pointers and talk to your mentor before moving on. |

## Self-check 1 — Readiness

**M3-R01.** Explain why averaging white noise over τ makes the Allan deviation fall as τ^(−½), and why a bias random walk makes it rise as τ^(+½). What does a flat region between them mean?

**M3-R02.** Starting from σ(τ) = N/√τ for white noise, show why you read N off the fitted line at τ = 1 s. If your plot only starts at τ = 2 s, how do you still get N?

**M3-R03.** From what N and K describe (rate white noise and the random walk of the bias), derive their units for a gyroscope. A datasheet gives N as 0.15 °/√h: convert it.

**M3-R04.** Your GNSS fixes are good on an open road but jump by several metres between tall buildings, although the receiver still tracks eight satellites. Which error source is the likely cause? Why can't ionosphere or troposphere errors explain the jumps, and why does averaging over a longer time help little?

**M3-R05.** An RTK receiver reports σ = 2 cm, then σ = 40 cm for a few minutes after you drive under a bridge, then 2 cm again. What happened, and what does RTK need that standalone GNSS does not?

**M3-R06.** You map a remote forest with no base station and no mobile coverage, and you may post-process afterwards. Can you use RTK or PPP, and what does your choice cost you?

**M3-R07.** A spinning LiDAR takes 0.1 s per revolution and the vehicle turns at 30°/s. How far is a point 40 m away displaced by the rotation between the start and end of the sweep (order of magnitude)?

**M3-R08.** To deskew a point measured at time tᵢ into the frame at t_ref, which two poses do you need and how do you combine them (in `T_<to>_<from>` notation)?

**M3-R09.** Why is a long, *static* recording needed for Allan variance analysis?

**M3-R10.** Why does it matter for your results whether a dataset's scans are already motion-compensated, and how would you find out for a dataset you have not used before?

**M3-R11.** The IMU–LiDAR extrinsic you use is off by 1° in yaw. How does the resulting error in the map grow with range, and why can this go unnoticed while the car drives straight?

## Self-check 2 — Apply

**M3-A01.** What values of N and K did you obtain for the gyro z-axis, and how do they compare with the datasheet (team IMU) or the MILUV authors' `mavros_imu.yaml`?

**M3-A02.** In your before/after deskew figure, where in the scan is the distortion largest, and why there?

**M3-A03.** From your time-offset sweep, what is the deskew error for a 10 ms offset? Is the curve symmetric around zero?

**M3-A04.** The OXTS IMU on KITTI is a high-grade unit. Would you expect a consumer MEMS IMU's N to be larger or smaller, and by roughly how much?

**M3-A05.** Your sweep implies a maximum tolerable clock offset for your error budget. What synchronization mechanism would you ask the hardware team for, to stay below it?

**M3-A06.** On the MILUV recording, is every gyro axis white-noise dominated around τ = 1 s? How can you tell from the plot, and what does that mean for a two-parameter (N, K) fit?

**M3-A07.** *(deep dive)* In your GNSS-error experiment, which variant hurt more, and which one left the 3σ bound more often? What does the filter model that explains the difference?

## Explain to your mentor
- Show your Allan plot and explain each region of the curve.
- Explain where in the pipeline (module 4 onwards) a residual time offset would show up first, and how you would detect it from data alone.
