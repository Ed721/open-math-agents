#include <cadical.hpp>
#include <bit>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
int main(){int n,q;string code;
 while(cin>>n>>q>>code){
  vector<pair<int,int>> E;int at=0;
  for(int j=1;j<q;j++)for(int i=0;i<j;i++,at++)if(((code[1+at/6]-63)>>(5-at%6))&1)E.emplace_back(i,j);
  CaDiCaL::Solver s;s.set("quiet",1);s.add(1);s.add(0);
  const unsigned full=(1u<<q)-1;
  for(unsigned x=0;x<=full;x++){
   int e=0;
   for(auto [i,j]:E){e++;bool a=x&(1u<<i),b=x&(1u<<j);if(a==b)s.add(a?e:-e);}
   s.add(0);
  }
  if(s.solve()==10){cout<<n<<" "<<q<<" "<<E.size()<<" "<<code<<" ";for(int e=1;e<=(int)E.size();e++)cout<<(s.val(e)>0);cout<<"\n";}
 }
}
