# SLAM, LiDAR & Navigation Onboarding Program

> **`solutions` branch.** This branch is the program with every module's reference solution filled in (pipeline code, starters, an example `CONVENTIONS.md`, design doc and mini-project report). Trainees work on `main`; use this branch to compare after you have made your own attempt. With the solutions, `python tools/module_tests.py --tier all` passes for every module.

A self-serve onboarding program for researchers joining the SLAM / 3D LiDAR / GNSS-IMU fusion / mapping team. It is written for people coming from bioinformatics: strong in statistics, data analysis and scientific programming, new to robotics, geometry, computer vision and deep learning. [`GLOSSARY.md`](GLOSSARY.md) starts with a map from bioinformatics terms you know to the SLAM terms you will meet. It is planned for **half time (about 2.5 days a week)**: the **basic tier** takes about 41 working days, roughly 16.5 weeks, so it fits in 4 months with no shortcuts, research mini-project included. The optional **deep dives** add about 48 more working days, and you choose which ones to take. Each module also has an optional **deep dive** that takes it further. Over modules 0–8 (plus 0b, 4b and 6b) you build **one LiDAR-inertial-GNSS mapping pipeline** in `pipeline/`, and each module adds one layer to it: classical geometry and estimation first, then camera vision, then your first trained neural network. An optional applied project follows.

All teaching is done by external, free resources. This repository gives you the assignments, starter code, tests, self-check quizzes and review checklists. Your mentor answers questions and reviews your work.

## Program map

