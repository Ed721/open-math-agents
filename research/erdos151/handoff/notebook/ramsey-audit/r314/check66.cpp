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
int main(){
 std::vector<std::string> rows;
 for(std::string row;std::cin>>row;)rows.push_back(row);
 if(rows.size()!=n)throw std::runtime_error("matrix order");
 int sum=0,delta=66,max_degree=0;
 for(int i=0;i<n;i++){
  if(rows[i].size()!=n||rows[i][i]!='0')throw std::runtime_error("matrix row");
  for(int j=0;j<n;j++){
   if(rows[i][j]=='1')adj[i]|=bit(j);
   else if(rows[i][j]!='0')throw std::runtime_error("matrix character");
  }
  sum+=count(adj[i]);
  delta=std::min(delta,count(adj[i]));
  max_degree=std::max(max_degree,count(adj[i]));
 }
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
  if(rows[i][j]!=rows[j][i])throw std::runtime_error("not symmetric");
  if(rows[i][j]=='1' && (adj[i]&adj[j]))throw std::runtime_error("triangle");
 }
 M w;
 std::cout<<"order "<<n<<" edges "<<sum/2<<" degree range "<<delta<<".."<<max_degree<<" triangle free\n";
 if(ind(bit(n)-1,14,0,w))throw std::runtime_error("independent fourteen");
 std::cout<<"no independent fourteen, "<<nodes<<" branches\n";
 if(!ind(bit(n)-1,13,0,w))throw std::runtime_error("no independent thirteen");
 std::cout<<"independent thirteen (0-based):";
 while(w)std::cout<<" "<<take(w);
 std::cout<<"\n";
}
