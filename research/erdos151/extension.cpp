// Enumerate induced one-vertex extensions and all one-for-two replacements.
// Input is the published 60x60 zero-one adjacency matrix in row-major order.
#include <algorithm>
#include <bit>
#include <cctype>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
#include <unordered_set>

using Mask = uint64_t;
using Family = std::vector<Mask>;
constexpr unsigned n = 60;
constexpr Mask full = (Mask{1} << n) - 1;
Mask adj[n], compatible[n];

Mask first(Mask s) { return s & -s; }
unsigned index_of(Mask one) { return std::countr_zero(one); }

void independent_sets(Mask candidates, Mask chosen, unsigned need, Family& out) {
    if (need == 0) { out.push_back(chosen); return; }
    while (std::popcount(candidates) >= int(need)) {
        Mask bit = first(candidates);
        candidates ^= bit;
        independent_sets(candidates & compatible[index_of(bit)], chosen | bit, need - 1, out);
    }
}

// Bron-Kerbosch on the complement graph. Every independent neighborhood can
// be enlarged to a maximal one without losing any hitting constraints.
void maximal_sets(Mask selected, Mask possible, Mask excluded, Family& out) {
    if (!possible) { if (!excluded) out.push_back(selected); return; }
    Mask pivots = possible | excluded;
    unsigned best = index_of(first(pivots));
    for (; pivots; pivots ^= first(pivots)) {
        unsigned v = index_of(first(pivots));
        if (std::popcount(possible & compatible[v]) > std::popcount(possible & compatible[best])) best = v;
    }
    Mask branches = possible & ~compatible[best];
    while (branches) {
        Mask bit = first(branches);
        unsigned v = index_of(bit);
        maximal_sets(selected | bit, possible & compatible[v], excluded & compatible[v], out);
        possible ^= bit;
        excluded |= bit;
        branches ^= bit;
    }
}

bool hits(Mask a, const Family& required) {
    return std::all_of(required.begin(), required.end(), [=](Mask s) { return (a&s) != 0; });
}

Family surviving(const Family& sets, Mask deleted) {
    Family kept;
    for (Mask s : sets) if (!(s & deleted)) kept.push_back(s);
    return kept;
}

// Enumerate every eligible subset of a maximal neighborhood. Eligibility is
// upward closed, so a failed one-vertex deletion prunes all its descendants.
void thin(Mask s, Mask removable, const Family& twelve, std::unordered_set<Mask>& out) {
    out.insert(s);
    while (removable) {
        Mask bit = first(removable);
        removable ^= bit;
        if (hits(s^bit,twelve)) thin(s^bit,removable,twelve,out);
    }
}

void replace_two(Mask deleted, const Family& tens, const Family& elevens, const Family& twelves) {
    Family twelve = surviving(twelves,deleted), maximal;
    maximal_sets(0,full^deleted,0,maximal);
    std::unordered_set<Mask> all;
    for (Mask s : maximal) if (hits(s,twelve)) thin(s,s,twelve,all);
    Family options(all.begin(),all.end());
    Family eleven = surviving(elevens,deleted);
    unsigned m=options.size();
    // Bit 0 allows a nonedge between the two new vertices, bit 1 an edge.
    std::vector<unsigned char> compatible_pairs(m*m,0);
    for (unsigned i=0;i<m;++i) for (unsigned j=i;j<m;++j) {
        Mask u=options[i],v=options[j];
        unsigned allowed = (hits(u|v,eleven) ? 1 : 0) | ((u&v)==0 ? 2 : 0);
        compatible_pairs[i*m+j]=compatible_pairs[j*m+i]=allowed;
    }
    for (unsigned i=0;i<m;++i) for (unsigned j=i;j<m;++j) {
        unsigned ij=compatible_pairs[i*m+j];
        if (!ij) continue;
        for (unsigned k=j;k<m;++k) {
            unsigned ik=compatible_pairs[i*m+k],jk=compatible_pairs[j*m+k];
            if (!ik || !jk) continue;
            for (unsigned edges=0;edges<7;++edges) {
                if (!(ij & (1u << (edges&1))) || !(ik & (1u << ((edges>>1)&1))) ||
                    !(jk & (1u << ((edges>>2)&1)))) continue;
                Mask united=options[i]|options[j]|options[k];
                if (edges==0 && !hits(united|deleted,tens)) continue;
                std::cout << "FOUND " << deleted << " " << options[i] << " " << options[j]
                          << " " << options[k] << " " << edges << std::endl;
                return;
            }
        }
    }
    std::cout << "two-deletion " << deleted << " options " << m << " excluded" << std::endl;
}

