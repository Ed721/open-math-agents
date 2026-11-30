#include "cadical.hpp"
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <sstream>
#include <string>
#include <vector>

using Mask = __uint128_t;
constexpr int n=66, target=67, bound=13;
using Graph=std::array<Mask,target>;
Mask bit(int v){return Mask{1}<<v;}
int count(Mask x){return std::popcount((uint64_t)x)+std::popcount((uint64_t)(x>>64));}
int pop(Mask& x){
  int v=(uint64_t)x?std::countr_zero((uint64_t)x):64+std::countr_zero((uint64_t)(x>>64));
  x&=x-1;
  return v;
}
void collect(const Graph& adj, Mask left, int k, Mask selected, std::vector<Mask>& out, size_t cap) {
  if(k==0){out.push_back(selected);return;}
  while(count(left)>=k && out.size()<cap){
    int v=pop(left);
    collect(adj,left&~adj[v],k-1,selected|bit(v),out,cap);
  }
}
Graph original{};
std::vector<Mask> original13;
struct Trial {
  const int d, oldn, fresh;
  int next{0};
  Graph core{}, fixed{};
  std::vector<int> old;
  int edge[target][target]{};
  Mask active{};
  CaDiCaL::Solver sat;
  void add(const std::vector<int>& clause){for(int x:clause)sat.add(x);sat.add(0);}
  void atmost(const std::vector<int>& xs, int cap){
    if((int)xs.size()<=cap)return;
    if(cap==0){for(int v:xs)add({-v});return;}
    std::vector<int> prior(cap+2);
    for(size_t i=0;i<xs.size();i++){
      std::vector<int> row(cap+2);
      for(int j=1;j<=std::min(cap+1,(int)i+1);j++){
        row[j]=++next;
        if(j==1)add({-xs[i],row[j]});
        else if(prior[j-1])add({-xs[i],-prior[j-1],row[j]});
        if(prior[j])add({-prior[j],row[j]});
      }
      prior=std::move(row);
    }
    add({-prior[cap+1]});
  }
  Trial(Mask omit, bool chords, int deletions):d(count(omit)),oldn(n-d),fresh(target-oldn){
    sat.set("quiet",1);
    for(int i=0;i<n;i++)if(!(omit&bit(i)))old.push_back(i);
    for(int i=0;i<oldn;i++)for(int j=i+1;j<oldn;j++)if(original[old[i]]&bit(old[j])){
      core[i]|=bit(j);core[j]|=bit(i);
    }
    if(!deletions)fixed=core;
    Mask base_active=0;
    for(int i=0;i<oldn;i++)if(count(core[i])<bound)base_active|=bit(i);
    active=deletions?bit(oldn)-1:base_active;
    std::vector<int> removed;
    for(int i=0;i<target;i++)for(int j=i+1;j<target;j++){
      if(i<oldn && !(active&bit(i)))continue;
      if(j<oldn && (core[i]&bit(j))){
        if(deletions){
          edge[i][j]=edge[j][i]=++next;
          removed.push_back(-next);
        }
        continue;
      }
      if(j<oldn && (!chords || !(active&bit(j)) ||
          count(core[i]&core[j])>deletions))continue;
      edge[i][j]=edge[j][i]=++next;
    }
    atmost(removed,deletions);
    for(int i=0;i<target;i++){
      std::vector<int> incidence;
      for(int j=0;j<target;j++)if(edge[i][j])incidence.push_back(edge[i][j]);
      atmost(incidence,bound-count(fixed[i]));
    }
    for(int a=0;a<target;a++)for(int b=a+1;b<target;b++){
      if(!edge[a][b] && !(fixed[a]&bit(b)))continue;
      for(int c=b+1;c<target;c++){
        if(!edge[a][c] && !(fixed[a]&bit(c)))continue;
        if(!edge[b][c] && !(fixed[b]&bit(c)))continue;
        std::vector<int> forbidden;
        for(int x:{edge[a][b],edge[a][c],edge[b][c]})if(x)forbidden.push_back(-x);
        add(forbidden);
      }
    }

    // For any surviving old independent 13-set, adding a fresh vertex
    // requires choosing a chord of the set or a spoke meeting it.
    Mask available_orig=0, base_orig=0;
    for(Mask a=active;a;){int i=pop(a);available_orig|=bit(old[i]);}
    for(Mask a=base_active;a;){int i=pop(a);base_orig|=bit(old[i]);}
    std::set<Mask> masks;
    for(Mask S:original13)if(!(S&omit)){
      Mask relevant=S&available_orig;
      if(count(S&base_orig)<=5)masks.insert(relevant);
    }
    std::vector<Mask> order(masks.begin(),masks.end()), kept;
    std::stable_sort(order.begin(),order.end(),[&](Mask S,Mask T){
      return count(S&base_orig)<count(T&base_orig);
    });
    for(Mask S:order){
      if(deletions && kept.size()>=700)break;
      if(std::any_of(kept.begin(),kept.end(),[&](Mask T){return (S&T)==T;}))continue;
      kept.push_back(S);
      std::vector<int> chord_clause;
      for(int i=0;i<oldn;i++)if(S&bit(old[i]))
        for(int j=i+1;j<oldn;j++)if((S&bit(old[j]))&&edge[i][j])chord_clause.push_back(edge[i][j]);
      for(int v=oldn;v<target;v++){
        auto clause=chord_clause;
        for(int i=0;i<oldn;i++)if(S&bit(old[i]))clause.push_back(edge[i][v]);
        add(clause);
      }
    }
  }
  int solve(int conflicts,int rounds,int deletions){
    for(int iteration=0;iteration<rounds;iteration++){
      sat.limit("conflicts",conflicts);
      int answer=sat.solve();
      if(answer!=10){
        if(answer==0)std::cerr<<"conflict cap at refinement "<<iteration<<"\n";
        return answer;
      }
      Graph g=fixed;
      for(int i=0;i<target;i++)for(int j=i+1;j<target;j++){
        if(edge[i][j]&&sat.val(edge[i][j])>0){g[i]|=bit(j);g[j]|=bit(i);}
      }
      std::vector<Mask> bad;
      // Every obstruction must use a fresh vertex. Avoid redundant rooted searches.
      Mask left=bit(oldn)-1;
      if(deletions)collect(g,left,bound+1,0,bad,128);
      for(int v=oldn;v<target;v++){
        collect(g,left&~g[v],bound,bit(v),bad,128u*(v-oldn+1+bool(deletions)));
        left|=bit(v);
      }
      if(bad.empty()){
        std::cout<<"WITNESS "<<oldn<<" old vertices, "<<next<<" variables, "<<iteration<<" refinements\n";
        for(int v=0;v<target;v++){
          for(int w=0;w<target;w++)std::cout<<(bool)(g[v]&bit(w));
          std::cout<<'\n';
        }
        std::cout.flush();
        return 10;
      }
      for(Mask S:bad){
        std::vector<int> clause;
        for(Mask t=S;t;){
          int i=pop(t);
          for(Mask z=t;z;){int j=pop(z);if(edge[i][j])clause.push_back(edge[i][j]);}
        }
        add(clause);
      }
    }
    return 0;
  }
};
int main(int argc,char**argv){
  if(argc<6)return 2;
  for(int v=0;v<n;v++){
    std::string row;std::cin>>row;
    if(row.size()!=n)return 2;
    for(int w=0;w<n;w++)if(row[w]=='1')original[v]|=bit(w);
  }
  collect(original,bit(n)-1,13,0,original13,1000000);
  int omit=std::stoi(argv[1]), limit=std::stoi(argv[2]), seed=std::stoi(argv[3]);
  int lane=std::stoi(argv[4]), lanes=std::stoi(argv[5]);
  int conflicts=argc>6?std::stoi(argv[6]):30000;
  bool chords=argc>7 && std::stoi(argv[7])!=0;
  int deletions=argc>7?std::max(0,std::stoi(argv[7])-1):0;
  std::vector<Mask> candidates;
  std::mt19937 gen(seed);
  if(omit<=3 && limit==0){
    for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){
      if(omit==2)candidates.push_back(bit(u)|bit(v));
      else for(int w=v+1;w<n;w++)candidates.push_back(bit(u)|bit(v)|bit(w));
    }
  }else{
    std::set<Mask> seen;
    // Half uniform samples, half high-degree independent omissions.
    Mask high=0;
    for(int v=0;v<n;v++)if(count(original[v])==bound)high|=bit(v);
    for(int i=0;i<limit;i++){
      Mask s=0;
      if(i%2){
        Mask choices=high;
        while(choices && count(s)<omit){
          int index=gen()%count(choices);
          Mask pool=choices;
          while(index--)pop(pool);
          int v=pop(pool);
          s|=bit(v);
          choices&=~(original[v]|bit(v));
        }
      }else while(count(s)<omit)s|=bit(gen()%n);
      if(count(s)==omit && seen.insert(s).second)candidates.push_back(s);
    }
  }
  if(const char* one=std::getenv("RUN_OMIT")){
    std::istringstream select(one);
    Mask chosen=0;
    for(int v;select>>v;){
      if(v<0 || v>=n)return 2;
      chosen|=bit(v);
    }
    if(count(chosen)!=omit)return 2;
    candidates={chosen};
  }
  std::shuffle(candidates.begin(),candidates.end(),gen);
  int undecided=0, excluded=0;
  const char* step_limit=std::getenv("RUN_STEPS");
  const int steps=step_limit?std::stoi(step_limit):(int)candidates.size();
  for(int i=lane;i<(int)candidates.size() && excluded+undecided<steps;i+=lanes){
    Trial trial(candidates[i],chords,deletions);
    const char* refine_limit=std::getenv("RUN_ROUNDS");
    int answer=trial.solve(conflicts,refine_limit?std::stoi(refine_limit):50,deletions);
    if(answer!=20){
      std::cerr<<"status "<<answer<<" omitted";
      for(Mask c=candidates[i];c;)std::cerr<<" "<<pop(c);
      std::cerr<<"\n";
      if(answer==10)return 0;
      undecided++;
    }else excluded++;
    if((excluded+undecided)%100==0)std::cerr<<"progress "<<excluded<<" "<<undecided<<"\n";
  }
  std::cerr<<"excluded "<<excluded<<", undecided "<<undecided<<"\n";
}
