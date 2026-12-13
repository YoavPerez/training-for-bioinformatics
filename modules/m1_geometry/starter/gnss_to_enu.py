"""Module 1: convert a drive's GNSS fixes to local ENU and plot the trajectory.

python modules/m1_geometry/starter/gnss_to_enu.py <drive_dir> --plot enu.png
"""

import argparse
from pathlib import Path

import numpy as np

from slampipe import geodesy, kitti


def drive_enu(drive_dir: Path) -> np.ndarray:
    """(N, 3) ENU positions of the OXTS fixes, origin at the first OXTS packet."""
    ox = kitti.Drive(Path(drive_dir)).oxts()
    return geodesy.wgs84_to_enu(ox.lat, ox.lon, ox.alt, ox.lat[0], ox.lon[0], ox.alt[0])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("drive_dir", type=Path)
    parser.add_argument("--plot", type=Path, required=True)
    args = parser.parse_args()
    enu = drive_enu(args.drive_dir)
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.plot(enu[:, 0], enu[:, 1], ".-")
    plt.plot(enu[0, 0], enu[0, 1], "go", label="start")
    plt.axis("equal")
    plt.xlabel("east [m]")
    plt.ylabel("north [m]")
    plt.legend()
    plt.savefig(args.plot, dpi=120)


if __name__ == "__main__":
    main()
