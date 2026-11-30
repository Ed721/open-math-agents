#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
using namespace std;using U=__uint128_t;using W=uint64_t;
U bit(int i){return U(1)<<i;}int pc(U x){return popcount((W)x)+popcount((W)(x>>64));}
int take(U&x){int i=(W)x?countr_zero((W)x):64+countr_zero((W)(x>>64));x&=x-1;return i;}
array<U,80> g{},closed{},sup{}; U common[80][80]{};int n,k,deg[80],mode,limit;U full,high;
int64_t combinations,legal,frozen,possible;
bool indep(U p,int left){if(!left)return true;while(pc(p)>=left){int i=take(p);if(indep(p&~sup[i],left-1))return true;}return false;}
void test(U D){
 ++legal;if(!mode)return;
 U left=full&~D,low=0;
 for(U t=left;t;){int i=take(t);if(deg[i]-pc(g[i]&D)<13)low|=bit(i);sup[i]=g[i]&left;}
 // Vertices at full degree can never acquire another edge.
 if(indep(left&~low,14)){++frozen;return;}
 for(U t=low;t;){int i=take(t);for(U z=t&~g[i];z;){int j=take(z);if(!(common[i][j]&left)){sup[i]|=bit(j);sup[j]|=bit(i);}}}
 if(indep(left,14)){++frozen;return;}
 ++possible;cout<<(W)D<<" "<<(W)(D>>64)<<"\n";
}
void rec(int first,int r,U D,U missing){
 if(!r){++combinations;if(!missing)test(D);return;}
 for(int a=first;a<=n-r;a++)rec(a+1,r-1,D|bit(a),missing&~closed[a]);
}
int main(int argc,char**argv){
 string file=argv[1];mode=argc>2?stoi(argv[2]):1;ifstream in(file);string row;
 while(in>>row){int i=n++;for(int j=0;j<(int)row.size();j++)if(row[j]=='1')g[i]|=bit(j);}
 full=bit(n)-1;k=n-67;
 for(int i=0;i<n;i++){deg[i]=pc(g[i]);closed[i]=g[i]|bit(i);if(deg[i]==14)high|=bit(i);if(deg[i]>14)return 1;for(int j=0;j<n;j++)common[i][j]=g[i]&g[j];}
 // For the regular 72-vertex vertex-transitive seed, translate an omission to zero.
 if(n==72)rec(1,k-1,1,high&~closed[0]);else rec(0,k,0,high);
 cerr<<"order "<<n<<" omitted "<<k<<" tested "<<combinations<<" cap-compatible "<<legal<<" immutable "<<frozen<<" unresolved "<<possible<<"\n";
}
