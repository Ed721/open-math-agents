from collections import Counter
from pathlib import Path
from linkscan import decode,obstruction
for n in (8,9):
    outs=[]
    counts=Counter()
    for code in Path(f'links{n}.g6').read_text().splitlines():
        _,e=decode(code)
        if obstruction(n,e) is not None:
            outs.append(code)
            counts[len(e)]+=1
    Path(f'marked{n}.g6').write_text('\n'.join(outs)+'\n')
    print(n,len(outs),sorted(counts.items()))
