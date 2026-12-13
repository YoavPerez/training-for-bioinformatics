#include "slam/vision/camera.hpp"

namespace slam::vision {

Mat3 PinholeCamera::K() const {
  Mat3 k;
  k << fx, 0.0, cx, 0.0, fy, cy, 0.0, 0.0, 1.0;
  return k;
}

bool PinholeCamera::inImage(const Vec2& uv) const {
  return uv.x() >= -0.5 && uv.x() < width - 0.5 && uv.y() >= -0.5 && uv.y() < height - 0.5;
}

std::optional<Vec2> project(const PinholeCamera& cam, const Vec3& p_cam, double min_depth) {
  if (p_cam.z() < min_depth) return std::nullopt;
  const Vec2 uv(cam.fx * p_cam.x() / p_cam.z() + cam.cx, cam.fy * p_cam.y() / p_cam.z() + cam.cy);
  if (!cam.inImage(uv)) return std::nullopt;
  return uv;
}

Vec3 unproject(const PinholeCamera& cam, const Vec2& uv, double depth) {
  return Vec3((uv.x() - cam.cx) / cam.fx * depth, (uv.y() - cam.cy) / cam.fy * depth, depth);
}

std::vector<ProjectedPoint> projectCloud(const PinholeCamera& cam, const Pose& T_cam_lidar,
                                         const PointCloud& cloud_lidar, double min_depth) {
  std::vector<ProjectedPoint> out;
  out.reserve(cloud_lidar.size());
  for (std::size_t i = 0; i < cloud_lidar.size(); ++i) {
    const Vec3 p_cam = T_cam_lidar * cloud_lidar[i];
    if (const auto uv = project(cam, p_cam, min_depth))
      out.push_back({*uv, p_cam.z(), static_cast<int>(i)});
  }
  return out;
}

}  // namespace slam::vision
