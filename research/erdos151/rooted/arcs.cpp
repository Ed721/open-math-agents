// Search for orientations certifying a uniform rooted coloring. Output only
// the graph6 codes still requiring another argument, one per line.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

struct Arc {
  int tail, head;
};

class Instance {
  using Triangle = std::array<int, 3>;
  int n;
  bool adjacent[16][16]{};
  std::vector<Triangle> triangles;
  std::vector<Arc> chosen;

  bool blue(int a, int b) const {
    for (auto [tail, head] : chosen)
      if ((tail == a && head == b) || (head == a && tail == b))
        return true;
    return false;
  }

  bool can_add(int tail, int head) const {
    for (auto [old_tail, old_head] : chosen) {
      if (old_head == head || (old_head == tail && old_tail == head))
        return false;
      if (adjacent[old_head][head] && old_head != tail && old_tail != head &&
          old_tail != tail && !adjacent[tail][old_head] &&
          !adjacent[old_tail][head])
        return false;
    }
    for (int v = 0; v < n; ++v)
      if (blue(v, tail) && blue(v, head))
        return false;
    return true;
  }

  // Check the actual heads and triangle conditions independently of the
  // incremental pruning. Four endpoints with repetitions are allowed.
  bool valid() const {
    for (const auto &t : triangles) {
      int blue_count = blue(t[0], t[1]) + blue(t[1], t[2]) + blue(t[0], t[2]);
      if (blue_count == 0 || blue_count == 3)
        return false;
    }
    for (size_t i = 0; i < chosen.size(); ++i) {
      auto a = chosen[i];
      if (!adjacent[a.tail][a.head])
        return false;
      for (size_t j = 0; j < i; ++j) {
        auto b = chosen[j];
        if (a.head == b.head || (a.head == b.tail && a.tail == b.head))
          return false;
        if (!adjacent[a.head][b.head] || blue(a.head, b.head))
          continue;
        const std::array<int, 4> points{a.tail, a.head, b.tail, b.head};
        bool contains_triangle = false;
        for (int x : points)
          for (int y : points)
            for (int z : points)
              contains_triangle |=
                  adjacent[x][y] && adjacent[y][z] && adjacent[z][x];
        if (!contains_triangle)
          return false;
      }
    }
    return true;
  }

public:
  explicit Instance(const std::string &code) : n(code.at(0) - 63) {
    if (n <= 0 || n >= 16 || code.size() != 1u + (n * (n - 1) / 2 + 5) / 6)
      throw std::runtime_error("invalid graph6 input");
    int pos = 0;
    for (int j = 1; j < n; ++j)
      for (int i = 0; i < j; ++i, ++pos)
        adjacent[j][i] = adjacent[i][j] =
            ((code.at(1 + pos / 6) - 63) >> (5 - pos % 6)) & 1;
    for (int i = 0; i < n; ++i)
      for (int j = i + 1; j < n; ++j)
        for (int k = j + 1; k < n; ++k)
          if (adjacent[i][j] && adjacent[i][k] && adjacent[j][k])
            triangles.push_back({i, j, k});
  }

  bool solve() {
    std::vector<Arc> best;
    for (const auto &t : triangles) {
      if (blue(t[0], t[1]) || blue(t[1], t[2]) || blue(t[0], t[2]))
        continue;
      std::vector<Arc> choices;
      for (int tail : t)
        for (int head : t)
          if (tail != head && can_add(tail, head))
            choices.push_back({tail, head});
      if (choices.empty())
        return false;
      if (best.empty() || choices.size() < best.size())
        best = choices;
    }
    if (best.empty()) {
      if (!valid())
        throw std::runtime_error("invalid orientation certificate");
      return true;
    }
    for (auto arc : best) {
      chosen.push_back(arc);
      if (solve())
        return true;
      chosen.pop_back();
    }
    return false;
  }
};

int main() {
  std::uint64_t total = 0, certified = 0;
  for (std::string code; std::cin >> code;) {
    ++total;
    if (Instance(code).solve())
      ++certified;
    else
      std::cout << code << '\n';
  }
  std::cerr << total << " graphs, " << certified << " orientations, "
            << (total - certified) << " remaining\n";
}
