#define main rewire_main
#include "rewire.cpp"
#undef main
int main(int argc,char**argv){
 ifstream in(argv[1]);int q=stoi(argv[2]),rounds=stoi(argv[3]);gen.seed(stoi(argv[4]));string row;
 for(int i=0;i<n;i++){in>>row;for(int j=0;j<n;j++)if(row[j]=='1')graph[i]|=b(j);}
 update();findSets(full,14,0);
 vector<W> constraints=demand;
 for(int i=0;i<n;i++)if(pc(graph[i])>13)constraints.push_back(graph[i]|b(i));
 for(int t=0;t<rounds;t++){
  W holes=0;auto need=constraints;
  while(!need.empty()&&pc(holes)<q){
   int cover[n]={};for(W z:need)while(z)cover[take(z)]++;
   int idx=max_element(cover,cover+n)-cover;
   vector<int> opts;
   for(int i=0;i<n;i++)if(cover[i]*3>=cover[idx])opts.push_back(i);
   idx=opts[gen()%opts.size()];
   holes|=b(idx);need.erase(remove_if(need.begin(),need.end(),[&](W z){return z&b(idx);}),need.end());
  }
  if(need.size())continue;
  while(pc(holes)<q)holes|=b(gen()%n);
  while(holes)cout<<take(holes)<<" ";cout<<'\n';
 }
}
