"""Module 3: Allan variance analysis of IMU data."""

from dataclasses import dataclass

import numpy as np


@dataclass
class NoiseParameters:
    white_noise: float  # N: noise density, e.g. [rad/s/sqrt(Hz)] for a gyro
    random_walk: float  # K: bias random walk, e.g. [rad/s^2/sqrt(Hz)] for a gyro


def simulate_rate_noise(n: int, fs: float, white_noise: float, random_walk: float, seed: int = 0) -> np.ndarray:
    """Provided: synthetic static sensor output (white noise + bias random walk) at rate fs [Hz]."""
    rng = np.random.default_rng(seed)
    dt = 1.0 / fs
    white = rng.normal(0.0, white_noise / np.sqrt(dt), n)
    bias = np.cumsum(rng.normal(0.0, random_walk * np.sqrt(dt), n))
    return white + bias


def allan_deviation(rate: np.ndarray, fs: float, taus: np.ndarray | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Overlapping Allan deviation of rate samples recorded at fs [Hz].

    taus: averaging times [s]; default is ~100 log-spaced values up to 1/10 of the record length.
    Returns (taus actually used, deviations).
    """
    rate = np.asarray(rate, dtype=float)
    n = rate.size
    dt = 1.0 / fs
    if taus is None:
        taus = np.logspace(np.log10(dt), np.log10(n * dt / 10.0), 100)
    m = np.unique(np.clip(np.round(np.asarray(taus) / dt).astype(int), 1, (n - 1) // 2))
    theta = np.concatenate([[0.0], np.cumsum(rate) * dt])  # integrated signal
    adev = np.empty(m.size)
    for i, mi in enumerate(m):
        d = theta[2 * mi :] - 2.0 * theta[mi:-mi] + theta[: -2 * mi]
        tau = mi * dt
        adev[i] = np.sqrt(np.sum(d**2) / (2.0 * tau**2 * d.size))
    return m * dt, adev


def fit_noise_parameters(taus: np.ndarray, adev: np.ndarray) -> NoiseParameters:
    """Estimates N and K from an Allan deviation curve."""
    taus = np.asarray(taus, dtype=float)
    avar = np.asarray(adev, dtype=float) ** 2
    # AVAR(tau) = N^2 / tau + K^2 tau / 3, fitted in relative error.
    A = np.column_stack([1.0 / taus, taus / 3.0]) / avar[:, None]
    coef, *_ = np.linalg.lstsq(A, np.ones_like(avar), rcond=None)
    n2, k2 = np.maximum(coef, 0.0)
    return NoiseParameters(float(np.sqrt(n2)), float(np.sqrt(k2)))
