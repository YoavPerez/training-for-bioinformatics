# Module 0b — Self-check answers

Answers and pointers only. If you missed one, read the pointer, not just the answer.

## Self-check 1 — Readiness
**M0B-R01.** The `FILE*` leaks: `fclose` is skipped. An RAII owner closes it in its destructor, and destructors of constructed locals run during stack unwinding. See: cpp_core_guidelines — "R: Resource management" (R.1)
**M0B-R02.** A: none (rule of zero; move-only via unique_ptr). B: rule of five, or wrap fd in an RAII type. None: fd leaks; destructor only: default copy duplicates fd, double close. See: cppref_rule_of_three — whole page
**M0B-R03.** No. `std::move` only casts, here to `const vector&&`; the move constructor needs a non-const rvalue, so the copy constructor runs: a silent copy. See: cppcon_move_semantics — whole talk
**M0B-R04.** Not copyable (copy is implicitly deleted), but movable. See: cppref_unique_ptr — class description
**M0B-R05.** optional for an expected "no value" outcome; exceptions for violated preconditions/errors the caller cannot ignore. See: cppref_optional — description
**M0B-R06.** Both look up in O(log n), but the vector is contiguous (cache-friendly) and samples arrive in time order, so appends are cheap. A map wins when you often insert in the middle. See: cppref_lower_bound — whole page
**M0B-R07.** Each call copies the block into a temporary MatrixXd (allocation + copy). `Ref<const MatrixXd>` binds without copying; a `MatrixBase<Derived>` template never copies but compiles per type. See: eigen_function_params — whole page
**M0B-R08.** Coefficient-wise results are written into `m` while it is still read (aliasing); products go through a temporary by default. Use `transposeInPlace()` or `.eval()`. See: eigen_aliasing — whole page
**M0B-R09.** (a) ASan, if the read leaves the allocation (spare capacity can hide it); (b) UBSan, signed overflow; (c) neither: only a test against a known answer. See: asan_docs — introduction
**M0B-R10.** `units`: PRIVATE (its users never see Eigen). `geom`: PUBLIC (users compile its header, so they need Eigen too). `traits`: INTERFACE (nothing of its own is compiled; only its users need Eigen). See: modern_cmake — "The Basics"

## Self-check 2 — Apply
**M0B-A01.** None (rule of zero): the unique_ptr with a custom deleter gives move-only, leak-free behaviour. See: cppref_rule_of_three — rule of zero
**M0B-A02.** `std::optional<T> out = std::move(slot); slot.reset();`. See: cppref_optional — "Modifiers"
**M0B-A03.** Eigen aliasing (Eigen's own assertion) and the `auto` expression (a failing test). See: eigen_pitfalls — "C++11 and the auto keyword"
**M0B-A04.** Binding a reference to a destroyed object is undefined behaviour, so the compiler may assume it never happens. See: cppcon_undefined_behavior — whole talk
**M0B-A05.** `Eigen::Ref` with inner stride 1 binds to the block directly; a non-matching layout would fail to compile or copy. See: eigen_function_params — "Ref"
**M0B-A06.** Users of `units` include `units.hpp`, which includes Eigen, so they need Eigen's include path. See: modern_cmake — "The Basics"
