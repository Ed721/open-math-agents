#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using M=__uint128_t;
M bit(int i){return M{1}<<i;}
int count(M s){return std::popcount((uint64_t)s)+std::popcount((uint64_t)(s>>64));}
int take(M& s){int i=(uint64_t)s?std::countr_zero((uint64_t)s):64+std::countr_zero((uint64_t)(s>>64));s&=s-1;return i;}
int n,m;
M universe;
std::vector<int> units;
std::vector<M> rows,spokes;
long long leaves,canon,searches;
M rotate(M x,int i){return ((x<<i)|(x>>(n-i)))&universe;}
bool trianglefree(M a){for(M s=a;s;){int j=take(s);if(a&rotate(a,j))return false;}return true;}
bool independent(M s,int k){
 if(!k)return true;
 while(count(s)>=k){auto v=take(s);if(independent(s&~rows[v],k-1))return true;}
 return false;
}
void test(M a,uint64_t ds) {
 ++leaves;
 for(int u:units){
  uint64_t b=0;
  for(uint64_t d=ds;d;){int i=std::countr_zero(d);d&=d-1;int j=(u*i)%n;j=std::min(j,n-j);b|=uint64_t{1}<<j;}
  if(b<ds)return;
 }
 ++canon;
 for(int i=0;i<n;i++)rows[i]=rotate(a,i);
 ++searches;
 if(!independent(universe&~(a|1),13)) {
  std::cout<<"WITNESS "<<n<<" distances";
  for(uint64_t d=ds;d;){int i=std::countr_zero(d);d&=d-1;std::cout<<" "<<i;}
  std::cout<<std::endl;
 }
}
void rec(M a,uint64_t ds,int degree,int from) {
 bool cap=degree==13 || degree==12 && n%2==1;
 if(cap){test(a,ds);return;}
 bool extendible=false;
 for(int d=from;d<=m;d++)if(degree+count(spokes[d])<=13 && trianglefree(a|spokes[d])){
  extendible=true;
  rec(a|spokes[d],ds|(uint64_t{1}<<d),degree+count(spokes[d]),d+1);
 }
 if(extendible)return;
 for(int d=1;d<from;d++)if(!(ds&(uint64_t{1}<<d)) && degree+count(spokes[d])<=13 && trianglefree(a|spokes[d]))return;
 test(a,ds);
}
int main(){
 for(n=67;n<=76;n++){
  m=n/2;universe=bit(n)-1;
  units.clear();
  for(int i=2;i<=m;i++)if(std::gcd(i,n)==1)units.push_back(i);
  rows.assign(n,0);spokes.assign(m+1,0);
  for(int i=1;i<=m;i++)spokes[i]=bit(i)|bit(n-i);
  leaves=canon=searches=0;
  rec(0,0,0,1);
  std::cout<<"tested "<<n<<" raw "<<leaves<<" symmetry classes "<<canon<<std::endl;
 }
}
