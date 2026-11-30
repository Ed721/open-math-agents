// Search for orientations certifying a uniform rooted coloring. Output only
// the graph6 codes still requiring another argument, one per line.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdlib>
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
  unsigned neighbors[16]{}, blue_neighbors[16]{}, heads_by_tail[16]{},
      heads_with_tail_adjacent[16]{}, used_heads=0;

  void set(Arc a, bool add) {
    const unsigned head = 1u << a.head;
    blue_neighbors[a.head] ^= 1u << a.tail;
    blue_neighbors[a.tail] ^= head;
    heads_by_tail[a.tail] ^= head;
    used_heads ^= head;
    for (unsigned mask = neighbors[a.tail]; mask; mask &= mask - 1)
      heads_with_tail_adjacent[std::countr_zero(mask)] ^= head;
    if (add) chosen.push_back(a);
    else chosen.pop_back();
  }

  bool blue(int a, int b) const {
    for (auto [tail, head] : chosen)
      if ((tail == a && head == b) || (head == a && tail == b))
        return true;
    return false;
  }

  bool can_add(int tail, int head) const {
    if (used_heads & (1u << head))
      return false;
    if (blue_neighbors[tail] & blue_neighbors[head])
      return false;
    const unsigned compatible = (1u << tail) | neighbors[tail] |
        heads_by_tail[tail] | heads_by_tail[head] | heads_with_tail_adjacent[head];
    return !(neighbors[head] & used_heads & ~compatible);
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
      for (int j = 0; j < n; ++j)
        if (adjacent[i][j])
          neighbors[i] |= 1u << j;
    for (int i = 0; i < n; ++i)
      for (int j = i + 1; j < n; ++j)
        for (int k = j + 1; k < n; ++k)
          if (adjacent[i][j] && adjacent[i][k] && adjacent[j][k])
            triangles.push_back({i, j, k});
  }

  bool solve() {
    std::array<Arc, 6> best;
    int best_count = 7;
    for (const auto &t : triangles) {
      if ((blue_neighbors[t[0]] & ((1u << t[1]) | (1u << t[2]))) ||
          (blue_neighbors[t[1]] & (1u << t[2])))
        continue;
      std::array<Arc, 6> choices;
      int count = 0;
      for (int tail : t)
        for (int head : t)
          if (tail != head && can_add(tail, head))
            choices[count++] = {tail, head};
      if (count == 0)
        return false;
      if (count < best_count) {
        std::copy_n(choices.begin(), count, best.begin());
        best_count = count;
        if (count == 1)
          break;
      }
    }
    if (best_count == 7) {
      if (!valid())
        throw std::runtime_error("invalid orientation certificate");
      return true;
    }
    for (int i = 0; i < best_count; ++i) {
      set(best[i], true);
      if (solve()) return true;
      set(best[i], false);
    }
    return false;
  }
};

int main() {
  std::uint64_t total = 0, certified = 0;
  for (std::string code; std::cin >> code;) {
    ++total;
    if (getenv("ARC_PROGRESS") && total % 5000000 == 0)
      std::cerr << total << " processed, " << total - certified - 1 << " remaining so far\n";
    if (Instance(code).solve())
      ++certified;
    else
      std::cout << code << '\n';
  }
  std::cerr << total << " graphs, " << certified << " orientations, "
            << (total - certified) << " remaining\n";
}
