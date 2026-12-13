#include "slam/sensors/deskew.hpp"

#include <algorithm>

#include "slam/geometry/transform.hpp"

namespace slam::sensors {

using geometry::compose;
using geometry::interpolate;
using geometry::inverse;

Pose poseAt(const Trajectory& traj, double t) {
  if (traj.empty()) throw std::invalid_argument("poseAt: empty trajectory");
  if (t <= traj.front().t) return traj.front().T;
  if (t >= traj.back().t) return traj.back().T;
  const auto hi = std::upper_bound(traj.begin(), traj.end(), t,
                                   [](double v, const TimedPose& p) { return v < p.t; });
  const auto lo = hi - 1;
  const double s = (t - lo->t) / (hi->t - lo->t);
  return interpolate(lo->T, hi->T, s);
}

Trajectory propagateImu(const std::vector<estimation::ImuSample>& imu, const Pose& T_world_imu0,
                        const Vec3& v_world) {
  Trajectory traj;
  if (imu.empty()) return traj;
  traj.reserve(imu.size());
  traj.push_back({imu.front().t, T_world_imu0});
  for (size_t k = 1; k < imu.size(); ++k) {
    const double dt = imu[k].t - imu[k - 1].t;
    const Vec3 w = 0.5 * (imu[k - 1].gyro + imu[k].gyro);  // midpoint rule
    Pose T = traj.back().T;
    T.linear() = T.linear() * geometry::so3Exp(w * dt);
    T.translation() += v_world * dt;
    traj.push_back({imu[k].t, T});
  }
  return traj;
}

PointCloud deskew(const PointCloud& points, const std::vector<double>& point_times,
                  const Trajectory& traj, double t_ref) {
  if (points.size() != point_times.size()) throw std::invalid_argument("deskew: size mismatch");
  const Pose T_ref_world = inverse(poseAt(traj, t_ref));
  PointCloud out;
  out.reserve(points.size());
  for (size_t i = 0; i < points.size(); ++i) {
    const Pose T_ref_i = compose(T_ref_world, poseAt(traj, point_times[i]));
    out.push_back(geometry::apply(T_ref_i, points[i]));
  }
  return out;
}

}  // namespace slam::sensors
