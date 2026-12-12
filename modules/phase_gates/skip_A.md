# Skip test A — Foundations (modules 0b and 1)

Take this **before** starting module 0b, only if you think you already know the material. Closed-book, 60 minutes. Score each module section separately with `skip_A_answers.md`; the rules are in [`README.md`](README.md#skip-tests). These questions test whether you can *use* the ideas, not whether you remember the resources: answer in your own words, with a sketch or an equation where it helps.

## Module 0b — C++ foundations

**SA-01.** A class holds a `std::vector<Eigen::Vector3d>` and a `std::unique_ptr<Impl>`, and declares no special member functions. Is it copyable? Movable? If it must be copyable, what do you write, and what do you leave to the compiler?

**SA-02.** Name two ways an Eigen expression can compute a wrong result without any compiler error or warning, and the habit that prevents each.

**SA-03.** A test passes in a Debug build and fails only in Release (`-O2`). Name two classes of bug that behave like this, and the tool you would reach for first.

**SA-04.** A `RingBuffer<T>` has only `void push(const T& x)`, which copies `x` into a slot. Why does `RingBuffer<std::unique_ptr<Scan>>::push(std::move(p))` fail to compile, and what do you change so that `push` works for move-only types and does not copy needlessly for copyable ones?

**SA-05.** In a sensor pipeline, give one example each of a failure you would report with `std::optional`, one with an exception, and one with an `assert`, and say what separates the three.

## Module 1 — 3D geometry, frames, geodesy

**SA-06.** You have `T_world_imu` for scans k and k+1 and the calibration `T_imu_lidar`. Write (a) the world position of a LiDAR point of scan k and (b) the relative transform from LiDAR frame k+1 into LiDAR frame k.

**SA-07.** Why is `so3Log` numerically delicate near an angle of 0 and near π, and which inputs must a test suite cover before you trust an implementation?

**SA-08.** To interpolate between two poses, why can you not blend the two rotation matrices entry by entry, and what do you do instead?

**SA-09.** Two tools give you the "same" orientation as quaternions, but the numbers differ in sign and in order. How do you decide whether they really are the same rotation?

**SA-10.** A local ENU frame is a tangent plane at a reference fix. Roughly how far (vertically) does the Earth's surface fall below that plane 20 km away, and what does that mean for how large an area one ENU frame should cover?

**SA-11.** For a small rotation vector ω, write the first-order approximation of exp(ω^). Where in this program do you rely on it?
