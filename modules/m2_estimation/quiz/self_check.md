# Module 2 — Self-check

Answer every question in writing **before** opening the answers file. The questions ask you to *use* the ideas (predict, derive, diagnose, explain a result), not to recall the resources. Answer in your own words, with a sketch or an equation where it helps. Then score yourself:

| Score (per section) | What to do |
|---|---|
| ≥ 80 % | Proceed. |
| 50–79 % | Revisit the pointers listed for the questions you missed, then re-answer them. |
| < 50 % | Revisit the pointers and talk to your mentor before moving on. |

## Self-check 1 — Readiness

**M2-R01.** Derive the Gauss-Newton step for minimizing ½‖r(x)‖² by linearizing r around x. In a pose-estimation problem, what makes JᵀJ singular?

**M2-R02.** From a poor start, a Gauss-Newton step makes the cost go up. What does Levenberg-Marquardt do differently, and how does its step behave when the damping is very large and when it is very small?

**M2-R03.** GNSS fixes arrive at 1 Hz and the IMU at 100 Hz. Your filter only runs when a fix arrives. Which Bayes-filter step is it skipping, what does that do to the state and the covariance between fixes, and which sensor drives each step?

**M2-R04.** In which sense is the Bayes filter the same algorithm as the HMM forward algorithm you know from bioinformatics? What plays the role of the hidden state and of the emissions?

**M2-R05.** Why does an *error-state* EKF estimate the attitude error as a 3-vector instead of filtering the quaternion directly?

**M2-R06.** A gyro's noise density is given in rad/s/√Hz. You sample at 200 Hz. What is the standard deviation of the noise on a single sample?

**M2-R07.** After the Kalman update, why are the "injection" and "reset" steps needed in an ESKF?

**M2-R08.** Why should the 3-D position NEES of a consistent filter average about 3? What would an average of 0.5 tell you?

**M2-R09.** *(deep dive)* You have 30 papers on GNSS/INS fusion and two days. How do you decide which few to read fully, and what do you lose if you read the first five from start to end instead?

**M2-R10.** The EKF linearizes the motion and measurement models once per step. Describe a situation where that is a poor approximation, and name one filter family that handles it better.

**M2-R11.** Your GNSS/INS filter receives only position fixes. While the car drives straight at constant speed, which part of the state becomes poorly observable, and what makes it observable again?

## Self-check 2 — Apply

**M2-A01.** In your notebook, how many iterations did plain Gauss-Newton need from the good start? What happened from the poor start?

**M2-A02.** In your outage experiment, how did the horizontal error grow during the outage (roughly linear, quadratic, other)? Which error source dominates that growth for a car-grade/RTK-grade INS?

**M2-A03.** After GNSS returns, how many fixes did it take for the error to fall back inside its pre-outage range? Explain that number from the covariance: why are the first fixes after an outage so effective?

**M2-A04.** Your filter's error left the 3σ bound in some segment. List two candidate causes you checked, in the order you checked them.

**M2-A05.** The prepared `gnss.csv` is simulated from the OXTS solution. Why, and what would happen to your result if you fused the OXTS position directly?

## Explain to your mentor
- Walk through one predict + update cycle of your 3-D ESKF on a whiteboard, with the dimensions of every matrix.
- How did you decide that your filter is consistent, and what would an overconfident filter look like in your plots?
- *(deep dive)* Present your paper summary in 3 minutes.
