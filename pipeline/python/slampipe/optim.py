"""Module 2: nonlinear least squares by Gauss-Newton."""

from collections.abc import Callable
from dataclasses import dataclass, field

import numpy as np


@dataclass
class GaussNewtonResult:
    x: np.ndarray
    converged: bool
    iterations: int
    cost_history: list[float] = field(default_factory=list)  # 0.5 * ||r||^2 per iteration, incl. start


def gauss_newton(
    residual: Callable[[np.ndarray], np.ndarray],
    jacobian: Callable[[np.ndarray], np.ndarray],
    x0: np.ndarray,
    max_iterations: int = 50,
    tol: float = 1e-10,
) -> GaussNewtonResult:
    """Minimizes 0.5 * ||residual(x)||^2. Converged when the step norm drops below tol."""
    x = np.asarray(x0, dtype=float).copy()
    r = residual(x)
    history = [0.5 * float(r @ r)]
    for it in range(1, max_iterations + 1):
        J = jacobian(x)
        dx = np.linalg.solve(J.T @ J, -J.T @ r)
        x = x + dx
        r = residual(x)
        history.append(0.5 * float(r @ r))
        if np.linalg.norm(dx) < tol:
            return GaussNewtonResult(x, True, it, history)
    return GaussNewtonResult(x, False, max_iterations, history)
