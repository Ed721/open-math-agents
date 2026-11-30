#include <bit>
#include <algorithm>
#include <array>
#include <map>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using Mask = uint32_t;
using Graph = std::vector<Mask>;
struct Triple {int a,b,c;};
bool independent(const Graph& rows, Mask available, int needed) {
    if (needed <= 0) return true;
    if (std::popcount(available) < needed) return false;
    int v=std::countr_zero(available);
    Mask rest=available ^ (Mask(1)<<v);
    return independent(rows, rest & ~rows[v], needed-1) ||
           independent(rows, rest, needed);
}
bool edge(const Graph& rows, int a, int b) { return rows[a] & (Mask(1)<<b); }
void flip(Graph& rows, int a, int b) { rows[a]^=Mask(1)<<b; rows[b]^=Mask(1)<<a; }
bool far(const Graph& rows, int a, int b) { return a!=b && !edge(rows,a,b) && !(rows[a]&rows[b]); }
Graph mark(Graph rows, Triple tri, int choice) {
    if (choice==0) return rows;
    flip(rows, tri.a, tri.b);
    flip(rows, choice==1?tri.a:tri.b,tri.c);
    return rows;
}
int main(int argc, char** argv) {
    assert(argc==2);
    int k=std::stoi(argv[1]);
    long hosts=0, total=0, diamonds=0, essential=0, pairs=0, coupled=0, read=0, eligible=0;
    std::map<std::pair<std::array<int,3>,int>,long> degrees;
    std::string code;
    while (std::cin >> code) {
        int n=code[0]-63, pos=0;
        assert(n>=1 && n<=27 && code.size()==size_t(1+(n*(n-1)/2+5)/6));
        Mask full=(Mask(1)<<n)-1;
        Graph rows(n);
        ++read;
        for (int b=1;b<n;++b) for (int a=0;a<b;++a,++pos)
            if ((code[1+pos/6]-63) & (1<<(5-pos%6))) flip(rows,a,b);
        std::vector<Triple> candidates;
        for (int a=0;a<n;++a) for (int b=a+1;b<n;++b) if (edge(rows,a,b)) {
            assert(!(rows[a]&rows[b]));
            if (std::popcount(rows[a])>k-1 || std::popcount(rows[b])>k-1) continue;
            Mask common=full & ~(rows[a]|rows[b]);
            for (int c=0;c<n;++c) if (far(rows,a,c) && far(rows,b,c)) {
                if (std::popcount(rows[c])>k-2) continue;
                Triple t{a,b,c};
                // Directly test both alternative representative edges.
                if (!independent(mark(rows,t,1),full,k+1) &&
                    !independent(mark(rows,t,2),full,k+1)) {
                    candidates.push_back(t);
                    int is_essential=independent(rows,common,k-1);
                    essential += is_essential;
                    std::array<int,3> ds={std::popcount(rows[a])-1,std::popcount(rows[b])-1,std::popcount(rows[c])};
                    std::sort(ds.begin(),ds.end());
                    ++degrees[{ds,is_essential}];
                }
                // A common edge in a diamond leaves two unrepresented pages.
                // A free set upgrading both endpoints must omit both pages.
                for (int d=c+1;d<n;++d) if (far(rows,a,d) && far(rows,b,d) && !edge(rows,c,d)) {
                    if (std::popcount(rows[a])>k-2 || std::popcount(rows[b])>k-2 ||
                        std::popcount(rows[d])>k-2) continue;
                    diamonds += !independent(rows,common & ~((Mask(1)<<c)|(Mask(1)<<d)),k-1);
                }
            }
        }
        if (!candidates.empty()) ++hosts;
        total += candidates.size();
        for (size_t i=0;i<candidates.size();++i) for (size_t j=0;j<i;++j) {
            Triple x=candidates[i], y=candidates[j];
            Mask xm=(Mask(1)<<x.a)|(Mask(1)<<x.b)|(Mask(1)<<x.c);
            Mask ym=(Mask(1)<<y.a)|(Mask(1)<<y.b)|(Mask(1)<<y.c);
            if (xm&ym) continue;
            ++pairs;
            bool good=true;
            for (int s=0;s<3;++s) for(int t=0;t<3;++t)
                good &= !independent(mark(mark(rows,x,s),y,t),full,k+1);
            coupled += good;
            std::cout << "disjoint " << code << " "<<x.a<<","<<x.b<<","<<x.c
                      << " "<<y.a<<","<<y.b<<","<<y.c<< " coexist="<<good<<"\n";
        }
    }
    for (auto [key,count] : degrees) {
        auto [ds,ess]=key;
        std::cout << ds[0]<<","<<ds[1]<<","<<ds[2]<<" essential="<<ess<<" "<<count<<"\n";
    }
    std::cout << read << " graphs " << hosts << " hosts " << total << " eligible triples "
              << diamonds << " eligible diamonds " << essential << " essential "
              << pairs << " disjoint " << coupled << " coexist\n";
}
