#include <algorithm>
#include <array>
#include <bit>
#include <iostream>
#include <string>
#include <map>
int main(int argc, char** argv) {
 if(argc!=2)return 1;
 int cap=std::stoi(argv[1]);
 std::map<int,int> total, kept;
 for(std::string code;std::cin>>code;) {
  int n=code[0]-63;
  ++total[n];
  std::array<unsigned,12> adj{};
  int bit=0,edges=0;
  for(int j=0;j<n;j++) for(int i=0;i<j;i++,bit++) {
   if((((code[1+bit/6]-63)>>(5-bit%6))&1)==0)continue;
   adj[i]|=1u<<j;adj[j]|=1u<<i; edges++;
  }
  std::array<int,12> weight{};
  for(int j=0;j<n;j++){
   int h=std::popcount(adj[j]);
   weight[j]=h+(h<=4?2:h<=6?1:0)-4;
  }
  bool ok=true;
  for(unsigned J=0;J<(1u<<n)&&ok;++J) {
   if(std::popcount(J)<3)continue;
   bool independent=true;int h1=-1,h2=-1,h3=-1;
   for(unsigned left=J;left;left&=left-1){
    int x=std::countr_zero(left);
    if(adj[x]&J){independent=false;break;}
    int w=weight[x];
    if(w>=h1){h3=h2;h2=h1;h1=w;}
    else if(w>=h2){h3=h2;h2=w;}
    else h3=std::max(h3,w);
   }
   if(independent&&std::popcount(J)+h1+h2+h3>cap)ok=false;
  }
  if(ok){++kept[n];std::cout<<n<<' '<<edges<<' '<<code<<'\n';}
 }
 for(auto [n,v]:total)std::cerr<<n<<" tested "<<v<<" survivors "<<kept[n]<<'\n';
}
