# Phase gate A — Foundations (modules 0, 0b, 1)

Closed-book, 45 minutes. Score yourself with `phase_A_answers.md`. The questions ask you to *use* the ideas (predict, derive, diagnose, explain a result), not to recall the resources. Answer in your own words, with a sketch or an equation where it helps.

**PA-01.** Write `T_world_lidar` in terms of `T_world_imu` and `T_lidar_imu`.

**PA-02.** A point is (2, 0, 0) in the lidar frame. `T_world_lidar` is a 90° rotation about z plus a translation (10, 0, 0). Where is the point in the world frame?

**PA-03.** In which kind of frame should a GNSS-fused global pose be expressed, and which kind of frame is continuous but drifts?

**PA-04.** Give two quaternions that represent the identity rotation.

**PA-05.** You store quaternions in `xyzw` order but a library reads `wxyz`. Describe the symptom for a small rotation about z.

**PA-06.** What is so3Log of a rotation by exactly π about the x axis? Is the answer unique?

**PA-07.** Why must SLERP flip one quaternion when their dot product is negative?

**PA-08.** What is the size and structure of the Jacobian of `exp` at zero for SO(3)?

**PA-09.** A teammate converts GNSS fixes to local metres by subtracting the reference latitude and longitude and multiplying by fixed metres per degree. Over a 2 km drive, does that work? When does it break, and what do the proper stages (WGS84 geodetic → ECEF → ENU at the reference) handle that it does not?

**PA-10.** You move 1° of longitude east at latitude 60°. Roughly how many kilometres is that?

**PA-11.** Your world-frame scan and a colleague's are offset by a constant ~1.2 m and a few degrees of yaw. List the convention or calibration mistakes that could explain it, most likely first, and how you would tell them apart.

**PA-12.** Bridge: two labs report variant positions, one on GRCh37 and one on GRCh38. What plays the role of the reference genome build in mapping, and what goes wrong if two people use different ones?

**PA-13.** *(deep dive)* A function takes `const Eigen::Matrix3Xd& pts` and is called with `cloud.leftCols(100)`. What happens, and how do you avoid it?

**PA-14.** A class owns an open file through `std::unique_ptr<FILE, Closer>`. Which special member functions should it declare, and what happens if someone tries to copy it?
