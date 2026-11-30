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
    std::array<int,10> adj{};
    std::vector<Edge> edges;
    int ix=0;
    for(int v=1;v<n;v++)for(int u=0;u<v;u++,ix++)
        if((code[1+ix/6]-63)&(1<<(5-ix%6))){
            adj[u]|=1<<v;
            adj[v]|=1<<u;
            edges.push_back({u,v,(int)edges.size()+1});
        }
    int triangles=0, hit=full, covered=0;
    for(auto [u,v,e]:edges)for(int c=adj[u]&adj[v]&~((1<<(v+1))-1);c;){
        int w=pop(c);
        int tri=(1<<u)|(1<<v)|(1<<w);
        hit&=tri;
        covered|=tri;
        triangles++;
    }
    if(!triangles)return 1;
    if(hit)return 2;
    if(covered!=full)return 3;
    int reach=1;
    while(true){
        int next=reach;
        for(int s=reach;s;)next|=adj[pop(s)];
        if(next==reach)break;
        reach=next;
    }
    if(reach!=full)return 4;
    std::vector<bool> independent(full+1,true), trianglefree(full+1,true);
    std::vector<int> allowed{0};
    for(int m=1;m<=full;m++){
        int p=m;
        int v=pop(p);
        auto near=adj[v]&p;
        independent[m]=independent[p]&&!near;
        trianglefree[m]=trianglefree[p]&&independent[near];
        if(trianglefree[m])allowed.push_back(m);
    }
    std::vector<std::array<int,10>> spokes(full+1);
    int variable=edges.size();
    for(int m:allowed)for(int s=m;s;){int v=pop(s);spokes[m][v]=++variable;}
    CaDiCaL::Solver sol;
    sol.set("quiet",1);
    sol.limit("conflicts",60000);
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
    std::array<std::array<int,10>,10> ids{};
    for(auto [u,v,e]:edges)ids[u][v]=ids[v][u]=e;
    for(auto [u,v,e]:edges){
        for(int w=v+1;w<n;w++)if(ids[u][w]&&ids[v][w])nae(e,ids[u][w],ids[v][w]);
        for(int m:allowed)if(spokes[m][u]&&spokes[m][v])nae(e,spokes[m][u],spokes[m][v]);
    }
    for(int a:allowed){
        if(independent[a]){
            for(int s=a;s;){int u=pop(s);sol.add(-spokes[a][u]);sol.add(0);++length;}
            continue;
        }
        for(int b:allowed){
            if(b>=a)break;
            if(independent[b])continue;
            int common=a&b;
            if(!independent[common])continue;
            for(int s=common;s;){
                int u=pop(s);
                emit(-spokes[a][u],-spokes[b][u]);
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
        int shared=a&b, shared_red=reds[a]&reds[b];
        if(!shared_red)continue;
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
    for(int m:allowed){
        if(m)std::cout<<',';
        std::cout<<'['<<m<<','<<reds[m]<<']';
    }
    std::cout<<"]}\n";
    return answer;
}
int main(){
    std::array<int,21> counts{};
    int seen=0;
    for(std::string graph;std::cin>>graph;){
        ++seen;
        auto status=solve(graph);
        counts[status]++;
        if(seen%2000==0)std::cerr<<seen<<" checked, "<<counts[10]<<" SAT, "<<counts[20]<<" UNSAT"<<std::endl;
    }
    for(int k=0;k<21;k++)if(counts[k])std::cerr<<"status "<<k<<" -> "<<counts[k]<<'\n';
    std::cerr<<"total "<<seen<<std::endl;
}
