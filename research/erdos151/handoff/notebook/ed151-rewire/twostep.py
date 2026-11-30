from pathlib import Path
p=Path('/tmp/ed151-rewire')
s=(p/'rewire.cpp').read_text()
i=s.index(' void maxima')
s=s[:i]+''' bool findset(U V,int k,U&answer)const{
  if(!k){answer=0;return true;}
  while(pc(V)>=k){int j=pop(V);if(findset(V&~adj[j],k-1,answer)){answer|=bit(j);return true;}}
  return false;
 }
 bool broken(const vector<pair<int,int>>&del,U&ans)const{
  for(auto [x,y]:del){
   if(adj[x]&bit(y))continue;
   U anti=full&~(adj[x]|adj[y]|bit(x)|bit(y));
   if(findset(anti,12,ans)){ans|=bit(x)|bit(y);return true;}
  }
  return false;
 }
'''+s[i:]
s=s.replace('if(good&&visited())return 0;', '''if(good&&visited())return 0;
     if(!good){
      vector<pair<int,int>> first;
      for(int r=0;r<c;r++)first.push_back({(mask>>r&1)?i:j,middle[r]});
      U intersection;
      if(!g.broken(first,intersection))abort();
      for(U scan=intersection;scan;){
       int u=pop(scan);
       if(!(intersection&bit(u)))continue;
       for(U choices=scan&intersection;choices;){
        int v=pop(choices);
        if(!(intersection&bit(u)))break;
        if(!(intersection&bit(v)))continue;
        U ks=g.adj[u]&g.adj[v];int num=pc(ks);
        if(num>6) continue;
        if(pc(g.adj[u])+pc(g.adj[v])+2-num>26)continue;
        g.toggle(u,v);
        U violation;
        if(g.broken(first,violation)){intersection&=violation;g.toggle(u,v);continue;}
        array<int,10> cc{};for(int t=0;t<num;t++)cc[t]=pop(ks);
        int du=pc(g.adj[u]),dv=pc(g.adj[v]);
        for(int m2=0;m2<(1<<num);m2++){
         int d2=popcount((unsigned)m2);if(du-d2>13||dv-num+d2>13)continue;
         vector<pair<int,int>> second;
         for(int t=0;t<num;t++){int a=(m2>>t&1)?u:v;g.toggle(a,cc[t]);second.push_back({a,cc[t]});}
         if(!seen.contains(g.key())&&!g.broken(second,violation)&&visited())return 0;
         for(auto [a,b]:second)g.toggle(a,b);
        }
        g.toggle(u,v);
       }
      }
     }''')
# From new low-frozen candidate (standalone input, seed parameter).
s=s.replace('ifstream f("seed.matrix")','ifstream f(argc>3?argv[3]:"seed.matrix")')
s=s.replace('if(c>7)continue;','if(c>5)continue;')
(p/'twostep.cpp').write_text(s)
