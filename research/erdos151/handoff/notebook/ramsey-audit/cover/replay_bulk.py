"""Convert JSON palettes to a simple record stream for replay_bulk.cpp."""
import json
from pathlib import Path
import sys
for name in sys.argv[1:]:
    for line in Path(name).open():
        d=json.loads(line)
        code=d['code']
        n=ord(code[0])-63
        graph_pairs=[(u,v) for v in range(n) for u in range(v)]
        graph_edges=[(u,v) for j,(u,v) in enumerate(graph_pairs) if ((ord(code[1+j//6])-63)>>(5-j%6))&1]
        entries=d['edges']
        assert all(c in [0,1] for _,c in entries)
        colors={tuple(edge):c for edge,c in entries}
        assert len(colors)==len(entries) and set(colors)==set(graph_edges)
        palette=dict(d['spokes'])
        assert len(palette)==len(d['spokes']) and all(0<=m<1<<n for m in palette)
        print(code, sum(colors[e]<<j for j,e in enumerate(graph_edges)), *(palette.get(m,-1) for m in range(1<<n)))
