# Changelog

## Unreleased — curriculum review

- **Quizzes test knowledge, not memory.** 66 self-check, phase-gate and skip-test questions that asked for definitions, names, lists, memorized numbers or what an author says are now scenarios, derivations or interpretations of the trainee's own results (e.g. M2-R08 derives why NEES averages 3 and reads a value of 0.5; M3-R04 diagnoses GNSS jumps between buildings); six diagnostic-quiz items too. Every quiz header says so, and `tools/check_quizzes.py` rejects recall phrasing ("stand for", "according to", "is called", "recommends"). The skip tests now contain basic-tier material only (SA-04, SC-07 and SC-08 replaced), so every fast-track section is scored on all its questions.
- **Basic tier and deep dive.** The program must fit **4 months at about 2.5 days a week, with no shortcuts**. Every module now has a mandatory *basic* tier (≈ 41 working days in total, including phase gates; efforts are in working days) and an optional *deep dive* that keeps the earlier full scope (≈ 48 working days if you take them all). **Deep dives are independent:** each starts with a *Needs:* line and needs only the basic tier, so trainees pick any of them in any order. To keep the basic estimates honest, module 2's 2-D ESKF and module 6b's `retrieve_top1`/`recall_at_1` are now provided code to read, module 0b's CMake exercise moved to its deep dive, and the module 8 basic study picks question 2, 4 or 7. READMEs are split into *Basic reading* / *Deep-dive reading* and *Basic* / *Deep dive* assignments, checklists into Basic and Deep dive sections with a time-spent line each, and self-check and phase-gate questions on deep-dive material are tagged *(deep dive)*. Deep-dive code has its own tests (pytest marker `deep`, ctest label `mN-deep`; so far m0b timed buffer and statistics, m4b two-view geometry, bundle adjustment and stereo): `python tools/module_tests.py --tier deep mN`. CI runs the basic tier per module and the deep dive as an optional step. `tools/check_quizzes.py` checks the README structure and that basic questions never point to deep-dive-only reading. Module 7 has a local fallback (kind/k3d, local DVC remote) when the team infrastructure is not ready.
- **New module 6b — Learned place recognition (PyTorch, CPU):** train a heading-invariant CNN on your Scan Context descriptors with the triplet loss and labels from the GNSS/INS trajectory; compare it with Scan Context on drive 0027 after training on drive 0018, over 3 seeds; reproduce a deliberately leaky random split; one ablation; a reproducible checkpoint (PyTorch focus). New provided app `scan_context_dump`, new `slampipe.learned`, CPU PyTorch in the dev image, `m6b` CI job. Phase gate C and skip test C cover it; mini-project question 10 builds on it. Program length was then about 13–16 weeks (see *Pacing* above).
- **Skip tests** for phases A, B and C (`modules/phase_gates/skip_?.md`), scored per module, with fast-track rules and a per-module minimum in `modules/phase_gates/README.md`. `tools/check_quizzes.py` checks them.
- **Predict first:** experiments ask for a written prediction before the run (README "Predict first"); the module 2 notebook has prediction cells plus noise-level and covariance experiments. Two module 4b TODOs no longer give away the formula.
- **Clearer deliverables:** fixed drive and outage windows (m2), a 0.05 m error budget and a new GNSS-error experiment (m3), a fixed benchmark setup (m4), two broken calibrations (m1, m4b), `report/plan.md` as the m8 entry point.
- **Coverage and order:** Euler angles (m1), EKF limits and observability (m2), extrinsic calibration (m3), the initial-guess problem (m4); readings added where a quiz pointed to material not yet assigned (m0, m1, m3, m5).
- **Quizzes:** trivia questions rewritten as big-picture ones (m0, m0b, m1, m2, m3, m4b, m6, m7, phase gates A, C, D).

## v1.0 — first cohort

**Program:** modules 0, 0b, 1, 2, 3, 4, 4b, 5, 6, 7, 8 (about 12–14 weeks including the mini-project; modules 1 and 5 re-estimated) in four phases with phase-gate self-checks,
then an optional applied project. One LiDAR–inertial–GNSS mapping pipeline in `pipeline/` grows module by module.

**Audience:** recent bioinformatics graduates. `GLOSSARY.md` opens with a "Coming from bioinformatics" table, and
each phase gate includes a bridge question.

**What each module contains:** linked free resources with precise pointers, self-check quizzes with answers and
pointers, starter code with TODOs, tests that fail until the module is done, a checklist, and a C++ focus task
(modules 1–7 and 4b).

**Data:** KITTI raw (CC BY-NC-SA 3.0, training and research only). `python data/download.py --sample` fetches the CI
sample (drive 2011_09_26_0002: LiDAR, OXTS, grayscale stereo pair); full drives with `--drive`, plus `--camera`
for images and `--extract-oxts` for 100 Hz OXTS. Module 3 can use a 16 h static IMU recording (MILUV, CC BY 4.0).

**Environment:** dev image `infra/docker/Dockerfile` (Ubuntu 24.04, GTSAM 4.3.0, Argo CLI 4.1.4, pinned Python
packages incl. OpenCV 4.12), VS Code dev container, GitHub Actions CI (lint, smoke, one job per module).

**Known limitations**
- KITTI is from 2011 (Velodyne HDL-64, OXTS RT3003); the GNSS in modules 5–6 is simulated from the OXTS solution.
- Not covered yet: localization in a prior map, extrinsic calibration, raw GNSS processing, tightly coupled
  LiDAR–inertial odometry, ROS (a separate team module is planned).
- The dev image needs about 10 GB; plan for about 60 GB more for datasets.

**Still in review ahead of the cohort:** modules 2 onwards are re-reviewed on a rolling schedule, one module ahead of
the first cohort. Fixes arrive as normal commits; pull from the template if your mentor asks you to.
