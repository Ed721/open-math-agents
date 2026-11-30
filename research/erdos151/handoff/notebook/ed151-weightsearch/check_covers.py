"""Check saved independent-set covers with exact integer arithmetic."""
from itertools import combinations
from pathlib import Path
import json

for name in ('seed66', 'furini72', 'kolodyazhny73', 'furini78'):
    matrix = Path(__file__).with_name(name + '.matrix')
    rows = matrix.read_text().splitlines()
    n = len(rows)
    assert all(len(row) == n and set(row) <= {'0', '1'} for row in rows)
    assert all(rows[i][i] == '0' for i in range(n))
    assert all(rows[i][j] == rows[j][i] for i, j in combinations(range(n), 2))
    cert = json.loads(Path(str(matrix) + '.covers').read_text())
    required = {'-1'} if '-1' in cert else {str(i) for i in range(n)}
    assert set(cert) == required
    assert required == {'-1'} or n > 67
    for erased, sets in cert.items():
        cover = [0] * n
        total = 0
        for weight, vertices in sets:
            assert type(weight) is int and weight > 0
            assert len(set(vertices)) == len(vertices)
            assert all(0 <= i < n and i != int(erased) for i in vertices)
            assert all(rows[i][j] == '0' for i, j in combinations(vertices, 2))
            for i in vertices:
                cover[i] += weight
            total += weight
        assert 13 * total < 67 * min(cover[i] for i in range(n) if i != int(erased))
    print(name, len(cert), 'verified')
