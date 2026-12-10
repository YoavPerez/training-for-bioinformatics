// Module 6b (provided): the Scan Context descriptor of every scan of a drive, plus the Scan Context
// retrieval baseline, for training and evaluating a learned place-recognition descriptor.
//
// Usage: scan_context_dump <drive_dir> <out_dir> [--exclude-recent n] [--candidates k]
//
// Writes, in scan order (uses your module 6 makeScanContext and scanContextDistance):
//   <out_dir>/scan_context.npy  float32 (N, num_rings, num_sectors), one descriptor per scan.
//   <out_dir>/sc_top1.csv       "query,match,distance": the best match of every scan k among
//                               scans 0 .. k - n (default n = 300: 30 s at 10 Hz, so only
//                               revisits count): the smallest scanContextDistance over the
//                               whole database (exhaustive, the fair baseline). With
//                               --candidates k > 0, the two-phase search of the Scan Context
//                               paper (Section III-C) instead: only the k database scans with
//                               the nearest ring key (fraction of occupied bins per ring).
#include <algorithm>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

#include "slam/io/kitti.hpp"
#include "slam/loop/scan_context.hpp"

using namespace slam;
namespace fs = std::filesystem;

namespace {

// Writes a C-ordered float32 array in NumPy's .npy format (version 1.0).
void writeNpy(const std::string& path, const std::vector<float>& data,
              const std::vector<int>& shape) {
  std::string dims;
  for (const int d : shape) dims += std::to_string(d) + ", ";
  std::string header = "{'descr': '<f4', 'fortran_order': False, 'shape': (" + dims + "), }";
  const std::size_t unpadded = 10 + header.size() + 1;  // magic + version + length, header, '\n'
  header.append((64 - unpadded % 64) % 64, ' ');
  header += '\n';
  std::ofstream out(path, std::ios::binary);
  out.write("\x93NUMPY\x01\x00", 8);
  const auto len = static_cast<std::uint16_t>(header.size());
  const char len_bytes[2] = {static_cast<char>(len & 0xff), static_cast<char>(len >> 8)};
  out.write(len_bytes, 2);
  out.write(header.data(), static_cast<std::streamsize>(header.size()));
  out.write(reinterpret_cast<const char*>(data.data()),
            static_cast<std::streamsize>(data.size() * sizeof(float)));
}

Eigen::VectorXd ringKey(const loop::Descriptor& d) {
  return (d.array() != 0.0).cast<double>().rowwise().mean();
}

}  // namespace

int main(int argc, char** argv) {
  const char* usage =
      "usage: scan_context_dump <drive_dir> <out_dir> [--exclude-recent n] [--candidates k]\n";
  if (argc < 3) {
    std::cerr << usage;
    return 2;
  }
  const fs::path drive(argv[1]);
  const fs::path out_dir(argv[2]);
  int exclude_recent = 300, candidates = 0;  // 0: exhaustive
  for (int a = 3; a < argc; ++a) {
    const std::string arg = argv[a];
    if (arg == "--exclude-recent" && a + 1 < argc)
      exclude_recent = std::stoi(argv[++a]);
    else if (arg == "--candidates" && a + 1 < argc)
      candidates = std::stoi(argv[++a]);
    else {
      std::cerr << usage;
      return 2;
    }
  }

  std::vector<fs::path> scans;
  for (const auto& entry : fs::directory_iterator(drive / "velodyne_points" / "data"))
    if (entry.path().extension() == ".bin") scans.push_back(entry.path());
  std::sort(scans.begin(), scans.end());
  if (scans.empty()) {
    std::cerr << "no scans in " << (drive / "velodyne_points" / "data") << "\n";
    return 1;
  }
  fs::create_directories(out_dir);

  const loop::ScanContextConfig config;
  std::vector<loop::Descriptor> descriptors;
  std::vector<Eigen::VectorXd> keys;
  descriptors.reserve(scans.size());
  keys.reserve(scans.size());
  for (const auto& path : scans) {
    descriptors.push_back(loop::makeScanContext(io::readVelodyneBin(path.string()), config));
    keys.push_back(ringKey(descriptors.back()));
  }

  std::vector<float> flat;
  flat.reserve(descriptors.size() * config.num_rings * config.num_sectors);
  for (const auto& d : descriptors)
    for (int r = 0; r < config.num_rings; ++r)
      for (int s = 0; s < config.num_sectors; ++s) flat.push_back(static_cast<float>(d(r, s)));
  writeNpy((out_dir / "scan_context.npy").string(), flat,
           {static_cast<int>(descriptors.size()), config.num_rings, config.num_sectors});

  std::ofstream csv(out_dir / "sc_top1.csv");
  csv << "query,match,distance\n" << std::setprecision(6);
  int queries = 0;
  for (int k = exclude_recent; k < static_cast<int>(descriptors.size()); ++k) {
    const int db_size = k - exclude_recent + 1;
    std::vector<std::pair<double, int>> by_key;
    by_key.reserve(db_size);
    for (int j = 0; j < db_size; ++j) by_key.emplace_back((keys[k] - keys[j]).squaredNorm(), j);
    const int n = candidates > 0 ? std::min(candidates, db_size) : db_size;
    std::partial_sort(by_key.begin(), by_key.begin() + n, by_key.end());
    int best = -1;
    double best_distance = 2.0;
    for (int c = 0; c < n; ++c) {
      const int j = by_key[c].second;
      const double distance = loop::scanContextDistance(descriptors[k], descriptors[j]).distance;
      if (distance < best_distance) {
        best_distance = distance;
        best = j;
      }
    }
    csv << k << ',' << best << ',' << best_distance << '\n';
    ++queries;
  }
  std::cerr << descriptors.size() << " descriptors, " << queries << " queries -> " << out_dir
            << "\n";
  return 0;
}
