"""Module 4b: two-frame monocular visual odometry on KITTI camera 0 (grayscale, rectified).

    python modules/m4b_vision/starter/mono_vo.py <drive_dir> <prep_dir> --out outputs/m4b

For each pair of consecutive frames: ORB features, ratio-test matching, essential matrix with RANSAC, relative
pose. Monocular VO has no metric scale, so each step is scaled with the ground-truth step length (the prep dir's
gt.tum). Writes vo.tum (IMU poses in the ENU world frame, comparable with gt.tum) and per-step errors.
"""

import argparse
from pathlib import Path

import cv2
import numpy as np
from scipy.spatial.transform import Rotation

from slampipe import kitti
from slampipe.vision import rotation_angle_deg


def match_features(img1: np.ndarray, img2: np.ndarray, n_features: int = 2000, ratio: float = 0.75):
    """ORB keypoints in both images, brute-force Hamming matching with Lowe's ratio test.
    Returns (x1, x2): (N, 2) float arrays of matched pixel coordinates."""
    orb = cv2.ORB_create(nfeatures=n_features)
    k1, d1 = orb.detectAndCompute(img1, None)
    k2, d2 = orb.detectAndCompute(img2, None)
    pairs = cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(d1, d2, k=2)
    good = [p[0] for p in pairs if len(p) == 2 and p[0].distance < ratio * p[1].distance]
    x1 = np.array([k1[m.queryIdx].pt for m in good], dtype=float).reshape(-1, 2)
    x2 = np.array([k2[m.trainIdx].pt for m in good], dtype=float).reshape(-1, 2)
    return x1, x2


def relative_pose(x1: np.ndarray, x2: np.ndarray, K: np.ndarray):
    """Essential matrix with RANSAC (prob 0.999, 1 px threshold) and cheirality check.
    Returns (R, t, inliers): T_cam2_cam1 = [R | t] with |t| = 1, and a boolean inlier mask over the matches."""
    E, mask = cv2.findEssentialMat(x1, x2, K, method=cv2.RANSAC, prob=0.999, threshold=1.0)
    _, R, t, mask = cv2.recoverPose(E, x1, x2, K, mask=mask)
    return R, t.ravel(), mask.ravel() > 0


def read_tum(path: Path) -> np.ndarray:
    """Provided: (N, 4, 4) poses from a TUM file."""
    rows = np.loadtxt(path)
    T = np.tile(np.eye(4), (len(rows), 1, 1))
    T[:, :3, :3] = Rotation.from_quat(rows[:, 4:8]).as_matrix()
    T[:, :3, 3] = rows[:, 1:4]
    return T


def write_tum(path: Path, times: np.ndarray, poses: np.ndarray) -> None:
    """Provided: writes (N, 4, 4) poses as TUM."""
    q = Rotation.from_matrix(poses[:, :3, :3]).as_quat(canonical=True)
    np.savetxt(path, np.column_stack([times, poses[:, :3, 3], q]), fmt="%.9f")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("drive_dir", type=Path)
    parser.add_argument("prep_dir", type=Path, help="output of slampipe.prepare for the same drive (gt.tum)")
    parser.add_argument("--out", type=Path, default=Path("outputs/m4b"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    drive = kitti.Drive(args.drive_dir)
    cam = drive.camera(0)
    T_cam_imu = cam.T_cam_velo @ kitti.calib_to_matrix(drive.calib("imu_to_velo"))
    gt = np.loadtxt(args.prep_dir / "gt.tum")
    T_world_imu_gt = read_tum(args.prep_dir / "gt.tum")
    T_world_cam_gt = T_world_imu_gt @ np.linalg.inv(T_cam_imu)  # frame k <-> OXTS packet k
    images = [cv2.imread(str(p), cv2.IMREAD_GRAYSCALE) for p in drive.image_paths(0)]
    n = min(len(images), len(gt))

    T_world_cam = [T_world_cam_gt[0]]
    rows = []
    for k in range(n - 1):
        x1, x2 = match_features(images[k], images[k + 1])
        R, t, inl = relative_pose(x1, x2, cam.K)
        T_gt = np.linalg.inv(T_world_cam_gt[k + 1]) @ T_world_cam_gt[k]  # T_cam2_cam1
        rot_err = rotation_angle_deg(R.T @ T_gt[:3, :3])
        dir_err = np.degrees(np.arccos(np.clip(t @ T_gt[:3, 3] / np.linalg.norm(T_gt[:3, 3]), -1.0, 1.0)))
        step = np.eye(4)
        step[:3, :3] = R
        step[:3, 3] = t * np.linalg.norm(T_gt[:3, 3])
        T_world_cam.append(T_world_cam[-1] @ np.linalg.inv(step))
        rows.append((k, len(x1), int(inl.sum()), rot_err, dir_err))

    errors = np.array(rows)
    np.savetxt(
        args.out / "steps.csv",
        errors,
        delimiter=",",
        header="k,matches,inliers,rot_err_deg,dir_err_deg",
        comments="",
        fmt=["%d", "%d", "%d", "%.5f", "%.4f"],
    )
    write_tum(args.out / "vo.tum", gt[:n, 0], np.array(T_world_cam) @ T_cam_imu)
    print(
        f"median rotation error {np.median(errors[:, 3]):.4f} deg, "
        f"median translation direction error {np.median(errors[:, 4]):.3f} deg, "
        f"median inliers {np.median(errors[:, 2]):.0f} of {np.median(errors[:, 1]):.0f}"
    )


if __name__ == "__main__":
    main()
