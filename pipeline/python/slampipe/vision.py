"""Module 4b: two-view geometry in numpy (no OpenCV here; module scripts compare against OpenCV).

Conventions: pixel coordinates are (N, 2) arrays; a projection matrix is P = K [R | t] with [R | t] = T_cam_world,
so x ~ P X for a world point X. Fundamental matrix F satisfies x2ᵀ F x1 = 0 for homogeneous pixels x1, x2.
"""

import numpy as np


def projection_matrix(K: np.ndarray, T_cam_world: np.ndarray) -> np.ndarray:
    """Provided: 3x4 P = K [R | t] from a 4x4 T_cam_world."""
    return K @ T_cam_world[:3, :]


def rotation_angle_deg(R: np.ndarray) -> float:
    """Provided: angle of a rotation matrix [deg]."""
    return float(np.degrees(np.arccos(np.clip((np.trace(R) - 1.0) / 2.0, -1.0, 1.0))))


def normalize_points(x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Hartley normalization: returns (x_n, T) with centroid 0 and mean distance √2, where [x_n, 1]ᵀ = T [x, 1]ᵀ."""
    centroid = x.mean(axis=0)
    scale = np.sqrt(2.0) / np.linalg.norm(x - centroid, axis=1).mean()
    T = np.array([[scale, 0.0, -scale * centroid[0]], [0.0, scale, -scale * centroid[1]], [0.0, 0.0, 1.0]])
    return (x - centroid) * scale, T


def eight_point(x1: np.ndarray, x2: np.ndarray) -> np.ndarray:
    """Normalized eight-point algorithm: F (rank 2, unit Frobenius norm) from N ≥ 8 correspondences."""
    if len(x1) < 8 or len(x1) != len(x2):
        raise ValueError("need at least 8 correspondences of equal length")
    n1, T1 = normalize_points(x1)
    n2, T2 = normalize_points(x2)
    u1, v1 = n1[:, 0], n1[:, 1]
    u2, v2 = n2[:, 0], n2[:, 1]
    A = np.column_stack([u2 * u1, u2 * v1, u2, v2 * u1, v2 * v1, v2, u1, v1, np.ones(len(u1))])
    F = np.linalg.svd(A)[2][-1].reshape(3, 3)
    U, s, Vt = np.linalg.svd(F)
    F = U @ np.diag([s[0], s[1], 0.0]) @ Vt
    F = T2.T @ F @ T1
    return F / np.linalg.norm(F)


def essential_from_fundamental(F: np.ndarray, K1: np.ndarray, K2: np.ndarray) -> np.ndarray:
    """E = K2ᵀ F K1, projected onto the essential manifold (singular values 1, 1, 0)."""
    U, _, Vt = np.linalg.svd(K2.T @ F @ K1)
    return U @ np.diag([1.0, 1.0, 0.0]) @ Vt


def triangulate_dlt(P1: np.ndarray, P2: np.ndarray, x1: np.ndarray, x2: np.ndarray) -> np.ndarray:
    """Linear (DLT) triangulation of N correspondences; returns (N, 3) world points."""
    out = np.empty((len(x1), 3))
    for i, ((u1, v1), (u2, v2)) in enumerate(zip(x1, x2, strict=True)):
        A = np.stack([u1 * P1[2] - P1[0], v1 * P1[2] - P1[1], u2 * P2[2] - P2[0], v2 * P2[2] - P2[1]])
        X = np.linalg.svd(A)[2][-1]
        out[i] = X[:3] / X[3]
    return out


def reprojection_errors(P: np.ndarray, X: np.ndarray, x: np.ndarray) -> np.ndarray:
    """Pixel distance between the projections of world points X (N, 3) and the observations x (N, 2)."""
    h = np.column_stack([X, np.ones(len(X))]) @ P.T
    return np.linalg.norm(h[:, :2] / h[:, 2:3] - x, axis=1)
