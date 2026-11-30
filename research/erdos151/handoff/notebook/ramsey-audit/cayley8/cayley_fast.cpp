// Check every possible incidence pattern of short additive relations,
// up to permutations and independent choices of signs for the generators.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <vector>
extern "C" {
#include "nauty.h"
}

constexpr int limit = 10;
using V = std::array<uint16_t, limit>;
using Basis = std::map<int, V>;
struct Equation { int a, b, c; unsigned labels; };
int m, prime;
std::vector<unsigned> inv;
std::vector<Equation> equations;
std::unordered_set<std::string> seen;
std::array<uint64_t, limit+1> flats{},calls{};
V zero{};

V minus_vec(const V& a, const V& b, unsigned multiple=1) {
  V v{};
  multiple=(prime-multiple)%prime;
  for(int i=0;i<m;++i)v[i]=(a[i]+multiple*b[i])%prime;
  return v;
}
int pivot(const V& x) {
  for(int i=0;i<m;++i)if(x[i])return i;
  return m;
}
V normalized(V x) {
  int j=pivot(x); if(j==m)return x;
  unsigned s=inv[x[j]];
  for(int i=j;i<m;++i)x[i]=(x[i]*s)%prime;
  return x;
}
V reduce(V x,const Basis& basis) {
  for(const auto& [i,v]:basis) if(x[i])x=minus_vec(x,v,x[i]);
  return x;
}

std::string canonical(const std::vector<Equation>& forced) {
  // Four initial color cells: signed literals, triple nodes, and two
  // different colors for the ends of the gadgets for repeated literals.
  struct Pair {int repeated, other;};
  std::vector<std::array<int,3>> triples;
  std::vector<Pair> pairs;
  for(auto e:forced)for(int flip: {0,1}) {
    const int a=e.a^flip,b=e.b^flip,c=e.c^flip;
    if(a==b)pairs.push_back({a,c});
    else if(b==c)pairs.push_back({b,a});
    else triples.push_back({a,b,c});
  }
  const int tstart=2*m,rstart=tstart+triples.size(),ostart=rstart+pairs.size();
  const int nv=ostart+pairs.size(), words=SETWORDSNEEDED(nv);
  std::vector<graph> src(words*nv), out(words*nv);
  std::vector<int> lab(nv),part(nv,1),orbits(nv);
  for(int i=0;i<nv;++i)lab[i]=i;
  for(int end: {tstart,rstart,ostart,nv})if(end)part[end-1]=0;
  for(int i=0;i<m;++i)ADDONEEDGE(src.data(),2*i,2*i+1,words);
  for(size_t i=0;i<triples.size();++i)for(int a:triples[i])
    ADDONEEDGE(src.data(),tstart+i,a,words);
  for(size_t i=0;i<pairs.size();++i) {
    ADDONEEDGE(src.data(),rstart+i,ostart+i,words);
    ADDONEEDGE(src.data(),rstart+i,pairs[i].repeated,words);
    ADDONEEDGE(src.data(),ostart+i,pairs[i].other,words);
  }
  DEFAULTOPTIONS_GRAPH(options);
  statsblk stats;
  options.getcanon=TRUE;
  options.defaultptn=FALSE;
  densenauty(src.data(),lab.data(),part.data(),orbits.data(),&options,&stats,words,nv,out.data());
  if(stats.errstatus)throw std::runtime_error("nauty error");
  std::string key=std::to_string(triples.size())+","+std::to_string(pairs.size())+":";
  key.append(reinterpret_cast<const char*>(out.data()),out.size()*sizeof(graph));
  return key;
}

bool visit(const Basis& basis) {
  ++calls[basis.size()];
  std::vector<V> sign;
  std::set<V> literals;
  for(int i=0;i<m;++i) {
    V unit{};unit[i]=1;
    V a=reduce(unit,basis),na=minus_vec(zero,a);
    if(a==zero||!literals.insert(a).second||!literals.insert(na).second)return true;
    sign.push_back(a);sign.push_back(na);
  }
  std::array<unsigned,2*limit> links{};
  for(int i=0;i<2*m;++i)for(int j=0;j<i;++j) {
    if(!literals.count(minus_vec(sign[i],sign[j])))continue;
    if(links[i]&links[j])return true;
    links[i]|=1u<<j;links[j]|=1u<<i;
  }
  struct Branch { unsigned labels; V eq; };
  std::vector<Branch> new_eq;
  std::vector<Equation> forced;
  std::set<unsigned> must;
  for(auto e:equations) {
    V relation=minus_vec(minus_vec(sign[e.a],sign[e.b^1]),sign[e.c^1]);
    if(relation==zero){forced.push_back(e);must.insert(e.labels);}
    else new_eq.push_back({e.labels,normalized(relation)});
  }
  if(!seen.insert(canonical(forced)).second)return true;
  ++flats[basis.size()];
  size_t fewest=new_eq.size()+1; int pick=-1;
  for(unsigned red=0;red<(1u<<(m-1));++red) {
    auto mono=[&](unsigned s){return !(s&red)||!(s&~red);};
    if(std::any_of(must.begin(),must.end(),mono))continue;
    size_t risk=0;
    for(const auto& b:new_eq)risk+=mono(b.labels);
    if(risk<fewest){fewest=risk;pick=red;}
  }
  if(pick<0) {
    std::cerr<<"Found an uncolorable nondegenerate relation space\n";
    for(auto [i,v]:basis){for(int j=0;j<m;++j)std::cerr<<v[j]<<" ";std::cerr<<"\n";}
    return false;
  }
  std::set<V> children;
  for(const auto& b:new_eq)if(!(b.labels&pick)||!(b.labels&~(unsigned)pick))children.insert(b.eq);
  for(const V& v:children) {
    Basis child=basis;int j=pivot(v);
    for(auto& [i,r]:child)if(r[j])r=minus_vec(r,v,r[j]);
    child.emplace(j,v);
    if(!visit(child))return false;
  }
  return true;
}

int main(int argc,char** argv) {
  if(argc!=3)return 2;
  m=std::atoi(argv[1]);prime=std::atoi(argv[2]);
  if(m<2||m>limit||prime<5||prime>65521)return 2;
  for(int d=2;d*d<=prime;++d)if(prime%d==0)return 2;
  inv.resize(prime);inv[1]=1;
  for(int i=2;i<prime;++i)inv[i]=prime-(prime/i)*inv[prime%i]%prime;
  for(int i=0;i<m;++i)for(int j=i;j<m;++j)for(int k=j;k<m;++k) {
    if(i==k)continue;
    for(int b:{0,1})for(int c:{0,1}) {
      if((i==j&&b)||(j==k&&b!=c))continue;
      equations.push_back({2*i,2*j+b,2*k+c,(1u<<i)|(1u<<j)|(1u<<k)});
    }
  }
  bool ok=visit({});
  std::cout<<"m="<<m<<" p="<<prime<<" success="<<ok<<" distinct by rank:";
  for(int i=0;i<=m;++i)std::cout<<" "<<flats[i];
  std::cout<<"\n";
  return ok?0:1;
}
