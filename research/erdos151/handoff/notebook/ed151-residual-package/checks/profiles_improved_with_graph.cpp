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
 const int d=12;array<int,20>g2{};
 for(int z=0;z<=d;z++){g2[z]=100;for(int s=0;s<z;s++)g2[z]=min(g2[z],z-s+2*low(s));}
 for(string line;cin>>line;){
 int q=line[0]-63,m=0,pos=0;array<unsigned,12> A{};for(int j=1;j<q;j++)for(int i=0;i<j;i++,pos++)
  if((line[1+pos/6]-63)>>(5-pos%6)&1){A[i]|=1u<<j;A[j]|=1u<<i;m++;}
 if(2*m<3*q || any_of(A.begin(),A.begin()+q,[q](unsigned mask){return popcount(mask)>q-4;}))continue;
 int savings2=0;array<int,12>cost{};
 for(int a=0;a<q;a++){int h=popcount(A[a]);int b=max(8,h+4);savings2+=g2[max(0,min(b,d)-1-h)];cost[a]=d-h-low(max(0,7-h));}
 array<int,16>del;del.fill(1000);
 del[q]=1+q*d-2*m-(savings2+1)/2;
 for(unsigned J=1;J<(1u<<q);J++){
  vector<int>leaf;bool ok=true;for(unsigned t=J;t;t&=t-1){int a=countr_zero(t);if(A[a]&J){ok=false;break;}leaf.push_back(cost[a]);}
  if(!ok)continue;sort(leaf.begin(),leaf.end());int c=1+d-leaf.size();del[1]=min(del[1],c);
  for(size_t k=0;k<leaf.size();k++){c+=leaf[k];del[k+2]=min(del[k+2],c);}
 }
 cout<<q;for(int r=1;r<=d+1;r++)cout<<" "<<del[r];cout<<" "<<line<<"\n";
 }
}
