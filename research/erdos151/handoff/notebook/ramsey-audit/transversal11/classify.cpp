#include <algorithm>
#include <array>
#include <bit>
#include <iostream>
#include <string>
#include <vector>
int main(){
 std::array<int,4> counts{};
 for(std::string g;std::cin>>g;){
  int n=g[0]-63,full=(1<<n)-1;
  int p=0;
  std::array<int,12> A{};
  for(int j=1;j<n;j++)for(int i=0;i<j;i++,p++)
   if((g[1+p/6]-63)&(1<<(5-p%6))){A[i]|=1<<j;A[j]|=1<<i;}
  std::vector<int> tris,cliques{0};
  for(int i=0;i<n;i++)cliques.push_back(1<<i);
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(A[i]&(1<<j)){
   cliques.push_back((1<<i)|(1<<j));
   for(int k=j+1;k<n;k++)if(A[i]&A[j]&(1<<k)){
    if(A[i]&A[j]&A[k])return 3;
    tris.push_back((1<<i)|(1<<j)|(1<<k));
   }
  }
  cliques.insert(cliques.end(),tris.begin(),tris.end());
  int status=2;
  for(auto c=cliques.rbegin();c!=cliques.rend();c++){
    const int remain=full^*c;
    if(std::none_of(tris.begin(),tris.end(),[&](int t){return (remain&t)==t;})){status=0;break;}
    bool universal=false;
    for(int j=0;j<n;j++)if((remain&(1<<j))&&((((1<<j)|A[j])&remain)==remain)){universal=true;break;}
    if(universal){status=1;break;}
  }
  if(status==2)
   for(int side=1;side<full;side++){
    const int other=full^side;
    bool independent_join=true;
    for(int i=0;i<n;i++)if(side&(1<<i))
     if(A[i]!=other){independent_join=false;break;}
    if(independent_join){status=3;break;}
   }
  counts[status]++;
  if(status==2)std::cout<<g<<"\n";
 }
 std::cerr<<counts[0]<<" triangle-free, "<<counts[1]<<" closed neighborhood, "<<counts[2]<<" check template, "<<counts[3]<<" independent joins\n";
}
