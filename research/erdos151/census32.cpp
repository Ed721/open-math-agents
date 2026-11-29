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
M bit(int i) { return M(1) << i; }
int take(M &a) {
  int i = std::countr_zero(a);
  a &= a - 1;
  return i;
}
Graph decode(const std::string &s) {
  int n = s.at(0) - 63, k = 0;
  Graph a(n);
  for (int v = 1; v < n; v++)
    for (int u = 0; u < v; u++, k++)
      if ((s.at(1 + k / 6) - 63) & (32 >> (k % 6)))
        a[u] |= bit(v), a[v] |= bit(u);
  return a;
}
std::string encode(const Graph &g) {
  std::string s(1 + (g.size() * (g.size() - 1) / 2 + 5) / 6, 63);
  s[0] += int(g.size());
  int k = 0;
  for (int v = 1; v < (int)g.size(); v++)
    for (int u = 0; u < v; u++, k++)
      if (g[v] & bit(u))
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
// Use the 22 common nonneighbors first, then each group of four neighbors,
// then the two roots. Add all cross edges that preserve triangle-freeness.
Graph glue(const Graph &h, Ext l, Ext r) {
  Graph a = h;
  a.resize(32);
  auto edge = [&](int u, int v) {
    a[u] |= bit(v);
    a[v] |= bit(u);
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
std::map<int, long long> optionalhist, sizes;
long long actual = 0;

long long examined = 0, third = 0;
bool matching(const Graph &a, M q) {
  if (!q)
    return true;
  auto x = take(q);
  for (auto next = q & a[x]; next;) {
    auto y = take(next);
    if (matching(a, q ^ bit(y)))
      return true;
  }
  return false;
}
// Check disjoint external neighborhoods and the necessary internal bare
// matching.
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
      needs |= bit(v);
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
    choose(a, w | bit(v), v + 1, left - 1);
}
// Test all independent four-sets disjoint from the two given neighborhoods.
void thirdSets(const Graph &a) {
  M t = (bit(30) - 1), d = t & ~(a[30] | a[31]);
  std::vector<M> independent8;
  auto all8 = [&](auto self, M r, M q, int k) -> void {
    if (k == 0) {
      independent8.push_back(q);
      return;
    }
    while (count(r) >= k) {
      auto v = take(r);
      self(self, r & ~a[v], q | bit(v), k - 1);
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
          M q = bit(i) | bit(j) | bit(k) | bit(l);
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
    if (independent(a, bit(32) - 1, 9))
      return;
    actual++;
    for (int k = 0; k <= 6; k++)
      choose(a, bit(30) | bit(31), 0, k);
    thirdSets(a);
    return;
  }
  subsets(a, edges, first + 1);
  auto [v, w] = edges[first];
  a[v] ^= bit(w);
  a[w] ^= bit(v);
  subsets(a, edges, first + 1);
  a[v] ^= bit(w);
  a[w] ^= bit(v);
}

std::set<Ext> attachments(const Graph &h, long long &candidateSum,
                          size_t &maxChoices, long long &pairSum,
                          long long &tripleSum) {
  constexpr int n = 22;
  constexpr unsigned all = (1U << n) - 1;
  std::vector<uint8_t> alpha(all + 1);
  std::vector<unsigned> d;
  for (unsigned q = 1; q <= all; q++) {
    auto v = std::countr_zero(q);
    auto rest = q & (q - 1);
    auto noNeighbors = rest & ~h[v];
    alpha[q] = std::max<int>(alpha[rest], 1 + alpha[noNeighbors]);
    auto k = count(q);
    if (k >= 3 && k == alpha[q])
      d.push_back(q);
  }
  if (alpha[all] != 6)
    std::abort();
  candidateSum += d.size();
  maxChoices = std::max(maxChoices, d.size());
  std::vector<std::vector<int>> pairs(d.size());
  for (size_t i = 0; i < d.size(); i++)
    for (size_t j = i; j < d.size(); j++) {
      if (alpha[all ^ (d[i] | d[j])] <= 5) {
        pairs[i].push_back(j);
        pairSum++;
      }
    }
  auto compatible = [&](int i, int j) {
    return std::binary_search(pairs[i].begin(), pairs[i].end(), j);
  };
  std::set<Ext> out;
  for (int i = 0; i < (int)d.size(); i++)
    for (int j : pairs[i]) {
      auto ij = d[i] | d[j];
      for (int k : pairs[j]) {
        if (!compatible(i, k) || alpha[all ^ (ij | d[k])] > 4)
          continue;
        tripleSum++;
        auto ik = d[i] | d[k], jk = d[j] | d[k], ijk = ij | d[k];
        for (int l : pairs[k]) {
          if (!compatible(i, l) || !compatible(j, l))
            continue;
          if (alpha[all ^ (ijk | d[l])] > 3)
            continue;
          if (alpha[all ^ (ij | d[l])] > 4 || alpha[all ^ (ik | d[l])] > 4 ||
              alpha[all ^ (jk | d[l])] > 4)
            continue;
          out.insert({d[i], d[j], d[k], d[l]});
        }
      }
    }
  return out;
}
int main() {
  std::string s;
  int graphs = 0, types = 0;
  long long tests = 0, valid = 0, extTotal = 0, choiceTotal = 0, pairTotal = 0,
            tripleTotal = 0;
  size_t maxChoices = 0;
  while (std::getline(std::cin, s)) {
    if (s.size() != 40 || s.front() != 85) {
      std::cerr << "Expected an order-22 graph6 row.\n";
      return 2;
    }
    auto h = decode(s);
    ++graphs;
    if (h.size() != 22)
      std::abort();
    for (int u = 0; u < 22; u++)
      for (M q = h[u]; q;) {
        int v = take(q);
        if (h[u] & h[v])
          std::abort();
      }
    auto ext = attachments(h, choiceTotal, maxChoices, pairTotal, tripleTotal);
    if (ext.empty())
      continue;
    types++;
    extTotal += ext.size();
    for (auto it = ext.begin(); it != ext.end(); ++it)
      for (auto jt = it; jt != ext.end(); ++jt) {
        auto a = glue(h, *it, *jt);
        tests++;
        if (independent(a, bit(32) - 1, 9))
          continue;
        std::vector<std::pair<int, int>> cross;
        for (int i = 22; i < 26; i++)
          for (int j = 26; j < 30; j++)
            if (a[i] & bit(j))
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
  std::cout << "census " << graphs << " candidates " << choiceTotal
            << " max candidates/base " << maxChoices << " compatible pairs "
            << pairTotal << " compatible triples " << tripleTotal
            << " extensions " << extTotal << " core types " << types
            << " gluings " << tests << " viable " << valid << "\n";
  return !(graphs == 191 && types == 71 && extTotal == 747 && tests == 11711 &&
           valid == 248 && examined == 3536 && actual == 540 &&
           sizes.size() == 1 && sizes[2] == 540 && third == 0);
}
