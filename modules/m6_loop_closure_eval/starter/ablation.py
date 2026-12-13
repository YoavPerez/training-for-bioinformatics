"""Module 6: ablation study over pipeline components.

    python modules/m6_loop_closure_eval/starter/ablation.py --build-dir build --out outputs/m6 \
        --drive data/kitti/2011_09_30/2011_09_30_drive_0027_sync outputs/prep_0027_s0 outputs/prep_0027_s1 ... \
        --drive data/kitti/2011_09_30/2011_09_30_drive_0018_sync outputs/prep_0018_s0 outputs/prep_0018_s1 ...

Each --drive takes the drive directory followed by one or more prep directories of that drive, one per
`prepare --seed` (the simulated GNSS differs per seed). Runs run_pipeline with GNSS, loop closure and deskew
switched on/off, evaluates every run with slampipe.evaluation (ATE/RPE distributions and bootstrap CIs) and
writes summary tables. A per-pose bootstrap CI does not include the variance across GNSS seeds, so the
GNSS-on combinations are also run once per prep directory and summarized across seeds.
"""

import argparse
import itertools
import statistics
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

VARIANTS = {
    "gnss": ("", "--no-gnss"),  # (on, off) flags
    "loops": ("--loops", ""),
    "deskew": ("--deskew", ""),
}


def variant_flags(gnss: bool, loops: bool, deskew: bool) -> list[str]:
    """Provided: command-line flags for one combination."""
    flags = [
        VARIANTS["gnss"][0 if gnss else 1],
        VARIANTS["loops"][0 if loops else 1],
        VARIANTS["deskew"][0 if deskew else 1],
    ]
    return [f for f in flags if f]


def run(build_dir: Path, drive: Path, prep: Path, out: Path, flags: list[str]) -> Path:
    """Provided: one pipeline run; returns its output directory. A run that already finished (its `.done` marker
    exists) is not repeated, so an interrupted ablation resumes where it stopped."""
    done = out / ".done"
    if done.exists():
        return out
    out.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [str(build_dir / "pipeline/apps/run_pipeline"), str(drive), str(prep), str(out), *flags],
        check=True,
        stderr=subprocess.DEVNULL,
    )
    done.write_text(" ".join(flags) + "\n")
    return out


def run_many(build_dir: Path, tasks: list[tuple[Path, Path, Path, list[str]]], jobs: int = 1) -> list[Path]:
    """Provided: runs (drive, prep, out, flags) tasks, `jobs` at a time; returns the output directories in order."""
    with ThreadPoolExecutor(max_workers=max(1, jobs)) as pool:
        return list(pool.map(lambda task: run(build_dir, *task), tasks))


def summarize_ablation(results: dict[tuple[bool, bool, bool], dict]) -> str:
    """Markdown table: one row per (gnss, loops, deskew) combination with ATE RMSE, median, p95 and the
    95 % CI of the mean, plus the difference to the all-on configuration."""
    ref = results[(True, True, True)]["ate"]["rmse"]
    lines = [
        "| GNSS | loops | deskew | ATE RMSE [m] | median | p95 | mean 95% CI | Δ RMSE vs all-on |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for (g, lo, d), r in sorted(results.items(), reverse=True):
        a = r["ate"]
        lines.append(
            f"| {'on' if g else 'off'} | {'on' if lo else 'off'} | {'on' if d else 'off'} | {a['rmse']:.3f} | "
            f"{a['median']:.3f} | {a['p95']:.3f} | [{a['mean_ci95'][0]:.3f}, {a['mean_ci95'][1]:.3f}] | "
            f"{a['rmse'] - ref:+.3f} |"
        )
    return "\n".join(lines)


def summarize_seeds(rmse: dict[tuple[bool, bool, bool], list[float]]) -> str:
    """Markdown table across prepare seeds: one row per (gnss, loops, deskew) combination with the number of
    seeds, the ATE RMSE of each seed, their mean, sample standard deviation (ddof=1) and min-max."""
    lines = [
        "| GNSS | loops | deskew | seeds | ATE RMSE per seed [m] | mean ± std | min–max |",
        "|---|---|---|---|---|---|---|",
    ]
    for (g, lo, d), values in sorted(rmse.items(), reverse=True):
        std = statistics.stdev(values) if len(values) > 1 else float("nan")
        lines.append(
            f"| {'on' if g else 'off'} | {'on' if lo else 'off'} | {'on' if d else 'off'} | {len(values)} | "
            f"{', '.join(f'{v:.3f}' for v in values)} | {statistics.mean(values):.3f} ± {std:.3f} | "
            f"{min(values):.3f}–{max(values):.3f} |"
        )
    return "\n".join(lines)


def split_drive_arg(items: list[Path]) -> tuple[Path, list[Path]]:
    """Provided: --drive DRIVE_DIR PREP_DIR [PREP_DIR ...] -> (drive_dir, prep_dirs)."""
    if len(items) < 2:
        raise SystemExit("--drive needs a drive directory and at least one prep directory")
    return items[0], items[1:]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--build-dir", type=Path, default=Path("build"))
    parser.add_argument("--out", type=Path, default=Path("outputs/m6"))
    parser.add_argument("--jobs", type=int, default=1, help="pipeline runs in parallel (each uses about one core)")
    parser.add_argument(
        "--drive",
        nargs="+",
        type=Path,
        action="append",
        metavar="PATH",
        required=True,
        help="DRIVE_DIR PREP_DIR [PREP_DIR ...]: a drive and one prep dir per prepare seed",
    )
    args = parser.parse_args()
    drives = [split_drive_arg(items) for items in args.drive]
    from slampipe.evaluation import evaluate

    def name(combo, seed_index=0):
        base = "_".join(f"{k}{int(v)}" for k, v in zip(VARIANTS, combo, strict=True))
        return base if seed_index == 0 else f"{base}_prep{seed_index}"

    for drive, preps in drives:
        results, absolute = {}, {}
        seed_rmse = {}, {}  # aligned, unaligned: combo -> [rmse per prep dir]
        runs = [
            (combo, i, prep)
            for combo in itertools.product([True, False], repeat=3)
            for i, prep in enumerate(preps if combo[0] else preps[:1])
        ]
        tasks = [(drive, p, args.out / drive.name / name(c, i), variant_flags(*c)) for c, i, p in runs]
        outs = run_many(args.build_dir, tasks, args.jobs)
        for (combo, i, prep), out in zip(runs, outs, strict=True):
            aligned = evaluate(out / "optimized.tum", prep / "gt.tum")
            unaligned = evaluate(out / "optimized.tum", prep / "gt.tum", align=False)
            if i == 0:
                results[combo], absolute[combo] = aligned, unaligned
            if combo[0]:
                seed_rmse[0].setdefault(combo, []).append(aligned["ate"]["rmse"])
                seed_rmse[1].setdefault(combo, []).append(unaligned["ate"]["rmse"])
        text = (
            f"### ATE after SE(3) alignment (first prep dir)\n{summarize_ablation(results)}\n\n"
            f"### ATE without alignment (absolute ENU frame, first prep dir)\n{summarize_ablation(absolute)}\n\n"
            f"### GNSS on, across {len(preps)} prepare seed(s), aligned\n{summarize_seeds(seed_rmse[0])}\n\n"
            f"### GNSS on, across {len(preps)} prepare seed(s), unaligned\n{summarize_seeds(seed_rmse[1])}"
        )
        (args.out / drive.name / "ablation.md").write_text(text + "\n")
        print(f"## {drive.name}\n{text}\n")


if __name__ == "__main__":
    main()
