"""Module 5: run the pipeline and compare it with the module 2 ESKF.

    python modules/m5_factor_graphs/starter/run_and_compare.py <drive_dir> <prep_dir> --build-dir build --out outputs/m5

Runs run_pipeline (odometry only, + GNSS, + GNSS + IMU) and eskf_run on the same prepared drive,
evaluates all of them against gt.tum and writes a comparison table and plot.
"""

import argparse
import subprocess
from pathlib import Path

import numpy as np


def run_pipeline(build_dir: Path, drive_dir: Path, prep_dir: Path, out_dir: Path, *options: str) -> Path:
    """Provided: runs the C++ pipeline and returns the directory with odometry.tum and optimized.tum."""
    out_dir.mkdir(parents=True, exist_ok=True)
    cmd = [str(build_dir / "pipeline/apps/run_pipeline"), str(drive_dir), str(prep_dir), str(out_dir), *options]
    subprocess.run(cmd, check=True, stderr=subprocess.DEVNULL)
    return out_dir


def eskf_as_tum(eskf_csv: Path, out_tum: Path) -> Path:
    """Converts eskf_run output (positions only) to TUM with identity orientation, for evo."""
    d = np.loadtxt(eskf_csv, delimiter=",", skiprows=1)
    quat = np.tile([0.0, 0.0, 0.0, 1.0], (len(d), 1))
    np.savetxt(out_tum, np.column_stack([d[:, :4], quat]), fmt="%.9f")
    return out_tum


def plot_trajectories(paths: dict, out_png: Path) -> None:
    """Top-down overlay (east vs north) of TUM trajectories."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(7, 7))
    for name, path in paths.items():
        xyz = np.loadtxt(path)[:, 1:4]
        ax.plot(xyz[:, 0], xyz[:, 1], label=name)
    ax.set_xlabel("east [m]")
    ax.set_ylabel("north [m]")
    ax.set_aspect("equal")
    ax.legend()
    fig.savefig(out_png, dpi=120)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("drive_dir", type=Path)
    parser.add_argument("prep_dir", type=Path)
    parser.add_argument("--build-dir", type=Path, default=Path("build"))
    parser.add_argument("--out", type=Path, default=Path("outputs/m5"))
    args = parser.parse_args()
    from slampipe.evaluation import evaluate_ate

    gt = args.prep_dir / "gt.tum"
    results = {}
    odo = run_pipeline(args.build_dir, args.drive_dir, args.prep_dir, args.out / "odo", "--no-gnss")
    results["lidar odometry"] = {"ate": evaluate_ate(odo / "odometry.tum", gt)}
    gnss = run_pipeline(args.build_dir, args.drive_dir, args.prep_dir, args.out / "gnss")
    results["graph: odo + GNSS"] = {"ate": evaluate_ate(gnss / "optimized.tum", gt)}
    imu = run_pipeline(args.build_dir, args.drive_dir, args.prep_dir, args.out / "imu", "--imu")
    results["graph: odo + GNSS + IMU"] = {"ate": evaluate_ate(imu / "optimized.tum", gt)}
    csv = args.out / "eskf.csv"
    subprocess.run([str(args.build_dir / "pipeline/apps/eskf_run"), str(args.prep_dir), str(csv)], check=True)
    results["ESKF (GNSS + IMU)"] = {"ate": evaluate_ate(eskf_as_tum(csv, args.out / "eskf.tum"), gt)}
    print(f"{'method':28s} {'rmse':>7s} {'median':>7s} {'p95':>7s}  mean 95% CI")
    for name, r in results.items():
        a = r["ate"]
        print(
            f"{name:28s} {a['rmse']:7.3f} {a['median']:7.3f} {a['p95']:7.3f}  "
            f"[{a['mean_ci95'][0]:.3f}, {a['mean_ci95'][1]:.3f}]"
        )
    plot_trajectories(
        {"ground truth": gt, "odometry": odo / "odometry.tum", "graph + GNSS + IMU": imu / "optimized.tum"},
        args.out / "trajectories.png",
    )


if __name__ == "__main__":
    main()
