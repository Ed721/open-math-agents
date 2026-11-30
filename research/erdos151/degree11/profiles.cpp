// Compute safe deletion costs for all available anchor set sizes.
// Input: graph6 link graphs. Output: distinct cost vectors, one per line.
#include <algorithm>
#include <array>
#include <bit>
#include <iostream>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>

constexpr int degree_cap = 11;
constexpr int absent = 1000;
using Costs = std::array<int, degree_cap + 2>;

int small_ramsey_lower(int order) {
  // Exact H for 0,...,8, the only possible unique-contact group sizes.
  constexpr std::array<int, 9> values{0, 1, 1, 2, 2, 2, 3, 3, 3};
  return values.at(order);
}

int double_saving(int exterior_count) {
  int best = exterior_count;
  for (int s = 1; s <= exterior_count; ++s)
    best = std::min(best, exterior_count - s + 2 * small_ramsey_lower(s));
  return best;
}

int main() {
  std::array<int, 12> counts{};
  std::set<Costs> profiles;
  for (std::string code; std::cin >> code;) {
    int q = code.at(0) - 63;
    if (q < 8 || q > 11 || code.size() != 1u + (q * (q - 1) / 2 + 5) / 6)
      throw std::runtime_error("Unexpected link graph");
    std::array<unsigned, 11> neighbors{};
    int edges = 0, pos = 0;
    for (int j = 1; j < q; ++j)
      for (int i = 0; i < j; ++i, ++pos) {
        if (((code.at(1 + pos / 6) - 63) >> (5 - pos % 6)) & 1) {
          neighbors[i] |= 1u << j;
          neighbors[j] |= 1u << i;
          ++edges;
        }
      }
    if (2 * edges < 3 * q)
      continue;
    std::vector<int> leaf_cost(q);
    bool possible = true;
    int savings = 0;
    for (int i = 0; i < q; ++i) {
      int h = std::popcount(neighbors[i]);
      if (h < 2 || h > q - 4) {
        possible = false;
        break;
      }
      // The actual core codegree c is <=h, and a marked reciprocal link
      // gives at least max(3,7-c) exterior core incidences at this anchor.
      savings += double_saving(std::max(3, 7 - h));
      leaf_cost[i] = degree_cap - h - small_ramsey_lower(std::max(0, 7 - h));
    }
    if (!possible)
      continue;
    ++counts[q];
    Costs cost;
    cost.fill(absent);
    cost[q] = 1 + q * degree_cap - 2 * edges - (savings + 1) / 2;
    for (unsigned chosen = 1; chosen < (1u << q); ++chosen) {
      bool independent = true;
      std::vector<int> leaves;
      for (unsigned m = chosen; m; m &= m - 1) {
        int i = std::countr_zero(m);
        if (neighbors[i] & chosen) {
          independent = false;
          break;
        }
        leaves.push_back(leaf_cost[i]);
      }
      if (!independent)
        continue;
      std::sort(leaves.begin(), leaves.end());
      int deletion = 1 + degree_cap - static_cast<int>(leaves.size());
      cost[1] = std::min(cost[1], deletion);
      for (size_t i = 0; i < leaves.size(); ++i) {
        deletion += leaves[i];
        cost[i + 2] = std::min(cost[i + 2], deletion);
      }
    }
    profiles.insert(cost);
  }
  if (counts[8] != 23 || counts[9] != 146 || counts[10] != 2232 ||
      counts[11] != 25266)
    throw std::runtime_error("Incomplete link census");
  for (const auto &row : profiles) {
    for (int r = 1; r <= 12; ++r)
      std::cout << row[r] << (r == 12 ? '\n' : ' ');
  }
  std::cerr << "Checked " << (counts[8] + counts[9] + counts[10] + counts[11])
            << " dense links.\n";
}
