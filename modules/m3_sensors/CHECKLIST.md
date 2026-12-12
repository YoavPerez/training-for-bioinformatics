# Module 3 — Checklist

## Basic
- [ ] Self-check 1 (Readiness) done — score: ___ / 11
- [ ] `allan.py` complete; Allan plots per axis with fitted lines
- [ ] Static recording used (length ___ h, rate ___ Hz) — or `--simulate` clearly labelled as a method check
- [ ] Noise parameter table vs datasheet (team IMU) or the MILUV authors' results in the PR
- [ ] `deskew.cpp` complete; `ctest --test-dir build -L '^m3$'` passes locally
- [ ] Before/after deskew figure in the PR
- [ ] Time-offset plot and write-up with a hand estimate and a tolerable-offset number (0.05 m RMS budget)
- [ ] `python tools/module_tests.py m3` passes
- [ ] C++ focus: `poseAt` is O(log n)
- [ ] Self-check 2 (Apply) done — score: ___ / 6 (questions not marked *deep dive*)
- [ ] "Explain to your mentor" prompts prepared
- [ ] Glossary updated
- [ ] PR(s) opened and review requested
- [ ] Time actually spent on the basic tier: ___ working days, against the README estimate. Log the real number even if it is far off: it corrects the estimate for the next cohort.

## Deep dive (optional)
- [ ] GNSS-error table (default, noise ×3, bias RW ×10) with prediction and explanation; M3-A07 answered
- [ ] Deskew on a real turning segment of a full drive
- [ ] C++ focus: module tests run clean under ASan/UBSan
- [ ] Time spent on the deep dive: ___ working days
