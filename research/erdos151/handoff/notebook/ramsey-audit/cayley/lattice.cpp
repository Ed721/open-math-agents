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

constexpr int limit=6;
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
std::string encode(const Basis& a){
    std::string key;
    for(const Row& r:a)for(int j=0;j<dimension;j++){
        uint64_t x=r[j]>=0?2*r[j]:-2*r[j]-1;
        while(x>=128){key.push_back((x&127)|128);x>>=7;}
        key.push_back(x);
    }
    return key;
}

Row unit(int i){
    Row r{};
    r[i%dimension]=i<dimension?1:-1;
    return r;
}
struct Relation{Row row;int support;};
std::vector<Relation> atoms;
std::vector<Row> degeneracy;
std::array<std::bitset<256>,32> monochrom;
struct LinkPair{int a,b;};
std::vector<std::vector<LinkPair>> links;
std::unordered_set<std::string> visited;
std::array<uint64_t,limit+1> ranks{};
uint64_t total=0, doubling_exceptions=0;
bool odd_doubling(const std::bitset<256>& present){
    std::array<unsigned,limit> g{};
    for(size_t i=0;i<atoms.size();i++){
        int support=atoms[i].support;
        if(!present[i]||__builtin_popcount(support)!=2)continue;
        int a=__builtin_ctz(support), b=__builtin_ctz(support&(support-1));
        g[a]|=1u<<b;
        g[b]|=1u<<a;
    }
    std::array<int,limit> color{};
    for(int v=0;v<dimension;v++)if(!color[v]){
        color[v]=1;
        unsigned stack=1u<<v;
        while(stack){
            int u=__builtin_ctz(stack);
            stack&=stack-1;
            for(unsigned left=g[u];left;left&=left-1){
                int w=__builtin_ctz(left);
                if(color[w]==color[u])return true;
                if(!color[w]){color[w]=-color[u];stack|=1u<<w;}
            }
        }
    }
    return false;
}

bool solve(const Basis& basis){
    if(!visited.insert(encode(basis)).second)return true;
    ranks[basis.size()]++;
    if(++total%500000==0)std::cerr<<total<<" states\n";
    for(const Row& a:degeneracy)if(member(basis,a))return true;
    std::bitset<256> present;
    std::array<unsigned,2*limit> link{};
    for(size_t i=0;i<atoms.size();i++)if(member(basis,atoms[i].row)){
        present[i]=true;
        for(auto [a,b]:links[i]){
            if(link[a]&link[b])return true;
            link[a]|=1u<<b;
            link[b]|=1u<<a;
        }
    }
    std::bitset<256> best;
    size_t count=257;
    for(int colors=0;colors<(1<<(dimension-1));colors++){
        if((monochrom[colors]&present).any())continue;
        size_t next=monochrom[colors].count();
        if(next<count){count=next;best=monochrom[colors];}
    }
    if(count==257){
        if(odd_doubling(present)){doubling_exceptions++;return true;}
        std::cout<<"UNCOLOURABLE basis\n";
        for(const Row& r:basis){for(int64_t x:r)std::cout<<x<<" ";std::cout<<"\n";}
        std::cout<<std::flush;
        return false;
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
        if(new_item){atoms.push_back({r,support});links.emplace_back();}
        auto& v=links[it->second];
        if(std::none_of(v.begin(),v.end(),[&](LinkPair p){return p.a==i&&p.b==j;}))v.push_back({i,j});
    }
    if(atoms.size()>256)return 3;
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
    std::cout<<"m "<<dimension<<" success "<<success<<" total "<<total<<" doubling exceptions "<<doubling_exceptions<<" atoms "<<atoms.size()<<" ranks";
    for(size_t i=0;i<=static_cast<size_t>(dimension);i++)std::cout<<" "<<ranks[i];
    std::cout<<"\n";
    return success?0:1;
}
