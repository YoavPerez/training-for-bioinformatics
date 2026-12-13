#include "slam/registration/icp.hpp"

#include <Eigen/Cholesky>
#include <cmath>

#include "slam/geometry/transform.hpp"
#include "slam/registration/kdtree.hpp"

namespace slam::registration {

IcpResult icpPointToPlane(const PointCloud& source, const PointCloud& target,
                          const std::vector<Vec3>& target_normals, const Pose& T_init,
                          const IcpConfig& config) {
  const KdTree tree(target);
  const double max_d2 = config.max_correspondence_distance * config.max_correspondence_distance;
  IcpResult result;
  Pose T = T_init;

  for (int it = 0; it < config.max_iterations; ++it) {
    Eigen::Matrix<double, 6, 6> H = Eigen::Matrix<double, 6, 6>::Zero();
    Eigen::Matrix<double, 6, 1> b = Eigen::Matrix<double, 6, 1>::Zero();
    double sq = 0.0;
    size_t n = 0;
    for (const auto& ps : source) {
      const Vec3 p = T * ps;
      const auto [j, d2] = tree.nearest(p);
      if (d2 > max_d2) continue;
      const Vec3& nq = target_normals[j];
      const double r = nq.dot(p - target[j]);
      const double w = (config.huber_threshold > 0.0 && std::abs(r) > config.huber_threshold)
                           ? config.huber_threshold / std::abs(r)
                           : 1.0;
      // Left perturbation T <- Exp([w, v]) T: dp = -skew(p) w + v.
      Eigen::Matrix<double, 6, 1> J;
      J.head<3>() = p.cross(nq);
      J.tail<3>() = nq;
      H += w * J * J.transpose();
      b += w * J * r;
      sq += r * r;
      ++n;
    }
    result.iterations = it + 1;
    result.num_correspondences = n;
    if (n < 6) break;
    result.rmse = std::sqrt(sq / static_cast<double>(n));
    const Eigen::Matrix<double, 6, 1> dx = H.ldlt().solve(-b);
    if (!dx.allFinite()) break;
    Pose dT = Pose::Identity();
    dT.linear() = geometry::so3Exp(dx.head<3>());
    dT.translation() = dx.tail<3>();
    T = dT * T;
    if (dx.head<3>().norm() < config.convergence_rotation &&
        dx.tail<3>().norm() < config.convergence_translation) {
      result.converged = true;
      break;
    }
  }
  T.linear() = Quat(T.linear()).normalized().toRotationMatrix();
  result.T_target_source = T;
  return result;
}

}  // namespace slam::registration
