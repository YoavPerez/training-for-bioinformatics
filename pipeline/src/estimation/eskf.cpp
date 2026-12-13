#include "slam/estimation/eskf.hpp"

#include <Eigen/Eigenvalues>
#include <algorithm>
#include <cassert>
#include <cmath>

#include "slam/geometry/transform.hpp"

namespace slam::estimation {

using geometry::skew;
using geometry::so3Exp;

Eskf::Eskf(const NominalState& x0, const Cov& P0, const ImuNoise& noise, const Vec3& gravity)
    : x_(x0), P_(P0), noise_(noise), gravity_(gravity) {
  checkInvariants();
}

void Eskf::checkInvariants() const {
#ifndef NDEBUG
  const double scale = std::max(1.0, P_.cwiseAbs().maxCoeff());
  assert((P_ - P_.transpose()).cwiseAbs().maxCoeff() <= 1e-9 * scale && "P must be symmetric");
  const Eigen::SelfAdjointEigenSolver<Cov> eig(P_, Eigen::EigenvaluesOnly);
  assert(eig.eigenvalues().minCoeff() >= -1e-9 * scale && "P must be positive semi-definite");
  assert(std::abs(x_.q.norm() - 1.0) < 1e-9 && "q must have unit norm");
#endif
}

void Eskf::predict(const ImuSample& imu, double dt) {
  const Vec3 a = imu.acc - x_.ba;
  const Vec3 w = imu.gyro - x_.bg;
  const Mat3 R = x_.q.toRotationMatrix();
  const Vec3 acc_world = R * a + gravity_;

  x_.p += x_.v * dt + 0.5 * acc_world * dt * dt;
  x_.v += acc_world * dt;
  const Mat3 dR = so3Exp(w * dt);
  x_.q = Quat(R * dR).normalized();

  Cov F = Cov::Identity();
  F.block<3, 3>(0, 3) = Mat3::Identity() * dt;
  F.block<3, 3>(3, 6) = -R * skew(a) * dt;
  F.block<3, 3>(3, 9) = -R * dt;
  F.block<3, 3>(6, 6) = dR.transpose();
  F.block<3, 3>(6, 12) = -Mat3::Identity() * dt;

  // Noise parameters are continuous-time densities, so every block scales with
  // dt.
  Cov Q = Cov::Zero();
  Q.block<3, 3>(3, 3) = Mat3::Identity() * noise_.acc_noise * noise_.acc_noise * dt;
  Q.block<3, 3>(6, 6) = Mat3::Identity() * noise_.gyro_noise * noise_.gyro_noise * dt;
  Q.block<3, 3>(9, 9) = Mat3::Identity() * noise_.acc_bias_rw * noise_.acc_bias_rw * dt;
  Q.block<3, 3>(12, 12) = Mat3::Identity() * noise_.gyro_bias_rw * noise_.gyro_bias_rw * dt;

  P_ = F * P_ * F.transpose() + Q;
  P_ = 0.5 * (P_ + P_.transpose());
  checkInvariants();
}

void Eskf::updatePosition(const Vec3& p_meas, const Mat3& R) {
  Eigen::Matrix<double, 3, kDim> H = Eigen::Matrix<double, 3, kDim>::Zero();
  H.block<3, 3>(0, 0) = Mat3::Identity();
  const Mat3 S = H * P_ * H.transpose() + R;
  // K = P H^T S^-1 = (S^-1 H P)^T since P and S are symmetric: solve instead of inverting S.
  const Eigen::Matrix<double, kDim, 3> K = S.ldlt().solve(H * P_).transpose();
  const Eigen::Matrix<double, kDim, 1> dx = K * (p_meas - x_.p);

  const Cov IKH = Cov::Identity() - K * H;
  P_ = IKH * P_ * IKH.transpose() + K * R * K.transpose();  // Joseph form
  P_ = 0.5 * (P_ + P_.transpose());

  x_.p += dx.segment<3>(0);
  x_.v += dx.segment<3>(3);
  x_.q = Quat(x_.q.toRotationMatrix() * so3Exp(dx.segment<3>(6))).normalized();
  x_.ba += dx.segment<3>(9);
  x_.bg += dx.segment<3>(12);
  checkInvariants();
}

}  // namespace slam::estimation
