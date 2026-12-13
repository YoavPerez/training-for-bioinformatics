#include "cppf/bug_hunt.hpp"

#include <algorithm>

namespace cppf::bugs {

// Bug: returned a reference to a local vector (heap-use-after-free). Fix:
// return by value.
std::vector<double> smoothed(const std::vector<double>& x, int k) {
  std::vector<double> out(x.size());
  double running = 0.0;
  for (std::size_t i = 0; i < x.size(); ++i) {
    running += x[i];
    if (i >= static_cast<std::size_t>(k)) running -= x[i - k];
    out[i] = running / std::min<double>(k, i + 1);
  }
  return out;
}

// Bug: loop read x[x.size()] (heap-buffer-overflow). Fix: strict < bound.
double meanOfLast(const std::vector<double>& x, std::size_t n) {
  double sum = 0.0;
  for (std::size_t i = x.size() - n; i < x.size(); ++i) sum += x[i];
  return sum / static_cast<double>(n);
}

// Bug: accumulated in int (signed overflow is undefined behaviour). Fix:
// accumulate in int64.
std::int64_t sumMicroseconds(const std::vector<std::int64_t>& stamps_us) {
  std::int64_t total = 0;
  for (std::int64_t s : stamps_us) total += s;
  return total;
}

// Bug: m = m.transpose() aliases (reads coefficients already overwritten). Fix:
// transposeInPlace or eval().
Eigen::Matrix3d transposed(Eigen::Matrix3d m) {
  m.transposeInPlace();
  return m;
}

// Bug: `auto` kept a lazy expression that was evaluated after v changed. Fix:
// name the concrete type.
Eigen::Vector3d incrementAndReturnOld(Eigen::Vector3d& v) {
  const Eigen::Vector3d old = v;
  v += Eigen::Vector3d::Ones();
  return old;
}

}  // namespace cppf::bugs
