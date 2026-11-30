// A vertex-transitive graph on 82 vertices with degree below 41 has a
// fixed-point-free automorphism of order 41 when connected. Test all
// ten-regular nonbare graphs on its two orbits with 15 triangles per vertex.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
#include <stdexcept>
using namespace std;
using Word=uint64_t;
constexpr int p=41;
constexpr Word universe=(1ULL<<p)-1;
Word bit(int x){return 1ULL<<x;}
Word rotate_mask(Word x,int s){return ((x<<s)&universe) | (x>>(p-s));}
vector<int> entries(Word x){vector<int> out;while(x){out.push_back(countr_zero(x));x&=x-1;}return out;}
int cls(int a,int b){int d=abs(a-b);return min(d,p-d);}
vector<Word> masks(int n,int k,int start=0,Word base=0){
 vector<Word> out;
 auto gen=[&](auto& rec,int s,int left,Word w)->void{
   if(!left){out.push_back(w);return;}
   for(int i=s;i<=n-left;++i)rec(rec,i+1,left-1,w|bit(i));
 };gen(gen,start,k,base);return out;
}
struct Layer{
 Word steps,one_side,orbit_colors;
 int pure_triangles,mixed_pairs;
 array<int,6>cross_rank;
 Word forbidden_steps;
};
struct Counts{long long pairs=0,kfree=0,minrank=0,fail=0;};
vector<Layer> layers(const vector<int>& cross,int m){
 int c=cross.size();Word C=0;
 for(int x:cross)C|=bit(x);
 array<Word,21> forbid{};
 for(int s=1;s<=20;++s){
   auto com=entries(C & rotate_mask(C,s));
   for(int i:com)for(int j:com)if(i<j)forbid[s]|=bit(cls(i,j));
 }
 vector<Layer> out;
 for(Word raw:masks(20,m)){
   Word steps=raw<<1,D=0;auto V=entries(steps);array<int,21> pos{};
   for(int i=0;i<m;++i){int s=V[i];D|=bit(s)|bit(p-s);pos[s]=i;}
   bool allowed=true;int twice_pure=0;
   vector<unsigned> clauses;
   auto link=entries(D);
   for(int i:link){
     Word near=D&rotate_mask(D,i);twice_pure+=popcount(near);
     if(popcount(near)+popcount(C & rotate_mask(C,i))<2){allowed=false;break;}
     for(int j:entries(near)){
       if(near & rotate_mask(D,j)){allowed=false;break;}
       if(i<j)clauses.push_back(bit(pos[cls(0,i)])|bit(pos[cls(0,j)])|bit(pos[cls(i,j)]));
     }
     if(!allowed)break;
   }
   if(!allowed)continue;
   for(int a:cross){
     Word N=C & rotate_mask(D,a);
     for(int b:entries(N))if(N & rotate_mask(D,b)){allowed=false;break;}
     if(!allowed)break;
   }
   if(!allowed)continue;
   Layer l{steps,D,0,twice_pure/2,0,{},0};
   for(int i=0;i<c;++i)for(int j=i+1;j<c;++j)if(steps & bit(cls(cross[i],cross[j]))){
       ++l.mixed_pairs;++l.cross_rank[i];++l.cross_rank[j];
   }
   if(l.pure_triangles+2*l.mixed_pairs>15)continue;
   for(int s:V)l.forbidden_steps|=forbid[s];
   for(int q=0;q<(1<<max(0,c-1));++q){
      unsigned need_red=0,need_blue=0;
      for(int i=0;i<c;++i)for(int j=i+1;j<c;++j){
          int d=cls(cross[i],cross[j]);
          if(!(steps&bit(d)) || (((q>>i)^(q>>j))&1))continue;
          if(q&bit(i))need_blue|=bit(pos[d]);else need_red|=bit(pos[d]);
      }
      for(unsigned r=0;r<(1u<<m);++r){
          if((need_red&~r)||(need_blue&r))continue;
          if(all_of(clauses.begin(),clauses.end(),[&](unsigned clause){return (clause&r)&&(clause&~r);})){
              l.orbit_colors|=bit(q);break;
          }
      }
   }
   out.push_back(l);
 }
 return out;
}
int inverse(int a){for(int x=1;x<p;++x)if((a*x)%p==1)return x;throw runtime_error("zero");}
void inspect(Word cross,int m,Counts& counts){
 auto C=entries(cross);int c=C.size();
 auto L=layers(C,m);
 map<pair<int,int>,vector<const Layer*>> buckets;
 for(auto& b:L)buckets[{b.pure_triangles,b.mixed_pairs}].push_back(&b);
 for(auto& a:L){
   if(!a.pure_triangles)continue; // if neither part has triangles, color all crossing edges blue
   if(m==2 && a.steps!=(bit(1)|bit(2)))continue;
   int k=15-a.pure_triangles-2*a.mixed_pairs;
   auto it=buckets.find({15-a.mixed_pairs-2*k,k});if(it==buckets.end())continue;
   for(auto b:it->second){
       ++counts.pairs;
       if(b->steps & a.forbidden_steps)continue;
       ++counts.kfree;bool ok=true;
       for(int j=0;j<c;++j)if(a.cross_rank[j]+b->cross_rank[j]<2){ok=false;break;}
       if(!ok)continue;
       ++counts.minrank;
       if(!(a.orbit_colors&b->orbit_colors)){
          ++counts.fail;if(counts.fail<10)cerr<<m<<" "<<cross<<" "<<a.steps<<" "<<b->steps<<"\n";
       }
   }
 }
}
int main(){
 for(int m=2;m<=5;++m){
   const int c=10-2*m;Counts cnt;int exteriors=0;
   if(c==0){
      for(auto& a:layers({},m))if(a.pure_triangles==15){++cnt.minrank;if(!a.orbit_colors)++cnt.fail;}
   }else if(c==6){
      for(Word C:masks(p,c-1,1,1)){
         bool keep=true;for(int x:entries(C))if(rotate_mask(C,(p-x)%p)<C){keep=false;break;}
         if(keep){++exteriors;inspect(C,m,cnt);}
      }
   }else{
      for(Word C:masks(p,c-2,2,3)){
         auto v=entries(C);bool keep=true;
         for(int a:v)for(int b:v)if(a!=b){
             int mul=inverse((b-a+p)%p);Word w=0;
             for(int y:v)w|=bit(((y-a+p)*mul)%p);
             if(w<C)keep=false;
         }
         if(keep){++exteriors;inspect(C,m,cnt);}
      }
   }
   cout<<"m="<<m<<" cross="<<c<<" external masks="<<exteriors<<" matched counts="<<cnt.pairs<<" k4-free="<<cnt.kfree<<" rank admissible="<<cnt.minrank<<" periodic failures="<<cnt.fail<<endl;
 }
}
