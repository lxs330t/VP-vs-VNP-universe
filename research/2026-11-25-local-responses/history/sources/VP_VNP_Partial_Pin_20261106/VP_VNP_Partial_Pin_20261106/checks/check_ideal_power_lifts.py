"""Exact finite checks for the I-adic lift and cross-cut correction counterexample.

No floating-point tests and no random guesses are used. The universal statements
are proved in defect_results_zh.md; this program checks signs, projections,
ideal-power witnesses, and normalization on K_{3,3}, n=2.
"""
from itertools import combinations, product
from math import comb
from pathlib import Path
import json

N = 2
LEFT = tuple(range(3))
RIGHT = tuple(range(3, 6))
VERTICES = LEFT + RIGHT
EDGES = tuple((u, v) for u in LEFT for v in RIGHT)
K = len(EDGES)
INC = {v: [(i, 0 if u == v else 1) for i, (u, w) in enumerate(EDGES)
           if u == v or w == v] for v in VERTICES}
MATS = tuple(tuple(((-2, -1, 1, 2, 3)[(7 * i + 3 * a + b) % 5])
                   for b in range(N)) for i in range(K) for a in range(N))
MATS = tuple(tuple(MATS[2 * i + a] for a in range(N)) for i in range(K))


def coefficient(b, q):
    return sum((-1) ** j * comb(b, j) for j in range(min(b, q) + 1))


def eval_partial_projection(vertices):
    """Direct label-restriction sum computing P_vertices U."""
    ans = 0
    for labels in product(range(N), repeat=len(vertices)):
        assignment = dict(zip(vertices, labels))
        term = 1
        for i, (u, v) in enumerate(EDGES):
            rows = [assignment[u]] if u in assignment else range(N)
            cols = [assignment[v]] if v in assignment else range(N)
            term *= sum(MATS[i][a][b] for a in rows for b in cols)
        ans += term
    return ans


def lifted_evaluation(r):
    q = 2 * r - 2
    ans = 0
    for j in range(q + 1):
        c = (-1) ** (q - j) * comb(len(VERTICES) - j - 1, q - j)
        for subset in combinations(VERTICES, j):
            ans += c * eval_partial_projection(subset)
    return ans


def ideal_power_witness(bad, choices, r):
    """Choose r edge-disjoint bad quadratic divisors on one bipartition side."""
    bad_left = [v for v in LEFT if v in bad]
    bad_right = [v for v in RIGHT if v in bad]
    side = bad_left if len(bad_left) >= len(bad_right) else bad_right
    assert len(side) >= r
    used = set()
    witness = []
    for v in side[:r]:
        pair = next((p, z) for p, z in combinations(INC[v], 2)
                    if choices[p[0]][p[1]] != choices[z[0]][z[1]])
        edge_pair = (pair[0][0], pair[1][0])
        assert not used.intersection(edge_pair)
        used.update(edge_pair)
        witness.append((v, edge_pair))
    assert len(used) == 2 * r
    return witness


def main():
    counts = [0] * (len(VERTICES) + 1)
    coefficient_values = {r: 0 for r in (1, 2, 3)}
    witnessed = {r: 0 for r in (1, 2, 3)}
    for choices in product(tuple(product(range(N), repeat=2)), repeat=K):
        bad = [v for v in VERTICES
               if len({choices[i][endpoint] for i, endpoint in INC[v]}) > 1]
        b = len(bad)
        counts[b] += 1
        value = 1
        for i, (a, z) in enumerate(choices):
            value *= MATS[i][a][z]
        for r in (1, 2, 3):
            q = 2 * r - 2
            c = coefficient(b, q)
            expected = 1 if b == 0 else (comb(b - 1, q) if b > q else 0)
            assert c == expected
            coefficient_values[r] += c * value
            if b > q:
                ideal_power_witness(bad, choices, r)
                witnessed[r] += 1

    assert counts == [comb(6, b) * 2 ** (6 - b) * 6 ** b for b in range(7)]
    evaluated = {r: lifted_evaluation(r) for r in (1, 2, 3)}
    assert coefficient_values == evaluated
    exact_target = eval_partial_projection(VERTICES)

    # The correction rank proof uses this concrete coefficient submatrix.
    import sympy as sp
    ranks = {}
    for n in (2, 3):
        for t in (1, 2, 3):
            dimension = n ** t
            block = sp.ones(dimension) - sp.eye(dimension)
            rank = block.rank()
            assert rank == dimension
            ranks[f"n={n},t={t}"] = rank

    results = {
        "graph": "K_3,3", "n": N, "k": K,
        "all_incidence_assignments_checked": sum(counts),
        "count_by_bad_vertices": counts,
        "exact_target_evaluation": exact_target,
        "lift_evaluation_from_coefficient_enumeration": coefficient_values,
        "lift_evaluation_from_partial_projection_circuits": evaluated,
        "ideal_power_witnesses_checked": witnessed,
        "all_bad_coefficient": {r: comb(5, 2*r-2) for r in (1, 2, 3)},
        "correction_submatrix_ranks": ranks,
        "status": "all exact checks passed"
    }
    out = Path(__file__).with_name("check_ideal_power_lifts_results.json")
    out.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
