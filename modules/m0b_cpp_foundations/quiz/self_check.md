# Module 0b — Self-check

Answer every question in writing **before** opening the answers file. The questions ask you to *use* the ideas (predict, derive, diagnose, explain a result), not to recall the resources. Answer in your own words, with a sketch or an equation where it helps. Then score yourself:

| Score (per section) | What to do |
|---|---|
| ≥ 80 % | Proceed. |
| 50–79 % | Revisit the pointers listed for the questions you missed, then re-answer them. |
| < 50 % | Revisit the pointers and talk to your mentor before moving on. |

## Self-check 1 — Readiness

**M0B-R01.** A function opens a file with `fopen`, calls a parser that may throw, then calls `fclose`. What leaks when the parser throws? How does wrapping the file in an RAII type fix it, and which language guarantee does the fix rely on?

**M0B-R02.** Class A owns a `std::vector` and a `std::unique_ptr`; class B owns a raw file descriptor `int fd` from `open()`. Which special member functions do you write for each, and why? What goes wrong if B declares none, and what if it declares only a destructor?

**M0B-R03.** `const std::vector<double> a = load(); auto b = std::move(a);` Is `a` moved from? Explain what `std::move` did, and what actually happened.

**M0B-R04.** A class has a `std::unique_ptr` member and declares no special member functions. Is it copyable? Movable?

**M0B-R05.** When do you return `std::optional<T>` and when do you throw an exception?

**M0B-R06.** *(deep dive)* You store time-stamped sensor samples and look them up by time. Why is a sorted `std::vector` with `std::lower_bound` usually a better choice than a `std::map`, and when would the map win?

**M0B-R07.** *(deep dive)* `double meanZ(const Eigen::MatrixXd& pts)` is called 10 000 times a second with `cloud.middleCols(0, 1000)`. What happens on every call? Which parameter types avoid it, and what does each cost?

**M0B-R08.** Why can `m = m.transpose();` give a wrong result in Eigen while `m = m * m;` is safe? What do you write instead of the first?

**M0B-R09.** For each bug, which sanitizer reports it (ASan, UBSan or neither), and why? (a) reading `v[v.size()]` of a `std::vector`; (b) `int x = INT_MAX; x += 1;`; (c) a wrong formula that returns a plausible number.

**M0B-R10.** *(deep dive)* Library `units` uses Eigen only inside its .cpp files; library `geom` exposes Eigen types in its public header; the header-only library `traits` has no sources. Which keyword (PRIVATE, PUBLIC or INTERFACE) do you use to link Eigen to each, and why?

## Self-check 2 — Apply

**M0B-A01.** Which special member functions did you declare for `ScanFile`, and why is that enough?

**M0B-A02.** In your `RingBuffer::pop`, how do you get the element out of the `std::optional` slot without copying it?

**M0B-A03.** Which bugs in the bug hunt were *not* found by a sanitizer, and what found them instead?

**M0B-A04.** GCC turned the dangling reference in `smoothed` into a null reference. Why is it allowed to do that?

**M0B-A05.** *(deep dive)* Your `centroid` is called with `big.middleCols(10, 20)`. How do you know no copy of the block is made?

**M0B-A06.** *(deep dive)* Your CMake build links Eigen to `units` with `PUBLIC`. What would break if you used `PRIVATE`?

## Explain to your mentor
- Walk through what happens, call by call, in `c = std::move(b);` for two open `ScanFile`s, and why no handle leaks.
- Show one sanitizer report from the bug hunt and explain every line you used to find the bug.
