#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <vector>

#include <bit>
#include <numeric>
#include <limits>
extern "C" {
#include "nauty.h"
}
constexpr int limit=8;
using Row=std::array<int64_t,limit>;
using Basis=std::vector<Row>;
int dimension=limit;

int pivot(const Row& r){
    for(int i=0;i<dimension;i++)if(r[i])return i;
    return dimension;
}
int mod(int64_t x,int p){int r=x%p;return r<0?r+p:r;}
void subtract(Row& a,const Row& b,int64_t multiplier){
    for(int i=0;i<dimension;i++){
        const __int128 value=__int128(a[i])-__int128(multiplier)*b[i];
        constexpr int64_t numeric_limit=int64_t{1}<<60;
        if(value<=-numeric_limit || value>=numeric_limit)
            throw std::overflow_error("unexpected lattice coefficient");
        a[i]=value;
    }
}
Row sign_normal(Row a){
    int i=pivot(a);
    if(i<dimension&&a[i]<0)for(auto& x:a)x=-x;
    return a;
}

Basis hermite(Basis a){
    int rank=0;
    for(int c=0;c<dimension;c++){
        int i=rank;
        while(i<(int)a.size()&&!a[i][c])i++;
        if(i==(int)a.size())continue;
        std::swap(a[i],a[rank]);
        for(i=rank+1;i<(int)a.size();i++){
            while(a[i][c]){
                subtract(a[rank],a[i],a[rank][c]/a[i][c]);
                std::swap(a[rank],a[i]);
            }
        }
        a[rank]=sign_normal(a[rank]);
        for(i=0;i<rank;i++){
            int64_t q=a[i][c]/a[rank][c];
            if(a[i][c]%a[rank][c]<0)q--;
            subtract(a[i],a[rank],q);
        }
        rank++;
    }
    a.resize(rank);
    return a;
}

// A dependency modulo a unit prime gives an integer row to adjoin.
Row divide_prime(const Basis& a,int p){
    std::array<Row,limit> values{}, terms{};
    for(size_t i=0;i<a.size();i++){
        Row r=a[i], coefficients{};
        coefficients[i]=1;
        for(int j=0;j<dimension;j++)r[j]=mod(r[j],p);
        int c;
        for(c=0;c<dimension;c++){
            if(!r[c])continue;
            if(!values[c][c])break;
            int mult=r[c];
            subtract(r,values[c],mult);
            subtract(coefficients,terms[c],mult);
            for(int j=0;j<dimension;j++){
                r[j]=mod(r[j],p);
                coefficients[j]=mod(coefficients[j],p);
            }
        }
        if(c==dimension){
            Row divided{};
            for(size_t j=0;j<a.size();j++)
                subtract(divided,a[j],-coefficients[j]);
            for(int j=0;j<dimension;j++){
                if(divided[j]%p)throw std::runtime_error("inexact modular dependency");
                divided[j]/=p;
            }
            if(pivot(divided)==dimension)throw std::runtime_error("integer dependency in basis");
            return divided;
        }
        const int inverse=r[c]; // Both nonzero residues are self-inverse mod 2 or 3.
        if(inverse!=1)for(int j=0;j<dimension;j++){
            r[j]=mod(r[j]*inverse,p);
            coefficients[j]=mod(coefficients[j]*inverse,p);
        }
        values[c]=r;
        terms[c]=coefficients;
    }
    return {};
}

Basis extend(Basis a,const Row& r){
    a.push_back(r);
    a=hermite(a);
    for(int p:{2,3}){
        for(;;){
            Row b=divide_prime(a,p);
            if(pivot(b)==dimension)break;
            a.push_back(b);
            a=hermite(a);
        }
    }
    return a;
}
bool member(const Basis& a,Row r){
    for(const Row& b:a){
        int c=pivot(b);
        if(r[c]%b[c])return false;
        subtract(r,b,r[c]/b[c]);
    }
    return pivot(r)==dimension;
}
struct Equation {int a,b,c;unsigned labels;};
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
  const int tstart=2*dimension,rstart=tstart+triples.size(),ostart=rstart+pairs.size();
  const int nv=ostart+pairs.size(), words=SETWORDSNEEDED(nv);
  std::vector<graph> src(words*nv), out(words*nv);
  std::vector<int> lab(nv),part(nv,1),orbits(nv);
  for(int i=0;i<nv;++i)lab[i]=i;
  for(int end: {tstart,rstart,ostart,nv})if(end)part[end-1]=0;
  for(int i=0;i<dimension;++i)ADDONEEDGE(src.data(),2*i,2*i+1,words);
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

