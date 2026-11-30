#include <iostream>
#include <vector>
#include <bit>
using namespace std;
using Bits=unsigned;
int independence(const vector<Bits>& e, int bound=99){
 int ans=0;
 auto rec=[&](auto&& self,Bits rem,int count){
   if(count+popcount(rem)<=ans || ans>=bound)return;
   if(!rem){ans=max(ans,count);return;}
   Bits r=rem;int best=-1, deg=-1;
   while(r){int v=countr_zero(r);r&=r-1;int d=popcount(e[v]&rem);if(d>deg){deg=d;best=v;}}
   if(deg==0){ans=max(ans,count+popcount(rem));return;}
   Bits bit=1u<<best;
   self(self,rem&~(bit|e[best]),count+1);
   self(self,rem&~bit,count);
 };
 rec(rec,(1u<<e.size())-1,0);return ans;
}
bool freeabove(const vector<Bits>& t,int n,int k){
 auto rec=[&](auto&& self,Bits rem)->bool{
   if(popcount(rem)<=k)return false;
   for(Bits edge:t)if((rem&edge)==edge){
      while(edge){Bits b=edge&-edge;edge^=b;if(self(self,rem^b))return true;}
      return false;
   }
   return true;
 };
 return rec(rec,(1u<<n)-1);
}
int main(){
 for(int n=10;n<=28;++n){
   for(int mask=1;mask<(1<<(n/2));++mask){
     if(popcount((unsigned)mask)<2)continue;
     vector<Bits> e(n),b(n),tr;
     for(int i=0;i<n;++i)for(int j=1;j<=n/2;++j)if(mask>>(j-1)&1){e[i]|=1u<<((i+j)%n);e[i]|=1u<<((i+n-j)%n);}
     bool k4=false;
     for(int i=0;i<n && !k4;++i)for(int j=i+1;j<n && !k4;++j)if(e[i]>>j&1){
       Bits c=e[i]&e[j];
       if(!c){b[i]|=1u<<j;b[j]|=1u<<i;tr.push_back((1u<<i)|(1u<<j));continue;}
       while(c){int z=countr_zero(c);c&=c-1;
         if(c&e[z]){k4=true;break;}
         if(z>j)tr.push_back((1u<<i)|(1u<<j)|(1u<<z));
       }
     }
     if(k4||!b[0]||b[0]==e[0])continue;
     int a=independence(e), ab=independence(b,a+1);
     if(ab<=a)continue;
     if(!freeabove(tr,n,a)){
      cout<<"FOUND "<<n<<" al "<<a<<" steps ";
      for(int j=1;j<=n/2;++j)if(mask>>(j-1)&1)cout<<j<<" ";
      cout<<endl;return 0;
     }
   }
   cout<<"through "<<n<<endl;
 }
}
