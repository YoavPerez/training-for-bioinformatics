"""Module 3: effect of an IMU–LiDAR time offset on deskewing.

python modules/m3_sensors/starter/time_offset.py data/samples/skewed --build-dir build --plot offset.png

The sample trajectory (traj_t) covers only the sweep, [0, 0.1] s. Shifted point times outside it are
clamped to the end poses by poseAt, so the error at large offsets is slightly underestimated.
"""

import argparse
from pathlib import Path

import numpy as np
from skew_tools import load_skewed, run_deskew, write_inputs


def offset_sweep(sample_dir: Path, binary: Path, offsets: np.ndarray, work_dir: Path) -> np.ndarray:
    """RMS distance [m] between the deskewed scan and the reference scan, for each time offset [s]."""
    sample = load_skewed(sample_dir)
    pts, traj = write_inputs(sample, work_dir)
    out = []
    for dt in offsets:
        fixed = run_deskew(binary, pts, traj, work_dir / "out.csv", 0.0, float(dt))
        out.append(np.sqrt(np.mean(np.sum((fixed - sample["reference"]) ** 2, axis=1))))
    return np.array(out)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("sample_dir", type=Path)
    parser.add_argument("--build-dir", type=Path, default=Path("build"))
    parser.add_argument("--plot", type=Path, required=True)
    args = parser.parse_args()
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    offsets = np.linspace(-0.02, 0.02, 21)
    rms = offset_sweep(args.sample_dir, args.build_dir / "pipeline/apps/deskew_scan", offsets, Path("outputs/m3"))
    sample = load_skewed(args.sample_dir)
    raw = np.sqrt(np.mean(np.sum((sample["points"] - sample["reference"]) ** 2, axis=1)))
    plt.plot(offsets * 1e3, rms, "o-", label="deskewed")
    plt.axhline(raw, ls="--", color="grey", label="not deskewed")
    plt.xlabel("time offset [ms]")
    plt.ylabel("RMS error vs reference [m]")
    plt.legend()
    plt.savefig(args.plot, dpi=120)


if __name__ == "__main__":
    main()
