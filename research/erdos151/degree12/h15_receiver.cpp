#include <algorithm>
#include <array>
#include <bit>
#include <iostream>
#include <string>
int main() {
    for (std::string g; std::cin >> g;) {
        int n = g[0] - 63;
        std::array<unsigned, 12> adj{};
        int bit = 0, m = 0;
        for (int j = 0; j < n; ++j)
            for (int i = 0; i < j; ++i, ++bit)
                if (((g[1 + bit / 6] - 63) >> (5 - bit % 6)) & 1) {
                    adj[i] |= 1u << j;
                    adj[j] |= 1u << i;
                    ++m;
                }
        std::array<int, 12> d{}, w{};
        for (int i = 0; i < n; ++i) {
            d[i] = std::popcount(adj[i]);
            w[i] = d[i] + (d[i] <= 4 ? 2 : d[i] <= 6 ? 1 : 0) - 4;
        }
        if (*std::max_element(d.begin(), d.end()) > n - 4) continue;
        bool okay = true;
        for (unsigned J = 0; J < (1u << n) && okay; ++J) {
            int size = std::popcount(J);
            if (size < 4) continue;
            unsigned s = J;
            while (s && !(adj[std::countr_zero(s)] & J)) s &= s - 1;
            if (s) continue;
            for (int a = 0; a < n; ++a) if ((J >> a) & 1)
                for (int b = a + 1; b < n; ++b) if ((J >> b) & 1)
                    for (int c = b + 1; c < n; ++c) if ((J >> c) & 1) {
                        for (int z = c + 1; z < n; ++z) if ((J >> z) & 1) {
                            int score = size + w[a] + w[b] + w[c] + w[z];
                            if (score >= 9
                                || (score == 8 && (size >= 6 || d[a] == 2 || d[b] == 2 || d[c] == 2 || d[z] == 2
                                    || (d[a] <= 3) + (d[b] <= 3) + (d[c] <= 3) + (d[z] <= 3) >= 2)))
                                okay = false;
                        }
                    }
        }
        if (okay) std::cout << n << ' ' << m << ' ' << g << '\n';
    }
}
