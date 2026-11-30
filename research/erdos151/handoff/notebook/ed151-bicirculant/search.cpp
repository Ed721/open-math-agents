#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
using W=uint64_t;
using namespace std;
#ifndef ORBIT_SIZE
#define ORBIT_SIZE 34
#endif
constexpr int m=ORBIT_SIZE;
constexpr W U=(W(1)<<m)-1;
W one(int i){return W(1)<<i;}
W rot(W x,int k){return ((x<<k)&U)|(x>>(m-k));}
int take(W& x){int i=countr_zero(x);x&=x-1;return i;}
W scale(W x,int u){W y=0;while(x)y|=one(take(x)*u%m);return y;}
bool tf(W x){for(W t=x;t;)if(rot(x,take(t))&x)return false;return true;}
struct Layer{
 W s;
 array<W,m> nb;
 vector<W> tests;
 bool has(W x,int k)const{
  if(k<=1)return k<=0||x;
  while(popcount(x)>=k){int a=take(x);if(has(x&~nb[a],k-1))return true;}
  return false;
 }
 void build(W x,int k,W base){
  if(k==0){tests.push_back(base);return;}
  while(popcount(x)>=k){int a=take(x);build(x&~nb[a],k-1,base|one(a));}
 }
};
int main(int argc,char**argv){
 int lane=argc>1?stoi(argv[1]):0,mod=argc>2?stoi(argv[2]):1;
 vector<Layer> ls;
 for(unsigned p=0;p<(1u<<(m/2));++p){
  W s=0;for(int i=1;i<=m/2;++i)if((p>>(i-1))&1)s|=one(i)|one(m-i);
  if(popcount(s)>13||!tf(s))continue;
  Layer l{};l.s=s;for(int i=0;i<m;i++)l.nb[i]=rot(s,i);
  if(l.has(U&~(s|1),13))continue;
  // A two-layer witness would require an independent crossing set,
  // so every surviving same-layer graph has independence at most thirteen.
  for(int size=13;size>=9;--size)l.build(U&~(s|1),size-1,1);
  ls.push_back(move(l));
 }
 cerr<<"layers "<<ls.size()<<"\n";
 vector<W> units;for(int u=1;u<m;++u)if(gcd(u,m)==1)units.push_back(u);
 array<long long,14> counts{};long long pairs=0,tests=0;
 for(const auto& a:ls){
  if(any_of(units.begin(),units.end(),[&](int u){return scale(a.s,u)<a.s;}))continue;
  for(const auto& b:ls){
   W bc=b.s;for(int u:units)bc=min(bc,scale(b.s,u));
   if(a.s>bc)continue;
   if(any_of(units.begin(),units.end(),[&](int u){return scale(a.s,u)==a.s&&scale(b.s,u)<b.s;}))continue;
   if(pairs++%mod!=lane)continue;
   int cap=13-max(popcount(a.s),popcount(b.s));
   W forbid=a.s|b.s;
   array<W,m> conflict{};for(int i=0;i<m;++i)conflict[i]=rot(forbid,i);
   auto candidate=[&](W c){
    for(W t=c;t;){int j=take(t);if(rot(c,(m-j)%m)<c)return;}
    counts[popcount(c)]++;
    // Every order-fourteen independent set using this layer can be translated
    // to contain zero in it. The other layer must have the remaining vertices.
    auto detects=[&](const Layer& first,const Layer& second,W steps){
     array<W,m> cross{};for(int i=0;i<m;i++)cross[i]=rot(steps,i);
     for(W I:first.tests){
      W left=U;for(W x=I;x&&left;)left&=~cross[take(x)];
      if(second.has(left,14-popcount(I)))return true;
     }
     return false;
    };
    if(detects(a,b,c)||detects(b,a,scale(c,m-1)))return;
    ++tests;
    auto complete=[&](auto& self,W x,W y,int k)->bool{
     if(b.has(y,k))return true;
     while(x&&popcount(x)+popcount(y)>=k){int i=take(x);if(self(self,x&~a.nb[i],y&~rot(c,i),k-1))return true;}return false;
    };
    if(!complete(complete,U&~(1|a.s),U&~c,13)) cout<<"WITNESS "<<a.s<<" "<<b.s<<" "<<c<<endl;
   };
   if(cap==0){candidate(0);continue;}
   auto rec=[&](auto& self,W possible,W skipped,W c)->void{
    if(popcount(c)==cap){candidate(c);return;}
    if(!possible){if(!skipped)candidate(c);return;}
    while(possible){int i=take(possible);self(self,possible&~conflict[i],skipped&~conflict[i],c|one(i));skipped|=one(i);}
   };
   rec(rec,U&~(forbid|1),0,1);
  }
 }
 cerr<<"pairs "<<pairs<<" counts";for(auto z:counts)cerr<<" "<<z;cerr<<" full "<<tests<<"\n";
}
