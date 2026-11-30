#include "cadical.hpp"
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>

struct Edge {int u,v,index;};
int pop(int& s){int k=std::countr_zero((unsigned)s);s&=s-1;return k;}
int solve(const std::string& code){
    const int n=code[0]-63, full=(1<<n)-1;
    std::array<int,12> adj{};
    std::vector<Edge> edges;
    int ix=0;
    for(int v=1;v<n;v++)for(int u=0;u<v;u++,ix++)
        if((code[1+ix/6]-63)&(1<<(5-ix%6))){
            adj[u]|=1<<v;
            adj[v]|=1<<u;
            edges.push_back({u,v,(int)edges.size()+1});
        }
    std::vector<bool> independent(full+1,true), trianglefree(full+1,true);
    std::vector<int> masks{0};
    for(int m=1;m<=full;m++){
        int p=m;
        int v=pop(p);
        auto near=adj[v]&p;
        independent[m]=independent[p]&&!near;
        trianglefree[m]=trianglefree[p]&&independent[near];
        if(trianglefree[m])masks.push_back(m);
    }
    std::vector<int> allowed, extension(full+1,-1);
    for(auto it=masks.rbegin();it!=masks.rend();++it){
        int m=*it;
        for(int s=full^m;s;){
            int v=pop(s);
            if(!(adj[v]&m)){extension[m]=extension[m|(1<<v)];break;}
        }
        if(extension[m]<0){allowed.push_back(m);extension[m]=m;}
    }
    std::reverse(allowed.begin(),allowed.end());
    std::vector<std::array<int,12>> spokes(full+1);
    int variable=edges.size();
    for(int m:allowed)for(int s=m;s;){int v=pop(s);spokes[m][v]=++variable;}
    CaDiCaL::Solver sol;
    sol.set("quiet",1);
    sol.limit("conflicts",100000);
    int length=0;
    auto emit=[&](int a,int b,int c=0,int d=0){
        sol.add(a);sol.add(b);
        if(c)sol.add(c);
        if(d)sol.add(d);
        sol.add(0);
        ++length;
    };
    auto nae=[&](int a,int b,int c){
        emit(a,b,c);emit(-a,-b,-c);
    };
    std::array<std::array<int,12>,12> ids{};
    for(auto [u,v,e]:edges)ids[u][v]=ids[v][u]=e;
    for(auto [u,v,e]:edges){
        for(int w=v+1;w<n;w++)if(ids[u][w]&&ids[v][w])nae(e,ids[u][w],ids[v][w]);
        for(int m:allowed)if(spokes[m][u]&&spokes[m][v])nae(e,spokes[m][u],spokes[m][v]);
    }
    for(int a:allowed)for(int b:allowed){
        if(b>a)break;
        int common=a&b;
        if(!independent[common])continue;
        for(int s=common;s;){
            int u=pop(s);
            for(int t=s;t;){
                int v=pop(t);
                if(a==b){
                    emit(spokes[a][u],-spokes[a][v]);
                    emit(spokes[a][v],-spokes[a][u]);
                }else{
                    emit(spokes[a][u],spokes[b][u],-spokes[a][v],-spokes[b][v]);
                    emit(spokes[a][v],spokes[b][v],-spokes[a][u],-spokes[b][u]);
                }
            }
        }
    }
    int answer=sol.solve();
    if(answer!=10){
        std::cerr<<(answer==20?"UNSAT ":"TIMEOUT ")<<code<<" "<<variable<<" "<<length<<std::endl;
        return answer;
    }
    std::vector<int> reds(full+1);
    auto red=[&](int v){return sol.val(v)>0;};
    for(int m:allowed)for(int s=m;s;){
        int v=pop(s);
        if(red(spokes[m][v]))reds[m]|=1<<v;
    }
    for(auto [u,v,e]:edges){
        for(int w=v+1;w<n;w++)if(ids[u][w]&&ids[v][w])
            assert(red(e)!=red(ids[u][w])||red(e)!=red(ids[v][w]));
        int both=(1<<u)|(1<<v);
        for(int m:allowed)if((m&both)==both)assert((reds[m]&both)!=(red(e)?both:0));
    }
    for(int a:allowed)for(int b:allowed){
        if(b>a)break;
        int shared=a&b, shared_red=reds[a]&reds[b], shared_blue=shared&~(reds[a]|reds[b]);
        if(!shared_red||!shared_blue)continue;
        bool has_edge=false;
        for(int s=shared;s;){int v=pop(s);if(adj[v]&shared){has_edge=true;break;}}
        assert(has_edge);
    }
    std::cout<<"{\"code\":\"";
    for(auto x:code){if(x=='\\')std::cout<<'\\';std::cout<<x;}
    std::cout<<"\",\"edges\":[";
    for(auto [u,v,e]:edges){
        if(e>1)std::cout<<',';
        std::cout<<"[["<<u<<','<<v<<"],"<<red(e)<<']';
    }
    std::cout<<"],\"spokes\":[";
    for(int m:masks){
        if(m)std::cout<<',';
        std::cout<<'['<<m<<','<<(reds[extension[m]]&m)<<']';
    }
    std::cout<<"]}\n";
    return answer;
}
int main(){
    int seen=0,sat=0,other=0;
    for(std::string graph;std::cin>>graph;){
        ++seen;
        if(solve(graph)==10)++sat;else ++other;
        if(seen%1000==0)std::cerr<<seen<<" seen, "<<sat<<" verified palettes, "<<other<<" other"<<std::endl;
    }
    std::cerr<<seen<<" seen, "<<sat<<" verified palettes, "<<other<<" other"<<std::endl;
}
