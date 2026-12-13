#include "slam/odometry/lidar_odometry.hpp"

#include "slam/geometry/transform.hpp"
#include "slam/registration/normals.hpp"

namespace slam::odometry {

Pose LidarOdometry::registerScan(const PointCloud& scan) {
  PointCloud filtered;
  filtered.reserve(scan.size());
  for (const auto& p : scan)
    if (p.norm() > config_.min_range) filtered.push_back(p);
  const PointCloud source = registration::voxelDownsample(filtered, config_.scan_voxel);

  Pose T_world_lidar = Pose::Identity();
  if (!poses_.empty()) {
    // Constant-velocity prediction.
    Pose delta = Pose::Identity();
    if (poses_.size() >= 2)
      delta = geometry::compose(geometry::inverse(poses_[poses_.size() - 2]), poses_.back());
    Pose prediction = geometry::compose(poses_.back(), delta);
    // Re-project onto SO(3): chained products amplify round-off exponentially
    // otherwise.
    prediction.linear() = Quat(prediction.linear()).normalized().toRotationMatrix();
    const auto normals = registration::estimateNormals(map_);
    T_world_lidar = registration::icpPointToPlane(source, map_, normals, prediction, config_.icp)
                        .T_target_source;
  }
  poses_.push_back(T_world_lidar);

  // Update the local map: add the new scan, re-voxelize, crop around the
  // current position.
  for (const auto& p : source) map_.push_back(T_world_lidar * p);
  map_ = registration::voxelDownsample(map_, config_.map_voxel);
  const Vec3 center = T_world_lidar.translation();
  PointCloud cropped;
  cropped.reserve(map_.size());
  for (const auto& p : map_)
    if ((p - center).norm() < config_.map_radius) cropped.push_back(p);
  map_ = std::move(cropped);
  return T_world_lidar;
}

}  // namespace slam::odometry
