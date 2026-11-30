from pathlib import Path
n=4065
map_id={i:i for i in range(1,n+1)}
with Path('witnessSAT.lrat').open() as f, Path('witnessSAT.compact.lrat').open('w') as out:
    for line in f:
        words=line.split()
        if not words:
            continue
        if words[1]=='d':
            ids=[map_id[int(w)] for w in words[2:] if w!='0' and int(w) in map_id]
            if ids:out.write(str(n)+' d '+' '.join(map(str,ids))+' 0\n')
        else:
            orig,*rest=map(int,words)
            end=rest.index(0)
            lit=rest[:end+1]
            hints=rest[end+1:-1]
            assert all(i>0 for i in hints)
            seq=[map_id[i] for i in hints]
            n+=1
            map_id[orig]=n
            out.write(' '.join(map(str,[n]+lit+seq+[0]))+'\n')
