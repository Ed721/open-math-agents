// Independent replay of the order-nine triangle transversal certificate.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <string>
#include <vector>
struct G {
  int n;
  std::vector<std::pair<int, int>> edges;
  std::vector<int> triangles;
  std::array<int, 10> adj{};
  std::array<std::array<int, 10>, 10> ids{};
};
G decode(const std::string &code) {
  G g;
  g.n = code[0] - 63;
  int idx = 0;
  assert(g.n > 0 && g.n <= 10);
  assert(code.size() == 1u + (g.n * (g.n - 1) / 2 + 5) / 6);
  for (int v = 0; v < g.n; v++)
    for (int u = 0; u < v; u++, idx++)
      if ((code[1 + idx / 6] - 63) & (1 << (5 - idx % 6))) {
        g.ids[u][v] = g.ids[v][u] = g.edges.size();
        g.edges.push_back({u, v});
        g.adj[u] |= 1 << v;
        g.adj[v] |= 1 << u;
      }
  for (auto [u, v] : g.edges)
    for (int w = v + 1; w < g.n; w++)
      if ((g.adj[u] & g.adj[v]) & (1 << w)) {
        assert(!(g.adj[u] & g.adj[v] & g.adj[w]));
        g.triangles.push_back((1 << u) | (1 << v) | (1 << w));
      }
  return g;
}
bool easy(const G &g) {
  const int full = (1 << g.n) - 1;
  for (int clique = 0; clique <= full; clique++) {
    if (std::popcount((unsigned)clique) > 3)
      continue;
    bool valid = true;
    for (int r = 0; r < g.n; r++)
      if ((clique & (1 << r)) && (((1 << r) | g.adj[r]) & clique) != clique) {
        valid = false;
        break;
      }
    if (!valid)
      continue;
    int remaining = full ^ clique;
    if (std::none_of(g.triangles.begin(), g.triangles.end(),
                     [&](int t) { return (remaining & t) == t; }))
      return true;
    for (int r = 0; r < g.n; r++)
      if ((remaining & (1 << r)) &&
          (((1 << r) | g.adj[r]) & remaining) == remaining)
        return true;
  }
  return false;
}
bool verify(const G &g, uint64_t red, const std::vector<int> &palette) {
  const int full = (1 << g.n) - 1;
  if (red >> g.edges.size())
    return false;
  for (auto [u, v] : g.edges)
    for (int w = v + 1; w < g.n; w++)
      if ((g.adj[u] & g.adj[v]) & (1 << w)) {
        int a = (red >> g.ids[u][v]) & 1, b = (red >> g.ids[u][w]) & 1,
            c = (red >> g.ids[v][w]) & 1;
        if (a == b && a == c)
          return false;
      }
  std::vector<int> allowed;
  for (int m = 0; m <= full; m++) {
    bool triangle_free = std::none_of(g.triangles.begin(), g.triangles.end(),
                                      [&](int t) { return (m & t) == t; });
    if (!triangle_free) {
      if (palette[m] != -1)
        return false;
      continue;
    }
    if (palette[m] < 0 || (palette[m] & ~m))
      return false;
    allowed.push_back(m);
    for (auto [u, v] : g.edges) {
      int ends = (1 << u) | (1 << v);
      if ((m & ends) == ends &&
          (palette[m] & ends) == (((red >> g.ids[u][v]) & 1) ? ends : 0))
        return false;
    }
  }
  for (int a : allowed)
    for (int b : allowed) {
      if (b > a)
        break;
      int common = a & b;
      if (!(palette[a] & palette[b]) || !(common & ~(palette[a] | palette[b])))
        continue;
      bool has_edge = false;
      for (int s = common; s; s &= s - 1) {
        int v = std::countr_zero((unsigned)s);
        if (g.adj[v] & common) {
          has_edge = true;
          break;
        }
      }
      if (!has_edge)
        return false;
    }
  return true;
}
int main(int argc, char **argv) {
  assert(argc == 2);
  std::ifstream graph_list(argv[1]);
  assert(graph_list.is_open());
  std::set<std::string> seen, needed;
  int total = 0, checked = 0;
  for (std::string g; graph_list >> g;) {
    assert(g.size() && g[0] - 63 == 9 && seen.insert(g).second);
    total++;
    if (!easy(decode(g)))
      assert(needed.insert(g).second);
  }
  for (std::string code; std::cin >> code;) {
    assert(needed.erase(code) == 1);
    auto graph = decode(code);
    uint64_t red;
    assert(bool(std::cin >> red));
    std::vector<int> palette(1 << graph.n);
    for (int &x : palette)
      assert(bool(std::cin >> x));
    assert(verify(graph, red, palette));
    checked++;
  }
  assert(needed.empty());
  assert(total == 103164 && checked == 16012);
  std::cout << "verified " << total << " graphs, including " << checked
            << " independent palette replays\n";
}
