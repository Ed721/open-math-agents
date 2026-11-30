#include <algorithm>
#include <bit>
#include <cstdint>
#include <numeric>
#include <random>
using namespace std;
using U=__uint128_t; using W=uint64_t;
int pc(U z){return popcount((W)z)+popcount((W)(z>>64));}
int pop(U&x){int v=(W)x?countr_zero((W)x):64+countr_zero((W)(x>>64));x&=x-1;return v;}
bool witness(U C,int n,int k,const U*adj,U&ans){
 if(!k){ans=0;return true;}
 while(pc(C)>=k){
  int x=pop(C);
  if(witness(C&~adj[x],n,k-1,adj,ans)){ans|=U(1)<<x;return true;}
 }
 return false;
}
extern "C" int separate(int n,int k,const unsigned char*matrix,unsigned seed,int trials,int*res){
 mt19937_64 gen(seed);
 int pi[100];iota(pi,pi+n,0);
 for(int i=0;i<trials;i++){
  shuffle(pi,pi+n,gen);
  U adj[100]={},ans;
  for(int a=0;a<n;a++)for(int b=0;b<n;b++)if(matrix[pi[a]*n+pi[b]])adj[a]|=U(1)<<b;
  if(!witness((U(1)<<n)-1,n,k,adj,ans))return i;
  for(int j=0;j<k;j++)res[i*k+j]=pi[pop(ans)];
 }
 return trials;
}
