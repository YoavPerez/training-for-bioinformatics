# Module 2 — Self-check answers

Answers and pointers only. If you missed one, read the pointer, not just the answer.

## Self-check 1 — Readiness
**M2-R01.** r(x + Δx) ≈ r + JΔx, so (JᵀJ) Δx = −Jᵀr. Singular when some direction changes no residual: sliding along a flat wall, or no prior fixing the gauge. See: barfoot_ser — "Nonlinear Non-Gaussian Estimation" → "Batch Discrete-Time Estimation" → "Maximum A Posteriori" (Gauss-Newton Method, PDF p. 164)
**M2-R02.** It solves (JᵀJ + λD) Δx = −Jᵀr and raises λ after a step that fails. Large λ: a short step along the (scaled) negative gradient, safe but slow. Small λ: the Gauss-Newton step, fast near the optimum. See: scipy_least_squares — `method='lm'` notes
**M2-R03.** Prediction: the state is not propagated and P does not grow between fixes, so each fix corrects a stale, over-trusted state. IMU: prediction; GNSS: correction. See: coursera_state_estimation — Module 2
**M2-R04.** Both recursively propagate p(state | observations so far); hidden state = pose, emissions = measurements. See: labbe_kalman — 02-Discrete-Bayes
**M2-R05.** The error lives in a minimal 3-D tangent space and stays small/near-linear; a quaternion has a unit-norm constraint. See: sola_eskf — Section 5.1 "Motivation"
**M2-R06.** σ_d = σ_c · √200 ≈ 14.1 σ_c. See: kalibr_imu_noise — "Additive White Noise"
**M2-R07.** The estimated error must be added to the nominal state and the error state set back to zero with its covariance adjusted. See: sola_eskf — Sections 6.2–6.3
**M2-R08.** If e ~ N(0, P), eᵀP⁻¹e is χ² with 3 degrees of freedom, mean 3. An average of 0.5: errors are far smaller than P claims; the filter is pessimistic. See: labbe_kalman — 08-Designing-Kalman-Filters, NEES section
**M2-R09.** A 5–10 minute first pass of each (abstract, headings, conclusions) decides what deserves a full read. Reading five in full spends the time before you know. See: keshav_read_paper — Section 2.1
**M2-R10.** Large uncertainty or strong nonlinearity within one step (e.g. a poor heading at start-up); unscented Kalman filters or particle filters, or re-linearizing smoothers. See: labbe_kalman — 11-Extended-Kalman-Filters
**M2-R11.** Heading (yaw) and the along-track accelerometer bias: at constant velocity they barely change the predicted position. Turns and accelerations map them into position. See: barfoot_ser — "Linear-Gaussian Estimation" (observability)

## Self-check 2 — Apply
**M2-A01.** About 10 from the good start. From [0.1, −5, 0] plain GN diverges (NaN) while LM converges; from [5, 1, −2] GN converges and LM can stall in a flat region (damping is no guarantee). See: scipy_least_squares — `method` parameter
**M2-A02.** Linear at first (velocity error at the outage start), then faster (quadratic/cubic) as attitude and bias errors integrate. See: sola_eskf — Section 5.3 (error kinematics)
**M2-A03.** Typically a few. P is large after the outage, so the position gain is near 1; velocity and attitude errors need several successive fixes to be observed. See: coursera_state_estimation — Module 3
**M2-A04.** For example: noise units/scaling in Q, wrong Jacobian sign, time alignment of GNSS vs IMU, a GNSS bias the filter does not model (`prepare --gnss-bias-rw`). See: kalibr_imu_noise — "Additive White Noise"
**M2-A05.** The OXTS solution is the ground truth; fusing it is circular and gives near-zero error. See: kitti_raw — devkit readme (OXTS is a GNSS/INS solution)
