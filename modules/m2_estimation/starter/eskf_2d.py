"""Module 2: planar error-state EKF, a PROVIDED worked example (read it before you write the 3-D C++ filter).

Read `predict` and `update_position` line by line next to Solà, Sections 5 and 6: the same steps (nominal
propagation, F and Q, gain, Joseph-form update, injection) appear in your 3-D filter with more states.

Nominal state: position p (2), velocity v (2), heading theta (1), all in the world frame.
Error state (fixed order): [dp_x, dp_y, dv_x, dv_y, dtheta].
IMU: body-frame acceleration (2) [m/s^2] and yaw rate [rad/s]; no biases in this warm-up.
Noise parameters are continuous-time densities.
"""

from dataclasses import dataclass, field

import numpy as np


def _rot(theta: float) -> np.ndarray:
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s], [s, c]])


@dataclass
class Eskf2D:
    p: np.ndarray
    v: np.ndarray
    theta: float
    P: np.ndarray  # 5x5 error-state covariance
    acc_noise: float  # [m/s^2/sqrt(Hz)]
    gyro_noise: float  # [rad/s/sqrt(Hz)]
    history: list = field(default_factory=list)

    def predict(self, acc_body: np.ndarray, yaw_rate: float, dt: float) -> None:
        """Propagates nominal state and error covariance with one IMU sample held over dt."""
        R = _rot(self.theta)
        a = R @ acc_body
        self.p = self.p + self.v * dt + 0.5 * a * dt * dt
        self.v = self.v + a * dt
        self.theta = self.theta + yaw_rate * dt
        F = np.eye(5)
        F[0:2, 2:4] = np.eye(2) * dt
        F[2:4, 4] = R @ np.array([-acc_body[1], acc_body[0]]) * dt  # d(R a)/dtheta
        Q = np.zeros((5, 5))
        Q[2:4, 2:4] = np.eye(2) * self.acc_noise**2 * dt
        Q[4, 4] = self.gyro_noise**2 * dt
        self.P = F @ self.P @ F.T + Q

    def update_position(self, z: np.ndarray, R: np.ndarray) -> None:
        """Fuses a 2-D position measurement with covariance R (2x2)."""
        H = np.zeros((2, 5))
        H[:, 0:2] = np.eye(2)
        S = H @ self.P @ H.T + R
        K = np.linalg.solve(S, H @ self.P).T  # = P H^T S^-1 (P, S symmetric), without inverting S
        dx = K @ (z - self.p)
        IKH = np.eye(5) - K @ H
        self.P = IKH @ self.P @ IKH.T + K @ R @ K.T
        self.p = self.p + dx[0:2]
        self.v = self.v + dx[2:4]
        self.theta = self.theta + dx[4]
