# Module 7 — Self-check answers

Answers and pointers only. If you missed one, read the pointer, not just the answer.

## Self-check 1 — Readiness
**M7-R01.** A first step lists them and outputs JSON; `withParam` fans out over it (`withItems` is a literal list). A hard-coded list goes stale and needs a template edit per dataset. See: argo_loops — whole page
**M7-R02.** Each step runs in its own container with its own filesystem. Hand it over as an output artifact (stored in the artifact repository and passed as an input artifact to B) or through a volume both steps mount. See: argo_artifacts — whole page
**M7-R03.** The tag can move to a different image, so the same workflow runs different code. See: missing_semester — lecture 8 "Metaprogramming" (dependency management)
**M7-R04.** It is a medium or large test: slow, resource-heavy, more prone to flakiness. Run small unit tests on every commit and the full run as a separate job. See: swe_book_testing — Ch. 11, "Test Size"
**M7-R05.** Thread order, unseeded randomness, floating-point reduction order, unordered containers. Run single-threaded with fixed seeds, re-enable one at a time, diff outputs. See: swe_book_testing — Ch. 11 (flakiness)
**M7-R06.** Versioning large binary data with pointers and caches, tied to code commits. See: dvc_docs — Get Started
**M7-R07.** It passes and fails without code changes; people learn to ignore it. See: google_testing_blog — "Flaky Tests at Google and How We Mitigate Them"
**M7-R08.** Offline: schema and template/parameter references. Only on the cluster: images, pull secrets, PVCs, RBAC, resources. CI lints every PR; a real run is a separate, rarer check. See: argo_lint — options

## Self-check 2 — Apply
**M7-A01.** Depends on your measurement (peak RSS and CPU time of one run). See: k8s_resources — "Requests and limits"
**M7-A02.** Depends on your runs; tolerance (relative to the baseline) above the observed spread. See: swe_book_testing — Ch. 14 "Larger Testing"
**M7-A03.** Depends on your cluster; limits are parallelism, node resources and shared storage. See: argo_loops — whole page
**M7-A04.** Depends on your PR. See: cpp_core_guidelines — sections used in review
**M7-A05.** A reviewed PR that changes `baseline.json` with evidence and an explanation. See: swe_book_testing — Ch. 14 "Larger Testing"
