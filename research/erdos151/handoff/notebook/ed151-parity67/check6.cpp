#include <array>
#include <bit>
#include <cstdint>
#include <iostream>

using M=uint64_t;
constexpr int n=33;
std::array<M,n> adj;
M bit(int i){return M(1)<<i;}
int pop(M& x){int i=std::countr_zero(x);x&=x-1;return i;}
bool independent(M left,int target){
    if(target==0)return true;
    while(std::popcount(left)>=target){
        int i=pop(left);
        if(independent(left&~adj[i],target-1))return true;
    }
    return false;
}
int main(){
    int checked=0;
    for(unsigned S=0;S<(1u<<16);++S){
        if(std::popcount(S)!=3)continue;
        adj.fill(0);
        for(int i=0;i<n;++i)for(int d=1;d<=16;++d)if(S>>(d-1)&1)
            adj[i]|=bit((i+d)%n)|bit((i+n-d)%n);
        bool trianglefree=true;
        for(M r=adj[0];r;)if(adj[pop(r)]&adj[0]){trianglefree=false;break;}
        if(!trianglefree)continue;
        ++checked;
        if(!independent(bit(n)-1,9)){
            std::cerr<<"No independent nine-set for mask "<<S<<'\n';
            return 1;
        }
    }
    std::cout<<"Degree-six triangle-free distance sets checked "<<checked<<'\n';
}
