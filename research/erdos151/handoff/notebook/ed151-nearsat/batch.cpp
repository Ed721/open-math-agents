#include <algorithm>
#include <bit>
#include <cstdint>
#include <numeric>
#include <random>
using U=__uint128_t;
using namespace std;
int pc(U z){return popcount((uint64_t)z)+popcount((uint64_t)(z>>64));}
int pop(U&z){int i=(uint64_t)z?countr_zero((uint64_t)z):64+countr_zero((uint64_t)(z>>64));z&=z-1;return i;}
struct Search{
 U adj[67]; int path[14],perm[67],*out,left,idx=0;
 void rec(U avail,int dep){
  if(dep==14){copy(path,path+14,out+14*idx++);--left;return;}
  while(left&&pc(avail)>=14-dep){
   int i=pop(avail);path[dep]=perm[i];rec(avail&~adj[i],dep+1);
  }
 }
};
extern "C" int batch(const unsigned char*b,unsigned seed,int nmax,int*out){
 Search s{};s.left=nmax;s.out=out;mt19937 rng(seed);
 iota(s.perm,s.perm+67,0);shuffle(s.perm,s.perm+67,rng);
 for(int i=0;i<67;i++)for(int j=0;j<67;j++)if(b[67*s.perm[i]+s.perm[j]])s.adj[i]|=U(1)<<j;
 s.rec((U(1)<<67)-1,0);return s.idx;
}
