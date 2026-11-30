import json
import sys

adj = [int(line.strip()[::-1], 2) for line in open(sys.argv[1])]
n = len(adj)
all_vertices = (1 << n) - 1
cycles = {20:[57,45,46], 44:[62,25,65], 51:[17,46,47]}

def vertices(mask):
    return [v for v in range(n) if mask >> v & 1]

def independent(left, size, chosen=0):
    if size == 0:
        yield chosen
        return
    while left.bit_count() >= size:
        bit = left & -left
        left ^= bit
        v = bit.bit_length()-1
        yield from independent(left & ~adj[v], size-1, chosen | bit)

def check_set(omit, chosen, expected=None):
    assert len(set(chosen)) == len(chosen) == 13 and omit not in chosen
    assert all(not (adj[u] >> v & 1) for u in chosen for v in chosen)
    residual = [N & ~(1<<omit) for N in adj]
    trace = [v for v in chosen if residual[v].bit_count() < 13]
    if expected is None:
        assert sum(13-residual[v].bit_count() for v in trace) <= 1
    else:
        assert trace == sorted(expected)
        a,b = trace
        assert residual[a].bit_count() == residual[b].bit_count() == 12
        assert residual[a] & residual[b]

if sys.argv[2] == 'generate':
    all_13 = list(independent(all_vertices,13))
    records = []
    for omit in range(n):
        residual = [N & ~(1<<omit) for N in adj]
        active = sum(1<<v for v in range(n) if v!=omit and residual[v].bit_count()<13)
        if omit in cycles:
            cycle=cycles[omit]
            pairs=zip(cycle, cycle[1:]+cycle[:1])
            record={'omit':omit,'cycle':cycle,'witnesses':[]}
            for a,b in pairs:
                trace=(1<<a)|(1<<b)
                I=next(vertices(I) for I in all_13 if not I>>omit&1 and I&active==trace)
                check_set(omit,I,(a,b))
                record['witnesses'].append(I)
        else:
            chosen=next(vertices(I) for I in all_13 if not I>>omit&1 and
                        sum(13-residual[v].bit_count() for v in vertices(I&active))<=1)
            check_set(omit,chosen)
            record={'omit':omit,'witnesses':[chosen]}
        records.append(record)
    print(json.dumps(records,indent=2))
else:
    if not __debug__:
        raise RuntimeError('run with assertions enabled')
    records=json.load(open(sys.argv[2]))
    assert [record['omit'] for record in records]==list(range(n))
    for record in records:
        omit=record['omit']
        if 'cycle' in record:
            cycle=record['cycle']
            assert len(cycle) >= 3 and len(cycle)%2 and len(set(cycle))==len(cycle)
            assert len(record['witnesses'])==len(cycle)
            for a,b,I in zip(cycle,cycle[1:]+cycle[:1],record['witnesses']):
                check_set(omit,I,(a,b))
        else:
            assert len(record['witnesses'])==1
            check_set(omit,record['witnesses'][0])
    print('Verified all 66 vertex omission certificates.')
