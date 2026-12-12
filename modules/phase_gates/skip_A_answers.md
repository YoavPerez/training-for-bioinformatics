# Skip test A — answers

## Module 0b — C++ foundations
**SA-01.** Movable, not copyable (unique_ptr). Write a copy constructor and copy assignment that clone `Impl`; default the moves and the destructor. See: cppref_rule_of_three — whole page
**SA-02.** Aliasing (`m = m.transpose()`; use `transposeInPlace()` or `.eval()`), and `auto` holding an expression that outlives its operands (use concrete types). See: eigen_pitfalls — whole page
**SA-03.** Undefined behaviour (uninitialized read, dangling reference, signed overflow) and data races; first tool: ASan + UBSan (TSan for races). See: asan_docs — introduction
**SA-04.** The rvalue binds to `const T&`, and copying a `unique_ptr` is deleted. Add `push(T&& x)` that moves into the slot (keeping `const T&` for copies), or take `T x` by value and move it in. See: cppcon_move_semantics — whole talk
**SA-05.** optional: an expected "no result" (no loop found); exception: a broken precondition the caller must handle (unreadable calibration); assert: a programming error (non-unit quaternion). See: cpp_core_guidelines — "E: Error handling"

## Module 1 — 3D geometry, frames, geodesy
**SA-06.** (a) p_world = T_world_imu,k · T_imu_lidar · p_lidar. (b) T_lidar_k_lidar_k+1 = (T_world_imu,k · T_imu_lidar)⁻¹ · (T_world_imu,k+1 · T_imu_lidar). See: modern_robotics — Ch. 3.3.1
**SA-07.** Near 0 the formula divides by sin θ (use a Taylor expansion); near π the axis comes from the symmetric part, with a sign ambiguity. Test 0, tiny, π − ε, π, many axes. See: micro_lie — Appendix B-A
**SA-08.** A blend of rotation matrices is not a rotation (it shrinks). Interpolate the relative rotation on the manifold (SLERP or exp/log) and the translation linearly. See: micro_lie — Sections II-A to II-E
**SA-09.** Put both in one storage order, then compare up to sign: |q₁·q₂| ≈ 1, or the angle of q₁⁻¹q₂ ≈ 0. q and −q are the same rotation. See: sola_eskf — Section 3
**SA-10.** About d²/2R = (20 km)² / (2 · 6371 km) ≈ 31 m. One ENU frame suits a drive or a site of a few km, not a country. See: navipedia_ecef_enu — whole page
**SA-11.** exp(ω^) ≈ I + [ω]ₓ. Used in every Jacobian: the ESKF attitude error, the ICP and graph updates. See: micro_lie — Sections II-A to II-E
