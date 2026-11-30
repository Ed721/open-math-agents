"""Check all residual cases and the supplied two-group orientation certificates."""
from gzip import open as gzip_open
from itertools import combinations, product
from pathlib import Path

from graph import indices, parse


def complete_tripartite(adj, selected):
    classes = {selected & ~adj[v] for v in indices(selected)}
    return (len(classes) == 3
            and all(part.bit_count() == 3
                    and all(not (adj[v] & part) for v in indices(part)) for part in classes))


def independent_join(adj):
    full = (1 << len(adj)) - 1
    for mask in range(1, full):
        other = full ^ mask
        if any(adj[v] != other for v in indices(mask)):
            continue
        if not any((adj[u] >> v & 1) and (adj[u] & adj[v] & other)
                   for u, v in combinations(indices(other), 2)):
            return True
    return False


def check_groups(adj, certificate):
    edges = [(u, v) for u, v in combinations(range(len(adj)), 2) if adj[u] >> v & 1]
    if len(certificate) != 2 or any(len(row) != len(edges) or set(row) - {".", "<", ">"}
                                    for row in certificate):
        return False
    blue = {edge for edge, mark in zip(edges, certificate[0]) if mark != "."}
    if {edge for edge, mark in zip(edges, certificate[1]) if mark != "."} != blue:
        return False
    triangles = [set(t) for t in combinations(range(len(adj)), 3)
                 if all(adj[u] >> v & 1 for u, v in combinations(t, 2))]
    if any(sum(edge in blue for edge in combinations(sorted(t), 2)) not in (1, 2)
           for t in triangles):
        return False
    groups = []
    for row in certificate:
        arcs = [(u, v) if mark == ">" else (v, u)
                for (u, v), mark in zip(edges, row) if mark != "."]
        for (t, u), (w, v) in combinations(arcs, 2):
            if not (adj[u] >> v & 1) or tuple(sorted((u, v))) in blue:
                continue
            if not any(triangle <= {t, u, w, v} for triangle in triangles):
                return False
        groups.append(arcs)
    return all(u != v or t == w for (t, u), (w, v) in product(*groups))


def check_small():
    if Path("arc-fail-8.g6").read_text().splitlines():
        raise SystemExit("An order-eight graph lacks an orientation")
    codes = Path("arc-fail-9.g6").read_text().splitlines()
    if len(codes) != 1 or not complete_tripartite(parse(codes[0]), (1 << 9) - 1):
        raise SystemExit("Unexpected exceptions at order nine")
    print("Small exceptions: only K3,3,3 at order nine")


def main():
    check_small()
    certificates = {}
    with gzip_open(Path(__file__).with_name("two-groups.txt.gz"), "rt") as source:
        for line in source:
            code, *rows = line.split()
            if code in certificates:
                raise SystemExit(f"Duplicate group orientation for {code}")
            certificates[code] = rows
    cycle_cases = []
    attachment_cases = []
    for order in (10, 11, 12):
        records = {}
        for line in Path(f"local-{order}.txt").read_text().splitlines():
            code, sizes, degree_sum, edges = line.split()
            records[code] = tuple(map(int, (sizes, degree_sum, edges)))
        codes = Path(f"arc-fail-{order}.g6").read_text().splitlines()
        totals = {"tripartite plus one": 0, "join": 0, "two groups": 0, "attachment": 0}
        for code in codes:
            size_mask, degree_sum, edges = records[code]
            adj = parse(code)
            if len(adj) != order:
                raise SystemExit(f"Unexpected order for {code}")
            if order == 10:
                if any(complete_tripartite(adj, ((1 << 10) - 1) ^ (1 << extra))
                       for extra in range(10)):
                    totals["tripartite plus one"] += 1
                elif not (size_mask >> 8) and independent_join(adj):
                    totals["join"] += 1
                else:
                    raise SystemExit(f"Unexpected order-ten exception: {code}")
                continue

            edge_ceiling = lambda size: 64 - size - degree_sum + edges
            if order == 11:
                if size_mask >> 7 or (size_mask >> 6 & 1 and edge_ceiling(6) > 4):
                    raise SystemExit(f"Order-eleven exception has an uncovered P: {code}")
                if size_mask >> 5 & 1 and edge_ceiling(5) >= 5:
                    if edges not in (34, 35):
                        raise SystemExit(f"Unexpected five-cycle case: {code}")
                    cycle_cases.append(code)
            elif size_mask != 16:
                raise SystemExit(f"Order-twelve exception with s other than four: {code}")

            certificate = certificates.pop(code, None)
            if certificate is not None:
                if not check_groups(adj, certificate):
                    raise SystemExit(f"Invalid two-group orientation for {code}")
                totals["two groups"] += 1
            elif order == 12 and edges in (38, 39) and edge_ceiling(4) <= 3:
                attachment_cases.append(code)
                totals["attachment"] += 1
            else:
                raise SystemExit(f"Missing two-group orientation for {code}")
        print(f"Order {order}: {len(records)} locally feasible, {len(codes)} arc exceptions", totals)
    if certificates:
        raise SystemExit("Unused two-group orientations")
    Path("cycle-11.g6").write_text("".join(code + "\n" for code in cycle_cases))
    Path("attachment-12.g6").write_text("".join(code + "\n" for code in attachment_cases))


if __name__ == "__main__":
    main()
