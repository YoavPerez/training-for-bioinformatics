"""Module 4: registration benchmark harness.

    python modules/m4_registration/starter/benchmark.py <drive_dir> <prep_dir> --build-dir build --out outputs/m4

Compares your ICP (through the icp_register tool) with Open3D and small_gicp on consecutive scan
pairs: accuracy against the OXTS ground truth, runtime, and convergence basin.
Open3D and small_gicp are optional imports; methods that are not installed are skipped.
"""

import argparse
import json
import subprocess
import time
from pathlib import Path

import numpy as np


# ---------------------------------------------------------------- provided: running the methods
def register_ours(binary: Path, source_bin: Path, target_bin: Path, init: np.ndarray, voxel: float = 0.5) -> dict:
    """Runs icp_register. init is a 4x4 initial guess (only x, y, z and yaw are passed on)."""
    yaw = np.degrees(np.arctan2(init[1, 0], init[0, 0]))
    cmd = [str(binary), str(source_bin), str(target_bin), str(voxel), *map(str, init[:3, 3]), str(yaw)]
    out = json.loads(subprocess.run(cmd, check=True, capture_output=True, text=True).stdout)
    return {"T": np.array(out["T_target_source"]).reshape(4, 4), "runtime_ms": out["runtime_ms"]}


def _load_xyz(path: Path) -> np.ndarray:
    return np.fromfile(path, dtype=np.float32).reshape(-1, 4)[:, :3].astype(np.float64)


def register_open3d(source_bin: Path, target_bin: Path, init: np.ndarray, voxel: float = 0.5) -> dict | None:
    try:
        import open3d as o3d
    except ImportError:
        return None
    src = o3d.geometry.PointCloud(o3d.utility.Vector3dVector(_load_xyz(source_bin))).voxel_down_sample(voxel)
    tgt = o3d.geometry.PointCloud(o3d.utility.Vector3dVector(_load_xyz(target_bin))).voxel_down_sample(voxel)
    t0 = time.perf_counter()
    tgt.estimate_normals(o3d.geometry.KDTreeSearchParamKNN(10))
    res = o3d.pipelines.registration.registration_icp(
        src, tgt, 1.0, init, o3d.pipelines.registration.TransformationEstimationPointToPlane()
    )
    return {"T": np.asarray(res.transformation), "runtime_ms": 1e3 * (time.perf_counter() - t0)}


def register_small_gicp(source_bin: Path, target_bin: Path, init: np.ndarray, voxel: float = 0.5) -> dict | None:
    try:
        import small_gicp
    except ImportError:
        return None
    t0 = time.perf_counter()
    res = small_gicp.align(
        _load_xyz(target_bin), _load_xyz(source_bin), init_T_target_source=init, downsampling_resolution=voxel
    )
    return {"T": np.asarray(res.T_target_source), "runtime_ms": 1e3 * (time.perf_counter() - t0)}


def pose_error(T_est: np.ndarray, T_ref: np.ndarray) -> tuple[float, float]:
    """(translation error [m], rotation error [deg]) between two 4x4 transforms."""
    D = np.linalg.inv(T_ref) @ T_est
    angle = np.degrees(np.arccos(np.clip((np.trace(D[:3, :3]) - 1.0) / 2.0, -1.0, 1.0)))
    return float(np.linalg.norm(D[:3, 3])), float(angle)


def _tum_to_matrices(path: Path) -> tuple[np.ndarray, np.ndarray]:
    from scipy.spatial.transform import Rotation

    d = np.loadtxt(path)
    T = np.repeat(np.eye(4)[None], len(d), axis=0)
    T[:, :3, :3] = Rotation.from_quat(d[:, 4:8]).as_matrix()
    T[:, :3, 3] = d[:, 1:4]
    return d[:, 0], T


