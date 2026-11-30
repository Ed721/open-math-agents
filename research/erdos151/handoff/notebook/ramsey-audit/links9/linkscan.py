"""Read triangle-free graph6 representatives from nauty geng -td2."""
from collections import Counter
from pathlib import Path
from functools import lru_cache

def decode(code):
    n = ord(code[0]) - 63
    bits = ''.join(f'{ord(char)-63:06b}' for char in code[1:])
    pairs = [(i, j) for j in range(n) for i in range(j)]
    return n, [pair for pair, bit in zip(pairs, bits) if bit == '1']

def charge_score(n, edges):
    # Lower bounds on the four-anchor weight expression for a full center.
    nbr = [0] * n
    for i,j in edges:
        nbr[i] |= 1 << j
        nbr[j] |= 1 << i
    def weight(d):
        kept = 2 if d <= 4 else (1 if d <= 6 else 0)
        return d + kept - 4
    best = 0
    for mask in range(1 << n):
        selected = [i for i in range(n) if mask >> i & 1]
        if len(selected) < 3 or any(nbr[i] & mask for i in selected):
            continue
        weights = sorted((weight(nbr[i].bit_count()) for i in selected), reverse=True)
        best = max(best, len(selected) + sum(weights[:3]))
    return best

@lru_cache(maxsize=None)
def color_masks(m):
    # Bit k denotes the kth assignment of edge colors.
    all_colors = (1 << (1 << m)) - 1
    one = []
    for i in range(m):
        step = 1 << i
        one.append(all_colors // ((1 << step) + 1) << step)
    return all_colors, one

def obstruction(n, edges):
    all_colors, one = color_masks(len(edges))
    remaining = all_colors
    for spokes in range(1 << n):
        good = all_colors
        for j,(u,v) in enumerate(edges):
            su,sv = (spokes >> u) & 1, (spokes >> v) & 1
            if su == sv:
                good &= (all_colors ^ one[j]) if su else one[j]
        remaining &= ~good
        if not remaining:
            return None
    return (remaining & -remaining).bit_length() - 1

def main():
    for n in (8,9):
        direct, eligible, marked = Counter(), Counter(), Counter()
        for code in Path(f'link{n}.g6').read_text().splitlines():
            _, edges = decode(code)
            m=len(edges)
            direct[m] += 1
            if n == 9 and (m > 16 or charge_score(n, edges) > 8):
                continue
            eligible[m] += 1
            w=obstruction(n,edges)
            if w is not None:
                marked[m] += 1
                if n == 9 and m >= 14:
                    print('dense',code,m,charge_score(n,edges),w)
        print(n,'original',sorted(direct.items()),'eligible',sorted(eligible.items()),'marked',sorted(marked.items()))
if __name__=='__main__':
    main()
