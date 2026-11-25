"""Polynomial-time extraction of periods on a supplied affine support.

Boolean polynomials are frozensets of square-free monomial bit masks, with
coefficient 1 in F_2. The exact-affine-hull hypothesis is semantic input: this
module does not compute it efficiently from arbitrary quadratic equations.
The optional executable check obtains hulls by enumeration only on small cases.
"""
from itertools import combinations
from random import Random
import json
from pathlib import Path


def evaluate(poly, x):
    return sum((x & monomial) == monomial for monomial in poly) & 1


def polar(poly, v, u):
    return evaluate(poly, v ^ u) ^ evaluate(poly, v) ^ evaluate(poly, u) ^ evaluate(poly, 0)


def basis(vectors):
    rows = {}
    for v in vectors:
        while v:
            bit = v.bit_length() - 1
            if bit in rows:
                v ^= rows[bit]
            else:
                rows[bit] = v
                break
    return [rows[i] for i in sorted(rows, reverse=True)]


def combine(vectors, coefficients):
    result = 0
    for i, v in enumerate(vectors):
        if (coefficients >> i) & 1:
            result ^= v
    return result


def span(vectors):
    return {combine(vectors, c) for c in range(1 << len(vectors))}


def nullspace(rows, n):
    """Basis of a homogeneous binary linear system; polynomial operations."""
    rows = basis(rows)
    pivots = [row.bit_length() - 1 for row in rows]
    # Each high pivot depends only on lower coordinates. Solve upwards.
    pairs = sorted(zip(pivots, rows))
    free = [j for j in range(n) if j not in set(pivots)]
    result = []
    for j in free:
        x = 1 << j
        for p, row in pairs:
            if (row & x).bit_count() & 1:
                x ^= 1 << p
        result.append(x)
    assert all(not ((r & x).bit_count() & 1) for r in rows for x in result)
    return result


def support_periods(polys, a, support_basis):
    """Return full-map periods on a+V, as vectors in the original space.

    If a+V=aff(Z(polys)) and the zero set is nonempty, these are precisely all
    translations of its solution set. If a+V merely contains the solutions,
    the returned directions still preserve them, but may miss some periods.
    The origin a need not itself be a satisfying assignment.
    """
    V = list(support_basis)
    if len(basis(V)) != len(V):
        raise ValueError("support_basis must be linearly independent")
    if any(any(m.bit_count() > 2 for m in p) for p in polys):
        raise ValueError("the theorem assumes Boolean degree at most two")
    radical_rows = []
    for q in polys:
        for u in V:
            radical_rows.append(sum(polar(q, v, u) << j for j, v in enumerate(V)))
    K = [combine(V, c) for c in nullspace(radical_rows, len(V))]
    constant_rows = [sum((evaluate(q, a ^ v) ^ evaluate(q, a)) << j
                         for j, v in enumerate(K)) for q in polys]
    T = [combine(K, c) for c in nullspace(constant_rows, len(K))]
    return basis(T)


def split_support(V, T):
    """Choose W with V=T direct-sum W."""
    current = list(T)
    W = []
    for v in V:
        if len(basis(current + [v])) > len(current):
            current.append(v)
            W.append(v)
    assert len(current) == len(V)
    return W


def verify():
    rng = Random(202611256)
    systems = quotient_checks = safe_outer_hull_checks = 0
    for n in range(1, 7):
        monomials = [0] + [1 << i for i in range(n)] + [
            (1 << i) | (1 << j) for i, j in combinations(range(n), 2)]
        for _ in range(65):
            polys = [frozenset(m for m in monomials if rng.randrange(5) == 0)
                     for _ in range(rng.randrange(1, 7))]
            S = {x for x in range(1 << n) if all(not evaluate(p, x) for p in polys)}
            if not S:
                continue
            a = min(S)
            V = basis(x ^ a for x in S)
            T = support_periods(polys, a, V)
            actual = {v for v in range(1 << n) if {x ^ v for x in S} == S}
            assert span(T) == actual
            systems += 1
            W = split_support(V, T)
            reduced = {w for w in span(W) if all(not evaluate(p, a ^ w) for p in polys)}
            rebuilt = {a ^ t ^ w for t in span(T) for w in reduced}
            assert rebuilt == S and len(S) == (1 << len(T)) * len(reduced)
            quotient_checks += 1
            # Full ambient space is always a sound outer hull; its computed
            # periods need not exhaust semantic solution-set symmetries.
            syntactic = support_periods(polys, 0, [1 << i for i in range(n)])
            assert span(syntactic) <= actual
            safe_outer_hull_checks += 1

    # A semantic symmetry absent from the raw vector-valued quadratic map.
    polys = [frozenset({1}), frozenset({3})]  # x_1, x_1*x_2
    assert support_periods(polys, 0, [1, 2]) == []
    assert span(support_periods(polys, 0, [2])) == {0, 2}
    report = {
        "seed": 202611256,
        "nonempty_systems": systems,
        "polynomial_linear_algebra_stabilizer_checks": systems,
        "quotient_and_witness_reconstruction_checks": quotient_checks,
        "safe_outer_hull_checks": safe_outer_hull_checks,
        "hidden_symmetry_example": "x1=0, x1*x2=0: full-map period 0, semantic period span(e2)",
        "status": "PASS",
        "scope": "The implementation uses linear algebra once a hull is supplied; test hulls are enumerated only for n<=6."
    }
    Path(__file__).with_name("affine_symmetry_results.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    verify()
