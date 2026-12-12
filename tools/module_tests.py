"""Runs the visible tests of one or all modules and reports pass/fail per module.

    python tools/module_tests.py [--tier basic|deep|all] [--build-dir build] [--expect pass|fail] [--no-build]
                                 [m1 m2 ...]

--tier basic   (default) the basic tier: pytest tests not marked `deep`, ctest tests labelled m<N>.
--tier deep    the deep dive only: pytest tests marked `deep`, ctest tests labelled m<N>-deep. Modules without
               deep-dive tests are skipped.
--tier all     both tiers.

--expect fail  asserts that every selected module's tests FAIL (untouched starter code).
--expect pass  asserts that every selected module's tests PASS (solutions overlaid).
A module's tests are its pytest files in modules/<module>/tests plus its ctest tests (labels above).
The C++ build directory is rebuilt first (cmake --build) if it has been configured, unless --no-build
(use it when the build directory is shared or already up to date).
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def module_dirs(selected: list[str]) -> list[Path]:
    dirs = sorted(p for p in (REPO / "modules").glob("m[0-9]*_*") if p.is_dir())
    if selected:
        dirs = [d for d in dirs if d.name.split("_")[0] in selected]
    return dirs


def has_deep_py(tests: Path) -> bool:
    return any("pytest.mark.deep" in f.read_text(encoding="utf-8") for f in tests.glob("test_*.py"))


def has_deep_cpp(tests: Path, label: str) -> bool:
    cmake = tests / "CMakeLists.txt"
    return cmake.exists() and f"LABELS {label}-deep" in cmake.read_text(encoding="utf-8")


def has_deep(module: Path) -> bool:
    tests = module / "tests"
    return has_deep_py(tests) or has_deep_cpp(tests, module.name.split("_")[0])


def run_module(module: Path, build_dir: Path, tier: str) -> bool:
    label = module.name.split("_")[0]
    ok = True
    ran = False
    tests = module / "tests"
    # pytest: the `deep` marker selects the tier. Exit code 5 means the tier selected no test in this module.
    run_py = any(tests.glob("test_*.py")) and (tier != "deep" or has_deep_py(tests))
    if run_py:
        marker = {"basic": ["-m", "not deep"], "deep": ["-m", "deep"], "all": []}[tier]
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", *marker, str(tests)], cwd=REPO)
        if r.returncode != 5:
            ran = True
            ok &= r.returncode == 0
    # ctest: basic tests are labelled m<N>, deep-dive tests m<N>-deep.
    run_cpp = (tests / "CMakeLists.txt").exists() and (tier != "deep" or has_deep_cpp(tests, label))
    if run_cpp:
        ran = True
        regex = {"basic": f"^{label}$", "deep": f"^{label}-deep$", "all": f"^{label}(-deep)?$"}[tier]
        r = subprocess.run(
            ["ctest", "--test-dir", str(build_dir), "-L", regex, "--output-on-failure", "--no-tests=error"], cwd=REPO
        )
        ok &= r.returncode == 0
    if not ran:
        print(f"{module.name}: no tests found")
        return False
    return ok


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--build-dir", type=Path, default=Path(os.environ.get("SLAM_BUILD_DIR", REPO / "build")))
    parser.add_argument("--tier", choices=["basic", "deep", "all"], default="basic")
    parser.add_argument("--expect", choices=["pass", "fail"])
    parser.add_argument("--no-build", action="store_true", help="do not run cmake --build first")
    parser.add_argument("modules", nargs="*")
    args = parser.parse_args()
    os.environ["SLAM_BUILD_DIR"] = str(args.build_dir.resolve())

    # Rebuild first, so the C++ tests never run stale binaries after you edit a source file (no-op when up to date).
    if not args.no_build and (args.build_dir / "CMakeCache.txt").is_file():
        if subprocess.run(["cmake", "--build", str(args.build_dir)], cwd=REPO).returncode != 0:
            print(f"ERROR: `cmake --build {args.build_dir}` failed: fix the compile errors above first")
            return 1

    modules = module_dirs(args.modules)
    if args.tier == "deep":
        for m in (m for m in modules if not has_deep(m)):
            print(f"{m.name}: no deep-dive tests, skipped")
        modules = [m for m in modules if has_deep(m)]
    results = {m.name: run_module(m, args.build_dir.resolve(), args.tier) for m in modules}
    print(f"\n=== module test summary ({args.tier} tier) ===")
    for name, passed in results.items():
        print(f"{name:32s} {'PASS' if passed else 'FAIL'}")
    if args.expect == "pass":
        return 0 if all(results.values()) else 1
    if args.expect == "fail":
        unexpected = [n for n, p in results.items() if p]
        for n in unexpected:
            print(f"ERROR: {n} tests pass on untouched starter code")
        return 1 if unexpected else 0
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
