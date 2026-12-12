# Module 7 — Self-check

Answer every question in writing **before** opening the answers file. The questions ask you to *use* the ideas (predict, derive, diagnose, explain a result), not to recall the resources. Answer in your own words, with a sketch or an equation where it helps. Then score yourself:

| Score (per section) | What to do |
|---|---|
| ≥ 80 % | Proceed. |
| 50–79 % | Revisit the pointers listed for the questions you missed, then re-answer them. |
| < 50 % | Revisit the pointers and talk to your mentor before moving on. |

## Self-check 1 — Readiness

**M7-R01.** Your workflow must run over a list of sequences that is only known at run time (e.g. every prepared folder on the volume). How does the fan-out get that list, and why should it not be written into the template?

**M7-R02.** Step A of your workflow writes `metrics.json` in its pod; step B, in another pod, needs the file. Why can't B just read the path A wrote to, and what are two ways to hand the file over?

**M7-R03.** Why should a container image never be referenced as `:latest` in a reproducible pipeline?

**M7-R04.** Your full-pipeline test on the sample takes 6 minutes, reads files and starts threads. Why should it not run in the same job as the unit tests, and what runs on every commit instead?

**M7-R05.** The same commit, drive and flags give ATE 1.21 m in one run and 1.24 m in the next. Where in a SLAM pipeline can that come from, and how would you find out which source it is?

**M7-R06.** *(deep dive)* What problem does a data-versioning tool solve that git alone does not?

**M7-R07.** What makes a test "flaky", and why is a flaky regression gate worse than none?

**M7-R08.** What can you check about a workflow without a cluster (e.g. `argo lint --offline`), and what can only fail on the cluster? How does that shape what your CI runs?

## Self-check 2 — Apply

**M7-A01.** What resource requests did you choose for `run-one`, and from which measurement?

**M7-A02.** What tolerance did you set for the gate, and what run-to-run spread justified it?

**M7-A03.** How long did your workflow take for N sequences, and what limited the parallel speed-up?

**M7-A04.** What did your production PR change, and what did the reviewer ask you to change?

**M7-A05.** If the baseline must be updated after a genuine improvement, what process do you follow?

## Explain to your mentor
- Walk through the life of one evaluation number: from the commit and the `prepare` options to the CI gate and the Argo summary.
- Explain what would happen to your gate if someone changed the GNSS simulation seed in `prepare`.
