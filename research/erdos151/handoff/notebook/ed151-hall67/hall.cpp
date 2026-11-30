#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
constexpr int n=53,k=13;
constexpr U full=(U(1)<<n)-1;
U bit(int v){return U(1)<<v;}
int take(U&v){int i=countr_zero(v); v&=v-1;return i;}
array<U,n> adj{},compat{};
vector<U> maximal,demands;
array<U,k> pack{},bestPack{};
mt19937_64 rng;
void allMax(U C,U X,U P){
 if(!C){if(!X)maximal.push_back(P);return;}
 U pivot=C|X;int v=take(pivot);
 U branch=C&~compat[v];
 while(branch){int x=take(branch);allMax(C&compat[x],X&compat[x],P|bit(x));C^=bit(x);X|=bit(x);}
}
void inds(U C,int r,U out){
 if(!r){demands.push_back(out);return;}
 while(popcount(C)>=r){int v=take(C);inds(C&compat[v],r-1,out|bit(v));}
}
void gather(int slot,int size){
 demands.clear();U choices[k];int t=0;
 for(int i=0;i<k;i++)if(i!=slot)choices[t++]=pack[i];
 vector<U> avail(1<<t,full);
 for(unsigned m=0;m<(1u<<t);m++){
  if(m)avail[m]=avail[m&(m-1)]&~choices[countr_zero(m)];
  int r=size-popcount(m);
  if(r>=0 && popcount(avail[m])>=r)inds(avail[m],r,0);
 }
}
unsigned score(U p,unsigned cap=~0u){
 unsigned v=0;for(U s:demands)if(!(s&p)&&++v>=cap)return v;return v;
}
unsigned cost(){gather(-1,14);return demands.size();}
void save(string name,const array<U,k>&P){
 ofstream out(name);
 for(int i=0;i<67;i++){
  for(int j=0;j<67;j++){
   int a=min(i,j),b=max(i,j);bool x=false;
   if(b<n)x=(adj[a]&bit(b));
   else if(a<n&&b<66)x=(P[b-n]&bit(a));
   else if(a>=n&&a<66&&b==66)x=true;
   out<<int(x);
  }out<<'\n';
 }
}
int main(int argc,char**argv){
 string filename=argv[1];int root=stoi(argv[2]);rng.seed(stoul(argv[3]));int rounds=stoi(argv[4]);
 ifstream in(filename);vector<string>A;string s;while(in>>s)A.push_back(s);
 vector<int>B,marks;
 for(int i=0;i<(int)A.size();i++)if(i!=root)(A[root][i]=='1'?marks:B).push_back(i);
 if(B.size()!=n||marks.size()!=12)return 4;
 for(int i=0;i<n;i++){for(int j=0;j<n;j++)if(A[B[i]][B[j]]=='1')adj[i]|=bit(j);compat[i]=full&~(adj[i]|bit(i));}
 allMax(full,0,0);shuffle(maximal.begin(),maximal.end(),rng);
 for(int i=0;i<12;i++){
  for(int j=0;j<n;j++)if(A[marks[i]][B[j]]=='1')pack[i]|=bit(j);
  for(U p:maximal)if(!(pack[i]&~p)){pack[i]=p;break;}
 }
 auto choose=[&](int i,int mode){
  gather(i,13);shuffle(demands.begin(),demands.end(),rng);
  unsigned best=score(pack[i]);U winner=pack[i];int ties=1;
  if(mode==2){best=~0u;ties=0;}
  size_t sample=mode?min<size_t>(maximal.size(),mode==2?160:3000):maximal.size();
  size_t start=rng()%maximal.size();
  for(size_t j=0;j<sample;j++){
   U p=maximal[(start+j)%maximal.size()];
   unsigned sc=score(p,best==~0u?best:best+1);
   if(sc<best){best=sc;winner=p;ties=1;}
   else if(sc==best&&rng()%++ties==0)winner=p;
   if(!best)break;
  }
  pack[i]=winner;return best;
 };
 choose(12,0);
 unsigned best=cost();bestPack=pack;
 cout<<root<<" packets "<<maximal.size()<<" initial "<<best<<endl;
 int stale=0,order[k];iota(order,order+k,0);
 for(int t=0;t<rounds && best;t++){
  shuffle(order,order+k,rng);
  for(int j=0;j<k;j++)choose(order[j],t%3==0?0:1);
  unsigned obj=cost();
  if(obj<best){best=obj;bestPack=pack;stale=0;cout<<root<<" step "<<t<<" best "<<best<<endl;save("candidate-"+to_string(root)+".matrix",bestPack);}
  else if(++stale>1){
   if(rng()%4)pack=bestPack;
   shuffle(order,order+k,rng);
   int changes=2+rng()%3;
   for(int j=0;j<changes;j++)choose(order[j],2);
   stale=0;
  }
 }
 if(!best)save("HALL-WITNESS-"+to_string(root)+".matrix",bestPack);
}
