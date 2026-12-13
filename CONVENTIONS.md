# Team Conventions

> Reference example of a completed conventions document, consistent with the pipeline code. Teams may decide differently.
> Status: ☐ draft ☑ reviewed by mentor ☐ adopted. Reviewer: mentor Commit: (filled at merge)

## 1. Frame names

| Frame id | Description | Origin | Axes (x / y / z) | Reference doc |
|---|---|---|---|---|
| `world` | Local ENU frame | First OXTS (INS) position of the drive | East / North / Up | Navipedia ECEF↔ENU |
| `imu` | OXTS IMU / body frame | IMU centre | Forward / Left / Up | KITTI devkit (sensor setup) |
| `lidar` | Velodyne HDL-64E | Sensor centre | Forward / Left / Up | KITTI devkit |
| `odom` | Odometry frame (continuous, drifts) | First LiDAR frame | as `lidar` at t0 | this document |
| `cam0` | Rectified left grayscale camera (KITTI camera 0) | Optical centre | Right / Down / Forward (optical axis) | KITTI IJRR, Sections II and IV-B |

## 2. Transform naming

- Symbol meaning: `T_a_b` = pose of frame b expressed in frame a; maps points from b to a
- Composition rule, written out: `T_a_c = T_a_b * T_b_c`
- Point transform, written out: `p_a = T_a_b * p_b`
- Variable naming in code: `T_<to>_<from>` (e.g. `T_world_lidar`); points `p_<frame>`

## 3. Rotations and quaternions

- Convention (Hamilton / JPL): Hamilton
- Storage order in memory and files (`wxyz` / `xyzw`): files use `xyzw` (TUM format); Eigen memory is `xyzw`; constructors take `wxyz`
- Library notes (which libraries use which order): Eigen ctor (w,x,y,z), coeffs() (x,y,z,w); SciPy `as_quat()` (x,y,z,w); GTSAM `Rot3::Quaternion(w,x,y,z)`
- Sign: canonical hemisphere enforced? ☑ yes (rule: w ≥ 0 when writing files) ☐ no
- Euler angles allowed in: plots and logs only (sequence: roll-pitch-yaw, extrinsic xyz, as in OXTS)

## 4. Units

| Quantity | Unit | Notes |
|---|---|---|
| Length | m | |
| Angle | rad | degrees only in plots |
| Time | s | float64 |
| Angular rate | rad/s | |
| Acceleration | m/s² | specific force from the IMU |
| Latitude / longitude | deg | only at the geodesy boundary |

## 5. Time

- Timestamp source (sensor clock / host clock / GNSS time): KITTI host timestamps as recorded in timestamps.txt
- Epoch: seconds since the first OXTS packet of the drive (written by `slampipe.prepare`)
- Representation (type and resolution): float64 seconds, ns resolution in files
- Synchronization method between sensors: per-frame association of the nearest OXTS packet (not hardware-triggered; offsets of 10–30 ms on the sample)
- Rule for which timestamp a scan carries (first point / last point / mid): velodyne timestamps.txt value (see devkit)

## 6. Geodesy

- Datum / ellipsoid: WGS84
- Local frame type (ENU / NED): ENU
- Local origin definition: first OXTS fix of the drive (lat, lon, alt)

## 7. Code and data

- File formats for trajectories: TUM — `t tx ty tz qx qy qz qw`
- Config file format and location: YAML under `configs/`
- Experiment record must include: commit hash, config file, dataset + drive id, prepare options and seed

## 8. Open questions / decisions log

| Date | Decision | Reason | Decided by |
|---|---|---|---|
| (merge date) | Hamilton, xyzw in files | Matches Eigen/SciPy/TUM | trainee + mentor |
