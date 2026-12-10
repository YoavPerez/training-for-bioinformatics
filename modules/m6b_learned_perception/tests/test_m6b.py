"""Module 6b acceptance tests: triplet mining, triplet loss, a heading-invariant network, training on a synthetic
two-lap drive, the recall@1 evaluation protocol, and the Scan Context dump of the sample drive."""

import subprocess

import numpy as np
import pytest
import torch

from slampipe import learned


def _two_laps(n_per_lap: int = 120, radius: float = 40.0) -> np.ndarray:
    """Positions of a car driving the same circle twice (about 2 m between scans)."""
    a = np.linspace(0.0, 2 * np.pi, n_per_lap, endpoint=False)
    lap = np.column_stack([radius * np.cos(a), radius * np.sin(a), np.zeros_like(a)])
    return np.vstack([lap, lap + [0.5, 0.3, 0.0]])


def _place_descriptors(positions: np.ndarray, seed: int = 0) -> np.ndarray:
    """Synthetic Scan Context images that change smoothly along the circle (random 'place' patterns every 8 m,
    blended in between), plus noise, each seen with a random heading (rolled columns)."""
    rng = np.random.default_rng(seed)
    angle = np.arctan2(positions[:, 1], positions[:, 0])
    s = (angle + np.pi) / (2 * np.pi) * 30  # position along the circle, in pattern units
    i0 = np.floor(s).astype(int) % 30
    w = (s - np.floor(s))[:, None, None]
    patterns = rng.uniform(0.0, 6.0, (30, 20, 60))
    out = (1 - w) * patterns[i0] + w * patterns[(i0 + 1) % 30] + rng.normal(0.0, 0.3, (len(positions), 20, 60))
    for k in range(len(out)):
        out[k] = np.roll(out[k], rng.integers(60), axis=1)
    return out.astype(np.float32)


def test_mine_triplets_respects_the_radii():
    pos = _two_laps()
    t = learned.mine_triplets(pos, 500, pos_radius=3.0, neg_radius=20.0, rng=np.random.default_rng(1))
    assert t.shape == (500, 3) and t.dtype.kind == "i"
    a, p, n = t.T
    assert np.all(a != p)
    assert np.all(np.linalg.norm(pos[a] - pos[p], axis=1) <= 3.0)
    assert np.all(np.linalg.norm(pos[a] - pos[n], axis=1) >= 20.0)
    assert len(np.unique(a)) > 100, "anchors should cover the whole drive"


def test_triplet_loss_values():
    e = torch.tensor([[1.0, 0.0]])
    f = torch.tensor([[0.0, 1.0]])
    assert learned.triplet_loss(e, e, f, margin=0.5).item() == pytest.approx(0.0)
    assert learned.triplet_loss(e, f, e, margin=0.5).item() == pytest.approx(np.sqrt(2) + 0.5, abs=1e-6)
    batch = learned.triplet_loss(torch.cat([e, e]), torch.cat([e, f]), torch.cat([f, e]), margin=0.5)
    assert batch.item() == pytest.approx((np.sqrt(2) + 0.5) / 2, abs=1e-6), "mean over the batch"


def test_placenet_is_small_normalized_and_heading_invariant():
    torch.manual_seed(0)
    model = learned.PlaceNet().eval()
    assert sum(p.numel() for p in model.parameters()) < 1_000_000
    x = torch.rand(4, 20, 60) * 6.0
    with torch.no_grad():
        y = model(x)
        assert y.shape[0] == 4 and y.ndim == 2
        assert torch.allclose(y.norm(dim=1), torch.ones(4), atol=1e-5)
        for shift in (1, 7, 31):
            assert torch.allclose(model(torch.roll(x, shift, dims=2)), y, atol=1e-4), f"roll by {shift} changed it"
        assert (y[0] @ y[1]).item() < 0.9999, "different places must not map to the same embedding"


def test_retrieve_and_recall_follow_the_protocol():
    pos = np.array([[0.0, 0, 0], [100, 0, 0], [200, 0, 0], [0.5, 0, 0], [300, 0, 0], [200, 1, 0]])
    emb = np.array([[1.0, 0], [0, 1], [-1, 0], [0.9, 0.1], [0, -1], [-0.2, 0.9]])
    matches = learned.retrieve_top1(emb, exclude_recent=2)
    assert matches[:2].tolist() == [-1, -1], "no database yet"
    assert matches[3] == 0 and matches[5] == 1
    recall, queries = learned.recall_at_1(matches, pos, exclude_recent=2, radius=5.0)
    assert queries == 2, "only scans 3 and 5 have a real revisit in their database"
    assert recall == pytest.approx(0.5)


def test_training_learns_places_on_a_synthetic_drive():
    pos = _two_laps()
    desc = _place_descriptors(pos)
    model, history = learned.train_place_net(desc[:120], pos[:120], epochs=4, triplets_per_epoch=1024, seed=0)
    assert len(history) == 4
    assert history[-1] < 0.5 * history[0], f"training loss did not drop: {history}"
    matches = learned.retrieve_top1(learned.embed(model, desc), exclude_recent=60)
    recall, queries = learned.recall_at_1(matches, pos, exclude_recent=60, radius=5.0)
    assert queries >= 100
    assert recall > 0.8, f"recall@1 on the second lap {recall:.2f} (trained on the first lap only)"


def test_training_is_reproducible():
    pos = _two_laps(60)
    desc = _place_descriptors(pos)
    _, h1 = learned.train_place_net(desc, pos, epochs=2, triplets_per_epoch=256, seed=3)
    _, h2 = learned.train_place_net(desc, pos, epochs=2, triplets_per_epoch=256, seed=3)
    assert h1 == pytest.approx(h2, rel=1e-6)


def test_scan_context_dump_of_the_sample(app, sample_drive, tmp_path):
    subprocess.run(
        [str(app("scan_context_dump")), str(sample_drive), str(tmp_path), "--exclude-recent", "30"],
        check=True,
        capture_output=True,
    )
    desc = learned.load_descriptors(tmp_path)
    assert desc.shape == (77, 20, 60) and desc.dtype == np.float32
    assert np.all(np.isfinite(desc)) and desc.max() > 0
    matches = learned.load_sc_matches(tmp_path, len(desc))
    assert np.all(matches[:30] == -1)
    k = np.arange(30, 77)
    assert np.all((matches[k] >= 0) & (matches[k] <= k - 30))
