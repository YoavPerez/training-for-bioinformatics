# Phase gates

A cumulative self-check at the end of each phase. Take it closed-book, time-boxed to 45 minutes (55 for phase C), then grade yourself with the answers file and bring the score to the phase demo with your mentor. Questions marked *(deep dive)* cover deep-dive material: answer them if you did that deep dive, and leave them out of the score otherwise.

| Gate | After | Questions | Answers |
|---|---|---|---|
| A — Foundations | modules 0, 0b, 1 | [`phase_A.md`](phase_A.md) | [`phase_A_answers.md`](phase_A_answers.md) |
| B — Estimation & sensors | modules 2–3 | [`phase_B.md`](phase_B.md) | [`phase_B_answers.md`](phase_B_answers.md) |
| C — Mapping core | modules 4, 4b, 5, 6, 6b | [`phase_C.md`](phase_C.md) | [`phase_C_answers.md`](phase_C_answers.md) |
| D — Production & research | modules 7–8 | [`phase_D.md`](phase_D.md) | [`phase_D_answers.md`](phase_D_answers.md) |

| Score | What to do |
|---|---|
| ≥ 80 % | Move on to the next phase. |
| 60–79 % | Revisit the pointers of the missed questions; discuss them at the phase demo. |
| < 60 % | Plan a catch-up with your mentor before starting the next phase. |

## Skip tests

A skip test lets you fast-track the modules of a phase you already know. Take it **before** the phase, not after. It is closed-book and time-boxed, and is scored **per module section**. Skip tests are an optional accelerator: the basic tier fits the program's time budget without them.

| Skip test | Take it before | Sections | Time | Answers |
|---|---|---|---|---|
| A | module 0b (after module 0) | 0b, 1 | 60 min | [`skip_A_answers.md`](skip_A_answers.md) |
| B | module 2 | 2, 3 | 60 min | [`skip_B_answers.md`](skip_B_answers.md) |
| C | module 4 | 4, 4b, 5, 6, 6b | 85 min | [`skip_C_answers.md`](skip_C_answers.md) |

Questions: [`skip_A.md`](skip_A.md), [`skip_B.md`](skip_B.md), [`skip_C.md`](skip_C.md).

Phases 0 and D have no skip test: module 0 sets up your environment and conventions, module 7's deliverables are exit criteria, and module 8 is the capstone. If you already know Argo or CI, tell your mentor; you can skim module 7's Learn segment.

**Rules.**
1. Score each module section on its own, leaving out questions marked *(deep dive)* (they cover deep-dive material and are for practice only). A section at **≥ 80 %** makes that module a candidate for the fast track; below that, do the module normally.
2. Your mentor confirms with a 15-minute talk through that module's "Explain to your mentor" prompts. Mentor and trainee decide together; the score alone does not skip anything.
3. A fast-tracked module skips the Learn segment and Self-check 1. You **still build its pipeline layer**, because later modules call your code, and you still do the minimum below. Everything else in the module is optional. Self-check 2 and the review stay.
4. The phase gate at the end of the phase is still taken by everyone, with the same score rules as above. If you miss questions on a fast-tracked module's topics, do that module's Learn segment for those topics before the next phase.

| Module | Fast-track minimum (on top of `python tools/module_tests.py mN` passing) |
|---|---|
| 0b | Bug-hunt notes (prediction, bug, tool, fix) |
| 1 | World-frame scan plot with the broken-calibration comparison |
| 2 | Outage plots and the one-page note |
| 3 | Allan noise table on the static recording; tolerable time-offset number |
| 4 | Benchmark report (needed for the mid-program checkpoint); the C++ focus task |
| 4b | LiDAR overlays (incl. the broken ones) and the VO error plots on one full drive |
| 5 | Everything except the Learn segment: the design-doc review and the comparison are not optional |
| 6 | Everything except the Learn segment: the false-loop experiment and the first ablation are not optional |
| 6b | Leaky vs drive-split results and the main result with 3 seeds; the reproduced checkpoint |
