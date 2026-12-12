# Module 4b — Checklist

## Basic
- [ ] Self-check 1 (Readiness) done — score: ___ / 8 (questions not marked *deep dive*)
- [ ] `camera.cpp` complete; `ctest --test-dir build -L '^m4b$'` passes locally
- [ ] LiDAR overlays: three frames + two wrong calibrations, each with a prediction and a one-line observation
- [ ] `mono_vo.py` complete; error plots and trajectory on the sample and one full drive
- [ ] Worst VO steps named and inspected (inlier matches drawn)
- [ ] Camera frame axes added to `CONVENTIONS.md`
- [ ] `python tools/module_tests.py m4b` passes
- [ ] C++ focus: `projectCloud` copies nothing, reserves once, reuses `project`
- [ ] Self-check 2 (Apply) done — score: ___ / 5
- [ ] "Explain to your mentor" prompts prepared
- [ ] Glossary updated
- [ ] PR(s) opened and review requested
- [ ] Time actually spent on the basic tier: ___ working days, against the README estimate. Log the real number even if it is far off: it corrects the estimate for the next cohort.

## Deep dive (optional)
- [ ] `vision.py` complete (no OpenCV inside); compared with `cv2.findFundamentalMat` on real matches
- [ ] `two_view_ba.py` complete; before/after table on ≥ 5 pairs, incl. the worst VO step
- [ ] `stereo_depth.py` complete; depth error vs depth plot (≥ 4 frames) with your predicted curve and an explanation of its shape
- [ ] `python tools/module_tests.py --tier deep m4b` passes
- [ ] C++ focus: `project_lidar` runtime over 20 scans in the PR
- [ ] Deep-dive self-check questions answered (M4B-R04, R09, R11, A06, A07)
- [ ] Time spent on the deep dive: ___ working days