int main(int argc, char** argv) {
    if (argc != 2 && argc != 4) return 2;
    std::ifstream input(argv[1]);
    std::vector<unsigned> data;
    for (char c; input.get(c); ) {
        if (c == '0' || c == '1') data.push_back(c-'0');
        else if (!std::isspace(static_cast<unsigned char>(c)) && c != '[' && c != ']') throw std::runtime_error("unexpected matrix character");
    }
    if (data.size()!=n*n) throw std::runtime_error("matrix size");
    for (unsigned i=0;i<n;++i) for (unsigned j=0;j<n;++j) {
        if (data[i*n+j]!=data[j*n+i] || (i==j && data[i*n+j])) throw std::runtime_error("not a simple graph");
        if (data[i*n+j]) adj[i] |= Mask{1} << j;
    }
    for (unsigned i=0;i<n;++i) {
        compatible[i] = full & ~(adj[i] | (Mask{1} << i));
        for (Mask t=adj[i]; t; t ^= first(t))
            if (adj[i] & adj[index_of(first(t))]) throw std::runtime_error("triangle");
    }
    Family elevens, twelves, thirteens;
    independent_sets(full,0,11,elevens);
    independent_sets(full,0,12,twelves);
    independent_sets(full,0,13,thirteens);
    if (twelves.empty() || !thirteens.empty()) throw std::runtime_error("incorrect independence number");
    std::cout << "independent 11-sets " << elevens.size() << ", 12-sets " << twelves.size() << ", 13-sets " << thirteens.size() << std::endl;
    if (argc==4) {
        Family tens;
        independent_sets(full,0,10,tens);
        unsigned start=std::stoul(argv[2]), stop=std::stoul(argv[3]);
        for (unsigned a=start;a<stop;++a) for (unsigned b=a+1;b<n;++b)
            replace_two((Mask{1}<<a)|(Mask{1}<<b),tens,elevens,twelves);
        return 0;
    }
    for (int omit=-1; omit<int(n); ++omit) {
        Mask deleted = omit < 0 ? 0 : Mask{1} << omit;
        Family twelve = surviving(twelves,deleted), maximal, allowed;
        maximal_sets(0,full ^ deleted,0,maximal);
        for (Mask s : maximal) if (hits(s,twelve)) allowed.push_back(s);
        std::cout << "omit " << omit << " maximal " << maximal.size() << " eligible " << allowed.size();
        if (omit < 0) { std::cout << std::endl; for (auto s:allowed) std::cout << "extension " << s << std::endl; continue; }
        if (allowed.empty()) throw std::runtime_error("deleted vertex must be restorable");
        Family eleven = surviving(elevens,deleted);
        unsigned joined=0, unjoined=0;
        for (unsigned i=0;i<allowed.size();++i) for (unsigned j=i;j<allowed.size();++j) {
            Mask a=allowed[i], b=allowed[j], shared=a&b;
            if (hits(a|b,eleven)) { ++unjoined; std::cout << " nonedge-pair " << a << "," << b; }
            // Adjacent new vertices may not share a neighbor. Enlarge the
            // disjoint starting neighborhoods inside their maximal supersets
            // until each shared vertex belongs to exactly one of the two.
            for (Mask part=shared;;part=(part-1)&shared) {
                Mask x=(a&~shared)|part, y=(b&~shared)|(shared^part);
                if (hits(x,twelve) && hits(y,twelve)) {
                    ++joined; std::cout << " edge-pair " << x << "," << y; break;
                }
                if (!part) break;
            }
        }
        std::cout << " joined " << joined << " unjoined " << unjoined << std::endl;
    }
}