The program has four **phases**. Each phase ends with a cumulative phase-gate self-check (`modules/phase_gates/`) and a short demo to your mentor. If you already know the material of phase A, B or C, take its **skip test** before the phase: modules you pass can be fast-tracked (rules in [`modules/phase_gates/README.md`](modules/phase_gates/README.md#skip-tests)).

| Phase | Module | Folder | Basic (working days) | Deep dive (working days) |
|---|---|---|---|---|
| **A. Foundations** | 0. Diagnostic and team conventions | [`modules/m0_conventions`](modules/m0_conventions/) | 1.5 | 1 (reading) |
|  | 0b. C++ foundations | [`modules/m0b_cpp_foundations`](modules/m0b_cpp_foundations/) | 3 | 3.5 |
|  | 1. 3D geometry, frames, geodesy | [`modules/m1_geometry`](modules/m1_geometry/) | 3.5 | 3 |
|  | *Phase gate A* | [`modules/phase_gates/phase_A.md`](modules/phase_gates/phase_A.md) |  |  |
| **B. Estimation & sensors** | 2. State estimation fundamentals | [`modules/m2_estimation`](modules/m2_estimation/) | 5 | 5 |
|  | 3. Sensors in depth | [`modules/m3_sensors`](modules/m3_sensors/) | 2.5 | 3 |
|  | *Phase gate B* | [`modules/phase_gates/phase_B.md`](modules/phase_gates/phase_B.md) |  |  |
| **C. Mapping core** | 4. Point clouds and registration (mid-program checkpoint) | [`modules/m4_registration`](modules/m4_registration/) | 3 | 3 |
|  | 4b. Camera geometry and visual odometry | [`modules/m4b_vision`](modules/m4b_vision/) | 3 | 6 |
|  | 5. Odometry to SLAM with factor graphs | [`modules/m5_factor_graphs`](modules/m5_factor_graphs/) | 6 (design-doc review included) | 4.5 |
|  | 6. Loop closure, maps, evaluation | [`modules/m6_loop_closure_eval`](modules/m6_loop_closure_eval/) | 3.5 (plus unattended compute) | 5 |
|  | 6b. Learned place recognition (PyTorch) | [`modules/m6b_learned_perception`](modules/m6b_learned_perception/) | 3.5 | 4 |
|  | *Phase gate C* | [`modules/phase_gates/phase_C.md`](modules/phase_gates/phase_C.md) |  |  |
| **D. Production & research** | 7. Productionizing the pipeline | [`modules/m7_production`](modules/m7_production/) | 3 (the production PR may run in parallel into module 8) | 2.5 |
|  | 8. Research skills mini-project | [`modules/m8_research_mini_project`](modules/m8_research_mini_project/) | 3 | 8 (a longer study) |
|  | *Phase gate D* | [`modules/phase_gates/phase_D.md`](modules/phase_gates/phase_D.md) |  |  |
| | **Total** (phase gates and demos add about 1 day) | | **≈ 41.5 days ≈ 16.5 weeks at half time** | ≈ 48.5 days, if you take them all |
| After training | Applied fusion project (tracks A/B/C) | [`applied_project/`](applied_project/) | open | |

**Basic tier and deep dive.** Every trainee does the **basic tier** of every module, in full: its readings, assignments, tests, self-check questions and review. It is sized to fit 4 months at half time without skip tests or dropped items, and every pipeline layer a later module calls is in it. Each module's **deep dive** is optional: more reading, more experiments, and sometimes more code (with its own tests, `--tier deep`). Do deep dives after the basic program, or inline when you are ahead; your mentor helps you pick the ones that fit your applied-project track. **Deep dives are independent of each other:** each needs only the basic tier (its first line, *Needs:*, says which), so you can take any of them, in any order. Self-check and phase-gate questions marked *(deep dive)* belong to the deep dive.

Efforts are in working days and are estimates, not deadlines. Log the time you actually spent at the end of each module's `CHECKLIST.md`; the first cohorts' numbers will replace these estimates. Do the modules in order, because each one builds on the last.

## About ROS
This program does not use ROS, and none of it requires ROS knowledge. The pipeline is plain C++/Python. Frames, transforms and conventions are taught from first principles. A dedicated ROS 2 module for the whole team is planned for later.

## How every module is organised

C++ runs through the whole program: module 0b builds the foundations, and modules 1–7 and 4b each have a **C++ focus** task (testing, class design, generic code, performance, API design, error handling, tooling, a lean projection loop) reviewed with the rest of the module. Module 6b, the deep-learning module, has a PyTorch focus task instead (reproducible training).

Every module has the same five segments, so you always know where you are:

| # | Segment | What you do | Where |
|---|---|---|---|
| 1 | **Learn** | Study the linked resources at the given chapter, lecture or timestamp. | `README.md` → *Basic reading* (then *Deep-dive reading*) |
| 2 | **Self-check 1: Readiness** | Answer the concept questions *before* coding, then grade yourself. | `quiz/self_check.md` |
| 3 | **Build** | Complete the `TODO`s in `pipeline/` and in the module's `starter/` until the tests pass. Experiments start with a *Predict first* prompt. | `README.md` → *Basic* (then *Deep dive*), `starter/`, `tests/` |
| 4 | **Self-check 2: Apply** | Answer questions about *your own* results and plots. Prepare the "explain to your mentor" prompts. | `quiz/self_check.md` |
| 5 | **Review** | Tick `CHECKLIST.md`, open a PR and request mentor review. | `CHECKLIST.md` |

### Predict first

Most experiments in the Build segment start with a *Predict first* prompt: before you run it, write down in the PR what you expect (a number, a shape, a ranking) and why. Do not edit the prediction afterwards. Then compare it with the result and explain the difference. A wrong prediction you can explain is worth more than a right guess. Your mentor reads the predictions at review.

### Using the self-check quizzes

- Answer every question in writing (in your PR description or a personal notes file) **before** opening `quiz/self_check_answers.md`.
- The answers file gives only the answer and a pointer to where to read (`See: <resource id> — <section>`). Resource ids are listed in [`resources/links.yaml`](resources/links.yaml).
- Score yourself with the table at the top of each quiz, and log the score in `CHECKLIST.md`. The scores are for you and your mentor to adjust pace. They are not a grade.
- "Explain to your mentor" prompts have no answer key. Discuss them at review.

## Your first day

1. Create your own repository from this template ("Use this template" on GitHub), clone it, and add your mentor as a reviewer. If you protect `main`, make only `image`, `lint` and `smoke` required status checks: the module jobs stay red until you finish each module.
2. Follow **Getting started** below until the pipeline builds and the smoke tests pass.
3. Open [`modules/m0_conventions/README.md`](modules/m0_conventions/README.md) and take the diagnostic quiz (90 minutes, closed book). Hand it to your mentor. If a section of it was easy for you, ask your mentor whether to take the matching skip test before that phase.
4. Push once and look at CI: `lint` and `smoke` are green, and the twelve `module mN` jobs are red. That is expected; each module's job turns green as you complete its basic tier. Each job also has a *deep dive (optional)* step that never turns the job red.

## Getting started

1. Read [`CONVENTIONS.md`](CONVENTIONS.md). You will complete it with your mentor in module 0.
2. Open the repo in the dev container (VS Code: *Reopen in Container*); it installs `slampipe` and fetches the sample for you. Or build and enter the image yourself:
   ```bash
   docker build -t slam-onboarding-dev -f infra/docker/Dockerfile .
   docker run --rm -it --cap-add=SYS_PTRACE --security-opt seccomp=unconfined \
       -v "$PWD":/workspace -w /workspace slam-onboarding-dev bash
   pip install -e .          # inside the container, once per new container
   ```
   (The two options let gdb and the module 0b sanitizer tests work. If the build stalls on downloads, see module 0, "Where to look if stuck".) All later commands run inside the container.
3. Fetch the CI sample data: `python data/download.py --sample` (the dev container already did this). For the full KITTI raw drives, see [`data/README.md`](data/README.md) and the license notice there.
4. Build and test the pipeline:
   ```bash
   infra/ci/build.sh . build            # cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release && cmake --build build
   ctest --test-dir build -L '^smoke$'
   pytest pipeline/python/tests
   ```
   Configure from the repository root (not `pipeline/`): the root `CMakeLists.txt` sets up the dependencies and the module tests.
   Module tests (plain `ctest --test-dir build` or `pytest`) **fail on purpose** on untouched starter code. Making them pass is the assignment.
   Run one module's acceptance tests (pytest + `ctest -L '^mN$'`) with `python tools/module_tests.py m1`, and its deep-dive tests, where it has any, with `python tools/module_tests.py --tier deep m1`.
5. Start with [`modules/m0_conventions/README.md`](modules/m0_conventions/README.md).

## Working agreements

- **Stuck protocol:** time-box a blocker to about 2 hours, write down what you tried, then ask your mentor.
- **Every assignment is a PR** and is reviewed like production code. Keep PRs small.
- **Paper club:** use [`templates/paper_summary.md`](templates/paper_summary.md) from module 2 on.
- **Reproducibility:** every reported number is tied to a commit, a config and a dataset version.
- **Shared glossary:** add terms you had to look up to `GLOSSARY.md`. Gaps in it show what isn't landing.

## Repository layout

```
CONVENTIONS.md       frames, quaternions, units, time (completed in module 0)
GLOSSARY.md          trainee-maintained glossary
resources/links.yaml every external resource, verified
templates/           paper summary, design doc, tech report, rubric
infra/               Docker image, Argo workflow templates, CI scripts
data/                dataset download scripts and CI sample subset
pipeline/            your growing C++/Python library (starter code with TODOs)
modules/             one folder per module + phase-gate self-checks
tools/               repo tooling (quiz linter, test runners)
applied_project/     post-training project tracks
```