# ---------------------------------------------------------------- your part
def gt_relative(prep_dir: Path, i: int, j: int) -> np.ndarray:
    """Ground-truth T_lidar_i_lidar_j (4x4) between velodyne frames i and j.

    Use gt.tum (T_world_imu per OXTS packet; the sync data has one packet per frame) and
    T_imu_lidar.txt from the prepared directory. Name every transform per CONVENTIONS.md.
    """
    _, T_world_imu = _tum_to_matrices(Path(prep_dir) / "gt.tum")
    T_imu_lidar = np.loadtxt(Path(prep_dir) / "T_imu_lidar.txt")
    T_world_lidar_i = T_world_imu[i] @ T_imu_lidar
    T_world_lidar_j = T_world_imu[j] @ T_imu_lidar
    return np.linalg.inv(T_world_lidar_i) @ T_world_lidar_j


def initial_error_sweep(
    register, T_true: np.ndarray, magnitudes_m: list[float], trials: int = 8, success_m: float = 0.1, seed: int = 0
) -> dict[float, float]:
    """Success rate per initial-error magnitude.

    For each magnitude, perturb T_true by a random horizontal translation of that length and a random
    yaw of (magnitude * 5) degrees, call register(init) -> 4x4 estimate, and count a success when the
    translation error is below success_m.
    """
    rng = np.random.default_rng(seed)
    out = {}
    for m in magnitudes_m:
        ok = 0
        for _ in range(trials):
            a, s = rng.uniform(0, 2 * np.pi), rng.choice([-1.0, 1.0])
            yaw = np.radians(s * 5.0 * m)
            D = np.eye(4)
            D[:2, :2] = [[np.cos(yaw), -np.sin(yaw)], [np.sin(yaw), np.cos(yaw)]]
            D[:2, 3] = m * np.array([np.cos(a), np.sin(a)])
            est = register(T_true @ D)
            ok += pose_error(est, T_true)[0] < success_m
        out[m] = ok / trials
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("drive_dir", type=Path)
    parser.add_argument("prep_dir", type=Path)
    parser.add_argument("--build-dir", type=Path, default=Path("build"))
    parser.add_argument("--out", type=Path, default=Path("outputs/m4"))
    args = parser.parse_args()
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    args.out.mkdir(parents=True, exist_ok=True)
    binary = args.build_dir / "pipeline/apps/icp_register"
    scans = sorted((args.drive_dir / "velodyne_points/data").glob("*.bin"))
    methods = {
        "ours": lambda s, t, init: register_ours(binary, s, t, init),
        "open3d": register_open3d,
        "small_gicp": register_small_gicp,
    }
    rows = []
    for k in range(0, len(scans) - 1, 5):
        T_true = gt_relative(args.prep_dir, k, k + 1)
        for name, fn in methods.items():
            r = fn(scans[k + 1], scans[k], np.eye(4))
            if r is not None:
                rows.append((name, *pose_error(r["T"], T_true), r["runtime_ms"]))
    for name in methods:
        sel = np.array([r[1:] for r in rows if r[0] == name])
        if len(sel):
            print(
                f"{name:10s} trans err median {np.median(sel[:, 0]):.3f} m, p90 {np.percentile(sel[:, 0], 90):.3f} m; "
                f"rot err median {np.median(sel[:, 1]):.3f} deg; runtime median {np.median(sel[:, 2]):.0f} ms"
            )
    mags = [0.0, 0.5, 1.0, 2.0, 3.0, 4.0]
    T_true = gt_relative(args.prep_dir, 10, 11)
    for name, fn in methods.items():
        if fn(scans[11], scans[10], np.eye(4)) is None:
            continue
        rates = initial_error_sweep(lambda init, fn=fn: fn(scans[11], scans[10], init)["T"], T_true, mags)
        plt.plot(list(rates), list(rates.values()), "o-", label=name)
    plt.xlabel("initial translation error [m] (yaw error = 5x deg)")
    plt.ylabel("success rate")
    plt.legend()
    plt.savefig(args.out / "basin.png", dpi=120)


if __name__ == "__main__":
    main()
