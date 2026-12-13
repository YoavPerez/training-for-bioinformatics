#include "slam/backend/graph_builder.hpp"

#include <gtsam/geometry/Pose3.h>
#include <gtsam/inference/Symbol.h>
#include <gtsam/navigation/GPSFactor.h>
#include <gtsam/navigation/ImuFactor.h>
#include <gtsam/nonlinear/LevenbergMarquardtOptimizer.h>
#include <gtsam/nonlinear/NonlinearFactorGraph.h>
#include <gtsam/nonlinear/PriorFactor.h>
#include <gtsam/nonlinear/Values.h>
#include <gtsam/slam/BetweenFactor.h>

#include <set>

namespace slam::backend {

using gtsam::symbol_shorthand::B;  // IMU bias
using gtsam::symbol_shorthand::V;  // velocity
using gtsam::symbol_shorthand::X;  // pose

struct GraphBuilder::Impl {
  gtsam::NonlinearFactorGraph graph;
  gtsam::Values initial;
  std::map<int, Vec3> initial_velocity;
  std::set<int> imu_keys;
};

GraphBuilder::GraphBuilder() : impl_(std::make_unique<Impl>()) {}
GraphBuilder::~GraphBuilder() = default;

void GraphBuilder::setInitial(int i, const Pose& T_world_i, const Vec3& v_world) {
  impl_->initial.insert_or_assign(X(i), gtsam::Pose3(T_world_i.matrix()));
  impl_->initial_velocity[i] = v_world;
}

void GraphBuilder::addPrior(int i, const Pose& T_world_i, const Sigmas6& sigmas) {
  const auto noise = gtsam::noiseModel::Diagonal::Sigmas(sigmas);
  impl_->graph.emplace_shared<gtsam::PriorFactor<gtsam::Pose3>>(
      X(i), gtsam::Pose3(T_world_i.matrix()), noise);
}

void GraphBuilder::addOdometry(int i, int j, const Pose& T_i_j, const Sigmas6& sigmas) {
  const auto noise = gtsam::noiseModel::Diagonal::Sigmas(sigmas);
  impl_->graph.emplace_shared<gtsam::BetweenFactor<gtsam::Pose3>>(
      X(i), X(j), gtsam::Pose3(T_i_j.matrix()), noise);
}

void GraphBuilder::addLoop(int i, int j, const Pose& T_i_j, const Sigmas6& sigmas,
                           double kernel_width) {
  // Cauchy is redescending: a grossly wrong loop gets almost no weight. Huber
  // would not be enough.
  const auto base = gtsam::noiseModel::Diagonal::Sigmas(sigmas);
  const auto robust = gtsam::noiseModel::Robust::Create(
      gtsam::noiseModel::mEstimator::Cauchy::Create(kernel_width), base);
  impl_->graph.emplace_shared<gtsam::BetweenFactor<gtsam::Pose3>>(
      X(i), X(j), gtsam::Pose3(T_i_j.matrix()), robust);
}

void GraphBuilder::addGnss(int i, const Vec3& p_world, const Vec3& sigmas) {
  const auto noise = gtsam::noiseModel::Diagonal::Sigmas(sigmas);
  impl_->graph.emplace_shared<gtsam::GPSFactor>(X(i), gtsam::Point3(p_world), noise);
}

void GraphBuilder::addImu(int i, int j, const std::vector<estimation::ImuSample>& samples,
                          const estimation::ImuNoise& noise) {
  auto params = gtsam::PreintegrationParams::MakeSharedU(9.81);
  params->accelerometerCovariance = gtsam::I_3x3 * noise.acc_noise * noise.acc_noise;
  params->gyroscopeCovariance = gtsam::I_3x3 * noise.gyro_noise * noise.gyro_noise;
  params->integrationCovariance = gtsam::I_3x3 * 1e-8;
  gtsam::PreintegratedImuMeasurements pim(params, gtsam::imuBias::ConstantBias());
  double total_dt = 0.0;
  for (size_t k = 0; k + 1 < samples.size(); ++k) {
    const double dt = samples[k + 1].t - samples[k].t;
    if (dt <= 0.0) continue;
    pim.integrateMeasurement(samples[k].acc, samples[k].gyro, dt);
    total_dt += dt;
  }
  impl_->graph.emplace_shared<gtsam::ImuFactor>(X(i), V(i), X(j), V(j), B(i), pim);
  gtsam::Vector6 bias_sigmas;
  bias_sigmas << gtsam::Vector3::Constant(noise.acc_bias_rw * std::sqrt(total_dt) + 1e-6),
      gtsam::Vector3::Constant(noise.gyro_bias_rw * std::sqrt(total_dt) + 1e-6);
  impl_->graph.emplace_shared<gtsam::BetweenFactor<gtsam::imuBias::ConstantBias>>(
      B(i), B(j), gtsam::imuBias::ConstantBias(), gtsam::noiseModel::Diagonal::Sigmas(bias_sigmas));
  impl_->imu_keys.insert(i);
  impl_->imu_keys.insert(j);
}

std::map<int, Pose> GraphBuilder::optimize(int max_iterations) {
  gtsam::NonlinearFactorGraph graph = impl_->graph;
  gtsam::Values initial = impl_->initial;
  if (!impl_->imu_keys.empty()) {
    for (int k : impl_->imu_keys) {
      const auto it = impl_->initial_velocity.find(k);
      initial.insert(V(k), it != impl_->initial_velocity.end() ? gtsam::Vector3(it->second)
                                                               : gtsam::Vector3::Zero().eval());
      initial.insert(B(k), gtsam::imuBias::ConstantBias());
    }
    const int first = *impl_->imu_keys.begin();
    graph.emplace_shared<gtsam::PriorFactor<gtsam::Vector3>>(
        V(first), initial.at<gtsam::Vector3>(V(first)),
        gtsam::noiseModel::Isotropic::Sigma(3, 10.0));
    graph.emplace_shared<gtsam::PriorFactor<gtsam::imuBias::ConstantBias>>(
        B(first), gtsam::imuBias::ConstantBias(), gtsam::noiseModel::Isotropic::Sigma(6, 0.1));
  }
  gtsam::LevenbergMarquardtParams params;
  params.maxIterations = max_iterations;
  const gtsam::Values result =
      gtsam::LevenbergMarquardtOptimizer(graph, initial, params).optimize();

  std::map<int, Pose> out;
  for (const auto& kv : result.extract<gtsam::Pose3>()) {
    Pose T = Pose::Identity();
    T.matrix() = kv.second.matrix();
    out[static_cast<int>(gtsam::Symbol(kv.first).index())] = T;
  }
  return out;
}

size_t GraphBuilder::numFactors() const { return impl_->graph.size(); }

}  // namespace slam::backend
