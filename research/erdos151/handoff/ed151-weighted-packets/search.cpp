#include <algorithm>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <random>
#include <vector>
using namespace std;
using Bits = uint32_t;
vector<Bits> overlaps;
bool large_clique(Bits todo, int size) {
    if (size <= 0) return true;
    while (popcount(todo) >= size) {
        const int v = countr_zero(todo);
        todo &= todo - 1;
        if (large_clique(todo & overlaps[v], size - 1)) return true;
    }
    return false;
}
int main() {
    mt19937 random(41825);
    constexpr int labels=8, radius=3, target=19;
    vector<int> triples;
    for (int t=0; t<(1<<labels); ++t)
        if (popcount(unsigned(t)) == radius) triples.push_back(t);
    for (int trial=0; trial<200000; ++trial) {
        shuffle(triples.begin(), triples.end(), random);
        overlaps.assign(target, 0);
        for (int i=0; i<target; ++i)
            for (int j=i+1; j<target; ++j)
                if (triples[i] & triples[j]) overlaps[i] |= Bits(1)<<j;
        if (large_clique((Bits(1)<<target)-1, labels+1)) continue;
        bool valid=true;
        for (int mask=0; mask<(1<<labels)-1 && valid; ++mask) {
            Bits inside=0;
            for (int i=0; i<target; ++i)
                if ((triples[i] & ~mask) == 0) inside |= Bits(1)<<i;
            if (large_clique(inside, popcount(unsigned(mask))+1)) valid=false;
        }
        if (valid) {
            printf("Trial %d; masks", trial);
            for (int i=0; i<target; ++i) printf(" %d", triples[i]);
            puts("");
            return 0;
        }
    }
    puts("No witness found");
}
