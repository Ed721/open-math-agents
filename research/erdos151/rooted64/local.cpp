// Keep inside graphs whose links can arise from some marked link at each vertex.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include "nauty.h"

struct Graph {
  int order;
  int size = 0;
  std::array<unsigned, 16> neighbors{};

  explicit Graph(const std::string &code) : order(code.at(0) - 63) {
    if (order < 1 || order > 13 ||
        code.size() != 1u + (order * (order - 1) / 2 + 5) / 6)
      throw std::runtime_error("Invalid graph6 record");
    int pos = 0;
    for (int v = 1; v < order; ++v)
      for (int u = 0; u < v; ++u, ++pos)
        if (((code.at(1 + pos / 6) - 63) >> (5 - pos % 6)) & 1) {
          neighbors[u] |= 1u << v;
          neighbors[v] |= 1u << u;
          ++size;
        }
  }
};

std::unordered_map<std::uint64_t, std::uint64_t> canonical_keys;

std::uint64_t induced_key(const Graph &input, unsigned selected) {
  int n = std::popcount(selected);
  if (n <= 1)
    return n;
  if (n > 9)
    throw std::runtime_error("Unexpected degree above nine");
  std::array<int, 9> vertices{};
  for (int i = 0; i < n; ++i) {
    vertices[i] = std::countr_zero(selected);
    selected &= selected - 1;
  }
  graph adjacency[9]{}, canonical[9]{};
  std::uint64_t raw = n;
  int pos = 4;
  for (int v = 1; v < n; ++v)
    for (int u = 0; u < v; ++u, ++pos)
      if ((input.neighbors[vertices[u]] >> vertices[v]) & 1u) {
        ADDONEEDGE(adjacency, u, v, 1);
        raw |= std::uint64_t{1} << pos;
      }
  if (auto found = canonical_keys.find(raw); found != canonical_keys.end())
    return found->second;

  int labeling[9], partition[9], orbits[9];
  DEFAULTOPTIONS_GRAPH(options);
  options.getcanon = TRUE;
  statsblk stats;
  densenauty(adjacency, labeling, partition, orbits, &options, &stats, 1, n, canonical);
  if (stats.errstatus)
    throw std::runtime_error("nauty canonicalization failed");

  std::uint64_t key = n;
  pos = 4;
  for (int v = 1; v < n; ++v)
    for (int u = 0; u < v; ++u, ++pos)
      if (ISELEMENT(GRAPHROW(canonical, u, 1), v))
        key |= std::uint64_t{1} << pos;
  canonical_keys.emplace(raw, key);
  return key;
}

int main() {
  std::map<std::uint64_t, int> minimum_order;
  for (int degree : {8, 9}) {
    std::ifstream links("marked" + std::to_string(degree) + ".g6");
    if (!links)
      throw std::runtime_error("Missing marked-link file");
    int count = 0;
    for (std::string code; links >> code;) {
      Graph link(code);
      if (link.order != degree)
        throw std::runtime_error("Wrong order in marked-link file");
      ++count;
      for (unsigned mask = 0; mask < (1u << degree); ++mask)
        minimum_order.try_emplace(induced_key(link, mask), degree);
    }
    if (count != (degree == 8 ? 7 : 61))
      throw std::runtime_error("Unexpected marked-link count");
  }

  std::uint64_t total = 0, feasible = 0;
  for (std::string code; std::cin >> code;) {
    Graph inside(code);
    ++total;
    int degree_sum = 0;
    int required_spokes = 0;
    bool possible = true;
    for (int v = 0; v < inside.order; ++v) {
      unsigned mask = inside.neighbors[v];
      auto found = minimum_order.find(induced_key(inside, mask));
      if (found == minimum_order.end()) {
        possible = false;
        break;
      }
      degree_sum += found->second;
      required_spokes = std::max(required_spokes, found->second - std::popcount(mask));
    }
    if (!possible)
      continue;
    unsigned sizes = 0;
    for (int s = 4; s <= 9; ++s)
      if (s >= required_spokes && 4 * inside.order + 3 * s <= 64 &&
          degree_sum + s + (s + 1) / 2 - inside.size <= 64)
        sizes |= 1u << s;
    if (sizes) {
      ++feasible;
      std::cout << code << ' ' << sizes << ' ' << degree_sum << ' ' << inside.size << '\n';
    }
  }
  std::cerr << total << " candidates; " << feasible << " locally feasible\n";
}
