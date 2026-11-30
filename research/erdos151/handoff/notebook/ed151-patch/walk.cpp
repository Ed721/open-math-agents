#include <cmath>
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
array<M,8> packet;
array<unsigned,8> inner;
int allowance[64];
int chosen[8];
array<string,66> base;
int labels[64];
int probed,extended,best; mt19937_64 moveRng; array<string,66> proposal; array<int,66> perm; int nFeasible=0;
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
 ++nodes;best=max(best,i);
 if(i==goal){
    ++nFeasible;
    if(moveRng()%nFeasible==0){
      proposal=base;
      for(int a=0;a<66;a++)for(int b=max(a+1,sz);b<66;b++){
        bool yes=a<sz?(packet[b-sz]&bit(a)):bool(inner[a-sz]&(1u<<(b-sz)));
        proposal[perm[a]][perm[b]]=proposal[perm[b]][perm[a]]=yes?'1':'0';
      }
    }
    return false;
  }
 for(int c=start;c<(int)candidates.size();c++){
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
using W=__uint128_t;
int popW(W w){return popcount((M)w)+popcount((M)(w>>64));}
int takeW(W& w){int v=(M)w?countr_zero((M)w):64+countr_zero((M)(w>>64));w&=w-1;return v;}
W bitW(int v){return W(1)<<v;}
using State=array<string,66>;
W C66[66];vector<W> demands66,options66;W bestOption;
void sets66(W C,int left,W chosen){
 if(!left){demands66.push_back(chosen);return;}
 while(popW(C)>=left){int v=takeW(C);sets66(C&C66[v],left-1,chosen|bitW(v));}
}
void maximal66(W C,W X,W P){
 if(!C){if(!X)options66.push_back(P);return;}
 W tmp=C|X;int pivot=takeW(tmp);W branch=C&~C66[pivot];
 while(branch){int x=takeW(branch);maximal66(C&C66[x],X&C66[x],P|bitW(x));C^=bitW(x);X|=bitW(x);}
}
int measure(const State& st){
 W f=bitW(66)-1,lo=0;
 for(int i=0;i<66;i++){
  W nb=0;for(int j=0;j<66;j++)if(st[i][j]=='1')nb|=bitW(j);
  C66[i]=f&~(nb|bitW(i));if(popW(nb)<13)lo|=bitW(i);
 }
 demands66.clear();options66.clear();sets66(f,13,0);maximal66(lo,0,0);
 int opt=demands66.size()+1;
 for(W p:options66){int miss=0;for(W d:demands66)if(!(d&p)&&++miss>=opt)break;
  if(miss<opt){opt=miss;bestOption=p;}}
 return opt;
}
void writeState(const State& a,string name){
 ofstream out(name);for(auto& s:a)out<<s<<'\n';
}

int main(int argc,char**argv){
 ifstream in(argv[1]);for(auto& s:base)in>>s;
 t=stoi(argv[2]);goal=t;int iter=stoi(argv[3]),seed=stoi(argv[4]);
 sz=66-t; if(t<2||t>6)return 3;
 full=~M(0)>>(64-sz);mt19937_64 rng(seed);
 array<int,66> order;iota(order.begin(),order.end(),0);
 moveRng.seed(seed);int current=measure(base),record=current;State champion=base;
 cout<<"initial "<<current<<" demands "<<demands66.size()<<" options "<<options66.size()<<endl;
 string tag=to_string(seed);
 for(int round=0;round<iter;round++){
  shuffle(order.begin(),order.end(),rng);
  low=0;perm=order;
  for(int i=0;i<sz;i++){
   labels[i]=order[i];neighbor[i]=0;
   for(int j=0;j<sz;j++)if(base[order[i]][order[j]]=='1')neighbor[i]|=bit(j);
   comp[i]=full&~(bit(i)|neighbor[i]);
   allowance[i]=13-popcount(neighbor[i]);
   if(allowance[i]>0)low|=bit(i);
  }
  demands.clear();candidates.clear();
  gather(full,13,0);
  shuffle(demands.begin(),demands.end(),rng);
  make(low,0);sort(candidates.begin(),candidates.end());
  best=0;nodes=0;
  nFeasible=0;fill(0,0);
  if(!nFeasible){cerr<<"original completion absent"<<endl;return 3;}
  if(proposal!=base){
   int next=measure(proposal);
   if(next<record){
    record=next;champion=proposal;writeState(champion,"champion-"+tag+".matrix");
    cout<<round<<" record "<<record<<" maxsets "<<demands66.size()<<" options "<<options66.size()<<" depth-packets "<<candidates.size()<<endl;
    if(!record){
      ofstream out("WIN-"+tag+".matrix");
      for(int i=0;i<66;i++)out<<champion[i]<<int(bool(bestOption&bitW(i)))<<'\\n';
      for(int i=0;i<66;i++)out<<int(bool(bestOption&bitW(i)));out<<"0\\n";return 0;
    }
   }
   double temp=max(80.,double(record)*0.14)*(1+(round%100)/80.);
   double r=generate_canonical<double,53>(rng);
   if(next<=current || r<exp((current-next)/temp)){base=proposal;current=next;}
  }
  if(round%200==199){base=champion;current=record;cout<<round<<" best "<<record<<endl;}
 }
}
