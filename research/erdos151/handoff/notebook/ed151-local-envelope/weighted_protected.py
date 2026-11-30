from pathlib import Path
p=Path('/tmp/ed151-local-envelope')
s=Path('/tmp/ed151-n74-protected.cpp').read_text()
s=s.replace('if(need==11&&m>=44){','''if((need>=2&&need<=9)||(need==10&&m>=36)||(need==11&&m>=44)||(need==14&&m>=67)||(need==15&&m>=75)){
     if(popcount(live)>=need) excluded=true;
     unsigned deletedOld=incident&~guaranteed;
     // A singleton at an uncompromised anchor may enter the retained independent set.
     for(unsigned x=A&~compromised;x;x&=x-1)deletedOld&=~unique[countr_zero(x)];
     int capSum[12]{};
     for(unsigned x=live;x;x&=x-1){
       int i=countr_zero(x), among=popcount(A&adj[i]), hcore=max(2,deg[i]-extras);
       int lost=1+popcount((A|deletedOld)&adj[i]);
       if(among>extras) lost++;
       int dr=min(need-1,12-lost),br=min(dr,12-max(8,hcore+4));
       capSum[i]=dr+br;
     }''')
s=s.replace('if(k>9)continue;','if(k>=need)continue;')
s=s.replace('capacity+=24-max(8,max(2,deg[i]-extras)+4)-1-popcount((unsigned)adj[i]&A);','capacity+=capSum[i];')
s=s.replace('R[11-k]','R[need-k]')
# At t=10 it is known a bad m>=36 induced graph is good? Conservative use m>=38 only (rooted64 note).
s=s.replace('need==10&&m>=36','need==10&&m>=38')
(p/'weighted.cpp').write_text(s)
