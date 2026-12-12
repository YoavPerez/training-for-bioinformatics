# Module 0 — Self-check

Answer every question in writing **before** opening the answers file. The questions ask you to *use* the ideas (predict, derive, diagnose, explain a result), not to recall the resources. Answer in your own words, with a sketch or an equation where it helps. Then score yourself:

| Score (per section) | What to do |
|---|---|
| ≥ 80 % | Proceed. |
| 50–79 % | Revisit the pointers listed for the questions you missed, then re-answer them. |
| < 50 % | Revisit the pointers and talk to your mentor before moving on. |

## Self-check 1 — Readiness

**M0-R01.** The KITTI IMU frame is right-handed with x forward and z up. Work out where y points. A colleague's plot shows the wall on the car's left at negative y: which mistake would you suspect?

**M0-R02.** An odometry frame and a globally corrected map frame: which one is continuous (no jumps) but drifts over time, and which one can jump when a correction arrives?

**M0-R03.** In this program `T_a_b` maps points from frame b to frame a. Given `T_world_lidar` and `T_lidar_imu`, write the expression for `T_world_imu`.

**M0-R04.** A quaternion is written (w, x, y, z) = (0.7071, 0, 0, 0.7071) in Hamilton convention. About which axis does it rotate, and by how many degrees?

**M0-R05.** You feed quaternions from a JPL-convention library into Hamilton-convention code. Rotations about a single axis still come out right. Why does the bug hide there, and which test would expose it?

**M0-R06.** Why must `CONVENTIONS.md` state the quaternion storage order explicitly? Give one place in this stack where two tools disagree about it, and what the bug looks like.

**M0-R07.** The KITTI OXTS records mix units (latitude/longitude vs roll/pitch/yaw). Where in the pipeline should unit conversion happen, and why only there?

**M0-R08.** A test that passed last week fails today, and 40 commits landed in between. Which git workflow finds the offending commit, and what does it need from you?

**M0-R09.** Odometry is smooth but drifts; GNSS does not drift but is noisy and can drop out. In one or two sentences, what does the pipeline you build in this program produce that neither gives alone?

## Self-check 2 — Apply

**M0-A01.** From the sample's velodyne scan count and its timestamps, what scan rate do you get? Does it match the sensor's nominal rate, and how would one dropped scan show up in what you computed?

**M0-A02.** The OXTS timestamps and the velodyne timestamps of the same frame index are not identical. Roughly how large is the offset in the sample? Which file did you read to find out?

**M0-A03.** Is the OXTS field `vf` expressed in the vehicle frame or in a world frame? What does that imply for computing distance travelled?

**M0-A04.** KITTI's calibration file `calib_imu_to_velo.txt` contains R and T. Using the convention in your `CONVENTIONS.md`, what is the name of the transform it describes?

**M0-A05.** You built the image twice, a week apart, and got different numpy versions. Explain why, and what must be true of the dependency list and of the base image for two builds to give the same environment.

## Explain to your mentor
- Walk through `T_world_lidar` vs `T_lidar_world`: which one do you use to put a LiDAR point on the map, and why?
- Why do we write the timestamp source and epoch into a conventions document instead of "just using the timestamps in the data"?
