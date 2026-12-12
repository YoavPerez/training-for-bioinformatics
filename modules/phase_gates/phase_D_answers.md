# Phase gate D — answers

**PD-01.** Dependency and base-image versions (a numpy or Eigen update changes defaults or floating-point results); configs and flags passed at run time; the data version and `prepare` options; random seeds. See: missing_semester — lecture 8 "Metaprogramming"
**PD-02.** Workflow parallelism, cluster capacity, pending pods, shared storage throughput. See: argo_loops — whole page
**PD-03.** Each pod emits an output artifact (or writes a per-sequence path); the summary takes them as inputs. One shared path: pods overwrite each other. See: argo_artifacts — whole page
**PD-04.** A flaky/non-deterministic pipeline or tolerance too tight; a changed base image or data. See: google_testing_blog — "Flaky Tests at Google and How We Mitigate Them"
**PD-05.** From the measured run-to-run (or seed-to-seed) spread, set above it but below meaningful regressions. See: swe_book_testing — Ch. 11 (test sizes and flakiness)
**PD-06.** A still-"correct" change (default, threshold, order) passes unit tests but shifts end-to-end quality. Bisect commits with the benchmark, then unit-test the cause. See: swe_book_testing — Ch. 11 "Testing Overview"
**PD-07.** Only that it helped on 0027 under those settings; drives are the unit of replication, so a general claim needs more drives and an explanation of why 0018 differs. See: statistics_done_wrong — "Pseudoreplication: choose your data wisely"
**PD-08.** It predicts an outcome that an experiment could contradict, e.g. "drift increases monotonically above 1 m voxels". See: spj_great_paper — "Identify your key idea"
**PD-09.** Inconclusive: the data are compatible with no effect or a negative one. See: statistics_done_wrong — "Statistical power and underpowered statistics"
**PD-10.** Give the baseline the same tuning budget (same sweep, same data split), and report both tuned on data not used for tuning. See: sandve_reproducible — Rules 1, 3, 4 and 6
**PD-11.** It was set before results, so it resists chasing what looks good midway. Useful cuts name concrete things you will not do; log the side effect as future work. See: spj_great_paper — "Nail your contributions"
**PD-12.** Drive id ↔ sample/accession id; seed ↔ random seeds of simulation/subsampling steps; commit ↔ pipeline version. See: sandve_reproducible — Rules 1 and 6
