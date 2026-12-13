"""Module 2: GNSS outage experiment with the 3-D ESKF.

    python -m slampipe.prepare <drive_dir> outputs/prep
    python modules/m2_estimation/starter/outage_experiment.py outputs/prep --build-dir build \
        --outage 60 100 --plot outage.png

Runs `eskf_run` twice (with and without an outage), compares both to gt.tum and plots the
position error together with the filter's 3-sigma bound.
"""

import argparse
import subprocess
from pathlib import Path

import numpy as np


def run_eskf(build_dir: Path, prep_dir: Path, out_csv: Path, outage: tuple[float, float] | None = None) -> np.ndarray:
    """Provided: runs the C++ filter and returns its CSV as an array (t, x, y, z, sx, sy, sz)."""
    cmd = [str(build_dir / "pipeline" / "apps" / "eskf_run"), str(prep_dir), str(out_csv)]
    if outage:
        cmd += ["--outage", str(outage[0]), str(outage[1])]
    subprocess.run(cmd, check=True)
    return np.loadtxt(out_csv, delimiter=",", skiprows=1)


def position_errors(estimate: np.ndarray, gt_tum: Path) -> np.ndarray:
    """(N, 3) position error of `estimate` rows against ground truth interpolated at their times."""
    gt = np.loadtxt(gt_tum)
    ref = np.column_stack([np.interp(estimate[:, 0], gt[:, 0], gt[:, i]) for i in (1, 2, 3)])
    return estimate[:, 1:4] - ref


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("prep_dir", type=Path)
    parser.add_argument("--build-dir", type=Path, default=Path("build"))
    parser.add_argument("--outage", type=float, nargs=2, required=True)
    parser.add_argument("--plot", type=Path, required=True)
    args = parser.parse_args()
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out = args.plot.with_suffix("")
    fig, ax = plt.subplots()
    for label, outage in [("no outage", None), ("outage", tuple(args.outage))]:
        est = run_eskf(args.build_dir, args.prep_dir, Path(f"{out}_{label.replace(' ', '_')}.csv"), outage)
        err = np.linalg.norm(position_errors(est, args.prep_dir / "gt.tum")[:, :2], axis=1)
        sigma = np.sqrt(est[:, 4] ** 2 + est[:, 5] ** 2)
        (line,) = ax.plot(est[:, 0], err, label=f"{label}: horizontal error")
        ax.plot(est[:, 0], 3 * sigma, "--", color=line.get_color(), label=f"{label}: 3σ")
        if outage:
            inside = (est[:, 0] >= outage[0]) & (est[:, 0] <= outage[1])
            print(f"error at outage start {err[inside][0]:.2f} m, end {err[inside][-1]:.2f} m")
    ax.axvspan(*args.outage, alpha=0.15, color="grey")
    ax.set_xlabel("time [s]")
    ax.set_ylabel("horizontal error [m]")
    ax.legend()
    fig.savefig(args.plot, dpi=120)


if __name__ == "__main__":
    main()
