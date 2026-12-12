# Module 3: Sensors in depth
**Effort:** basic ~2.5 days (~1 week at half time, plus an unattended download) · deep dive ~3 days · **Phase:** B — Estimation & sensors

## Goal
Know how each sensor lies and how to correct for it: characterize IMU noise, understand GNSS error sources, deskew LiDAR scans, and measure what a clock offset between sensors does.

**Builds on:** the ESKF noise parameters (module 2) and transforms (module 1). **Used by:** the IMU noise values in the factor graph (module 5); deskewing is a candidate mini-project question (module 8).

---

## Segment 1 — Learn

### Basic reading
- [Kalibr wiki — IMU Noise Model](https://github.com/ethz-asl/kalibr/wiki/IMU-Noise-Model) — docs — "Additive White Noise", "Bias", "How to Obtain the Parameters for your IMU" → "From the Allan standard deviation (AD)"
- [ESA — GNSS Data Processing, Vol. I](https://gssc.esa.int/navipedia/GNSS_Book/ESA_GNSS-Book_TM-23_Vol_I.pdf) — book (free PDF) — the section on time systems (GNSS time: why a receiver is also a precise clock, which is what hardware time sync uses)
- [ESA Navipedia — GNSS Measurements Modelling](https://gssc.esa.int/navipedia/index.php/GNSS_Measurements_Modelling) — docs — error budget
- [ESA Navipedia — Multipath](https://gssc.esa.int/navipedia/index.php/Multipath) — docs — whole page
- [ESA Navipedia — RTK Fundamentals](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals) and [Precise Point Positioning](https://gssc.esa.int/navipedia/index.php/Precise_Point_Positioning) — docs — whole pages
- [LiDAR Odometry — 5 Minutes with Cyrill](https://www.youtube.com/watch?v=9FhKgAEQTOg) — video — whole video (scanning model, motion distortion)
- [Geiger et al. — Vision meets Robotics: The KITTI Dataset](https://www.cvlibs.net/publications/Geiger2013IJRR.pdf) — paper — Section IV-C "Velodyne and IMU Calibration": how the extrinsic `T_velo_imu` you used in module 1 was obtained, and how accurate it is
- [Dellenbach et al. — CT-ICP](https://arxiv.org/abs/2109.12979) — paper — Section V "Experiments", the paragraph on KITTI-corrected vs KITTI-raw (only that part)

### Deep-dive reading
- [ESA — GNSS Data Processing, Vol. I](https://gssc.esa.int/navipedia/GNSS_Book/ESA_GNSS-Book_TM-23_Vol_I.pdf) — book (free PDF) — Ch. 1.1 "An Intuitive Approach to GNSS Positioning"; Ch. 4.2 "Measurement Features and Noise"; Ch. 5.4 "Atmospheric Effects Modelling"
- [Coursera — State Estimation and Localization for Self-Driving Cars](https://www.coursera.org/learn/state-estimation-localization-self-driving-cars) — course — Module 4 "LIDAR Sensing" (Module 3 was in module 2)

Note: the Stanford "GPS: An Introduction to Satellite Navigation" course from the original curriculum is no longer offered on Coursera; the ESA book replaces it.

## Segment 2 — Self-check 1: Readiness
Answer the Readiness part of [`quiz/self_check.md`](quiz/self_check.md) before coding, then grade yourself.

## Segment 3 — Build

### Basic
1. **Allan variance.** Implement `allan_deviation` and `fit_noise_parameters` in [`pipeline/python/slampipe/allan.py`](../../pipeline/python/slampipe/allan.py). Complete [`starter/allan_static.py`](starter/allan_static.py) and run it on a **static** IMU recording of at least 2 hours: the public 16-hour [MILUV](https://doi.org/10.25452/figshare.plus.28386041.v1) recording (`python data/download.py --static-imu`, ~1.7 GB download, ~11 GB temporary disk), or one from the team's hardware if your mentor provides it. Compare your parameters with a reference: your IMU's datasheet (team hardware), or for MILUV the authors' own results (`mavros_imu.yaml`, `mavros_output.log`, `mavros_allan_variance.csv`, downloaded next to the data); only open those after you have your numbers.
2. **Deskew.** Implement `poseAt`, `propagateImu` and `deskew` in [`pipeline/src/sensors/deskew.cpp`](../../pipeline/src/sensors/deskew.cpp).
3. **Before/after.** `data/samples/skewed/scan.npz` holds a KITTI raw scan with strong synthetic distortion added (a 45°/s turn), so the effect is easy to see and to check against a reference. Deskew it with the `deskew_scan` tool (helpers in [`starter/skew_tools.py`](starter/skew_tools.py)) and plot before/after top-down views.
4. **Time offset.** Complete [`starter/time_offset.py`](starter/time_offset.py): sweep an IMU–LiDAR clock offset from −20 ms to +20 ms and plot the deskew error against it. *Predict first:* from the 45°/s turn and the ranges in the scan, estimate the error at 10 ms by hand before you run the sweep. The error budget for the tolerable-offset number is **0.05 m RMS** on this sample, unless your mentor gives you a different one.

### Deep dive
Optional. Do it after the basic program, or now if you are ahead; your mentor helps you pick the deep dives that fit your applied-project track. Deep dives are independent of each other: each needs only the basic tier.
**Needs:** the basic tier of modules 1–3 (item 1 uses your module 2 ESKF and the drive you prepared there).
1. **GNSS errors through your filter.** With your module 2 ESKF on the drive you prepared there, prepare three variants of the GNSS input: default; white noise ×3 (`--gnss-sigma-h 4.5 --gnss-sigma-v 9`); and a 10× larger bias random walk (`--gnss-bias-rw 0.5`). Same `--seed` for all three. *Predict first:* which variant hurts the filter more, and which one makes the error leave the 3σ bound more often? Then run `eskf_run` on each and report, per variant, the horizontal RMSE and the fraction of epochs inside 3σ (reuse `position_errors` from your outage script). Explain the result with what the filter does and does not model.
2. **Deskew on real data.** Repeat the before/after on a real turning segment of a full drive: KITTI raw scans are *not* motion-compensated (the odometry-benchmark copies are), the per-point times must be derived from the azimuth, and the motion comes from your IMU propagation. Find out how the CT-ICP paper derives the per-point times.
3. The sanitizer run of the C++ focus task below.

### C++ focus: generic code and sanitizers on your own code
- [Back to Basics: Templates, part 1](https://www.youtube.com/watch?v=XN319NYEOcE) and [part 2](https://www.youtube.com/watch?v=2Y9XbltAfXs) — video
- [cppreference: std::lower_bound](https://en.cppreference.com/w/cpp/algorithm/lower_bound) — docs
- [AddressSanitizer](https://clang.llvm.org/docs/AddressSanitizer.html) — docs — "Usage"

Task (basic): make `poseAt` O(log n) with a standard algorithm. Task (deep dive): build the module 3 tests once with `-DCMAKE_CXX_FLAGS="-fsanitize=address,undefined -fno-omit-frame-pointer"` in a separate build directory, run them, and fix anything reported (module 0b explains the `setarch -R` workaround if ASan hangs).

### Deliverables
- [ ] `allan.py` and `deskew.cpp` merged through PR review
- [ ] Noise-parameter report: Allan plots, a table of N and K per axis, and the comparison with the datasheet (team IMU) or the MILUV authors' results
- [ ] Before/after deskew figure
- [ ] Short write-up of the time-offset experiment (error vs offset, your hand estimate, and the offset you can tolerate for 0.05 m RMS)
- [ ] Deep dive: GNSS-error table (3 variants: RMSE, fraction inside 3σ), your prediction, and a short explanation; real-data deskew; sanitizer run

### Acceptance criteria
- Tests in `tests/` pass in CI (`python tools/module_tests.py m3`).
- The noise report states the recording length and rate, and gives units for every parameter.
- The time-offset write-up gives a number (ms) for the tolerable offset and says how you derived it.
- Deep dive: the GNSS-error table uses the same drive, seed and filter settings for all three variants, and says so.

## Segment 4 — Self-check 2: Apply
Answer the Apply part of [`quiz/self_check.md`](quiz/self_check.md) using your plots, and prepare the "Explain to your mentor" prompts.

## Segment 5 — Review
Tick [`CHECKLIST.md`](CHECKLIST.md), open a PR and request review.

## Where to look if stuck
- Overlapping Allan deviation and how N and K appear on the log-log plot: Kalibr wiki, "From the Allan standard deviation (AD)".
- Before trusting any fit on the MILUV recording: derive the sample rate from the timestamps and check the intervals for gaps (not from a config file), check the units of every reference number you compare with, and look at the slope of each axis's curve before fitting a model to it.
- Which pose to interpolate and in which direction to apply it: the transform chain in your `CONVENTIONS.md` and module 1's `interpolate`.
- Per-point time in a spinning LiDAR: the "LiDAR Odometry — 5 Minutes" video; KISS-ICP paper, Step 1 "Motion Prediction and Scan Deskewing".
- Real-drive deskew (stretch): `deskew_scan` takes points with per-point times and a TUM trajectory (format in its usage line and in `skew_tools.write_inputs`); write your IMU-propagated poses for the sweep in that format. Per-point times: CT-ICP Section V.
- GNSS error magnitudes: ESA book Ch. 4.2 and Navipedia "GNSS Measurements Modelling".
- Stuck for ~2 hours? Write down what you tried and ask your mentor.
