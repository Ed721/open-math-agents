#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;

int rank_g, n;
std::vector<std::array<int,8>> digits;
std::vector<int> positive, power3, neg;
std::vector<std::vector<int>> differences;
std::vector<std::vector<bool>> zero_at;
std::array<bool,243> present{};
std::vector<int> generators;
uint64_t count_all, count_functional, count_k4, count_unresolved;

bool has_k4() {
    std::array<int,16> signed_gens{};
    std::array<unsigned,16> links{};
    int m = generators.size();
    for (int i=0;i<m;++i) {
        signed_gens[2*i]=generators[i];
        signed_gens[2*i+1]=neg[generators[i]];
    }
    for(int i=0;i<2*m;++i) for(int j=0;j<i;++j) {
        if (!present[differences[signed_gens[i]][signed_gens[j]]]) continue;
        if (links[i]&links[j]) return true;
        links[i] |= 1u<<j;
        links[j] |= 1u<<i;
    }
    return false;
}
void add_direction(int v, bool included) {
    present[v] = present[neg[v]] = included;
}
void visit(int i,int optional,unsigned available) {
    ++count_all;
    if(available) ++count_functional;
    else {
        if (has_k4()) { ++count_k4; return; }
        ++count_unresolved;
        std::cout<<"unresolved rank "<<rank_g<<" n="<<n<<" directions";
        for(int v:generators)std::cout<<" "<<v;
        std::cout<<"\n";
    }
    if(!optional)return;
    for(int g=i;g<(int)positive.size();++g) {
        int v=positive[g];
        unsigned next=available;
        for (unsigned bits=available;bits;bits &= bits-1) {
            unsigned j=std::countr_zero(bits);
            if(zero_at[v][j]) next &= ~(1u<<j);
        }
        generators.push_back(v);
        add_direction(v,true);
        visit(g+1,optional-1,next);
        add_direction(v,false);
        generators.pop_back();
    }
}
int main() {
    for(rank_g=2;rank_g<=5;rank_g++) {
        power3.assign(rank_g+1,1);
        for(int i=1;i<=rank_g;i++) power3[i]=3*power3[i-1];
        n=power3[rank_g]; digits.assign(n,{});neg.assign(n,0);
        for(int v=1;v<n;v++) {
            int w=v;
            for(int j=0;j<rank_g;j++) {
                int c=w%3; w/=3;digits[v][j]=c;
                neg[v]+=((3-c)%3)*power3[j];
            }
        }
        positive.clear();
        for(int v=1;v<n;v++)
            if(v<neg[v]&&std::find(power3.begin(),power3.end(),v)==power3.end())
                positive.push_back(v);
        int funcs=1<<(rank_g-1);
        zero_at.assign(n,std::vector<bool>(funcs));
        for(int v:positive) for(int l=0;l<funcs;l++) {
            int val=digits[v][0];
            for(int j=1;j<rank_g;j++) val+=digits[v][j]*(1+((l>>(j-1))&1));
            zero_at[v][l]=(val%3==0);
        }
        count_all=count_functional=count_k4=count_unresolved=0;
        generators.clear();
        present.fill(false);
        differences.assign(n,std::vector<int>(n));
        for (int i=0;i<n;++i) for(int j=0;j<n;++j) {
            for (int c=0;c<rank_g;++c) {
                differences[i][j] +=
                    (digits[i][c]+3-digits[j][c])%3*power3[c];
            }
        }
        for(int j=0;j<rank_g;j++) {
            int v=power3[j];generators.push_back(v);add_direction(v,true);
        }
        visit(0,8-rank_g,(1u<<funcs)-1);
        std::cerr<<rank_g<<" total "<<count_all<<" linear "<<count_functional
                 <<" K4 "<<count_k4<<" unresolved "<<count_unresolved<<"\n";
    }
}
