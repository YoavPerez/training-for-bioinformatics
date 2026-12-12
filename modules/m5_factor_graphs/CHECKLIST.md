# Module 5 — Checklist

## Basic
- [ ] Self-check 1 (Readiness) done — score: ___ / 8 (questions not marked *deep dive*)
- [ ] `design_doc.md` written, reviewed and set to **Status: approved** before back-end code
- [ ] `lidar_odometry.cpp` complete; `ctest --test-dir build -L '^m5$'` passes locally
- [ ] `graph_builder.cpp` (odometry, GNSS, IMU, optimize) complete
- [ ] `ate_errors` and `bootstrap_ci` in `evaluation.py` complete
- [ ] Odometry sigmas, keyframe policy and any change to `run_pipeline.cpp` match the design doc and are listed in the PR
- [ ] Pipeline run on the sample and one full drive; `prepare` options and seed recorded
- [ ] Comparison table (with CIs), trajectory plots and the predicted ranking in the PR
- [ ] `python tools/module_tests.py m5` passes
- [ ] C++ focus: pimpl explained in the PR; no owning raw pointers
- [ ] Self-check 2 (Apply) done — score: ___ / 5
- [ ] "Explain to your mentor" prompts prepared
- [ ] Glossary updated
- [ ] PRs opened and review requested
- [ ] Time actually spent on the basic tier: ___ working days, against the README estimate. Log the real number even if it is far off: it corrects the estimate for the next cohort.

## Deep dive (optional)
- [ ] Pipeline and comparison on a second full drive, with a prediction
- [ ] Fixed-lag note; M5-R09 and M5-R10 answered
- [ ] Time spent on the deep dive: ___ working days
