// Exact lower Riemann bounds on the ordered logarithmic factor simplices.
// Compile with a C++17 compiler supporting unsigned __int128.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>

using U128 = unsigned __int128;
using U64 = unsigned long long;
constexpr U64 scale = 100000000000000ULL;

struct Certificate {
    int grid, k;
    std::array<int, 3> bins{};
    U64 lower = 0, cells = 0;

    void count_cell(int bin_sum) {
        int dims = k - 1;
        U128 center_product = 2 * (grid - bin_sum) - dims;
        int order_divisor = 1, run = 0;
        std::array<int, 8> subset_center{};
        long long difference = 0;
        for (int j = 0; j < dims; ++j) {
            int center = 2 * bins[j] + 1;
            center_product *= center;
            run = j && bins[j] == bins[j - 1] ? run + 1 : 1;
            order_divisor *= run;
            for (int mask = 0; mask < (1 << j); ++mask)
                subset_center[mask + (1 << j)] = subset_center[mask] + center;
        }
        for (int mask = 0; mask < (1 << dims); ++mask) {
            int v = subset_center[mask];
            long long z = std::max(0, 2 * grid - 4 * v);
            long long z_complement = std::max(0, 4 * v - 6 * grid);
            int sign = __builtin_parity(static_cast<unsigned>(mask)) ? -1 : 1;
            difference += sign * (z*z + (k % 2 ? -1 : 1)*z_complement*z_complement);
        }
        long long amplitude = std::max(0LL, std::llabs(difference) - 6 * dims * (1 << dims));
        U128 numerator = U128(scale) * amplitude * amplitude * (1 << k) * grid;
        U128 denominator = U128(16) * grid * grid * grid * grid * center_product * order_divisor;
        lower += static_cast<U64>(numerator / denominator);
        ++cells;
    }

    void enumerate(int j, int first, int sum) {
        for (int a = first; sum + (k - j) * (a + 1) <= grid; ++a) {
            bins[j] = a;
            if (j == k - 2) {
                // The largest of the independent coordinates can reach (a+1)/grid.
                if (sum + a + (k - 1) + a + 1 <= grid) count_cell(sum + a);
            } else {
                enumerate(j + 1, a, sum + a);
            }
        }
    }
};

int main(int argc, char** argv) {
    int grid = argc == 2 ? std::atoi(argv[1]) : 1000;
    if (grid < 1000 || grid > 3000 || grid % 1000 != 0) return 2;
    for (int k = 2; k <= 4; ++k) {
        Certificate c{grid, k};
        c.enumerate(0, grid / 1000, 0);
        std::cout << k << " factors: " << c.lower << "/" << scale
                  << " (" << c.cells << " cells)\n";
    }
}
