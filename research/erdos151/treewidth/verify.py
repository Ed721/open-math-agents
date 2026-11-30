"""Check the finite separator arithmetic in the treewidth and pathwidth proof."""
from bisect import bisect_left

# Maximum order of a triangle-free graph with independence at most its index.
UPPER = [0, 2, 5, 8, 13, 17, 22, 27, 35, 41, 49, 58, 67, 76, 86, 97]
LOWER = [0, 2, 5, 8, 13, 17, 22, 27, 35, 39, 46, 52, 60, 66, 73, 81,
         91, 94, 105, 110, 121, 130, 133, 150]


def ramsey_bounds(max_budget):
    upper = UPPER.copy()
    lower = LOWER.copy()
    for k in range(len(upper), max_budget + 1):
        upper.append(upper[-1] + k + 1)
    lower.extend([0] * max(0, max_budget + 1 - len(lower)))
    for k in range(2, len(lower)):
        lower[k] = max(lower[k], *(lower[i] + lower[k-i] + i
                                   for i in range(1, k//2 + 1)))
    return lower, upper


def admissible_tree(nodes, cap, bounds):
    # The remaining child branches form an unordered multiset. Each contributes
    # its guarantee to the sum of free vertices at the current bag.
    cost = [0] + [cap+1] * (nodes-1)
    for p in range(1, nodes + 1):
        outside = nodes-p
        if cost[p-1] + bounds[outside] > cap:
            continue
        if p == nodes:
            return True
        if bounds[p] + bounds[outside] > cap:
            continue
        for x in range(p, nodes):
            cost[x] = min(cost[x], cost[x-p] + bounds[p])
    return False


def certify(width, is_path):
    lower, upper = ramsey_bounds(180)
    bag = width + 1
    limit = (width + 2 * (upper[width-1]+1) if is_path else
             bag + 3 * (upper[width]+1))
    bounds = [0]
    unresolved = []
    for n in range(1, limit):
        free = max(bounds[-1], min(13, bisect_left(upper, n)))
        if n > bag:
            nodes = n-width
            if is_path:
                free = max(free, max(bounds[p] + bounds[nodes-p]
                                     for p in range(1, nodes)))
            else:
                while not admissible_tree(nodes, free, bounds):
                    free += 1
        bounds.append(free)
        if n >= 67 and lower[free] < n:
            unresolved.append((n, free))
    return limit, unresolved


if __name__ == '__main__':
    support = certify(20, False)
    tree = certify(21, False)
    path = certify(21, True)
    assert support == (600, [(67, 13)]), support
    assert tree == (667, [(67, 13), (68, 13)]), tree
    assert path == (407, []), path
    print('Treewidth 21: orders 67–666 leave only 67 and 68, both resolved by Order67.md.')
    print('Pathwidth 21: all orders 67–406 pass.')
