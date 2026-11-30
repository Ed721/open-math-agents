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

void all(M left,int k,M chosen,int size){
 if(k==0){std::cout<<size;while(chosen)std::cout<<" "<<take(chosen);std::cout<<"\n";return;}
 while(count(left)>=k){
  int v=take(left);
  all(left&~adj[v],k-1,chosen|bit(v),size);
 }
}
int main(){
 for(int v=0;v<n;v++){
  std::string row;std::cin>>row;
  for(int w=0;w<n;w++)if(row.at(w)=='1')adj[v]|=bit(w);
 }
 all(bit(n)-1,13,0,13);
 all(bit(n)-1,12,0,12);
}
