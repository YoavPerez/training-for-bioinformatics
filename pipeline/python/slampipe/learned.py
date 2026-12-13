"""Module 6b: learned place recognition on Scan Context images, in PyTorch.

Inputs: the descriptors of every scan, written by the provided `scan_context_dump` tool (your module 6
makeScanContext), and the ground-truth position of every scan, from a `slampipe.prepare` directory.
"""

from pathlib import Path

import numpy as np
import torch
from scipy.spatial import cKDTree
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
    rng = np.random.default_rng() if rng is None else rng
    tree = cKDTree(positions)
    near = tree.query_ball_point(positions, pos_radius)
    not_far = tree.query_ball_point(positions, neg_radius)
    n = len(positions)
    anchors = [i for i in range(n) if len(near[i]) > 1 and len(not_far[i]) < n]
    if not anchors:
        raise ValueError("no anchor has both a positive and a negative")
    out = np.empty((n_triplets, 3), dtype=int)
    for row in range(n_triplets):
        a = anchors[rng.integers(len(anchors))]
        positives = [j for j in near[a] if j != a]
        excluded = set(not_far[a])
        while True:
            neg = int(rng.integers(n))
            if neg not in excluded:
                break
        out[row] = (a, positives[rng.integers(len(positives))], neg)
    return out


def triplet_loss(anchor: torch.Tensor, positive: torch.Tensor, negative: torch.Tensor, margin: float = 0.5):
    """Mean over the batch of max(0, d(a, p) - d(a, n) + margin), with Euclidean (not squared) distances."""
    d_ap = torch.linalg.vector_norm(anchor - positive, dim=1)
    d_an = torch.linalg.vector_norm(anchor - negative, dim=1)
    return torch.clamp(d_ap - d_an + margin, min=0.0).mean()


class PlaceNet(nn.Module):
    """Maps a (B, num_rings, num_sectors) batch of Scan Context descriptors to (B, embedding_dim) unit vectors.

    The embedding must not change when the descriptor's columns are rolled (the same place seen with another
    heading), and must stay small (< 1 M parameters: it trains on a CPU).
    """

    def __init__(self, num_rings: int = 20, embedding_dim: int = 64):
        super().__init__()

        def block(c_in: int, c_out: int) -> nn.Sequential:
            # Circular padding along sectors keeps the convolution equivariant to column rolls; no stride.
            return nn.Sequential(
                nn.Conv2d(c_in, c_out, 3, padding=1, padding_mode="circular"),
                nn.BatchNorm2d(c_out),
                nn.ReLU(),
            )

        # Max-pooling along rings only (kernel (2, 1)) halves the cost per block; sectors are never pooled or
        # strided, so the roll equivariance survives.
        ring_pool = nn.MaxPool2d((2, 1))
        self.features = nn.Sequential(block(1, 16), ring_pool, block(16, 32), ring_pool, block(32, 64))
        self.head = nn.Linear(64 * (num_rings // 4), embedding_dim)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        f = self.features(x.unsqueeze(1) / HEIGHT_SCALE)  # (B, 64, R / 4, S), equivariant to sector rolls
        f = f.amax(dim=3)  # max over sectors: invariant to rolls
        return nn.functional.normalize(self.head(f.flatten(1)), dim=1)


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
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    model = PlaceNet(num_rings=descriptors.shape[1])
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)
    x = torch.as_tensor(descriptors, dtype=torch.float32)
    history = []
    for _ in range(epochs):
        model.train()
        triplets = torch.as_tensor(mine_triplets(positions, triplets_per_epoch, rng=rng))
        losses = []
        for start in range(0, len(triplets), batch_size):
            a, p, n = triplets[start : start + batch_size].T
            loss = triplet_loss(model(x[a]), model(x[p]), model(x[n]), margin)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            losses.append(loss.item())
        history.append(float(np.mean(losses)))
    return model, history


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
