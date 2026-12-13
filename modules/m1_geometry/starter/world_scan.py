"""Module 1: transform one LiDAR scan into the world (ENU) frame using the OXTS poses.

python modules/m1_geometry/starter/world_scan.py <drive_dir> --frame 40 --plot scan_world.png
"""

import argparse
from pathlib import Path

import numpy as np
from scipy.spatial.transform import Rotation

from slampipe import geodesy, kitti


def pose_world_imu(drive: kitti.Drive, frame: int) -> np.ndarray:
    """4x4 T_world_imu at an OXTS frame; world = ENU at the first OXTS packet. Use roll/pitch/yaw from OXTS."""
    ox = drive.oxts()
    enu = geodesy.wgs84_to_enu(ox.lat[frame], ox.lon[frame], ox.alt[frame], ox.lat[0], ox.lon[0], ox.alt[0])
    T = np.eye(4)
    T[:3, :3] = Rotation.from_euler("xyz", [ox.roll[frame], ox.pitch[frame], ox.yaw[frame]]).as_matrix()
    T[:3, 3] = enu
    return T


def scan_in_world(drive_dir: Path, frame: int) -> np.ndarray:
    """(N, 3) points of velodyne scan `frame` expressed in the world frame."""
    drive = kitti.Drive(Path(drive_dir))
    T_velo_imu = kitti.calib_to_matrix(drive.calib("imu_to_velo"))
    T_world_velo = pose_world_imu(drive, frame) @ np.linalg.inv(T_velo_imu)
    p_velo = drive.scan(frame)[:, :3].astype(float)
    return p_velo @ T_world_velo[:3, :3].T + T_world_velo[:3, 3]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("drive_dir", type=Path)
    parser.add_argument("--frame", type=int, default=0)
    parser.add_argument("--plot", type=Path, required=True)
    args = parser.parse_args()
    points = scan_in_world(args.drive_dir, args.frame)
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    sub = points[::10]
    plt.scatter(sub[:, 0], sub[:, 1], c=sub[:, 2], s=0.2, cmap="viridis")
    plt.axis("equal")
    plt.xlabel("east [m]")
    plt.ylabel("north [m]")
    plt.colorbar(label="up [m]")
    plt.savefig(args.plot, dpi=150)


if __name__ == "__main__":
    main()
