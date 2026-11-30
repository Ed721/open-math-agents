#include <algorithm>
#include <array>
#include <bit>
#include <iostream>
#include <string>
#include <vector>
int n;
int E[8];
int lists[8];
int A[16];
long long tableaux,eligible,blocked;
int take(int& t){int v=std::countr_zero((unsigned)t);t&=t-1;return v;}
bool choices(int i,std::array<int,8>& picked) {
 if(i==n)return true;
 int avail=lists[i];
 for(int z=E[i]&((1<<i)-1);z;){int j=take(z);avail&=~(1<<picked[j]);}
 for(;avail;){picked[i]=take(avail);if(choices(i+1,picked))return true;}
 return false;
}
bool k4_after(int u,int v) {
 if(!(A[u]&A[v]))return false;
 for(int c=A[u]&A[v];c;){int w=take(c);if(A[w]&c)return true;}
 return false;
}
void enumerate(int i,int used) {
 if(i==n) {
  ++tableaux;
  for(int x=0;x<n;x++){
   int supported=0;
   for(int z=E[x];z;){int y=take(z);supported|=lists[y];}
   if(lists[x]&~supported)return;
  }
  ++eligible;
  std::array<int,8> p{};
  if(!choices(0,p)){
   ++blocked;
   if(blocked<=3){for(int x=0;x<n;x++){int s=lists[x],a=take(s),b=take(s);std::cout<<"("<<a<<","<<b<<") ";}std::cout<<'\n';}
  }
  return;
 }
 for(int u=0;u<=used;u++)for(int v=u+1;v<=used+(u==used);v++){
  auto mask=(1<<u)|(1<<v);
  bool compatible=true;
  for(int z=E[i]&((1<<i)-1);z;){int j=take(z);if(lists[j]==mask){compatible=false;break;}}
  if(!compatible)continue;
  bool added=!(A[u]&(1<<v));
  if(added&&k4_after(u,v))continue;
  A[u]|=1<<v;A[v]|=1<<u;
  lists[i]=mask;
  enumerate(i+1,std::max(used,v+1));
  if(added){A[u]&=~(1<<v);A[v]&=~(1<<u);}
 }
}
int main(){
 for(std::string code;std::cin>>code;){
  n=code[0]-63;
  std::fill(E,E+8,0);
  int k=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)
    if((code[1+k/6]-63)&(1<<(5-k%6))){E[i]|=1<<j;E[j]|=1<<i;}
  tableaux=eligible=blocked=0;
  enumerate(0,0);
  std::cout<<code<<" "<<tableaux<<" "<<eligible<<" "<<blocked<<"\n";
 }
}
