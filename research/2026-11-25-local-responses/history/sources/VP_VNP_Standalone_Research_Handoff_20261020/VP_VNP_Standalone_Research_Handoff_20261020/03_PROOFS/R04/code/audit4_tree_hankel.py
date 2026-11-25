"""Exact finite tree/context Hankel checks for minimum-lift calibrations."""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import json

from audit4_rank_counterexamples import rank

HOLE = "#"


def degree(t):
    if isinstance(t, str):
        return 0 if t == HOLE else 1
    return degree(t[0])+degree(t[1])


def cuts(t):
    """Every (one-hole context, retained subtree) decomposition."""
    yield HOLE, t
    if isinstance(t, tuple):
        for c, u in cuts(t[0]):
            yield (c, t[1]), u
        for c, u in cuts(t[1]):
            yield (t[0], c), u


def hankel(polynomial):
    entries = {}
    rows, cols = set(), set()
    for t, coeff in polynomial.items():
        if not coeff:
            continue
        for c, u in cuts(t):
            rows.add(c)
            cols.add(u)
            # Reconstruction from (c,u) is unique; an entry is the coefficient
            # of one tree, not the count of its subtree occurrences.
            if (c, u) in entries:
                assert entries[c, u] == coeff
            entries[c, u] = Fraction(coeff)
    rows, cols = sorted(rows, key=repr), sorted(cols, key=repr)
    mat = [[entries.get((c, u), 0) for u in cols] for c in rows]
    blocks = {}
    for e in sorted({degree(t) for t in cols}):
        selected = [t for t in cols if degree(t) == e]
        block = [[entries.get((c, u), 0) for u in selected] for c in rows]
        blocks[e] = rank(block)
    total = rank(mat)
    assert total == sum(blocks.values())
    return {"rank": total, "grade_ranks": blocks,
            "rows": len(rows), "columns": len(cols)}


def multiply(q, ell):
    out = defaultdict(Fraction)
    for t, a in q.items():
        for u, b in ell.items():
            out[t, u] += a*b
    return dict(out)


def main():
    results = {"status": "PASS", "pure_powers": []}
    chains = [(1, 2), (1, 2, 3), (1, 2, 4), (1, 2, 4, 5),
              (1, 2, 3, 5, 7), (1, 2, 4, 8), (1, 2, 4, 8, 9),
              (1, 2, 3, 5, 10, 15)]
    for chain in chains:
        trees = {1: "x"}
        for e in chain[1:]:
            a, b = next((a, b) for a in trees for b in trees if a+b == e)
            trees[e] = (trees[a], trees[b])
        result = hankel({trees[chain[-1]]: 1})
        assert result["rank"] == len(chain)
        result["chain"] = chain
        results["pure_powers"].append(result)
    q = {(x, x): 1 for x in ("x", "y", "z", "w")}
    result = hankel(q)
    assert result["grade_ranks"] == {1: 4, 2: 1}
    results["nondegenerate_quadratic"] = result
    # (x+y+z)(x²+y²+z²−xy−yz−zx) has E=3 and slice rank 1.
    q = {("x", "x"): 1, ("y", "y"): 1, ("z", "z"): 1,
         ("x", "y"): -1, ("y", "z"): -1, ("z", "x"): -1}
    result = hankel(multiply(q, {x: 1 for x in ("x", "y", "z")}))
    assert result["grade_ranks"] == {1: 3, 2: 1, 3: 1}
    results["reducible_essential_ternary_cubic"] = result
    # x²z+y³ is irreducible over C, so E=3 and slice rank exactly 2.
    f = {(("x", "x"), "z"): 1, (("y", "y"), "y"): 1}
    result = hankel(f)
    assert result["grade_ranks"] == {1: 3, 2: 2, 3: 1}
    results["irreducible_ternary_cubic"] = result
    out = Path(__file__).resolve().parents[1]/"results/audit4_tree_hankel.json"
    out.write_text(json.dumps(results, indent=2)+"\n")
    print(json.dumps({"status": results["status"], "output": str(out)}, indent=2))


if __name__ == "__main__":
    main()
