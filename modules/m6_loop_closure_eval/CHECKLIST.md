# Module 6 — Checklist

## Basic
- [ ] Self-check 1 (Readiness) done — score: ___ / 9 (questions not marked *deep dive*)
- [ ] Scan Context and `verifyLoop` complete; `ctest --test-dir build -L '^m6$'` passes locally
- [ ] `addLoop` with a kernel and `kLoopKernelWidth` chosen by experiment; false-loop evidence in the PR
- [ ] `rpe_errors` in `evaluation.py` complete
- [ ] Loops detected on a drive with revisits; plot of accepted and rejected loops (`loops.csv`) and ATE with/without `--loops` in the PR
- [ ] Predictions written before the ablation; first ablation on 0027 (GNSS, loops, deskew on/off) with CIs
- [ ] GNSS rows repeated over 3 `prepare` seeds; spread across seeds reported next to the CIs
- [ ] Every result tied to commit, flags, drive and `prepare` seed
- [ ] `python tools/module_tests.py m6` passes
- [ ] C++ focus: failure paths classified (optional / exception / assert) in the PR
- [ ] Self-check 2 (Apply) done — score: ___ / 5
- [ ] "Explain to your mentor" prompts prepared
- [ ] Glossary updated
- [ ] PR(s) opened and review requested
- [ ] Time actually spent on the basic tier: ___ working days, against the README estimate. Log the real number even if it is far off: it corrects the estimate for the next cohort.

## Deep dive (optional)
- [ ] Full ablation on ≥ 2 drives, GNSS rows over ≥ 5 seeds; sweep assumption checked
- [ ] Map figure: odometry vs optimized poses near a loop closure, plus one number per map that shows the change
- [ ] Deep-dive self-check questions answered (M6-R10, R11, R12)
- [ ] Time spent on the deep dive: ___ working days
