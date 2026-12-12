# Phase gate D — Production & research (modules 7–8)

Closed-book, 45 minutes. Score yourself with `phase_D_answers.md`. The questions ask you to *use* the ideas (predict, derive, diagnose, explain a result), not to recall the resources. Answer in your own words, with a sketch or an equation where it helps.

**PD-01.** A year from now you must reproduce a pipeline run exactly. A colleague says the commit hash is enough. Name three things it does not pin, each with an example of how it could change the result.

**PD-02.** Your Argo fan-out over 30 sequences finishes in the same time as over 3. What do you look at?

**PD-03.** Your summary step must collect `metrics.json` from 30 parallel `run-one` pods. Sketch how the files reach it, and say what goes wrong if every pod writes to the same path on a shared volume.

**PD-04.** A regression gate failed on a PR that only changed documentation. Name two possible causes.

**PD-05.** How do you choose the tolerance of a regression gate?

**PD-06.** After a refactor all unit tests pass, but the nightly benchmark shows ATE 20 % worse. How is that possible? What does each kind of test catch that the other cannot, and how would you find the change responsible?

**PD-07.** Your mini-project shows a clear gain on drive 0027 and none on 0018. What can you claim, and what would you need before claiming the method helps in general?

**PD-08.** What makes a hypothesis falsifiable? Give one for "voxel size vs drift".

**PD-09.** Your effect is 3 % with a CI of ±5 %. What is the correct conclusion?

**PD-10.** A reviewer asks: "Is your method better, or did you just tune it more than the baseline?" Which experiment answers that?

**PD-11.** Halfway through your mini-project you find a promising side effect worth a week of work. How does the scope cut in your plan help you decide, and what makes a scope cut useful rather than decorative?

**PD-12.** Bridge: experiment tracking in this program and in a bioinformatics pipeline (e.g. a variant-calling workflow): what are the equivalents of the drive id, the `prepare` seed and the commit hash?
