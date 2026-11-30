#include <algorithm>
#include <array>
#include <bit>
#include <iostream>
#include <sstream>
#include <string>
using namespace std;
constexpr int S=27720;
int table[13][13][13][2];
int H(int z){return (z>=1)+(z>=3)+(z>=6)+(z>=9)+(z>=14)+(z>=18);}
int main(){
 for(int h=2;h<=8;h++)for(int c=0;c<=h;c++)for(int old=0;old<=h;++old)for(int avoid=0;avoid<=1;++avoid){
  int best=100*S;
  for(int z=max(3,7-h);z<=9;++z)for(int m=(c>0);m<=z;++m){
   int x=max(0,c-m);
   int extra=x*(S/(2*(x+2)));
   int save=(avoid?0:max(old,H(z-m+old)))*S;
   best=min(best,m*(S/2)+extra+save);
  }
  table[h][c][old][avoid]=best;
 }
 int host,goal; while(cin>>host>>goal){ string line; getline(cin,line);
  istringstream row(line);int q;row>>q;array<int,14>D;D.fill(1000);
  for(int r=1;r<=13;r++)row>>D[r];string code;row>>code;
  array<int,12>adj{},deg{};int pos=0,e=0;
  for(int j=1;j<q;j++)for(int i=0;i<j;i++,pos++)if((code[1+pos/6]-63)>>(5-pos%6)&1){adj[i]|=1<<j;adj[j]|=1<<i;++e;}
  for(int i=0;i<q;i++)deg[i]=popcount((unsigned)adj[i]);
  const unsigned U=(1u<<q)-1;int extras=e-(3*q+1)/2;
  bool excluded=false;
  for(unsigned A=1;A<U&&!excluded;A++){
   unsigned out=U^A;
   int r=popcount(A),init=1;
   if(r<2)continue;
   int old[12]{},kp[12]{},s0[12]{},s1[12]{},Sbest=0;
   unsigned incident=0, unique[12]{};
   for(unsigned x=out;x;x&=x-1){
    int j=countr_zero(x);unsigned N=adj[j]&A;
    if(N){incident|=1u<<j;init++;if(has_single_bit(N)){old[countr_zero(N)]++;unique[countr_zero(N)]|=1u<<j;}}
   }
   for(unsigned x=A;x;x&=x-1){
    int i=countr_zero(x);
    init+=12-deg[i];
    kp[i]=max(0,(int)popcount((unsigned)adj[i]&A)-extras);
    s0[i]=table[deg[i]][kp[i]][old[i]][0];
    s1[i]=table[deg[i]][kp[i]][0][1];
    Sbest+=s0[i];
   }
   int best=Sbest;
   unsigned T=incident; do {
    int score=Sbest+popcount(T)*S;unsigned compromised=0, guaranteed=T;
    for(unsigned x=T;x;x&=x-1)compromised|=adj[countr_zero(x)]&A;
    for(unsigned x=compromised;x;x&=x-1){int i=countr_zero(x);score+=s1[i]-s0[i]+popcount(unique[i]&~T)*S;guaranteed|=unique[i];}
    best=max(best,score);
    int m=host-init+(score+S-1)/S,need=goal-r;
    unsigned live=guaranteed|(out&~incident);
    int R[]={1,1,3,6,9,14,18,23,28,36,41,50,59,68,77,87};
    if(need>=1 && need<=8){
     if(m>=R[need])excluded=true;
     if(need>=2)for(unsigned x=live;x;x&=x-1){
      int i=countr_zero(x), bi=12-max(8,max(2,deg[i]-extras)+4);
      if(bi<m-R[need-1])excluded=true;
      if(need>=3)for(unsigned y=(live&~adj[i])&((1u<<i)-1);y;y&=y-1){
       int j=countr_zero(y),bj=12-max(8,max(2,deg[j]-extras)+4);
       if(bi+bj<m-1-R[need-2])excluded=true;
      }
     }
    }
    if(need==9&&(m>=36||(m>=33&&live)))excluded=true;
    if(need==9&&m>=31){
     for(unsigned x=live;x;x&=x-1){
      int i=countr_zero(x),bi=12-max(8,max(2,deg[i]-extras)+4);
      if(bi<m-28)excluded=true;
      for(unsigned y=(live&~adj[i])&((1u<<i)-1);y;y&=y-1){
       int j=countr_zero(y),bj=12-max(8,max(2,deg[j]-extras)+4);
       if(bi+bj<m-24||(m==32&&popcount(live)>=3))excluded=true;
      }
     }
     if(m==32&&popcount(live)>=4)excluded=true;
    }

    if(need==10&&(m>=41||(m>=40&&live)))excluded=true;
    if(need==11&&(m>=50||(m>=47&&live)))excluded=true;
    if((need>=2&&need<=9)||(need==10&&m>=38)||(need==11&&m>=44)||(need==14&&m>=67)||(need==15&&m>=75)){
     if(popcount(live)>=need) excluded=true;
     unsigned deletedOld=incident&~guaranteed;
     // A singleton at an uncompromised anchor may enter the retained independent set.
     for(unsigned x=A&~compromised;x;x&=x-1)deletedOld&=~unique[countr_zero(x)];
     int capSum[12]{};
     for(unsigned x=live;x;x&=x-1){
       int i=countr_zero(x), among=popcount(A&adj[i]), hcore=max(2,deg[i]-extras);
       int lost=1+popcount((A|deletedOld)&adj[i]);
       if(among>extras) lost++;
       int dr=min(need-1,12-lost),br=min(dr,12-max(8,hcore+4));
       capSum[i]=dr+br;
     }
     for(unsigned P=live;P&&!excluded;P=(P-1)&live){
      int k=popcount(P);if(k>=need)continue;
      bool indy=true;int capacity=0;
      for(unsigned x=P;x;x&=x-1){
       int i=countr_zero(x);
       if(adj[i]&P){indy=false;break;}
       capacity+=capSum[i];
      }
      if(!indy)continue;
      for(unsigned x=live&~P;x;x&=x-1){int i=countr_zero(x);capacity-=max(0,popcount((unsigned)adj[i]&P)-2);}
      if(capacity<2*(m-k-R[need-k]+1))excluded=true;
     }
    }
    if(need==10&&m>=38)for(unsigned x=live;x;x&=x-1){
     int i=countr_zero(x),bi=12-max(8,max(2,deg[i]-extras)+4);
     if((m>=39&&bi<4)||bi<2||(live&~adj[i]&~(1u<<i)))excluded=true;
    }
    if(excluded||!T)break;
    T=(T-1)&incident;
   }while(true);
   D[r]=min(D[r],init-(best+S-1)/S);
  }
  if(!excluded)cout<<host<<" "<<q<<" "<<code<<"\n";
 }
}
