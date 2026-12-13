#pragma once
// Exercise 2: time-ordered samples with linear interpolation, e.g. poses or IMU
// readings. T must support T + T and double * T (double, Eigen fixed-size
// vectors, ...).

#include <algorithm>
#include <cstddef>
#include <optional>
#include <stdexcept>
#include <utility>
#include <vector>

#include "cppf/not_implemented.hpp"

namespace cppf {

template <class T>
class TimedBuffer {
 public:
  // Times must be strictly increasing; otherwise throws std::invalid_argument
  // and changes nothing.
  void insert(double t, T value) {
    if (!times_.empty() && t <= times_.back())
      throw std::invalid_argument("TimedBuffer: time not increasing");
    times_.push_back(t);
    values_.push_back(std::move(value));
  }

  // Linear interpolation at t; std::nullopt outside [startTime(), endTime()] or
  // when empty. Must be O(log n): use a standard algorithm, not a linear scan.
  std::optional<T> at(double t) const {
    if (times_.empty() || t < times_.front() || t > times_.back()) return std::nullopt;
    const auto it = std::lower_bound(times_.begin(), times_.end(), t);
    const auto i = static_cast<std::size_t>(it - times_.begin());
    if (*it == t) return values_[i];
    const double a = (t - times_[i - 1]) / (times_[i] - times_[i - 1]);
    return T((1.0 - a) * values_[i - 1] + a * values_[i]);
  }

  // Removes samples older than t, but keeps the newest sample at or before t so
  // that at(t) still works.
  void dropBefore(double t) {
    const auto it = std::upper_bound(times_.begin(), times_.end(), t);
    if (it == times_.begin()) return;
    const auto keep_from = (it - times_.begin()) - 1;  // newest sample at or before t
    times_.erase(times_.begin(), times_.begin() + keep_from);
    values_.erase(values_.begin(), values_.begin() + keep_from);
  }

  std::size_t size() const noexcept { return times_.size(); }
  // Both throw std::out_of_range when empty.
  double startTime() const {
    if (times_.empty()) throw std::out_of_range("TimedBuffer is empty");
    return times_.front();
  }
  double endTime() const {
    if (times_.empty()) throw std::out_of_range("TimedBuffer is empty");
    return times_.back();
  }

 private:
  std::vector<double> times_;
  std::vector<T> values_;
};

}  // namespace cppf
