#include <algorithm>
#include <array>
#include <cstdint>
#include <bit>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using M=__uint128_t;
auto bit(int i){return M{1}<<i;}
int count(M s){return std::popcount((uint64_t)s)+std::popcount((uint64_t)(s>>64));}
int take(M& s){int i=(uint64_t)s?std::countr_zero((uint64_t)s):64+std::countr_zero((uint64_t)(s>>64));s&=s-1;return i;}
constexpr int n=66;
std::array<M,n> adj;
long long nodes;
bool ind(M left,int k,M chosen,M& witness){
 ++nodes;
 if(k==0){witness=chosen;return true;}
 while(count(left)>=k){
  auto v=take(left);
  if(ind(left&~adj[v],k-1,chosen|bit(v),witness))return true;
 }
 return false;
}

bool extend(M available, M chosen, const std::vector<M>& obligations, M& out) {
    M smallest=0;
    int size=67;
    for(M needed:obligations) {
        if(needed&chosen)continue;
        M options=needed&available;
        int c=count(options);
        if(!c)return false;
        if(c<size){size=c;smallest=options;}
    }
    if(size==67){out=chosen;return true;}
    while(smallest){
        int v=take(smallest);
        available&=~bit(v);
        if(extend(available&~adj[v],chosen|bit(v),obligations,out))return true;
    }
    return false;
}
void all(M left,int k,M chosen,std::vector<M>& out,M allowed) {
    if(k==0){out.push_back(chosen&allowed);return;}
    while(count(left)>=k){
       int v=take(left);
       all(left&~adj[v],k-1,chosen|bit(v),out,allowed);
    }
}
int main(){
    for(int v=0;v<n;v++){
        std::string row;std::cin>>row;
        for(int w=0;w<n;w++)if(row.at(w)=='1')adj[v]|=bit(w);
    }
    const M allv=bit(n)-1;
    int deletable=0, adaptable=0;
    for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)if(adj[u]&bit(v)){
        M skipped;
        if(ind(allv&~(adj[u]|adj[v]),12,0,skipped))continue;
        deletable++;
        adj[u]^=bit(v);adj[v]^=bit(u);
        std::vector<M> wants;
        M can=0;
        for(int w=0;w<n;w++)if(count(adj[w])<13)can|=bit(w);
        all(allv,13,0,wants,can);
        std::sort(wants.begin(),wants.end());
        wants.erase(std::unique(wants.begin(),wants.end()),wants.end());
        if(extend(can,0,wants,skipped)){
            std::cout<<"extended after deleting "<<u<<" "<<v<<" by:";
            while(skipped)std::cout<<" "<<take(skipped);
            std::cout<<"\n";
            adaptable++;
        }
        adj[u]^=bit(v);adj[v]^=bit(u);
    }
    std::cout<<"deletable "<<deletable<<" adaptable "<<adaptable<<"\n";
}
