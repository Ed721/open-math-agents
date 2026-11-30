#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <string>

using M=__uint128_t;
constexpr int n=67;
std::array<M,n> adj;
M bit(int i){return M(1)<<i;}
int count(M x){return std::popcount(uint64_t(x))+std::popcount(uint64_t(x>>64));}
int pop(M &x){
    const int v=uint64_t(x)?std::countr_zero(uint64_t(x)):64+std::countr_zero(uint64_t(x>>64));
    x&=x-1;
    return v;
}
bool independent(M todo,int need,M used,M& answer){
    if(!need){answer=used;return true;}
    while(count(todo)>=need){
        int v=pop(todo);
        if(independent(todo&~adj[v],need-1,used|bit(v),answer))return true;
    }
    return false;
}
int flip(int i){return i==66?66:(i+33)%66;}
int main(int argc,char** argv){
    std::array<std::string,n> rows;
    for(auto& row:rows)if(!(std::cin>>row)||row.size()!=n)return 2;
    std::string extra;
    if(std::cin>>extra)return 2;
    int degree_sum=0;
    for(int i=0;i<n;++i)for(int j=0;j<n;++j){
        const auto v=rows[i][j];
        if(v!='0'&&v!='1')return 2;
        if(v!=rows[j][i]||v!=rows[flip(i)][flip(j)])return 2;
        if(v=='1'){
            if(i==j)return 2;
            adj[i]|=bit(j);
            ++degree_sum;
        }
    }
    for(int i=0;i<n;++i){
        if(count(adj[i])>13)return 2;
        for(M r=adj[i];r;)if(adj[pop(r)]&adj[i])return 2;
    }
    M witness=0;
    int alpha=0;
    for(int k=16;k>=1;--k)if(independent(bit(n)-1,k,0,witness)){alpha=k;break;}
    for(int k=alpha+1;independent(bit(n)-1,k,0,witness);++k)alpha=k;
    std::cout<<"edges "<<degree_sum/2<<", apex degree "<<count(adj[66])
             <<", independence "<<alpha<<", independent set:";
    while(witness)std::cout<<' '<<pop(witness);
    std::cout<<'\n';
    return argc>1 && alpha!=std::stoi(argv[1]);
}
