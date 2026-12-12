// Module 0b acceptance tests, deep dive: timed buffer, Eigen statistics (ctest label m0b-deep).
#include <gtest/gtest.h>

#include <Eigen/Core>
#include <Eigen/Geometry>
#include <cmath>
#include <stdexcept>
#include <vector>

#include "cppf/stats.hpp"
#include "cppf/timed_buffer.hpp"

using namespace cppf;

// ---------------------------------------------------------------- TimedBuffer
TEST(M0bTimedBuffer, InterpolatesScalars) {
  TimedBuffer<double> tb;
  tb.insert(0.0, 0.0);
  tb.insert(1.0, 10.0);
  tb.insert(3.0, 30.0);
  EXPECT_DOUBLE_EQ(*tb.at(0.5), 5.0);
  EXPECT_DOUBLE_EQ(*tb.at(2.0), 20.0);
  EXPECT_DOUBLE_EQ(*tb.at(3.0), 30.0);
  EXPECT_DOUBLE_EQ(*tb.at(0.0), 0.0);
  EXPECT_FALSE(tb.at(-0.1).has_value());
  EXPECT_FALSE(tb.at(3.1).has_value());
}

TEST(M0bTimedBuffer, InterpolatesEigenVectors) {
  TimedBuffer<Eigen::Vector3d> tb;
  tb.insert(10.0, Eigen::Vector3d(0, 0, 0));
  tb.insert(12.0, Eigen::Vector3d(2, 4, 6));
  EXPECT_TRUE(tb.at(11.0)->isApprox(Eigen::Vector3d(1, 2, 3)));
}

TEST(M0bTimedBuffer, RejectsNonIncreasingTimesWithoutChangingState) {
  TimedBuffer<double> tb;
  tb.insert(1.0, 1.0);
  EXPECT_THROW(tb.insert(1.0, 2.0), std::invalid_argument);
  EXPECT_THROW(tb.insert(0.5, 2.0), std::invalid_argument);
  EXPECT_EQ(tb.size(), 1u);
  EXPECT_DOUBLE_EQ(tb.endTime(), 1.0);
}

TEST(M0bTimedBuffer, EmptyBufferBehaviour) {
  TimedBuffer<double> tb;
  EXPECT_FALSE(tb.at(0.0).has_value());
  EXPECT_THROW(tb.startTime(), std::out_of_range);
  EXPECT_THROW(tb.endTime(), std::out_of_range);
}

TEST(M0bTimedBuffer, DropBeforeKeepsInterpolationValid) {
  TimedBuffer<double> tb;
  for (int i = 0; i < 10; ++i) tb.insert(i, i * 2.0);
  tb.dropBefore(4.5);
  EXPECT_DOUBLE_EQ(tb.startTime(), 4.0);
  EXPECT_DOUBLE_EQ(*tb.at(4.5), 9.0);
  EXPECT_EQ(tb.size(), 6u);
  tb.dropBefore(-1.0);
  EXPECT_EQ(tb.size(), 6u);
}

TEST(M0bTimedBuffer, LargeBufferIsFast) {
  TimedBuffer<double> tb;
  for (int i = 0; i < 1000000; ++i) tb.insert(i * 0.01, i);
  double sum = 0.0;
  for (int q = 0; q < 1000000; ++q) sum += *tb.at(q * 0.009 + 0.0005);
  EXPECT_GT(sum, 0.0);  // finishes quickly only with a logarithmic search (ctest TIMEOUT 30 s)
}

// ---------------------------------------------------------------- Eigen statistics
TEST(M0bStats, CentroidAndCovarianceOfKnownSet) {
  Eigen::Matrix3Xd pts(3, 4);
  pts << 1, -1, 1, -1,  //
      2, 2, -2, -2,     //
      0, 0, 0, 0;
  EXPECT_TRUE(centroid(pts).isApprox(Eigen::Vector3d::Zero()) || centroid(pts).norm() < 1e-12);
  const Eigen::Matrix3d C = covariance(pts);
  EXPECT_NEAR(C(0, 0), 4.0 / 3.0, 1e-12);
  EXPECT_NEAR(C(1, 1), 16.0 / 3.0, 1e-12);
  EXPECT_NEAR(C(0, 1), 0.0, 1e-12);
  EXPECT_THROW(covariance(pts.leftCols(1)), std::invalid_argument);
}

TEST(M0bStats, AcceptsBlocksAndMapsWithoutCopies) {
  Eigen::Matrix3Xd big = Eigen::Matrix3Xd::Random(3, 100);
  EXPECT_TRUE(centroid(big.middleCols(10, 20)).isApprox(big.middleCols(10, 20).rowwise().mean()));
  std::vector<double> raw{1, 1, 1, 3, 3, 3};
  const Eigen::Map<const Eigen::Matrix3Xd> mapped(raw.data(), 3, 2);
  EXPECT_TRUE(centroid(mapped).isApprox(Eigen::Vector3d(2, 2, 2)));
}

TEST(M0bStats, TransformInPlaceWritesThroughToTheCaller) {
  std::vector<double> raw{1, 0, 0, 0, 1, 0};
  Eigen::Map<Eigen::Matrix3Xd> mapped(raw.data(), 3, 2);
  Eigen::Isometry3d T = Eigen::Isometry3d::Identity();
  T.linear() = Eigen::AngleAxisd(M_PI / 2, Eigen::Vector3d::UnitZ()).toRotationMatrix();
  T.translation() = Eigen::Vector3d(10, 0, 0);
  transformInPlace(T, mapped);
  EXPECT_NEAR(raw[0], 10.0, 1e-12);  // (1,0,0) -> (10,1,0)
  EXPECT_NEAR(raw[1], 1.0, 1e-12);
  EXPECT_NEAR(raw[3], 9.0, 1e-12);  // (0,1,0) -> (9,0,0)
}
