#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
using M=__uint128_t;
M bit(int i) {return M{1}<<i;}
int take(M& s) {
    auto low=(uint64_t)s;
    int v=low?std::countr_zero(low):64+std::countr_zero((uint64_t)(s>>64));
    s&=s-1;
    return v;
}
int count(M s) {return std::popcount((uint64_t)s)+std::popcount((uint64_t)(s>>64));}
std::vector<M> adj;
int limit, found;
void indep(M s,int left,M chosen) {
    if(!left) {
        while(chosen)std::cout<<1+take(chosen)<<" ";
        std::cout<<"0\n";++found;return;
    }
    while(found<limit && count(s)>=left) {
        auto v=take(s);
        indep(s&~adj[v],left-1,chosen|bit(v));
    }
}
int main(int argc,char** argv){
    for(std::string r;std::cin>>r;){
        M s=0;
        for(int i=0;i<(int)r.size();i++)if(r[i]=='1')s|=bit(i);
        adj.push_back(s);
    }
    limit=std::atoi(argv[1]);
    M remain=bit(adj.size())-1;
    for(int i=2;i<argc;i++)remain&=~bit(std::atoi(argv[i])-1);
    for(M eligible=remain;eligible;){
        int v=take(eligible);
        for(M a=adj[v]&remain;a;){
            int w=take(a);
            if(v==w || !(adj[w]&bit(v)) || (adj[v]&adj[w]&remain))return 1;
        }
    }
    indep(remain,14,0);
}
