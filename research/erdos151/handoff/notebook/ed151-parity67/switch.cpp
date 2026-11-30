#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <random>
#include <string>
#include <tuple>
#include <vector>

using M=__uint128_t;
using W=uint64_t;
constexpr int half=33,n=67;
const M full=(M(1)<<n)-1;
using Graph=std::array<M,n>;
M bit(int i){return M(1)<<i;}
int count(M x){return std::popcount(W(x))+std::popcount(W(x>>64));}
int pop(M& x){
    int i=W(x)?std::countr_zero(W(x)):64+std::countr_zero(W(x>>64));
    x&=x-1;
    return i;
}
W independent_count(const Graph& g,M left,int remaining){
    if(remaining==1)return count(left);
    W total=0;
    while(count(left)>=remaining){
        int v=pop(left);
        total+=independent_count(g,left&~g[v],remaining-1);
    }
    return total;
}
void set(Graph& g,int i,int j,bool add){
    if(add){g[i]|=bit(j);g[j]|=bit(i);}
    else{g[i]&=~bit(j);g[j]&=~bit(i);}
}
using Orbit=std::tuple<int,int,int>;
std::array<std::pair<int,int>,2> edges(Orbit o){
    auto [i,j,s]=o;
    return {{{i,j+s*half},{i+half,j+(1-s)*half}}};
}
void dump(const Graph& g){
    std::ofstream out("switch-best.matrix");
    for(int i=0;i<n;++i){
        for(int j=0;j<n;++j)out<<int(bool(g[i]&bit(j)));
        out<<'\n';
    }
}
int main(int argc,char** argv){
    int seconds=argc>1?std::stoi(argv[1]):20;
    unsigned seed=argc>2?std::stoul(argv[2]):1;
    double heat=argc>3?std::stod(argv[3]):0.015;
    std::mt19937 gen(seed);
    auto start=std::chrono::steady_clock::now();
    Graph g{};
    for(int i=0;i<n;++i){
        std::string row;
        if(!(std::cin>>row)||row.size()!=n)return 2;
        for(int j=0;j<n;++j)if(row[j]=='1')g[i]|=bit(j);
    }
    std::vector<Orbit> orbits;
    for(int i=0;i<half;++i)for(int j=i+1;j<half;++j)for(int s=0;s<2;++s)
        if(g[i]&bit(j+s*half))orbits.emplace_back(i,j,s);
    W energy=independent_count(g,full,14),best=energy;
    std::cout<<"start "<<energy<<'\n';
    int trials=0,valid=0,accepted=0;
    Graph best_graph=g;
    while(std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<seconds&&best){
        ++trials;
        using Pair=std::pair<int,int>;
        std::vector<Pair> removed,added;
        auto append=[](std::vector<Pair>& out,Orbit o){
            for(auto e:edges(o))out.push_back(e);
        };
        int a=gen()%orbits.size(),b=gen()%orbits.size();
        auto [i,j,s]=orbits[a];
        auto [k,l,t]=orbits[b];
        if(gen()%16==0){
            if(!(g[66]&bit(i))||!(g[k]&bit(k+half)))continue;
            removed={{66,i},{66,i+half},{k,k+half}};
            added={{i,i+half},{66,k},{66,k+half}};
        }else if(gen()%9==0){
            append(removed,orbits[a]);
            append(added,{i,j,1-s});
        }else{
            if(i==k||i==l||j==k||j==l)continue;
            if(gen()&1)std::swap(k,l);
            append(removed,orbits[a]);append(removed,orbits[b]);
            append(added,{std::min(i,k),std::max(i,k),gen()&1});
            append(added,{std::min(j,l),std::max(j,l),gen()&1});
        }
        bool possible=true;
        Graph candidate=g;
        for(auto [u,v]:removed)set(candidate,u,v,false);
        for(auto [u,v]:added){
            if((candidate[u]&bit(v))||(candidate[u]&candidate[v]))possible=false;
            set(candidate,u,v,true);
        }
        if(!possible)continue;
        ++valid;
        Graph edited=g;
        W changed=energy;
        for(auto [u,v]:removed){
            set(edited,u,v,false);
            changed+=independent_count(edited,full&~(edited[u]|edited[v]|bit(u)|bit(v)),12);
        }
        for(auto [u,v]:added){
            changed-=independent_count(edited,full&~(edited[u]|edited[v]|bit(u)|bit(v)),12);
            set(edited,u,v,true);
        }
        double progress=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()/seconds;
        double temp=std::max(1.0,heat*best*(1-progress));
        if(changed<=energy||std::generate_canonical<double,53>(gen)<std::exp((double(energy)-changed)/temp)){
            ++accepted;
            g=edited;
            orbits.clear();
            for(int u=0;u<half;++u)for(int v=u+1;v<half;++v)for(int sign=0;sign<2;++sign)
                if(g[u]&bit(v+sign*half))orbits.emplace_back(u,v,sign);
            energy=changed;
            if(energy<best){
                best=energy;
                best_graph=g;
                std::cout<<"best "<<best<<" valid "<<valid<<'\n';
            }
        }
    }
    if(best!=independent_count(best_graph,full,14))return 3;
    for(int i=0;i<n;++i)for(M row=best_graph[i];row;)
        if(best_graph[i]&best_graph[pop(row)])return 4;
    dump(best_graph);
    std::cout<<"trials "<<trials<<", valid "<<valid<<", accepted "<<accepted<<", best "<<best<<'\n';
}
