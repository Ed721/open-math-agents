#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
bool feasible(int n,int t,int k,const vector<int>& f){
 int nodes=n-t;
 vector<int> cost(nodes,k+1);cost[0]=0;
 for(int p=1;p<=nodes;p++){
  if(cost[p-1]+f[nodes-p]>k)continue;
  if(p==nodes)return true;
  if(f[p]+f[nodes-p]>k)continue;
  for(int x=p;x<nodes;x++)cost[x]=min(cost[x],cost[x-p]+f[p]);
 }
 return false;
}
int main(int argc,char**argv){
 int t=atoi(argv[1]),cap=atoi(argv[2]);
 vector<int> f(cap+1,0),th={1,3,6,9,14,18,23,28,36,42,50,59,68};
 for(int n=1;n<=cap;n++){
  f[n]=max(f[n-1],(int)(upper_bound(th.begin(),th.end(),n)-th.begin()));
  if(n>t+1)while(!feasible(n,t,f[n],f))f[n]++;
  cout<<n<<" "<<f[n]<<"\n";
 }
}
