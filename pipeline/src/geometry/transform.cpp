#include "slam/geometry/transform.hpp"

#include <algorithm>
#include <cmath>

namespace slam::geometry {

Mat3 skew(const Vec3& v) {
  Mat3 S;
  S << 0.0, -v.z(), v.y(),  //
      v.z(), 0.0, -v.x(),   //
      -v.y(), v.x(), 0.0;
  return S;
}

Pose compose(const Pose& T_a_b, const Pose& T_b_c) { return T_a_b * T_b_c; }

Pose inverse(const Pose& T_a_b) {
  Pose T_b_a = Pose::Identity();
  const Mat3 R_b_a = T_a_b.linear().transpose();
  T_b_a.linear() = R_b_a;
  T_b_a.translation() = -R_b_a * T_a_b.translation();
  return T_b_a;
}

Vec3 apply(const Pose& T_a_b, const Vec3& p_b) {
  return T_a_b.linear() * p_b + T_a_b.translation();
}

PointCloud applyAll(const Pose& T_a_b, const PointCloud& cloud_b) {
  PointCloud cloud_a;
  cloud_a.reserve(cloud_b.size());
  for (const auto& p : cloud_b) cloud_a.push_back(apply(T_a_b, p));
  return cloud_a;
}

Quat slerp(const Quat& q0, const Quat& q1_in, double t) {
  Quat q1 = q1_in;
  double d = q0.coeffs().dot(q1.coeffs());
  if (d < 0.0) {  // shortest path
    q1.coeffs() = -q1.coeffs();
    d = -d;
  }
  if (d > 1.0 - 1e-9) {  // nearly identical: normalized lerp
    Quat q;
    q.coeffs() = (1.0 - t) * q0.coeffs() + t * q1.coeffs();
    return q.normalized();
  }
  const double theta = std::acos(d);
  const double s = std::sin(theta);
  Quat q;
  q.coeffs() =
      (std::sin((1.0 - t) * theta) / s) * q0.coeffs() + (std::sin(t * theta) / s) * q1.coeffs();
  return q.normalized();
}

Pose interpolate(const Pose& T0, const Pose& T1, double t) {
  Pose T = Pose::Identity();
  T.linear() = slerp(Quat(T0.linear()), Quat(T1.linear()), t).toRotationMatrix();
  T.translation() = (1.0 - t) * T0.translation() + t * T1.translation();
  return T;
}

Mat3 so3Exp(const Vec3& phi) {
  const double theta = phi.norm();
  const Mat3 K = skew(phi);
  if (theta < 1e-8) return Mat3::Identity() + K + 0.5 * K * K;
  const double a = std::sin(theta) / theta;
  const double b = (1.0 - std::cos(theta)) / (theta * theta);
  return Mat3::Identity() + a * K + b * K * K;
}

Vec3 so3Log(const Mat3& R) {
  const double c = std::clamp((R.trace() - 1.0) * 0.5, -1.0, 1.0);
  const double theta = std::acos(c);
  const Vec3 w(R(2, 1) - R(1, 2), R(0, 2) - R(2, 0), R(1, 0) - R(0, 1));
  if (theta < 1e-8) return 0.5 * w;
  if (M_PI - theta < 1e-4) {
    // Near pi: recover the axis from the symmetric part, R + I = 2 a a^T
    // (approximately).
    const Mat3 B = 0.5 * (R + Mat3::Identity());
    int k;
    B.diagonal().maxCoeff(&k);
    Vec3 axis = B.col(k) / std::sqrt(std::max(B(k, k), 1e-12));
    axis.normalize();
    if (axis.dot(w) < 0.0) axis = -axis;  // sign consistent with the antisymmetric part
    return theta * axis;
  }
  return (theta / (2.0 * std::sin(theta))) * w;
}

}  // namespace slam::geometry
