#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;using W=__uint128_t;using M=uint64_t;
constexpr int n=67;constexpr W full=(W(1)<<n)-1;
W b(int x){return W(1)<<x;}
int take(W& s){int v=M(s)?countr_zero(M(s)):64+countr_zero(M(s>>64));s&=s-1;return v;}
int pc(W x){return popcount(M(x))+popcount(M(x>>64));}
using Graph=array<W,n>;
Graph graph{},ind{},champion{};
mt19937_64 gen;
vector<W> demand,pack;
int score(W a,int stop){int k=0;for(W s:demand)if(!(a&s)&&++k>=stop)return k;return k;}
void findSets(W eligible,int size,W set){
 if(!size){demand.push_back(set);return;}
 while(pc(eligible)>=size){int v=take(eligible);findSets(eligible&ind[v],size-1,set|b(v));}
}
void generate(W C,W X,W P){
 if(!C){if(!X)pack.push_back(P);return;}
 W tmp=C|X;int v=take(tmp);W branch=C&~ind[v];
 while(branch){int x=take(branch);generate(C&ind[x],X&ind[x],P|b(x));C^=b(x);X|=b(x);}
}
void update(){for(int v=0;v<n;v++)ind[v]=full&~(graph[v]|b(v));}
void save(string name,const Graph& G){
 ofstream out(name);for(W r:G){for(int i=0;i<n;i++)out<<int(bool(r&b(i)));out<<'\n';}
}
int main(int argc,char**argv){
 int seed=stoi(argv[2]),rounds=stoi(argv[3]);gen.seed(seed);
 ifstream in(argv[1]);string row;
 for(int i=0;i<n;i++){in>>row;if(row.size()!=n)return 4;for(int j=0;j<n;j++)if(row[j]=='1')graph[i]|=b(j);}
 update();findSets(full,14,0);
 int obj=demand.size(),best=obj,stale=0;champion=graph;int last=-1;
 cout<<"initial "<<obj<<endl;
 for(int t=0;t<rounds&&best;t++){
  update();int v=gen()%n;
  if(t%3==0 || v==last){
   demand.clear();findSets(full,14,0);
   if((int)demand.size()!=obj)return 5;
   W witness=demand[gen()%demand.size()];int j=gen()%14;while(j--)take(witness);v=take(witness);
  }
  last=v;W old=graph[v],allowed=old;int cap=t%20==0?15:(t%4==0?14:13);
  for(int w=0;w<n;w++)if(w!=v&&pc(graph[w])<cap)allowed|=b(w);
  demand.clear();findSets(full^b(v),13,0);
  shuffle(demand.begin(),demand.end(),gen);
  int prior=score(old,10000000);int target=prior;W winner=old;int tie=1;
  bool kick=stale>=50;
  if(kick){cap=15;allowed=full^b(v);target=100000000;}
  pack.clear();generate(allowed,0,0);
  shuffle(pack.begin(),pack.end(),gen);
  int samples=kick?200:8000;
  for(int j=0;j<min<int>(pack.size(),samples);j++){
   W p=pack[j];int k=score(p,target+1);
   if(k<target){target=k;winner=p;tie=1;}else if(k==target && gen()%++tie==0)winner=p;
  }
  if(winner!=old){
   W diff=winner^old;
   while(diff){int w=take(diff);graph[w]^=b(v);}
   graph[v]=winner;
   obj+=target-prior;
  }
  if(obj<best){
   best=obj;champion=graph;stale=0;cout<<t<<" best "<<best<<" pool "<<pack.size()<<endl;
   save("best-"+to_string(seed)+".matrix",graph);
  }else stale++;
  if(kick){stale=(t%3?48:0);}
  if(t%150==149){graph=champion;obj=best;stale=0;cout<<t<<" champion "<<best<<endl;}
 }
}
