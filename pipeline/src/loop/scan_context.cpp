#include "slam/loop/scan_context.hpp"

#include <cmath>
#include <limits>

#include "slam/registration/normals.hpp"

namespace slam::loop {

Descriptor makeScanContext(const PointCloud& scan, const ScanContextConfig& config) {
  Descriptor d = Descriptor::Zero(config.num_rings, config.num_sectors);
  for (const auto& p : scan) {
    const double r = std::hypot(p.x(), p.y());
    if (r >= config.max_range || r < 1e-6) continue;
    double theta = std::atan2(p.y(), p.x());
    if (theta < 0.0) theta += 2.0 * M_PI;
    const int ring =
        std::min(config.num_rings - 1, static_cast<int>(r / config.max_range * config.num_rings));
    const int sector = std::min(config.num_sectors - 1,
                                static_cast<int>(theta / (2.0 * M_PI) * config.num_sectors));
    d(ring, sector) = std::max(d(ring, sector), p.z() + config.sensor_height);
  }
  return d;
}

DescriptorMatch scanContextDistance(const Descriptor& a, const Descriptor& b) {
  const int n = static_cast<int>(a.cols());
  DescriptorMatch best{std::numeric_limits<double>::max(), 0};
  for (int shift = 0; shift < n; ++shift) {
    double sum = 0.0;
    int valid = 0;
    for (int c = 0; c < n; ++c) {
      const auto ca = a.col(c);
      const auto cb = b.col((c + shift) % n);
      const double na = ca.norm(), nb = cb.norm();
      if (na < 1e-9 || nb < 1e-9) continue;
      sum += 1.0 - ca.dot(cb) / (na * nb);
      ++valid;
    }
    const double dist = valid > 0 ? sum / valid : 1.0;
    if (dist < best.distance) best = {dist, shift};
  }
  return best;
}

std::optional<Pose> verifyLoop(const PointCloud& source, const PointCloud& target,
                               const Pose& T_init, double max_rmse,
                               const registration::IcpConfig& config) {
  const auto normals = registration::estimateNormals(target);
  const auto res = registration::icpPointToPlane(source, target, normals, T_init, config);
  if (!res.converged || res.rmse > max_rmse) return std::nullopt;
  return res.T_target_source;
}

std::optional<LoopCandidate> LoopDetector::queryAndAdd(int id, const PointCloud& scan) {
  Descriptor d = makeScanContext(scan, config_);
  std::optional<LoopCandidate> best;
  for (const auto& [other_id, other] : db_) {
    if (id - other_id < exclude_recent_) continue;
    const DescriptorMatch m = scanContextDistance(d, other);
    if (m.distance < max_distance_ && (!best || m.distance < best->match.distance))
      best = LoopCandidate{other_id, m};
  }
  db_.emplace_back(id, std::move(d));
  return best;
}

}  // namespace slam::loop
