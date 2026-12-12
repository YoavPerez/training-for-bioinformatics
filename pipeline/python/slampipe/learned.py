"""Module 6b: learned place recognition on Scan Context images, in PyTorch.

Inputs: the descriptors of every scan, written by the provided `scan_context_dump` tool (your module 6
makeScanContext), and the ground-truth position of every scan, from a `slampipe.prepare` directory.
"""

from pathlib import Path

import numpy as np
import torch
from torch import nn

HEIGHT_SCALE = 10.0  # [m] Scan Context bins hold heights of a few metres; divide by this so inputs are O(1)


# ---------------------------------------------------------------- provided
def load_descriptors(dump_dir: Path) -> np.ndarray:
    """(N, num_rings, num_sectors) float32 descriptors written by scan_context_dump, in scan order."""
    return np.load(Path(dump_dir) / "scan_context.npy")


def load_sc_matches(dump_dir: Path, n_scans: int) -> np.ndarray:
    """(N,) Scan Context top-1 match per scan from sc_top1.csv; -1 where the scan had no database."""
    matches = np.full(n_scans, -1, dtype=int)
    rows = np.loadtxt(Path(dump_dir) / "sc_top1.csv", delimiter=",", skiprows=1, ndmin=2)
    matches[rows[:, 0].astype(int)] = rows[:, 1].astype(int)
    return matches


def scan_positions(prep_dir: Path) -> np.ndarray:
    """(N, 3) ground-truth position (local ENU) of every scan: gt.tum interpolated at lidar_times.csv."""
    gt = np.loadtxt(Path(prep_dir) / "gt.tum")
    t = np.loadtxt(Path(prep_dir) / "lidar_times.csv", ndmin=1)
    return np.column_stack([np.interp(t, gt[:, 0], gt[:, i]) for i in (1, 2, 3)])


@torch.no_grad()
def embed(model: nn.Module, descriptors: np.ndarray, batch_size: int = 256) -> np.ndarray:
    """(N, D) embeddings of all descriptors, computed in eval mode."""
    model.eval()
    x = torch.as_tensor(descriptors, dtype=torch.float32)
    return torch.cat([model(x[i : i + batch_size]) for i in range(0, len(x), batch_size)]).numpy()


# ---------------------------------------------------------------- your part
def mine_triplets(
    positions: np.ndarray,
    n_triplets: int,
    pos_radius: float = 3.0,
    neg_radius: float = 20.0,
    rng: np.random.Generator | None = None,
) -> np.ndarray:
    """(n_triplets, 3) int array of (anchor, positive, negative) indices into `positions`.

    positive: a different scan within pos_radius of the anchor; negative: a scan at least neg_radius away.
    Anchors without any positive or without any negative are never used. Distances are 3-D Euclidean [m].
    """
    # TODO(m6b): the labels come from geometry, not from a person. scipy.spatial.cKDTree.query_ball_point
    # finds the scans within a radius quickly.
    del positions, n_triplets, pos_radius, neg_radius, rng
    raise NotImplementedError("mine_triplets")


def triplet_loss(anchor: torch.Tensor, positive: torch.Tensor, negative: torch.Tensor, margin: float = 0.5):
    """Mean over the batch of max(0, d(a, p) - d(a, n) + margin), with Euclidean (not squared) distances."""
    # TODO(m6b): FaceNet, Section 3.1. Batches are (B, D) tensors; stay in torch so gradients flow.
    del anchor, positive, negative, margin
    raise NotImplementedError("triplet_loss")


class PlaceNet(nn.Module):
    """Maps a (B, num_rings, num_sectors) batch of Scan Context descriptors to (B, embedding_dim) unit vectors.

    The embedding must not change when the descriptor's columns are rolled (the same place seen with another
    heading), and must stay small (< 1 M parameters: it trains on a CPU).
    """

    def __init__(self, num_rings: int = 20, embedding_dim: int = 64):
        super().__init__()
        # TODO(m6b): design the layers. Which operations commute with a roll of the columns, and which one
        # removes it? Write your argument in the PR; the test only checks the result.
        del num_rings, embedding_dim

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # TODO(m6b): scale the input by HEIGHT_SCALE, apply your layers, return L2-normalized embeddings.
        del x
        raise NotImplementedError("PlaceNet.forward")


def train_place_net(
    descriptors: np.ndarray,
    positions: np.ndarray,
    epochs: int = 15,
    triplets_per_epoch: int = 4096,
    batch_size: int = 128,
    lr: float = 1e-3,
    margin: float = 0.5,
    seed: int = 0,
) -> tuple[PlaceNet, list[float]]:
    """Trains a PlaceNet with the triplet loss; returns the model and the mean training loss of every epoch.

    Deterministic for a given seed: seed numpy (triplet mining) and torch (initialization, batches).
    """
    # TODO(m6b): fresh triplets every epoch, mini-batches, Adam. PyTorch "Learn the Basics", Optimization Loop.
    del descriptors, positions, epochs, triplets_per_epoch, batch_size, lr, margin, seed
    raise NotImplementedError("train_place_net")


def retrieve_top1(embeddings: np.ndarray, exclude_recent: int = 300) -> np.ndarray:
    """Provided. (N,) index of the nearest embedding (Euclidean) among scans 0 .. k - exclude_recent; -1 if none.
    The same database rule as scan_context_dump, so the two methods are compared fairly."""
    matches = np.full(len(embeddings), -1, dtype=int)
    for k in range(exclude_recent, len(embeddings)):
        db = embeddings[: k - exclude_recent + 1]
        matches[k] = int(np.argmin(np.linalg.norm(db - embeddings[k], axis=1)))
    return matches


def recall_at_1(
    matches: np.ndarray, positions: np.ndarray, exclude_recent: int = 300, radius: float = 5.0
) -> tuple[float, int]:
    """Provided. (recall, number of queries). A query is a scan k with at least one scan within `radius` among scans
    0 .. k - exclude_recent (a real revisit); it is recalled when its match lies within `radius` of it."""
    hits, queries = 0, 0
    for k in range(exclude_recent, len(positions)):
        db = positions[: k - exclude_recent + 1]
        if np.min(np.linalg.norm(db - positions[k], axis=1)) >= radius:
            continue
        queries += 1
        hits += bool(matches[k] >= 0 and np.linalg.norm(positions[matches[k]] - positions[k]) < radius)
    return (hits / queries if queries else float("nan")), queries
