"""Generate all marked links from the two triangle-free minimum-degree-two lists."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from link_catalog import decode, obstruction

for order, expected in [(8, 7), (9, 61)]:
    graphs = Path(f"links{order}.g6").read_text().splitlines()
    marked = []
    for code in graphs:
        size, edges = decode(code)
        if size != order:
            raise SystemExit(f"Wrong order in links{order}.g6: {code}")
        if obstruction(size, edges) is not None:
            marked.append(code)
    if len(marked) != expected:
        raise SystemExit(f"Expected {expected} marked links at order {order}, got {len(marked)}")
    Path(f"marked{order}.g6").write_text("".join(code + "\n" for code in marked))
    print(f"Order {order}: {len(graphs)} links tested, {len(marked)} marked")
