#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>

constexpr int nmax=36;
using M=uint64_t;
std::array<M,nmax> adj;
M bit(int i){return M(1)<<i;}
int take(M &m){int i=std::countr_zero(m);m&=m-1;return i;}
bool extend(std::vector<M>& components,int i){
    M result=bit(i);
    std::vector<M> spare;
    for(M c:components){
        int touches=std::popcount(c&adj[i]);
        if(touches>1)return false;
        if(touches)result|=c;
        else spare.push_back(c);
    }
    spare.push_back(result);
    components=std::move(spare);
    return true;
}
bool forest(M left,int need,const std::vector<M>& components){
    if(need==0)return true;
    while(std::popcount(left)>=need){
        int i=take(left);
        auto after=components;
        if(extend(after,i)&&forest(left,need-1,after))return true;
    }
    return false;
}
bool greedy(M left,int goal,int trials,std::mt19937& rng){
    std::vector<int> labels;
    for(M copy=left;copy;)labels.push_back(take(copy));
    for(int trial=0;trial<trials;trial++){
        std::shuffle(labels.begin(),labels.end(),rng);
        std::vector<M> comp;
        int size=0;
        for(int i:labels)if(extend(comp,i)&&++size==goal)return true;
    }
    return false;
}
int main(int argc,char**argv){
    const int r=argc>1?std::stoi(argv[1]):0;
    if(r<0||r>3)return 2;
    const int n=33+r;
    std::mt19937 rng(20261130);
    int total=0,nogreedy=0,noforest=0,masks=0;
    for(unsigned S=0;S<(1u<<(n/2));++S){
        int degree=2*std::popcount(S);
        if(n%2==0&&(S>>((n/2)-1)&1))degree--;
        if(degree<10||degree>12+(r==3))continue;
        adj.fill(0);
        for(int i=0;i<n;i++)for(int d=1;d<=n/2;d++)if(S>>(d-1)&1){
            adj[i]|=bit((i+d)%n)|bit((i+n-d)%n);
        }
        bool okay=true;
        for(M row=adj[0];row;)if(adj[take(row)]&adj[0]){okay=false;break;}
        if(!okay)continue;
        ++masks;
        const int goal=14;
        const bool all=greedy(bit(n)-1,goal+r,40,rng);
        auto test=[&](M removed){
            M left=(bit(n)-1)&~removed;
            int sum=0;
            for(M row=left;row;){
                int i=take(row),d=std::popcount(adj[i]&left);
                if(d>12)return;
                sum+=d;
            }
            if(sum<296)return;
            ++total;
            if(all||greedy(left,goal,100,rng))return;
            ++nogreedy;
            if(forest(left,goal,{}))return;
            ++noforest;
            std::cout<<"Surviving distances:";
            for(int d=1;d<=n/2;d++)if(S>>(d-1)&1)std::cout<<' '<<d;
            std::cout<<"; removed:";
            while(removed)std::cout<<' '<<take(removed);
            std::cout<<'\n';
        };
        if(r==0)test(0);
        if(r==1)test(1);
        if(r==2)for(int i=1;i<n;i++)test(1|bit(i));
        if(r==3)for(int i=1;i<n;i++)for(int j=i+1;j<n;j++)test(1|bit(i)|bit(j));
    }
    std::cout<<"seed order "<<n<<", triangle-free distance masks "<<masks
             <<", eligible quotients "<<total<<", exact fallback "
             <<nogreedy<<", without an induced forest of target size "<<noforest<<'\n';
    return noforest!=0;
}
