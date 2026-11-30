from pathlib import Path
src=Path('/tmp/ramsey-audit/cayley/lattice.cpp').read_text()
fast=(Path(__file__).resolve().parent/'cayley_fast.cpp').read_text()
src=src.replace('constexpr int limit=6;', '''#include <bit>
#include <numeric>
#include <limits>
extern "C" {
#include "nauty.h"
}
constexpr int limit=8;''')
src=src.replace('256','512').replace('std::array<std::bitset<512>,32>','std::array<std::bitset<512>,128>')
i=src.index('std::string encode(')
j=src.index('Row unit(',i)
src=src[:i]+'''struct Equation {int a,b,c;unsigned labels;};
'''+fast[fast.index('std::string canonical('):fast.index('bool visit(')].replace('2*m','2*dimension').replace('i<m','i<dimension')+src[j:]
src=src.replace('struct Relation{Row row;int support;};','struct Relation{Row row;int support;Equation equation;};')
i=src.index('bool odd_doubling(')
j=src.index('bool solve(',i)
src=src[:i]+'''uint64_t bad_no_core=0;
std::map<std::pair<int,int>,uint64_t> bad_kinds;
uint64_t volume(const Basis& a){
    uint64_t out=1;
    for(const auto& row:a)out*=row[pivot(row)];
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
    doubling_exceptions++;
    if(!core)bad_no_core++;
    bad_kinds[{std::popcount(core),core_order}]++;
    std::cout<<"BAD "<<basis.size()<<" "<<core<<" "<<core_order<<" "<<torsion_mask;
    for(const Row& r:basis)for(int j=0;j<dimension;j++)std::cout<<" "<<r[j];
    std::cout<<"\\n";
}
'''+src[j:]
src=src.replace('    if(!visited.insert(encode(basis)).second)return true;\n    ranks[basis.size()]++;\n    if(++total%500000==0)std::cerr<<total<<" states\\n";\n','')
src=src.replace('    std::bitset<512> present;','    std::bitset<512> present;\n    std::vector<Equation> forced;')
src=src.replace('        present[i]=true;', '        present[i]=true;\n        forced.push_back(atoms[i].equation);')
src=src.replace('    std::bitset<512> best;','    if(!visited.insert(canonical(forced)).second)return true;\n    ranks[basis.size()]++;\n    if(++total%100000==0)std::cerr<<total<<" states "<<doubling_exceptions<<" bad "<<bad_no_core<<" no core\\n";\n    std::bitset<512> best;')
i=src.index('    if(count==257){')
j=src.index('    for(size_t i=0;i<atoms.size();i++)if(best[i])',i)
src=src[:i]+'''    if(count==513){classify_bad(basis);return true;}
'''+src[j:]
src=src.replace('size_t count=257','size_t count=513')
# The old relation iterator uses differently ordered literal numbering.
src=src.replace('if(new_item){atoms.push_back({r,support});links.emplace_back();}','''if(new_item){
            auto literal=[](int x){return 2*(x%dimension)+(x>=dimension);};
            std::array<int,3> a{literal(i),literal((j+dimension)%(2*dimension)),
                                          literal((k+dimension)%(2*dimension))};
            std::sort(a.begin(),a.end());
            atoms.push_back({r,support,{a[0],a[1],a[2],unsigned(support)}});
            links.emplace_back();
        }''')
src=src.replace('    return success?0:1;','''    std::cerr<<"no core "<<bad_no_core<<"\\n";
    for(const auto& [p,n]:bad_kinds)std::cerr<<"core size "<<p.first<<" order "<<p.second<<" count "<<n<<"\\n";
    return success?0:1;''')
Path('/tmp/ramsey-audit/cayley8/cayley8.cpp').write_text(src)
