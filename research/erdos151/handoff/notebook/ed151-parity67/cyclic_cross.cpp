#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>

using Mask = __uint128_t;
constexpr int order=66, period=35;
std::array<Mask,order> neighbors;
Mask bit(int v){return Mask(1)<<v;}
int count(Mask x){return std::popcount(uint64_t(x))+std::popcount(uint64_t(x>>64));}
int take(Mask &x){
    int v=uint64_t(x)?std::countr_zero(uint64_t(x)):64+std::countr_zero(uint64_t(x>>64));
    x&=x-1;
    return v;
}
bool independent(Mask candidates,int goal){
    if(goal==0)return true;
    while(count(candidates)>=goal){
        int v=take(candidates);
        if(independent(candidates&~neighbors[v],goal-1))return true;
    }
    return false;
}
int distance(int i,int j){
    int d=i>j?i-j:j-i;
    return std::min(d,period-d);
}
int main(){
    std::array<bool,18> A{};
    for(int x:{1,7,11,16})A[x]=true;
    int trianglefree=0, degree_eligible=0, passed=0, min_upper=order;
    for(int gap=1;gap<=17;++gap){
        std::vector<int>L;
        for(int i=1;i<35;++i)if(i!=gap)L.push_back(i);
        for(int d=0;d<=17;++d)for(int e=d;e<=17;++e){
            if(d==e && d!=0)continue; // singleton {e} is represented as d=0.
            std::array<bool,18>B{};
            if(d)B[d]=true;
            if(e)B[e]=true;
            neighbors.fill(0);
            auto put=[](int i,int j){
                neighbors[i]|=bit(j);
                neighbors[j]|=bit(i);
            };
            for(int i=0;i<33;++i)for(int j=i+1;j<33;++j){
                int dist=distance(L[i],L[j]);
                if(A[dist]){put(i,j);put(i+33,j+33);}
                if(B[dist]){put(i,j+33);put(j,i+33);}
            }
            bool okay=true;
            for(int i=0;i<order&&okay;++i)
                for(Mask row=neighbors[i];row;)
                    if(neighbors[take(row)]&neighbors[i]){okay=false;break;}
            if(!okay)continue;
            ++trianglefree;
            for(int i=0;i<order;++i)if(count(neighbors[i])>13)okay=false;
            if(!okay)continue;
            ++degree_eligible;
            // Adding a vertical edge can neither spoil another vertical's
            // triangle test nor make a triangle using two vertical edges.
            for(int i=0;i<33;++i)
                if(!(neighbors[i]&neighbors[i+33]))put(i,i+33);
            if(independent((bit(order)-1),14)){
                int a=14;
                while(a<min_upper && independent(bit(order)-1,a+1))++a;
                min_upper=std::min(min_upper,a);
                continue;
            }
            ++passed;
            std::cout<<"SURVIVOR "<<gap<<' '<<d<<' '<<e<<'\n';
        }
    }
    std::cout<<"Triangle-free off-diagonal candidates "<<trianglefree
             <<", degree eligible "<<degree_eligible
             <<", minimum verified independence "<<min_upper
             <<", survivors "<<passed<<'\n';
    return passed!=0;
}
