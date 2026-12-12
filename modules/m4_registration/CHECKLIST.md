# Module 4 — Checklist

## Basic
- [ ] Self-check 1 (Readiness) done — score: ___ / 9 (questions not marked *deep dive*)
- [ ] `icp.cpp` complete (incl. Huber kernel); `ctest --test-dir build -L '^m4$'` passes locally
- [ ] `benchmark.py` complete; 50 consecutive pairs of drive 0027 (frames stated), same voxel size for all methods; predictions written before running
- [ ] Error distributions and runtime table per method in the PR
- [ ] Convergence-basin plot in the PR
- [ ] `python tools/module_tests.py m4` passes
- [ ] C++ focus: no allocations in the ICP inner loop (buffers reused, large objects by reference)
- [ ] Self-check 2 (Apply) done — score: ___ / 4
- [ ] "Explain to your mentor" prompts prepared
- [ ] Mid-program checkpoint scheduled with your mentor
- [ ] Glossary updated
- [ ] PR(s) opened and review requested
- [ ] Time actually spent on the basic tier: ___ working days, against the README estimate. Log the real number even if it is far off: it corrects the estimate for the next cohort.

## Deep dive (optional)
- [ ] Profile (flame graph) before/after; one optimization with repeated measurements; M4-R08 and M4-A03 answered
- [ ] C++ focus: the profile shows that allocation is not a hotspot
- [ ] Time spent on the deep dive: ___ working days
