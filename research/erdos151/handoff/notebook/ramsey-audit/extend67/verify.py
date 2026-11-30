"""Direct verifier for a triangle-free graph of order 67 with alpha at most 13."""
from pathlib import Path
import sys


def main(path, order=67):
    lines = Path(path).read_text().splitlines()
    if lines and lines[0].startswith('WITNESS '):
        lines.pop(0)
    if len(lines) != order or any(len(row) != order or set(row)-{'0','1'} for row in lines):
        raise ValueError(f'expected a {order} by {order} binary matrix')
    adjacency = [int(row[::-1],2) for row in lines]
    for i,row in enumerate(lines):
        if row[i] != '0' or any(lines[j][i]!=row[j] for j in range(order)):
            raise ValueError('input must encode a simple undirected graph')
        if any(adjacency[i]&adjacency[j] for j in range(order) if row[j]=='1'):
            raise ValueError('triangle found')

    def independent(left, need):
        if need == 0:
            return True
        while left.bit_count() >= need:
            v = left.bit_length()-1
            left ^= 1 << v
            if independent(left & ~adjacency[v], need-1):
                return True
        return False

    if independent((1<<order)-1,14):
        raise ValueError('independent 14-set found')
    print(f'Verified a {order}-vertex triangle-free graph with independence number at most 13.')


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv)>2 else 67)
