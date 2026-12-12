# Module 1 — Self-check answers

Answers and pointers only. If you missed one, read the pointer, not just the answer.

## Self-check 1 — Readiness
**M1-R01.** No: det = −1 makes it a reflection, which mirrors the cloud (left and right swap). Check MᵀM ≈ I and det M ≈ +1, and re-orthonormalize small numerical errors; then M⁻¹ = Mᵀ. See: modern_robotics — Ch. 3.2.1
**M1-R02.** R_b_a = Rᵀ, t_b_a = −Rᵀ t. See: modern_robotics — Ch. 3.3.1 (inverse of a transformation matrix)
**M1-R03.** The 16 entries are constrained (RᵀR = I, last row fixed); free edits leave SE(3). A 6-vector in the tangent space, applied with exp, always gives a valid pose. See: micro_lie — Sections II-A to II-E, Appendix D
**M1-R04.** (0, 1, 0). See: micro_lie — Section II-D and Appendix B-A
**M1-R05.** Near 0: division by sin θ → 0; near π: the antisymmetric part vanishes so the axis must come from the symmetric part. See: modern_robotics — Ch. 3.2.3.3 (matrix logarithm of rotations)
**M1-R06.** Yes, same rotation; naive SLERP takes the long way (> 180°). See: sola_eskf — Sections 2.4 and 2.7 (SLERP)
**M1-R07.** Distances are right, but the axes are ECEF X, Y, Z, rotated from ENU by angles set by the reference latitude and longitude, so a flat drive seems to climb. Missing: that rotation. See: navipedia_ecef_enu — whole page
**M1-R08.** Latitude and longitude only (not height). See: navipedia_ecef_enu — rotation matrix
**M1-R09.** Forward-then-turn and turn-then-forward end 1 m apart in different places; composition is not commutative, so the frame names must chain (b next to b). See: modern_robotics — Ch. 3.3.1 (properties of transformation matrices)
**M1-R10.** The axis order (e.g. yaw·pitch·roll about fixed or moving axes) and the frame/sign conventions; Euler angles hit gimbal lock (singular at ±90° pitch) and do not compose simply. See: modern_robotics_pdf — Appendix B.1

## Self-check 2 — Apply
**M1-A01.** Roughly west (heading ≈ 180° from east; ENU x decreasing). See: kitti_raw — devkit readme, OXTS yaw definition
**M1-A02.** Well under a metre; plausible for a flat street, limited by the vertical accuracy of the GNSS/INS solution, which is worse than the horizontal (read ahead: module 3). See: navipedia_measurements — error budget (vertical vs horizontal)
**M1-A03.** About 0.9–1.1 m: the OXTS unit is mounted ~0.93 m above the road (velodyne ~1.73 m). See: kitti_ijrr — Fig. 3 "Sensor Setup"
**M1-A04.** Shifted by about twice the 1.2 m IMU–LiDAR offset (≈ 2.4 m) and slightly mis-rotated; the road no longer lies ~1 m below the IMU. See: modern_robotics — Ch. 3.3.1
**M1-A05.** The near-π case (angle π − ε, small ε) or the exact-π case. See: micro_lie — Appendix B-A
