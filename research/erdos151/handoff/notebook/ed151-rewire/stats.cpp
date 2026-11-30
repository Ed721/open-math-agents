#define main rewire_main
#include "rewire.cpp"
#undef main
int main(int argc,char**argv){
 ifstream in(argv[1]);string row;
 for(int i=0;i<n;i++){in>>row;if(row.size()!=n)return 4;for(int j=0;j<n;j++)if(row[j]=='1')graph[i]|=b(j);}
 update();
 int last;
 for(int k=14;k<=17;k++){demand.clear();findSets(full,k,0);cout<<"i"<<k<<" "<<demand.size()<<endl;if(!demand.size())break;}
 demand.clear();findSets(full,14,0);vector<int> uncovered(n);
 for(W d:demand)for(int i=0;i<n;i++)uncovered[i]+=!(d&b(i));
 sort(uncovered.begin(),uncovered.end());cout<<"smallest #14 after deleting 1: ";
 for(int i=0;i<8;i++)cout<<uncovered[i]<<" ";cout<<endl;
 vector<int> deg;for(W r:graph)deg.push_back(pc(r));sort(deg.begin(),deg.end());
 cout<<"degrees";for(int d=8;d<20;d++)cout<<" "<<d<<":"<<count(deg.begin(),deg.end(),d);cout<<endl;
}
