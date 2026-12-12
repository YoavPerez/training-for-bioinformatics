// Module 0b acceptance tests, basic tier: ring buffer, RAII scan file.
// The timed buffer and the Eigen statistics are the deep dive: test_cpp_foundations_deep.cpp.
#include <gtest/gtest.h>

#include <cstdio>
#include <filesystem>
#include <memory>
#include <string>
#include <type_traits>
#include <vector>

#include "cppf/ring_buffer.hpp"
#include "cppf/scan_file.hpp"

using namespace cppf;

// ---------------------------------------------------------------- RingBuffer
TEST(M0bRingBuffer, FifoOrderAndSize) {
  RingBuffer<int, 3> rb;
  EXPECT_TRUE(rb.empty());
  EXPECT_FALSE(rb.push(1));
  EXPECT_FALSE(rb.push(2));
  EXPECT_EQ(rb.size(), 2u);
  EXPECT_EQ(rb[0], 1);
  EXPECT_EQ(rb[1], 2);
  EXPECT_EQ(rb.pop(), 1);
  EXPECT_EQ(rb.pop(), 2);
  EXPECT_FALSE(rb.pop().has_value());
}

TEST(M0bRingBuffer, OverwritesOldestWhenFull) {
  RingBuffer<int, 3> rb;
  for (int i = 1; i <= 3; ++i) rb.push(i);
  EXPECT_TRUE(rb.full());
  EXPECT_TRUE(rb.push(4));  // overwrote 1
  std::vector<int> seen;
  rb.forEach([&](int v) { seen.push_back(v); });
  EXPECT_EQ(seen, (std::vector<int>{2, 3, 4}));
  EXPECT_EQ(rb.size(), 3u);
}

TEST(M0bRingBuffer, WrapsAroundManyTimes) {
  RingBuffer<int, 4> rb;
  for (int i = 0; i < 1000; ++i) rb.push(i);
  EXPECT_EQ(rb[0], 996);
  EXPECT_EQ(rb[3], 999);
  EXPECT_THROW(rb[4], std::out_of_range);
}

TEST(M0bRingBuffer, WorksWithMoveOnlyTypes) {
  static_assert(!std::is_copy_constructible_v<std::unique_ptr<int>>);
  RingBuffer<std::unique_ptr<int>, 2> rb;
  rb.push(std::make_unique<int>(7));
  rb.push(std::make_unique<int>(8));
  rb.push(std::make_unique<int>(9));  // drops 7
  auto first = rb.pop();
  ASSERT_TRUE(first.has_value());
  EXPECT_EQ(**first, 8);
  EXPECT_EQ(*rb[0], 9);
}

// ---------------------------------------------------------------- ScanFile
namespace {
std::string writeScan(const std::vector<PointXYZI>& pts) {
  const auto path =
      std::filesystem::temp_directory_path() / ("m0b_scan_" + std::to_string(pts.size()) + ".bin");
  std::FILE* f = std::fopen(path.string().c_str(), "wb");
  std::fwrite(pts.data(), sizeof(PointXYZI), pts.size(), f);
  std::fclose(f);
  return path.string();
}
}  // namespace

TEST(M0bScanFile, ReadsPoints) {
  const std::vector<PointXYZI> pts{{1, 2, 3, 0.5f}, {4, 5, 6, 0.25f}, {-1, 0, 1, 1.0f}};
  ScanFile scan(writeScan(pts));
  EXPECT_TRUE(scan.isOpen());
  EXPECT_EQ(scan.numPoints(), 3u);
  const auto read = scan.readAll();
  ASSERT_EQ(read.size(), 3u);
  EXPECT_FLOAT_EQ(read[1].y, 5.0f);
  EXPECT_FLOAT_EQ(read[2].intensity, 1.0f);
  EXPECT_EQ(scan.readAll().size(), 3u) << "readAll must start from the beginning every time";
}

TEST(M0bScanFile, MissingFileThrowsAndLeaksNothing) {
  const int before = ScanFile::openCount();
  try {
    ScanFile scan("/definitely/not/here.bin");
    FAIL() << "expected an exception";
  } catch (const std::runtime_error& e) {
    EXPECT_NE(std::string(e.what()).find("not/here.bin"), std::string::npos);
  }
  EXPECT_EQ(ScanFile::openCount(), before);
}

TEST(M0bScanFile, MoveOnlyAndNoLeaks) {
  static_assert(!std::is_copy_constructible_v<ScanFile>, "ScanFile must not be copyable");
  static_assert(!std::is_copy_assignable_v<ScanFile>, "ScanFile must not be copy-assignable");
  static_assert(std::is_nothrow_move_constructible_v<ScanFile>, "moves must be noexcept");
  static_assert(std::is_nothrow_move_assignable_v<ScanFile>, "moves must be noexcept");
  const std::string path = writeScan({{0, 0, 0, 0}, {1, 1, 1, 1}});
  const int before = ScanFile::openCount();
  {
    ScanFile a(path);
    EXPECT_EQ(ScanFile::openCount(), before + 1);
    ScanFile b(std::move(a));
    EXPECT_FALSE(a.isOpen());  // NOLINT(bugprone-use-after-move): checking the moved-from state
    EXPECT_TRUE(b.isOpen());
    EXPECT_EQ(ScanFile::openCount(), before + 1);
    ScanFile c(path);
    c = std::move(b);  // c's own file must be closed, not leaked
    EXPECT_EQ(ScanFile::openCount(), before + 1);
    std::vector<ScanFile> files;
    for (int i = 0; i < 10; ++i) files.emplace_back(path);  // reallocation moves elements
    EXPECT_EQ(ScanFile::openCount(), before + 11);
  }
  EXPECT_EQ(ScanFile::openCount(), before);
}
