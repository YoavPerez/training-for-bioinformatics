"""Module 6b: a learned place-recognition descriptor against your Scan Context.

    build/pipeline/apps/scan_context_dump data/kitti/2011_09_30/2011_09_30_drive_0018_sync outputs/sc_0018
    build/pipeline/apps/scan_context_dump data/kitti/2011_09_30/2011_09_30_drive_0027_sync outputs/sc_0027
    python modules/m6b_learned_perception/starter/place_recognition.py \\
        --train outputs/sc_0018 outputs/prep_0018 --test outputs/sc_0027 outputs/prep_0027 \\
        --seeds 0 1 2 --out outputs/m6b

Trains one PlaceNet per seed on the --train drive, then evaluates recall@1 on the revisits of the --test drive,
next to the Scan Context matches of the same queries (sc_top1.csv). Writes results.md, outcomes.csv and
outcomes.png to --out.

--leaky trains on a random 80 % of the *test* drive's scans instead, and evaluates only the queries among the
other 20 %: the split you must never use for a result. Run it once and explain the number.
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402, F401  (needed by the TODO in main)
import numpy as np  # noqa: E402

from slampipe import learned  # noqa: E402

EXCLUDE_RECENT = 300  # scans (30 s): only revisits count; scan_context_dump uses the same default
RADIUS = 5.0  # [m] a retrieved scan within this distance is a correct match


def load(dump_dir: Path, prep_dir: Path) -> tuple[np.ndarray, np.ndarray]:
    """Provided: descriptors and ground-truth positions of one drive, checked to have one row per scan."""
    desc, pos = learned.load_descriptors(dump_dir), learned.scan_positions(prep_dir)
    if len(desc) != len(pos):
        raise SystemExit(f"{dump_dir}: {len(desc)} descriptors but {len(pos)} scan times in {prep_dir}")
    return desc, pos


def outcomes(matches: np.ndarray, sc_matches: np.ndarray, pos: np.ndarray, queries: np.ndarray) -> np.ndarray:
    """Provided: per query, 0 = both right, 1 = only Scan Context right, 2 = only learned right, 3 = both wrong."""

    def right(m):
        return (m[queries] >= 0) & (np.linalg.norm(pos[np.maximum(m[queries], 0)] - pos[queries], axis=1) < RADIUS)

    learned_ok, sc_ok = right(matches), right(sc_matches)
    return np.select([learned_ok & sc_ok, sc_ok, learned_ok], [0, 1, 2], default=3)


def revisit_queries(pos: np.ndarray) -> np.ndarray:
    """Provided: indices of the scans that have a real revisit in their database (the recall@1 queries)."""
    return np.array(
        [
            k
            for k in range(EXCLUDE_RECENT, len(pos))
            if np.min(np.linalg.norm(pos[: k - EXCLUDE_RECENT + 1] - pos[k], axis=1)) < RADIUS
        ],
        dtype=int,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--train", nargs=2, type=Path, metavar=("DUMP_DIR", "PREP_DIR"))
    parser.add_argument("--test", nargs=2, type=Path, metavar=("DUMP_DIR", "PREP_DIR"), required=True)
    parser.add_argument("--seeds", nargs="+", type=int, default=[0, 1, 2])
    parser.add_argument("--epochs", type=int, default=15)
    parser.add_argument("--leaky", action="store_true", help="random 80/20 split of the test drive (do not report)")
    parser.add_argument("--out", type=Path, default=Path("outputs/m6b"))
    args = parser.parse_args()
    if not args.leaky and args.train is None:
        parser.error("--train is required unless --leaky")
    args.out.mkdir(parents=True, exist_ok=True)

    test_desc, test_pos = load(*args.test)
    sc_matches = learned.load_sc_matches(args.test[0], len(test_desc))
    queries = revisit_queries(test_pos)
    # TODO(m6b): for each seed: train a PlaceNet (on --train, or with --leaky on a random 80 % of the test drive's
    # scans, evaluating only the queries among the other 20 %), embed the test drive, retrieve_top1 with
    # EXCLUDE_RECENT, and classify every query with outcomes(). Write results.md with one row per seed (learned
    # recall@1, Scan Context recall@1 on the same queries, number of queries, final training loss) and the mean
    # and standard deviation over seeds. Without --leaky, also write outcomes.csv (query, outcome) and outcomes.png
    # (the trajectory with every query coloured by its outcome) for the first seed.
    del sc_matches, queries
    raise NotImplementedError("place_recognition main")


if __name__ == "__main__":
    main()
