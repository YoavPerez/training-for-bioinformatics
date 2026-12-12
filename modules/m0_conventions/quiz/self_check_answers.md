# Module 0 — Self-check answers

Answers and pointers only. If you missed one, read the pointer, not just the answer.

## Self-check 1 — Readiness
**M0-R01.** Left: y = z × x. A left-side wall at negative y means the frame was flipped or mislabelled on import (a left-handed frame, or a camera-style frame mixed in). See: kitti_raw — devkit readme, "Coordinate Systems"
**M0-R02.** The odometry frame drifts but is continuous; the map frame can jump. See: stachniss_slam_intro — whole lecture
**M0-R03.** `T_world_imu = T_world_lidar * T_lidar_imu`. See: modern_robotics — Ch. 3.3 (composition of homogeneous transforms)
**M0-R04.** z axis, 90° (w = cos(θ/2), vector part = sin(θ/2)·axis). See: sola_eskf — Section 1 (quaternion definition) and Section 3
**M0-R05.** The product's handedness differs (i·j = k vs −k), which reverses composition order; rotations about one axis commute. Compose 90° about x then z and compare with matrices. See: sola_eskf — Section 3, comparison table
**M0-R06.** Libraries differ: Eigen's constructor is w-first but `coeffs()` is xyzw; SciPy and TUM files are xyzw. A swap silently turns small rotations into ~180° ones. See: sola_eskf — Section 3, comparison table
**M0-R07.** Once, at the input boundary (the reader), into the units of `CONVENTIONS.md` (lat/lon arrive in degrees, angles in radians); inside, every function can then assume one unit. See: kitti_raw — devkit readme, OXTS field list
**M0-R08.** `git bisect` (binary search over history); it needs one known-good and one known-bad commit and a reliable test (`git bisect run <test>`). See: missing_semester — lecture 6 "Version Control (Git)"
**M0-R09.** One globally consistent trajectory and map: locally smooth like odometry, globally anchored by GNSS and loop closures. See: stachniss_slam_intro — whole lecture

## Self-check 2 — Apply
**M0-A01.** 77 scans over about 7.8 s: about 10 Hz, the HDL-64E rate. A dropped scan barely changes the count but shows as one interval of about 0.2 s in the timestamp differences. See: kitti_raw — devkit readme, velodyne_points/timestamps.txt
**M0-A02.** ≈ 10–30 ms per frame (mean ≈ 17 ms on the sample; it varies); compare oxts/timestamps.txt with velodyne_points/timestamps.txt. See: kitti_raw — devkit readme, "timestamps"
**M0-A03.** Neither: forward velocity, heading-aligned and parallel to the earth surface (not body, not world); integrate speed × dt for distance, no frame transform needed. See: kitti_raw — devkit readme, OXTS field list
**M0-A04.** `T_velo_imu` (maps IMU-frame points into the velodyne frame), if your convention is `T_to_from`. See: kitti_raw — devkit readme, calibration section
**M0-A05.** Unpinned or range requirements resolve to the newest release at build time. Pin every package with `==`, pin the base image tag or digest and the build args. See: missing_semester — lecture 8 "Metaprogramming" (dependency management)
