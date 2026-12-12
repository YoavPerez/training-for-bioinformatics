# Module 1: 3D geometry, frames, geodesy
**Effort:** basic ~3.5 days (~1.4 weeks at half time) · deep dive ~3 days · **Phase:** A — Foundations

## Goal
Become fluent with rotations, rigid transforms and Earth-referenced coordinates, and put the first verified layer of the pipeline in place: the transform library and the GNSS → ENU conversion.

**Builds on:** `CONVENTIONS.md` (module 0) and GoogleTest/Eigen habits (module 0b). **Used by:** your transform library is called by the ESKF (module 2), deskewing (module 3), ICP (module 4) and odometry (module 5); `geodesy.py` feeds `prepare`, which makes the GNSS input for modules 2–8.

---

## Segment 1 — Learn

### Basic reading
- [Modern Robotics (Lynch & Park)](https://hades.mech.northwestern.edu/index.php/Modern_Robotics) — book + videos — Chapter 3 "Rigid-Body Motions", sections 3.1–3.3, with the Chapter 3 videos on the same page
- [Solà et al. — A micro Lie theory for state estimation in robotics](https://arxiv.org/abs/1812.01537) — paper — Sections II-A to II-C; Appendix B (SO(3))
- [Eigen — Space transformations tutorial](https://eigen.tuxfamily.org/dox/group__TutorialGeometry.html) — docs — "Transformation types"; Isometry vs Affine
- [Eigen — Geometry module](https://eigen.tuxfamily.org/dox/group__Geometry__Module.html) — docs — Quaternion class reference (storage order)
- [Solà — Quaternion kinematics for the ESKF](https://arxiv.org/abs/1711.02508) — paper — Sections 2.4 and 2.7 (q and −q, SLERP): you implement SLERP yourself
- [Modern Robotics PDF](https://hades.mech.northwestern.edu/images/7/7f/MR.pdf) — book — Appendix B.1 "Euler Angles": OXTS gives roll/pitch/yaw, so you must know the order they compose in and where Euler angles break down
- [ESA Navipedia — Ellipsoidal and Cartesian Coordinates Conversion](https://gssc.esa.int/navipedia/index.php/Ellipsoidal_and_Cartesian_Coordinates_Conversion) — docs — "From Ellipsoidal to Cartesian coordinates"
- [ESA Navipedia — Transformations between ECEF and ENU](https://gssc.esa.int/navipedia/index.php/Transformations_between_ECEF_and_ENU_coordinates) — docs — whole page

### Deep-dive reading
- [Solà et al. — A micro Lie theory for state estimation in robotics](https://arxiv.org/abs/1812.01537) — paper — Sections II-D and II-E; Appendix D (SE(3))
- [ESA Navipedia — Reference Frames in GNSS](https://gssc.esa.int/navipedia/index.php/Reference_Frames_in_GNSS) — docs — whole page
- [Modern Robotics PDF](https://hades.mech.northwestern.edu/images/7/7f/MR.pdf) — book — the rest of Appendix B "Other Representations of Rotations"

## Segment 2 — Self-check 1: Readiness
Answer the Readiness part of [`quiz/self_check.md`](quiz/self_check.md) before coding, then grade yourself.

## Segment 3 — Build

### Basic
1. **Transform library (C++).** Implement every `TODO(m1)` in [`pipeline/src/geometry/transform.cpp`](../../pipeline/src/geometry/transform.cpp) against the API in `pipeline/include/slam/geometry/transform.hpp`. Respect the "do not call" notes in the TODOs: the point is to implement them yourself.
2. **Geodesy (Python).** Implement `wgs84_to_ecef` and `ecef_to_enu` in [`pipeline/python/slampipe/geodesy.py`](../../pipeline/python/slampipe/geodesy.py).
3. **GNSS track.** Complete [`starter/gnss_to_enu.py`](starter/gnss_to_enu.py): convert the drive's OXTS fixes to ENU and plot east vs north.
4. **Scan in the world.** Complete [`starter/world_scan.py`](starter/world_scan.py): put one velodyne scan into the world frame using the OXTS pose and the IMU–velodyne calibration, and plot it top-down together with the GNSS track. Name every transform according to `CONVENTIONS.md`.
   *Predict first* (in the PR, before running): how far below the IMU should the road surface be, and in which compass direction does the sample drive go? After it works, **break it on purpose**: use the inverse of the IMU–velodyne calibration, and before you plot, write down what you expect to see (how far the scan moves, and whether it rotates). Compare and explain any difference.

### Deep dive
Optional. Do it after the basic program, or now if you are ahead; your mentor helps you pick the deep dives that fit your applied-project track. Deep dives are independent of each other: each needs only the basic tier.
**Needs:** module 1's basic tier; one full drive downloaded (`data/README.md`).
1. Run both scripts on a full drive (e.g. `2011_09_30_drive_0027`, see `data/README.md`) as well as on the sample.
2. The `TEST_P` round-trip test of the C++ focus task below.

### C++ focus: unit testing and passing Eigen types
- [GoogleTest Primer](https://google.github.io/googletest/primer.html) — docs — then "Advanced GoogleTest Topics" → value-parameterized tests (linked from the primer)
- [Eigen — Writing functions taking Eigen types as parameters](https://eigen.tuxfamily.org/dox/TopicFunctionTakingEigenTypes.html) and [Common pitfalls](https://eigen.tuxfamily.org/dox/TopicPitfalls.html) — docs — "Pass-by-value"

Task (basic): no Eigen object may be passed by value in code you write. Task (deep dive): add a value-parameterized test (`TEST_P`) to `tests/test_transform.cpp` that runs `so3Log`/`so3Exp` round trips near π about at least five different axes.

### Deliverables
- [ ] Transform library and geodesy merged through PR review
- [ ] ENU trajectory plot of the sample
- [ ] One rendered world-frame scan overlaid on the trajectory, plus the deliberately broken one, each with your prediction
- [ ] Deep dive: the ENU plot and world-frame scan on one full drive; the `TEST_P` test

### Acceptance criteria
- Tests in `tests/` pass in CI (`python tools/module_tests.py m1`): C++ `ctest --test-dir build -L '^m1$'` and pytest.
- Every transform variable in your scripts follows the `T_<to>_<from>` naming from `CONVENTIONS.md`.
- Plots have units and equal axis scaling.

## Segment 4 — Self-check 2: Apply
Answer the Apply part of [`quiz/self_check.md`](quiz/self_check.md) using your plots, and prepare the "Explain to your mentor" prompts.

## Segment 5 — Review
Tick [`CHECKLIST.md`](CHECKLIST.md), open a PR (keep it small: library first, scripts in a second PR) and request review.

## Where to look if stuck
- Exp/log formulas and their small-angle behaviour: micro Lie theory, Appendix B-A.
- Behaviour of the log near π: Modern Robotics, Section 3.2.3.3 (matrix logarithm of rotations), special cases.
- SLERP and the sign of quaternions: [Solà — Quaternion kinematics for the ESKF](https://arxiv.org/abs/1711.02508), Sections 2.4 and 2.7.
- ECEF and ENU: the two Navipedia pages above. Check your result against points whose ECEF coordinates you can derive by hand (equator, poles).
- OXTS roll/pitch/yaw definitions and the calibration file format: the KITTI raw devkit readme ([KITTI raw page](https://www.cvlibs.net/datasets/kitti/raw_data.php)).
- The order in which roll, pitch and yaw are composed into a rotation: the devkit's `matlab/convertOxtsToPose.m`.
- Stuck for ~2 hours? Write down what you tried and ask your mentor.
