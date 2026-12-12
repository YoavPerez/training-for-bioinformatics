# Skip test B — Estimation & sensors (modules 2 and 3)

Take this **before** starting module 2, only if you think you already know the material. Closed-book, 60 minutes. Score each module section separately with `skip_B_answers.md`; the rules are in [`README.md`](README.md#skip-tests). Answer in your own words, with a sketch or an equation where it helps.

## Module 2 — State estimation fundamentals

**SB-01.** A prediction has variance 4 and a measurement of the same scalar has variance 1. Give the fused variance and the Kalman gain, then write the matrix form of the gain.

**SB-02.** For a linear-Gaussian problem, how is one Kalman update related to one Gauss-Newton step on a least-squares cost? What changes when the models are nonlinear (EKF vs iterated EKF vs smoother)?

**SB-03.** Why does an error-state filter estimate attitude as a 3-vector error, and what do the "inject" and "reset" steps do after an update?

**SB-04.** IMU noise is given as continuous-time densities. How do you turn them into the discrete process noise of one step of length Δt, and what symptom does a wrong power of Δt produce?

**SB-05.** How do you check that a filter is consistent without looking at the RMSE, and what does an overconfident filter look like in an error-plus-3σ plot?

**SB-06.** GNSS drops out for 60 s. Describe how the INS position error grows and what dominates the growth.

## Module 3 — Sensors in depth

**SB-07.** An Allan deviation plot falls with slope −½ up to τ = 20 s, flattens, then rises with slope +½. Explain each region physically, and why a recording taken while the car was moving would be useless for this analysis.

**SB-08.** A gyro datasheet gives an angle random walk of 0.3 °/√h. Convert it to rad/s/√Hz.

**SB-09.** In an urban canyon, which GNSS error source dominates? Why does the receiver's reported σ not capture it, and how should a fusion back-end treat such fixes?

**SB-10.** A car turns at 30 °/s with a 10 Hz spinning LiDAR. Estimate the distortion of a point 50 m away, and say what deskewing needs as input.

**SB-11.** The IMU and LiDAR clocks are 20 ms apart. What symptom appears in the map, when is it worst, and how could you estimate the offset from logged data alone?
