#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <string>
#include <vector>
using namespace std;
using U=__uint128_t;using W=uint64_t;constexpr int n=66;constexpr U full=(U(1)<<n)-1;
U bit(int i){return U(1)<<i;}
int pc(U x){return popcount((W)x)+popcount((W)(x>>64));}
int pop(U&x){int j=(W)x?countr_zero((W)x):64+countr_zero((W)(x>>64));x&=x-1;return j;}
struct Graph{
 array<U,n> adj{};
 void toggle(int u,int v){adj[u]^=bit(v);adj[v]^=bit(u);}
 int isets(U V,int k,int cap=1)const{
  if(!k)return 1;
  int count=0;
  while(pc(V)>=k){
   int i=pop(V);count+=isets(V&~adj[i],k-1,cap-count);
   if(count>=cap)break;
  }return count;
 }
 bool findset(U V,int k,U&answer)const{
  if(!k){answer=0;return true;}
  while(pc(V)>=k){int j=pop(V);if(findset(V&~adj[j],k-1,answer)){answer|=bit(j);return true;}}
  return false;
 }
 bool broken(const vector<pair<int,int>>&del,U&ans)const{
  for(auto [x,y]:del){
   if(adj[x]&bit(y))continue;
   U anti=full&~(adj[x]|adj[y]|bit(x)|bit(y));
   if(findset(anti,12,ans)){ans|=bit(x)|bit(y);return true;}
  }
  return false;
 }
 void maxima(U V,int k,U chosen,U allowed,vector<U>&out)const{
  if(!k){out.push_back(chosen&allowed);return;}
  while(pc(V)>=k){int i=pop(V);maxima(V&~adj[i],k-1,chosen|bit(i),allowed,out);}
 }
 bool hit(U allowed,U chosen,const vector<U>&obs,U&ans)const{
  U best=0;int size=n+1;
  for(U E:obs)if(!(chosen&E)){U x=allowed&E;int k=pc(x);if(!k)return false;if(k<size){size=k;best=x;}}
  if(size==n+1){ans=chosen;return true;}
  while(best){int i=pop(best);allowed&=~bit(i);if(hit(allowed&~adj[i],chosen|bit(i),obs,ans))return true;}
  return false;
 }
 int frozen(U& allowed)const{
  U fullDeg=0;for(int i=0;i<n;i++)if(pc(adj[i])==13)fullDeg|=bit(i);
  allowed=full^fullDeg;
  return isets(fullDeg,13,3000);
 }
 bool extend(U allowed,U&ans)const{
  vector<U>obs;maxima(full,13,0,allowed,obs);
  sort(obs.begin(),obs.end());obs.erase(unique(obs.begin(),obs.end()),obs.end());return hit(allowed,0,obs,ans);
 }
 void emit(string name,U newN=0)const{
  ofstream f(name);for(int i=0;i<n;i++){for(int j=0;j<n;j++)f<<(bool)(adj[i]&bit(j));if(newN)f<<(bool)(newN&bit(i));f<<'\n';}
  if(newN){for(int j=0;j<n;j++)f<<(bool)(newN&bit(j));f<<"0\n";}
 }
 W key()const{W v=1327;for(auto N:adj){v=(v^(W)N)*11400714819323198485ULL;v=(v^(W)(N>>64))*11400714819323198485ULL;}return v;}
};
struct State{Graph graph;int frozen;W random;};
int main(int argc,char**argv){
 int lane=argc>1?stoi(argv[1]):0,width=argc>2?stoi(argv[2]):10;
 mt19937_64 rng(123470+lane);
 Graph seed;ifstream f(argc>3?argv[3]:"seed.matrix");string line;
 for(int i=0;i<n;++i){f>>line;for(int j=0;j<n;++j)if(line.at(j)=='1')seed.adj[i]|=bit(j);}
 U allowed;int record=seed.frozen(allowed);vector<State> frontier{{seed,record,rng()}};set<W>seen{seed.key()};
 for(int depth=0;depth<80&&!frontier.empty();depth++){
  vector<State> next;
  long long considered=0,valid=0,zeros=0;
  for(auto&state:frontier){
   Graph g=state.graph;
   auto visited=[&](){
    if(!seen.insert(g.key()).second)return false;
    valid++;U allowed;int score=g.frozen(allowed);
    if(!score){zeros++;U W;if(g.extend(allowed,W)){g.emit("witness-"+to_string(lane)+".matrix",W);return true;}}
    if(score<record){record=score;g.emit("best-"+to_string(lane)+".matrix");cerr<<"record "<<record<<" depth "<<depth<<endl;}
    next.push_back({g,score,rng()});return false;
   };
   for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
    if(g.adj[i]&bit(j)){
     U a=full&~(g.adj[i]|g.adj[j]|bit(i)|bit(j));
     if(g.isets(a,12))continue;
     g.toggle(i,j);if(visited())return 0;g.toggle(i,j);continue;
    }
    U common=g.adj[i]&g.adj[j];int c=pc(common);
    if(c>5)continue;
    array<int,10> middle{};for(int r=0;r<c;r++)middle[r]=pop(common);
    int di=pc(g.adj[i]),dj=pc(g.adj[j]);
    for(int mask=0;mask<(1<<c);mask++){
     int z=popcount((unsigned)mask);if(di+1-z>13||dj+1-(c-z)>13)continue;
     for(int r=0;r<c;r++)g.toggle((mask>>r&1)?i:j,middle[r]);
     g.toggle(i,j);considered++;
     bool good=true;
     for(int r=0;r<c&&good;r++){
      int x=(mask>>r&1)?i:j,y=middle[r];
      U anti=full&~(g.adj[x]|g.adj[y]|bit(x)|bit(y));
      good=!g.isets(anti,12);
     }
     if(good&&visited())return 0;
     if(!good){
      vector<pair<int,int>> first;
      for(int r=0;r<c;r++)first.push_back({(mask>>r&1)?i:j,middle[r]});
      U intersection;
      if(!g.broken(first,intersection))abort();
      for(U scan=intersection;scan;){
       int u=pop(scan);
       if(!(intersection&bit(u)))continue;
       for(U choices=scan&intersection;choices;){
        int v=pop(choices);
        if(!(intersection&bit(u)))break;
        if(!(intersection&bit(v)))continue;
        U ks=g.adj[u]&g.adj[v];int num=pc(ks);
        if(num>6) continue;
        if(pc(g.adj[u])+pc(g.adj[v])+2-num>26)continue;
        g.toggle(u,v);
        U violation;
        if(g.broken(first,violation)){intersection&=violation;g.toggle(u,v);continue;}
        array<int,10> cc{};for(int t=0;t<num;t++)cc[t]=pop(ks);
        int du=pc(g.adj[u]),dv=pc(g.adj[v]);
        for(int m2=0;m2<(1<<num);m2++){
         int d2=popcount((unsigned)m2);if(du-d2>13||dv-num+d2>13)continue;
         vector<pair<int,int>> second;
         for(int t=0;t<num;t++){int a=(m2>>t&1)?u:v;g.toggle(a,cc[t]);second.push_back({a,cc[t]});}
         if(!seen.contains(g.key())&&!g.broken(second,violation)&&visited())return 0;
         for(auto [a,b]:second)g.toggle(a,b);
        }
        g.toggle(u,v);
       }
      }
     }
     g.toggle(i,j);for(int r=0;r<c;r++)g.toggle((mask>>r&1)?i:j,middle[r]);
    }
   }
  }
  cerr<<"depth "<<depth<<" considered "<<considered<<" valid "<<valid<<" frozen-zero "<<zeros<<" seen "<<seen.size()<<endl;
  sort(next.begin(),next.end(),[](const State&a,const State&b){return pair(a.frozen,a.random)<pair(b.frozen,b.random);});
  if((int)next.size()>width){
   shuffle(next.begin()+width/2,next.end(),rng);next.resize(width);
  }
  frontier=move(next);
 }
}
