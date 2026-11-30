#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
using namespace std;
using U=__uint128_t;using W=uint64_t;
int pc(U x){return popcount((W)x)+popcount((W)(x>>64));}
int first(U x){return (W)x?countr_zero((W)x):64+countr_zero((W)(x>>64));}
U bit(int i){return U(1)<<i;}
U nbr[128];long long hist[129];int threshold; ofstream fout;
void visit(U R,U P,U X,int k){
 if(!P){if(!X){hist[k]++;if(k>=threshold){W z[2]={(W)R,(W)(R>>64)};fout.write((char*)z,16);}}return;}
 int pivot=-1,best=-1;for(U s=P|X;s;s&=s-1){int v=first(s);int value=pc(nbr[v]&P);if(value>best){pivot=v;best=value;}}
 for(U s=P&~nbr[pivot];s;s&=s-1){int i=first(s);U a=bit(i);visit(R|a,P&nbr[i],X&nbr[i],k+1);P^=a;X|=a;}
}
int main(int argc,char**argv){
 if(argc<4)return 1;ifstream f(argv[1]);string row;int n=0;while(f>>row){if(row.size()>127)return 2;for(int j=0;j<(int)row.size();j++)if(row[j]=='0'&&j!=n)nbr[n]|=bit(j);n++;}
 threshold=stoi(argv[2]);fout.open(argv[3],ios::binary);visit(0,bit(n)-1,0,0);
 cout<<argv[1]<<" ";for(int k=0;k<=n;k++)if(hist[k])cout<<k<<":"<<hist[k]<<" ";cout<<"\n";
}
