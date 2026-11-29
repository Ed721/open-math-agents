#include "nauty.h"
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using M = uint64_t;
using Graph = std::vector<M>;
using Ext = std::array<M, 4>;
int count(M a) { return std::popcount(a); }
M maskBit(int i) { return M(1) << i; }
int take(M &a) {
  int i = std::countr_zero(a);
  a &= a - 1;
  return i;
}
// The input is the complete order-27 catalogue in short graph6 format.
Graph decode(const std::string &s) {
  int n = s.at(0) - 63, k = 0;
  Graph a(n);
  for (int v = 1; v < n; v++)
    for (int u = 0; u < v; u++, k++)
      if ((s.at(1 + k / 6) - 63) & (32 >> (k % 6)))
        a[u] |= maskBit(v), a[v] |= maskBit(u);
  return a;
}
std::string encode(const Graph &g) {
  std::string s(1 + (g.size() * (g.size() - 1) / 2 + 5) / 6, 63);
  s[0] += int(g.size());
  int k = 0;
  for (int v = 1; v < (int)g.size(); v++)
    for (int u = 0; u < v; u++, k++)
      if (g[v] & maskBit(u))
        s[1 + k / 6] += 32 >> (k % 6);
  return s;
}
bool independent(const Graph &a, M s, int k) {
  if (k <= 0)
    return true;
  while (count(s) >= k) {
    int v = take(s);
    if (independent(a, s & ~a[v], k - 1))
      return true;
  }
  return false;
}
// On the 22 common nonneighbors, align two degree-four rooted halves.
// The last two labels are the roots. Add every triangle-free cross edge.
Graph glue(const Graph &h, Ext l, Ext r) {
  Graph a = h;
  a.resize(32);
  auto edge = [&](int u, int v) {
    a[u] |= maskBit(v);
    a[v] |= maskBit(u);
  };
  for (int i = 0; i < 4; i++) {
    edge(30, 22 + i);
    edge(31, 26 + i);
    for (M b = l[i]; b;)
      edge(22 + i, take(b));
    for (M b = r[i]; b;)
      edge(26 + i, take(b));
    for (int j = 0; j < 4; j++)
      if (!(l[i] & r[j]))
        edge(22 + i, 26 + j);
  }
  return a;
}

using Perm = std::array<int, 22>;
std::vector<Perm> generators;
void automorphism(int, int *p, int *, int, int, int) {
  Perm copied;
  std::copy_n(p, 22, copied.begin());
  generators.push_back(copied);
}
Ext moved(Ext e, const Perm &p) {
  Ext f{};
  for (int i = 0; i < 4; i++)
    for (M q = e[i]; q;)
      f[i] |= maskBit(p[take(q)]);
  std::sort(f.begin(), f.end());
  return f;
}
// Enumerate the orbit of this four-neighborhood attachment on canonical labels.
auto canon(const Graph &h, const Ext &e) {
  static DEFAULTOPTIONS_GRAPH(options);
  options.getcanon = TRUE;
  options.userautomproc = automorphism;
  std::array<graph, 22> g, cg;
  EMPTYGRAPH(g.data(), 1, 22);
  for (int i = 0; i < 22; i++)
    for (M q = h[i]; q;) {
      int j = take(q);
      if (i < j)
        ADDONEEDGE(g.data(), i, j, 1);
    }
  Perm lab, plen, orbits, inv{};
  statsblk stats;
  generators.clear();
  densenauty(g.data(), lab.data(), plen.data(), orbits.data(), &options, &stats,
             1, 22, cg.data());
  if (stats.errstatus)
    std::abort();
  for (int i = 0; i < 22; i++)
    inv[lab[i]] = i;
  auto base = moved(e, inv);
  std::set<Ext> all{base};
  std::vector<Ext> queue{base};
  while (!queue.empty()) {
    auto f = queue.back();
    queue.pop_back();
    for (const auto &old_gen : generators) {
      Perm canonical_gen{};
      for (int i = 0; i < 22; i++)
        canonical_gen[i] = inv[old_gen[lab[i]]];
      auto k = moved(f, canonical_gen);
      if (all.insert(k).second)
        queue.push_back(k);
    }
  }
  Graph hcanon(22);
  for (int i = 0; i < 22; i++)
    for (M q = h[lab[i]]; q;)
      hcanon[i] |= maskBit(inv[take(q)]);
  return std::make_pair(hcanon, all);
}
std::map<int, long long> optionalhist, sizes;
long long actual = 0;

