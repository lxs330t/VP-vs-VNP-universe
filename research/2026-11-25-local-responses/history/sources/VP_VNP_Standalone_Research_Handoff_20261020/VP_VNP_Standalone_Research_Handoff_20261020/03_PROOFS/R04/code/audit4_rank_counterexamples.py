"""Exact regressions for explicitly scoped rank/cut counterexamples.

All arithmetic is integral/rational; these checks illustrate general proofs in
agents/audit4.md and do not replace them.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import comb, factorial
from pathlib import Path
import json


def rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    h, w, r = len(a), len(a[0]), 0
    for j in range(w):
        pivot = next((i for i in range(r, h) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        v = a[r][j]
        a[r] = [x/v for x in a[r]]
        for i in range(h):
            if i != r and a[i][j]:
                v = a[i][j]
                a[i] = [x-v*y for x, y in zip(a[i], a[r])]
        r += 1
        if r == h:
            break
    return r


def weak_compositions(d, n):
    if n == 1:
        yield (d,)
        return
    for j in range(d+1):
        for tail in weak_compositions(d-j, n-1):
            yield (j,) + tail


def verify_product_cut(r):
    subsets = list(product((0, 1), repeat=r))
    mat = [[int(all(u+v == 1 for u, v in zip(s, t)))
            for t in subsets] for s in subsets]
    got = rank(mat)
    assert got == 2**r
    return {"r": r, "HMC_upper": max(0, r-1),
            "coefficient_rank": got}


def verify_reused_bilinear_power(r, d):
    alphas = list(weak_compositions(d, r))
    values = [factorial(d)//int_product(factorial(x) for x in a)
              for a in alphas]
    mat = [[values[i] if i == j else 0 for j in range(len(alphas))]
           for i in range(len(alphas))]
    got = rank(mat)
    assert got == comb(r+d-1, d)
    return {"r": r, "power": d, "degree": 2*d,
            "prefix_products": r, "rank": got,
            "diagonal_nonzero": all(values)}


def int_product(xs):
    a = 1
    for x in xs:
        a *= x
    return a


def verify_monomial_hankel(r):
    # Row and column monomials are squarefree; entry coefficient of x^(s+t).
    subsets = list(product((0, 1), repeat=r))
    mat = [[int(all(u+v == 1 for u, v in zip(s, t)))
            for t in subsets] for s in subsets]
    got = rank(mat)
    assert got == 2**r
    return {"r": r, "ordinary_commutative_Hankel_rank": got,
            "HMC_upper": max(0, r-1)}


def verify_symmetric_word_lift(r, k):
    # Select one ordered prefix per k-subset and one ordered suffix per
    # (r-k)-subset.  Full symmetrization has coefficient 1/r! on each word.
    subsets = [a for a in product((0, 1), repeat=r) if sum(a) == k]
    suffixes = [a for a in product((0, 1), repeat=r) if sum(a) == r-k]
    mat = [[Fraction(int(all(u+v == 1 for u, v in zip(s, t))), factorial(r))
            for t in suffixes] for s in subsets]
    got = rank(mat)
    assert got == comb(r, k)
    return {"variables": r, "cut": k,
            "chosen_lift_Hankel_rank_lower": got,
            "HMC_of_commutative_target_upper": max(0, r-1)}


def verify_extremal_optimization(w):
    opts = [(c+2)*2**h for c in range(w+1)
            for h in range(w//2+1) if c+2*h <= w]
    expected = 2**(w//2+1) if w % 2 == 0 else 3*2**(w//2)
    assert max(opts) == expected
    return {"w": w, "maximum": expected}


def main():
    result = {
        "status": "PASS",
        "product_cut": [verify_product_cut(r) for r in range(1, 7)],
        "reused_bilinear_power": [verify_reused_bilinear_power(r, d)
            for r, d in [(1, 1), (2, 4), (3, 3), (4, 4), (5, 3)]],
        "ordinary_Hankel": [verify_monomial_hankel(r) for r in range(1, 7)],
        "chosen_nonassociative_lift": [verify_symmetric_word_lift(r, r//2)
            for r in range(2, 8)],
        "essential_degree_optimization": [verify_extremal_optimization(w)
            for w in range(31)],
        "note": "Exact finite regressions; general proofs in agents/audit4.md."
    }
    out = Path(__file__).resolve().parents[1]/"results/audit4_rank_counterexamples.json"
    out.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"status": result["status"], "output": str(out)}, indent=2))


if __name__ == "__main__":
    main()
