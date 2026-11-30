#include <array>
#include <bit>
#include <iostream>
#include <set>
#include <string>
#include <utility>

using Pair = std::pair<long long, long long>;
std::array<unsigned, 12> adj;
std::array<Pair, 1 << 12> memo;

Pair partition(unsigned S) {
 if (!S) return {1, 0};
 if (memo[S].first) return memo[S];
 unsigned v = std::countr_zero(S);
 unsigned R = S & (S-1);
 auto [za, wa] = partition(R);
 auto [zb, wb] = partition(R & ~adj[v]);
 return memo[S] = {za + 8*zb, wa + 8*(wb + zb)};
}

int main() {
 std::array<std::set<Pair>, 13> rows;
 for (std::string s; std::cin >> s;) {
  unsigned q = s[0] - 63;
  adj.fill(0);
  unsigned edge = 0;
  for (unsigned j=0; j<q; ++j)
   for (unsigned i=0; i<j; ++i, ++edge)
    if (((s[1+edge/6]-63)>>(5-edge%6))&1) {
     adj[i] |= 1u << j;
     adj[j] |= 1u << i;
    }
  memo.fill({0,0});
  rows[q].insert(partition((1u << q)-1));
 }
 rows[0].insert({1,0});
 for (unsigned q=0; q<rows.size(); ++q)
  for (auto [z,w] : rows[q])
   std::cout << q << ' ' << z << ' ' << w << '\n';
}