long long examined = 0, third = 0;
bool matching(const Graph &a, M q) {
  if (!q)
    return true;
  auto x = take(q);
  for (auto next = q & a[x]; next;) {
    auto y = take(next);
    if (matching(a, q ^ maskBit(y)))
      return true;
  }
  return false;
}
// Test the necessary private-neighbor and bare-matching conditions on W.
void check(const Graph &a, M w) {
  M outward = 0, needs = 0;
  for (auto q = w; q;) {
    auto v = take(q);
    auto n = a[v] & ~w;
    auto d = count(n);
    if (d < 3 || d > 4 || (outward & n))
      return;
    outward |= n;
    if (d == 3)
      needs |= maskBit(v);
  }
  if (matching(a, needs))
    sizes[count(w)]++;
}
void choose(const Graph &a, M w, int next, int left) {
  if (!left) {
    check(a, w);
    return;
  }
  for (int v = next; v <= 30 - left; v++)
    choose(a, w | maskBit(v), v + 1, left - 1);
}
// A valid third neighborhood is an independent four-set disjoint from
// the two existing ones and meeting every independent eight-set in T.
void thirdSets(const Graph &a) {
  M t = (maskBit(30) - 1), d = t & ~(a[30] | a[31]);
  std::vector<M> independent8;
  auto all8 = [&](auto self, M r, M q, int k) -> void {
    if (k == 0) {
      independent8.push_back(q);
      return;
    }
    while (count(r) >= k) {
      auto v = take(r);
      self(self, r & ~a[v], q | maskBit(v), k - 1);
    }
  };
  all8(all8, t, 0, 8);
  for (M x = d; x;) {
    int i = take(x);
    for (M y = x & ~a[i]; y;) {
      int j = take(y);
      for (M z = y & ~a[j]; z;) {
        int k = take(z);
        for (M u = z & ~a[k]; u;) {
          int l = take(u);
          M q = maskBit(i) | maskBit(j) | maskBit(k) | maskBit(l);
          if (std::all_of(independent8.begin(), independent8.end(),
                          [&](M set) { return set & q; }))
            third++;
        }
      }
    }
  }
}
void subsets(Graph &a, const std::vector<std::pair<int, int>> &edges,
             int first) {
  if (first == (int)edges.size()) {
    examined++;
    if (independent(a, maskBit(32) - 1, 9))
      return;
    actual++;
    for (int k = 0; k <= 6; k++)
      choose(a, maskBit(30) | maskBit(31), 0, k);
    thirdSets(a);
    return;
  }
  subsets(a, edges, first + 1);
  auto [v, w] = edges[first];
  a[v] ^= maskBit(w);
  a[w] ^= maskBit(v);
  subsets(a, edges, first + 1);
  a[v] ^= maskBit(w);
  a[w] ^= maskBit(v);
}
int main() {
  std::map<Graph, std::set<Ext>> groups;
  std::string s;
  int graphs = 0, low = 0;
  long long tests = 0, valid = 0;
  while (std::getline(std::cin, s)) {
    if (s.size() != 60 || s.front() != 90) {
      std::cerr << "Expected a 27-vertex graph6 row.\n";
      return 2;
    }
    auto a = decode(s);
    ++graphs;
    for (int v = 0; v < 27; v++)
      if (count(a[v]) == 4) {
        low++;
        std::vector<int> t, n;
        for (int i = 0; i < 27; i++)
          if (i != v)
            (a[v] & maskBit(i) ? n : t).push_back(i);
        Graph h(22);
        Ext e{};
        for (int i = 0; i < 22; i++) {
          for (int j = 0; j < 22; j++)
            if (a[t[i]] & maskBit(t[j]))
              h[i] |= maskBit(j);
          for (int j = 0; j < 4; j++)
            if (a[t[i]] & maskBit(n[j]))
              e[j] |= maskBit(i);
        }
        auto [hc, extensions] = canon(h, e);
        groups[hc].insert(extensions.begin(), extensions.end());
      }
  }
  for (auto &[h, extensions] : groups) {
    for (auto it = extensions.begin(); it != extensions.end(); ++it)
      for (auto jt = it; jt != extensions.end(); ++jt) {
        auto a = glue(h, *it, *jt);
        tests++;
        if (independent(a, maskBit(32) - 1, 9))
          continue;
        std::vector<std::pair<int, int>> cross;
        for (int i = 22; i < 26; i++)
          for (int j = 26; j < 30; j++)
            if (a[i] & maskBit(j))
              cross.emplace_back(i, j);
        optionalhist[cross.size()]++;
        subsets(a, cross, 0);
        if (++valid == 1)
          std::cout << "First valid graph6 " << encode(a) << "\n";
      }
  }
  std::cout << "Cross realizations examined " << examined << " third sets "
            << third << "\n";
  std::cout << "Actual labeled amalgams " << actual << "\n";
  for (auto [n, k] : optionalhist)
    std::cout << "cross " << n << " count " << k << "\n";
  for (auto [n, k] : sizes)
    std::cout << "candidate W size " << n << " count " << k << "\n";
  std::cout << "census " << graphs << " rooted " << low << " core types "
            << groups.size() << " gluings " << tests << " viable " << valid
            << "\n";
  return !(graphs == 477142 && low == 625 && groups.size() == 71 &&
           tests == 11711 && valid == 248 && examined == 3536 &&
           actual == 540 && sizes.size() == 1 && sizes[2] == 540 && third == 0);
}
