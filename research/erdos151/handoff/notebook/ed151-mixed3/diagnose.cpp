#include <array>
#include <bit>
#include <iostream>
#include <vector>

int order, h;
std::vector<int> generators;
std::array<int,100> to_label{};
long long valid=0,bad=0,branch=0;
void add(int d,int label) { to_label[d]=to_label[(order-d)%order]=label; }
void visit(int start) {
 ++branch;
 std::array<unsigned,16> N{};
 unsigned m=generators.size(), clauses[140], t=0;
 for(unsigned u=0;u<2*m;++u) for(unsigned v=0;v<u;++v) {
  int a=generators[u/2];
  int b=generators[v/2];
  if(u%2)a=order-a;
  if(v%2)b=order-b;
  int c=to_label[(a+order-b)%order];
  if(c<0)continue;
  if(N[u]&N[v])return;
  N[u]|=1u<<v;
  N[v]|=1u<<u;
  unsigned clause=(1u<<(u/2))|(1u<<(v/2))|(1u<<c);
  if(clause==1)continue;
  clauses[t++]=clause&~1u;
 }
 ++valid;
 bool solved=false;
 for(unsigned r=0;r<(1u<<m);r+=2) {
  bool ok=true;
  for(unsigned i=0;i<t;++i){
   unsigned s=clauses[i];
   if(!(s&r)||!(s&~r)){ok=false;break;}
  }
  if(ok){solved=true;break;}
 }
 if(!solved){
  ++bad;
  std::cout<<order;
  for(int d:generators)std::cout<<' '<<d;
  std::cout<<'\n';
 }
 if(m==8)return;
 for(int d=start;d<(order+1)/2;++d) {
  if(d==h)continue;
  add(d,m);
  generators.push_back(d);
  visit(d+1);
  generators.pop_back();
  add(d,-1);
 }
}
int main(){
 for(order=6;order<=39;order+=3){
  h=order/3;to_label.fill(-1);add(h,0);
  generators={h};valid=bad=branch=0;visit(1);
  std::cerr<<order<<" branch="<<branch<<" valid="<<valid<<" bad="<<bad<<'\n';
 }
}
