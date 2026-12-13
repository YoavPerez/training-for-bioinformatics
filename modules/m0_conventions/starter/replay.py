"""Module 0: replay one KITTI drive and summarize it.

    python modules/m0_conventions/starter/replay.py data/samples/kitti/2011_09_26/2011_09_26_drive_0002_sync

Uses the provided reader in pipeline/python/slampipe/kitti.py.
"""

import argparse
from pathlib import Path

import numpy as np

from slampipe import kitti


def summarize(drive_dir: Path) -> dict[str, float]:
    """Returns {"n_scans": int, "duration_s": float, "distance_m": float}.

    duration_s: from the first to the last velodyne timestamp.
    distance_m: distance travelled, from the OXTS forward velocity and OXTS timestamps.
    """
    drive = kitti.Drive(Path(drive_dir))
    lidar_t = drive.lidar_times()
    ox_t = drive.oxts_times()
    vf = drive.oxts().vf
    distance = float(np.sum(0.5 * (vf[1:] + vf[:-1]) * np.diff(ox_t)))
    return {
        "n_scans": len(drive.scan_paths()),
        "duration_s": float(lidar_t[-1] - lidar_t[0]),
        "distance_m": distance,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("drive_dir", type=Path)
    parser.add_argument("--plot", type=Path, help="save a speed-over-time plot here")
    args = parser.parse_args()
    print(summarize(args.drive_dir))
    if args.plot:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        drive = kitti.Drive(args.drive_dir)
        t = drive.oxts_times()
        plt.plot(t - t[0], drive.oxts().vf)
        plt.xlabel("time [s]")
        plt.ylabel("forward speed [m/s]")
        plt.savefig(args.plot, dpi=120)


if __name__ == "__main__":
    main()