Row unit(int i){
    Row r{};
    r[i%dimension]=i<dimension?1:-1;
    return r;
}
struct Relation{Row row;int support;Equation equation;};
std::vector<Relation> atoms;
std::vector<Row> degeneracy;
std::array<std::bitset<512>,128> monochrom;
struct LinkPair{int a,b;};
std::vector<std::vector<LinkPair>> links;
std::unordered_set<std::string> visited;
std::array<uint64_t,limit+1> ranks{};
uint64_t total=0, bad_states=0;
uint64_t bad_no_core=0;
bool all_bad=false;
std::map<std::pair<int,int>,uint64_t> bad_kinds;
uint64_t volume(const Basis& a){
    uint64_t out=1;
    for(const auto& row:a){
        const uint64_t p=row[pivot(row)];
        if(p>625 || out>625/p)throw std::runtime_error("pivot volume bound");
        out*=p;
    }
    return out;
}
void classify_bad(const Basis& basis){
    int torsion_mask=0;
    std::array<uint64_t,limit> orders{};
    uint64_t vol=volume(basis);
    for(int i=0;i<dimension;i++){
        Basis b=basis;
        b.push_back(unit(i));
        b=hermite(b);
        if(b.size()!=basis.size())continue;
        auto v=volume(b);
        if(vol%v)throw std::runtime_error("nonintegral algebraic index");
        orders[i]=vol/v;
        torsion_mask|=1<<i;
    }
    unsigned core=0;
    uint64_t core_order=0;
    for(unsigned s=torsion_mask;s;s=(s-1)&torsion_mask){
        int size=std::popcount(s),best=std::popcount(core);
        if(size<5||size<best)continue;
        Basis b=basis;
        uint64_t exponent=1;
        for(int i=0;i<dimension;i++)if(s>>i&1){
            b.push_back(unit(i));
            exponent=std::lcm(exponent,orders[i]);
        }
        uint64_t v=volume(hermite(b));
        if(vol%v)throw std::runtime_error("nonintegral subgroup index");
        if(vol/v!=exponent)continue;
        if((size>best||exponent<core_order)&&exponent<=625){core=s;core_order=exponent;}
    }
    bad_states++;
    if(!core)bad_no_core++;
    bad_kinds[{std::popcount(core),core_order}]++;
    std::cout<<"BAD "<<basis.size()<<" "<<core<<" "<<core_order<<" "<<torsion_mask;
    for(const Row& r:basis)for(int j=0;j<dimension;j++)std::cout<<" "<<r[j];
    std::cout<<"\n";
}
bool solve(const Basis& basis){
    for(const Row& a:degeneracy)if(member(basis,a))return true;
    std::bitset<512> present;
    std::vector<Equation> forced;
    std::array<unsigned,2*limit> link{};
    for(size_t i=0;i<atoms.size();i++)if(member(basis,atoms[i].row)){
        present[i]=true;
        forced.push_back(atoms[i].equation);
        for(auto [a,b]:links[i]){
            if(link[a]&link[b])return true;
            link[a]|=1u<<b;
            link[b]|=1u<<a;
        }
    }
    if(!visited.insert(canonical(forced)).second)return true;
    ranks[basis.size()]++;
    if(++total%100000==0)std::cerr<<total<<" states "<<bad_states<<" bad "<<bad_no_core<<" no core\n";
    std::bitset<512> best;
    size_t count=513;
    for(int colors=0;colors<(1<<(dimension-1));colors++){
        if((monochrom[colors]&present).any())continue;
        size_t next=monochrom[colors].count();
        if(next<count){count=next;best=monochrom[colors];}
    }
    if(count==513){
        classify_bad(basis);
        if(!all_bad)return true;
        for(size_t i=0;i<atoms.size();i++)if(!present[i])best[i]=true;
    }
    for(size_t i=0;i<atoms.size();i++)if(best[i]){
        Basis child=extend(basis,atoms[i].row);
        if(!member(child,atoms[i].row))throw std::runtime_error("failed extension");
        if(!solve(child))return false;
    }
    return true;
}

int main(int argc,char**argv){
    if(argc>1)dimension=std::stoi(argv[1]);
    all_bad=argc>2 && std::string(argv[2])=="--all";
    if(dimension<1||dimension>limit)return 2;
    std::map<Row,int> index;
    for(int i=0;i<2*dimension;i++)for(int j=i+1;j<2*dimension;j++)for(int k=0;k<2*dimension;k++){
        Row r=unit(i);
        subtract(r,unit(j),1);
        subtract(r,unit(k),1);
        r=sign_normal(r);
        int support=0;
        for(int c=0;c<dimension;c++)if(r[c])support|=1<<c;
        if((support&(support-1))==0)continue;
        auto [it,new_item]=index.emplace(r,atoms.size());
        if(new_item){
            auto literal=[](int x){return 2*(x%dimension)+(x>=dimension);};
            std::array<int,3> a{literal(i),literal((j+dimension)%(2*dimension)),
                                          literal((k+dimension)%(2*dimension))};
            std::sort(a.begin(),a.end());
            atoms.push_back({r,support,{a[0],a[1],a[2],unsigned(support)}});
            links.emplace_back();
        }
        auto& v=links[it->second];
        if(std::none_of(v.begin(),v.end(),[&](LinkPair p){return p.a==i&&p.b==j;}))v.push_back({i,j});
    }
    if(atoms.size()>512)return 3;
    for(int i=0;i<dimension;i++){
        degeneracy.push_back(unit(i));
        for(int j=i+1;j<dimension;j++)for(int sign:{1,-1}){
            Row r=unit(i);
            subtract(r,unit(j),sign);
            degeneracy.push_back(r);
        }
    }
    for(int colors=0;colors<(1<<(dimension-1));colors++)
        for(size_t i=0;i<atoms.size();i++){
            int s=atoms[i].support;
            if(!(colors&s)||!(~colors&s))monochrom[colors][i]=true;
        }
    bool success=solve({});
    std::cout<<"m "<<dimension<<" success "<<success<<" total "<<total<<" bad states "<<bad_states<<" atoms "<<atoms.size()<<" ranks";
    for(size_t i=0;i<=static_cast<size_t>(dimension);i++)std::cout<<" "<<ranks[i];
    std::cout<<"\n";
    std::cerr<<"no core "<<bad_no_core<<"\n";
    for(const auto& [p,n]:bad_kinds)std::cerr<<"core size "<<p.first<<" order "<<p.second<<" count "<<n<<"\n";
    return success?0:1;
}
