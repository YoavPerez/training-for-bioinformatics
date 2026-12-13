#include "cppf/scan_file.hpp"

#include <atomic>
#include <stdexcept>

namespace cppf {

namespace {
std::atomic<int> g_open_files{0};
}

namespace detail {
std::FILE* openCounted(const std::string& path) {
  std::FILE* f = std::fopen(path.c_str(), "rb");
  if (f != nullptr) ++g_open_files;
  return f;
}

void CountedFileCloser::operator()(std::FILE* f) const noexcept {
  if (f != nullptr) {
    std::fclose(f);
    --g_open_files;
  }
}
}  // namespace detail

int ScanFile::openCount() noexcept { return g_open_files.load(); }

ScanFile::ScanFile(const std::string& path) : file_(detail::openCounted(path)), path_(path) {
  if (!file_) throw std::runtime_error("cannot open " + path);
}

bool ScanFile::isOpen() const noexcept { return static_cast<bool>(file_); }

std::size_t ScanFile::numPoints() const {
  if (!file_) throw std::logic_error("ScanFile is not open");
  const long here = std::ftell(file_.get());
  std::fseek(file_.get(), 0, SEEK_END);
  const long bytes = std::ftell(file_.get());
  std::fseek(file_.get(), here, SEEK_SET);
  return static_cast<std::size_t>(bytes) / sizeof(PointXYZI);
}

std::vector<PointXYZI> ScanFile::readAll() {
  if (!file_) throw std::logic_error("ScanFile is not open");
  std::vector<PointXYZI> points(numPoints());
  std::fseek(file_.get(), 0, SEEK_SET);
  const std::size_t n = std::fread(points.data(), sizeof(PointXYZI), points.size(), file_.get());
  points.resize(n);
  return points;
}

}  // namespace cppf
