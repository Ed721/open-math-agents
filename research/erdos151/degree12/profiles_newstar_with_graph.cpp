#include <iostream>
#include <array>
#include <bit>
#include <fstream>
#include <string>
#include <algorithm>
#include <vector>
using namespace std;
int low(int m) {
 int r[]={1,3,6,9,14,18,23,28,36,41,50,59,68,77,87,98,109};
 int k=0; for(int x:r) k+=m>=x;return k;
}
int main(){
 const int d = 12, scale = 27720;
 int lower_saving[13][13]{};
 for (int z0=3;z0<=12;z0++) for (int h=2;h<=9;h++) {
  int best=100*scale;
  for(int z=z0;z<=12;z++) for(int k=1;k<=z;k++) {
   int excess=max(0,h-k);
   const int estimate=(k+2*low(z-k))*scale+excess*(scale/(excess+2));
   best=min(best,estimate);
  }
  lower_saving[z0][h]=best;
 }
 for(string line;cin>>line;){
 int q=line[0]-63,m=0,pos=0;array<unsigned,12> A{};for(int j=1;j<q;j++)for(int i=0;i<j;i++,pos++)
  if((line[1+pos/6]-63)>>(5-pos%6)&1){A[i]|=1u<<j;A[j]|=1u<<i;m++;}
 if(2*m<3*q || any_of(A.begin(),A.begin()+q,[q](unsigned mask){return popcount(mask)>q-4;}))continue;
 int savings2=0;array<int,12>cost{};
 for(int a=0;a<q;a++){int h=popcount(A[a]);const int hc=max(2,h-(m-(3*q+1)/2));savings2+=lower_saving[max(3,7-h)][hc];cost[a]=d-h-low(max(3,7-h));}
 array<int,16>del;del.fill(1000);
 del[q]=1+q*d-2*m-(savings2+2*scale-1)/(2*scale);
 for(unsigned J=1;J<(1u<<q);J++){
  vector<int>leaf;bool ok=true;for(unsigned t=J;t;t&=t-1){int a=countr_zero(t);if(A[a]&J){ok=false;break;}leaf.push_back(cost[a]);}
  if(!ok)continue;sort(leaf.begin(),leaf.end());int c=1+d-leaf.size();del[1]=min(del[1],c);
  for(size_t k=0;k<leaf.size();k++){c+=leaf[k];del[k+2]=min(del[k+2],c);}
 }
 cout<<q;for(int r=1;r<=d+1;r++)cout<<" "<<del[r];cout<<" "<<line<<"\n";
 }
}
