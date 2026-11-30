# Replaying the order-67 handoff

Download the original two McKay inputs into `ed151-n67-bare-packing/`. The catalogue page describes completeness and the proof gives the expected SHA-256 digests. [Catalogue](https://users.cecs.anu.edu.au/~bdm/data/ramsey.html) · [Input links and digests](ed151-n67-bare-packing/README.md)

From this directory, with Python 3.10 or newer, run each command with assertions enabled.

```sh
python3 ed151-n67-bare-packing/verify.py
python3 ed151-n67-bare-packing/tight43.py
python3 ed151-n67-bare-packing/cap5.py
python3 ed151-n67-bare-packing/audit_alt.py
python3 ed151-bare-packing-extension/extension.py
python3 ed151-unique-high/check.py ed151-n67-bare-packing
```

For the defect census use Python with `python-sat` and the CaDiCaL 1.9.5 backend. Run `python3 ed151-four-defects/verify.py 5` for the five-triple case. For the cluster portfolios, use the same dependencies and run `python3 portfolio.py 6` inside `ed151-cluster/`. The graph6 inputs for four, five and six labels were generated with nauty 2.8.8 `geng -qk` at the indicated order.

Under the pinned Lean environment, run `lake env lean` on `ed151-four-defects/Guarded.lean` and `ed151-three-triangles/Representative.lean` individually. The SAT enumerations and the catalogue replays are distinct from these kernel checks.
