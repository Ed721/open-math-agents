from bisect import bisect_right


def profiles(remaining, largest, budget, f, nodes):
    if remaining == 0:
        yield ()
    for part in range(1, min(remaining, largest) + 1):
        if f[part] <= budget and f[part] + f[nodes - part] <= 13:
            for suffix in profiles(remaining - part, part, budget - f[part], f, nodes):
                yield (part,) + suffix


thresholds = (1, 3, 6, 9, 14, 18, 23, 28, 36, 42, 50, 59)
guarantees = [bisect_right(thresholds, size) for size in range(68)]
for width in (21, 22):
    nodes = 67 - width
    print(width, list(profiles(nodes - 1, nodes // 2, 13, guarantees, nodes)))
