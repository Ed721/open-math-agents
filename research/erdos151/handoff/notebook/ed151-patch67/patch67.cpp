#include <sstream>
#include <unordered_set>
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <vector>
using namespace std;
using M = uint64_t;
int sz,t,goal;
M full,low,neighbor[64],comp[64];
vector<M> demands,candidates;
array<M,18> packet;
array<unsigned,18> inner;
int allowance[64];
int chosen[18];
array<string,67> base;
int labels[64];
M bit(int v);
int probed,extended,best;
long nodeLimit; bool hitLimit=false;
unordered_set<M> seen;
bool hits(M p){for(M s:demands)if(!(s&p))return false;return true;}
void subsets(M mask,M movable){
 if(!seen.insert(mask).second||!hits(mask))return;
 candidates.push_back(mask);
 for(M v=movable;v;v&=v-1){int i=countr_zero(v);subsets(mask^bit(i),mask^bit(i));}
}
void maximal(M C,M X,M P){
 if(!C){if(!X)subsets(P,P);return;}
 M both=C|X;int pivot=countr_zero(both);
 for(M v=C&~comp[pivot];v;v&=v-1){int i=countr_zero(v);
  maximal(C&comp[i],X&comp[i],P|bit(i));C^=bit(i);X|=bit(i);}
}

long nodes;
M bit(int v){return M(1)<<v;}
int take(M& U){int v=countr_zero(U);U&=U-1;return v;}

void gather(M C,int r,M got){
 if(!r){demands.push_back(got);return;}
 while(popcount(C)>=r){
  int v=take(C);gather(C&comp[v],r-1,got|bit(v));
 }
}
bool ind(M C,int r){
 if(r<=0)return true;
 while(popcount(C)>=r){
  int v=take(C);if(ind(C&comp[v],r-1))return true;
 }
 return false;
}
void make(M C,M got){
 if(!C){
  if(got)for(M d:demands){if(!(d&got))return;}
  if(got||demands.empty())candidates.push_back(got);
  return;
 }
 int v=take(C);
 make(C,got);make(C&comp[v],got|bit(v));
}
bool compatible(int i,unsigned L,unsigned subset,M available,int count){
 if(subset==0)return !ind(available,13-count);
 int v=countr_zero(subset);
 subset&=subset-1;
 return compatible(i,L,subset,available,count)
  && compatible(i,L,subset&~inner[v],available&~packet[v],count+1);
}
void output(){
 ofstream out("patch-witness.matrix");
 for(int i=0;i<67;i++){for(int j=0;j<67;j++){
  int a=min(i,j),b=max(i,j);
  bool edge=b<sz ? bool(neighbor[a]&bit(b)) :
   a<sz ? bool(packet[b-sz]&bit(a)) : bool(inner[a-sz]&(1u<<(b-sz)));
  out<<int(edge);
 }out<<'\n';}
}
bool fill(int i,int start){
 if(nodes++>=nodeLimit){hitLimit=true;return false;} best=max(best,i);
 if(i==goal){output();return true;}
 for(int c=start;c<(int)candidates.size();c++){
  if(hitLimit)return false;
  M p=candidates[c];bool budget=true;
  for(M x=p;x;){int v=take(x);if(!allowance[v]){budget=false;break;}}
  if(!budget)continue;
  unsigned possible=0;
  for(int j=0;j<i;j++)if(!(p&packet[j])&&popcount(packet[j])+popcount(inner[j])<13)possible|=1u<<j;
  packet[i]=p;chosen[i]=c;
  for(unsigned L=possible;;L=(L-1)&possible){
   bool good=popcount(p)+popcount(L)<=13;
   for(unsigned s=L;good&&s;s&=s-1)if(inner[countr_zero(s)]&L)good=false;
   if(good&&compatible(i,L,((1u<<i)-1)&~L,full&~p,0)){
    inner[i]=L;for(int j=0;j<i;j++)if((L>>j)&1)inner[j]|=1u<<i;
    for(M x=p;x;)allowance[take(x)]--;
    if(fill(i+1,c))return true;
    for(M x=p;x;)allowance[take(x)]++;
    for(int j=0;j<i;j++)inner[j]&=~(1u<<i);inner[i]=0;
   }
   if(!L)break;
  }
 }
 return false;
}
int main(int argc,char**argv){
 ifstream in(argv[1]);for(auto& row:base)in>>row;
 int seed=stoi(argv[3]);nodeLimit=stol(argv[4]);mt19937_64 rng(seed);
 ifstream patches(argv[2]);string line;
 while(getline(patches,line)){
  istringstream omitted(line);set<int> holes;int v;while(omitted>>v)holes.insert(v);
  goal=holes.size();sz=67-goal;if(sz>64||goal>16||goal<3)return 3;
  full=~M(0)>>(64-sz);low=0;int t=0;
  for(int v=0;v<67;v++)if(!holes.count(v))labels[t++]=v;
  bool bad=false;
  for(int i=0;i<sz;i++){
   neighbor[i]=0;for(int j=0;j<sz;j++)if(base[labels[i]][labels[j]]=='1')neighbor[i]|=bit(j);
   comp[i]=full&~(bit(i)|neighbor[i]);allowance[i]=13-popcount(neighbor[i]);
   if(allowance[i]<0)bad=true;if(allowance[i]>0)low|=bit(i);
  }
  if(bad||ind(full,14)){cout<<"ineligible "<<line<<endl;continue;}
  demands.clear();candidates.clear();seen.clear();gather(full,13,0);shuffle(demands.begin(),demands.end(),rng);
  maximal(low,0,0);shuffle(candidates.begin(),candidates.end(),rng);
  best=0;nodes=0;hitLimit=false;inner.fill(0);
  cout<<"start "<<line<<" needs "<<demands.size()<<" packets "<<candidates.size()<<endl;
  bool found=fill(0,0);
  cout<<"end "<<line<<" depth "<<best<<" nodes "<<nodes<<" limited "<<hitLimit<<" solved "<<found<<endl;
  if(found)return 0;
 }
}
