#include "cppf/stats.hpp"

#include <stdexcept>

namespace cppf {

Eigen::Vector3d centroid(const Eigen::Ref<const Eigen::Matrix3Xd>& points) {
  if (points.cols() == 0) throw std::invalid_argument("centroid of an empty set");
  return points.rowwise().mean();
}

Eigen::Matrix3d covariance(const Eigen::Ref<const Eigen::Matrix3Xd>& points) {
  if (points.cols() < 2) throw std::invalid_argument("covariance needs at least 2 points");
  const Eigen::Matrix3Xd centred = points.colwise() - centroid(points);
  return centred * centred.transpose() / static_cast<double>(points.cols() - 1);
}

void transformInPlace(const Eigen::Isometry3d& T, Eigen::Ref<Eigen::Matrix3Xd> points) {
  points = (T.linear() * points).colwise() + T.translation();
}

}  // namespace cppf
