"""Finite exact-arithmetic checks; not a proof of an asymptotic lower bound."""
from collections import defaultdict
from itertools import combinations, permutations, product
from pathlib import Path
import json
import math
import random
import sympy as sp


def subsets(k):
    return [frozenset(c) for j in range(k + 1) for c in combinations(range(k), j)]


def block_ranks(poly, k):
    poly = {w: c for w, c in poly.items() if c != 0}
    out = {}
    for S in subsets(k):
        j = len(S)
        data = {(w[:j], w[j:]): c for w, c in poly.items()
                if frozenset(x[0] for x in w[:j]) == S}
        if not data:
            out[S] = 0
            continue
        rows = sorted({a for a, _ in data})
        cols = sorted({b for _, b in data})
        ri, ci = {a: i for i, a in enumerate(rows)}, {b: i for i, b in enumerate(cols)}
        M = sp.MutableSparseMatrix(len(rows), len(cols), {})
        for (a, b), c in data.items():
            M[ri[a], ci[b]] = c
        out[S] = int(M.rank())
    return out


def check_centering():
    result = []
    aa = (-1 + sp.I / sp.sqrt(3)) / 2
    bb = (-1 - sp.I / sp.sqrt(3)) / 2
    assert sp.simplify(aa + bb + 1) == 0
    assert sp.simplify(aa**3 + bb**3) == 0
    for n in (2, 3, 4):
        N = n + 2
        Q = sp.eye(N) - sp.ones(N) / N
        Lam = sp.eye(n).row_join(aa * sp.ones(n, 1)).row_join(bb * sp.ones(n, 1))
        assert all(sp.simplify(x) == 0 for x in Lam * Q - Lam)
        U = Lam * Q
        for i, j, k in product(range(n), repeat=3):
            value = sum(U[i, a] * U[j, a] * U[k, a] for a in range(N))
            assert sp.simplify(value - int(i == j == k)) == 0
        result.append({"n": n, "source_labels": N, "all_cubic_coefficients": "exact"})
    return result


def check_local_gram():
    result = []
    for n in (3, 4, 5):
        Q = sp.eye(n) - sp.ones(n) / n
        B0 = sp.Matrix(n * n, n, lambda z, a: Q[z // n, a] * Q[z % n, a])
        B = B0 * Q
        assert B.T * B == (1 - sp.Rational(2, n)) * Q
        assert B.rank() == n - 1
        G3 = sp.Matrix(n, n, lambda a, b: Q[a, b]**3)
        assert G3.rank() == n
        assert sum(G3) == sp.Rational((n - 1) * (n - 2), n)
        for a, b, c in product(range(n), repeat=3):
            d = sum(Q[a, i] * Q[b, i] * Q[c, i] for i in range(n))
            formula = (int(a == b == c) - sp.Rational(int(a == b) + int(a == c) + int(b == c), n)
                       + sp.Rational(2, n * n))
            assert d == formula and d != 0
        result.append({"n": n, "flattening_rank": n - 1, "orbit_vector_rank": n})
    return result


def check_legal_path():
    edges = ((0, 1), (1, 2), (2, 3))
    n, k, v = 2, 3, 4
    SS, pp = subsets(k), list(permutations(range(k)))
    def boundary(S):
        return sum(any(i in S and u in e for i, e in enumerate(edges))
                   and any(i not in S and u in e for i, e in enumerate(edges)) for u in range(v))
    poly, counts = defaultdict(int), defaultdict(int)
    for index, phi in enumerate(product(range(n), repeat=v)):
        letters = tuple((i, phi[u], phi[w]) for i, (u, w) in enumerate(edges))
        pi, sigma = pp[index % len(pp)], pp[(index + 1) % len(pp)]
        c = 2 if index % 2 else -1
        poly[tuple(letters[i] for i in pi)] += c
        poly[tuple(letters[i] for i in sigma)] += 1 - c
        for j in range(k + 1):
            counts[frozenset(pi[:j])] += 1
    ranks = block_ranks(poly, k)
    for S in SS:
        assert counts[S] <= ranks[S] * n**(v - boundary(S))
    pathcost = min(sum(n**boundary(frozenset(pi[:j])) for j in range(k + 1)) for pi in pp)
    assert sum(ranks.values()) >= pathcost
    fixed = {}
    for phi in product(range(n), repeat=v):
        fixed[tuple((i, phi[u], phi[w]) for i, (u, w) in enumerate(edges))] = 1
    fixed_rank = sum(block_ranks(fixed, k).values())
    assert fixed_rank == pathcost
    weights = {S: 1 + sum(i + 1 for i in S) % 5 for S in SS}
    weighted_min = min(sum(weights[frozenset(pi[:j])] * n**boundary(frozenset(pi[:j]))
                           for j in range(k + 1)) for pi in pp)
    assert sum(weights[S] * ranks[S] for S in SS) >= weighted_min
    return {"graph": "three-edge path", "n": n, "mixed_legal_rank": sum(ranks.values()),
            "optimal_path_cost": pathcost, "fixed_order_rank": fixed_rank,
            "all_flow_capacity_checks": "passed", "weighted_check": "passed"}


def check_pair_and_swap():
    m, n, k = 2, 2, 4
    pair = defaultdict(int)
    sym = defaultdict(lambda: sp.Rational(0))
    for aa in product(range(n), repeat=m):
        letters = tuple((g, aa[g // 2]) for g in range(k))
        pair[letters] += 1
        for pi in permutations(range(k)):
            sym[tuple(letters[g] for g in pi)] += sp.Rational(1, math.factorial(k))
    rp, rs = sum(block_ranks(pair, k).values()), sum(block_ranks(sym, k).values())
    assert rp == m * n + m + 1
    assert rs == (2 * (n + 1))**m
    N = 3
    re = sp.Matrix(N * N, N * N, lambda i, j: int(i // N == j % N and i % N == j // N))
    assert re.rank() == N * N
    return {"m": m, "n": n, "pair_rank": rp, "symmetric_rank": rs,
            "swap_old_middle_dimension": 1, "swap_new_middle_dimension": int(re.rank())}


def check_defect_flow_and_cube():
    k, rng = 4, random.Random(20261108)
    SS = subsets(k)
    rho = {S: (1 if len(S) in (0, k) else rng.randrange(1, 4)) for S in SS}
    B = {}
    for S in SS:
        for e in set(range(k)) - S:
            B[S, e] = sp.Matrix(rho[S | {e}], rho[S], lambda i, j: rng.randrange(-2, 3))
    empty, full = frozenset(), frozenset(range(k))
    u, c, h = {empty: sp.ones(1, 1)}, {empty: sp.ones(1, 1)}, {full: sp.ones(1, 1)}
    D = {}
    for S in SS[1:]:
        u[S] = sum((B[S - {e}, e] * u[S - {e}] for e in S), sp.zeros(rho[S], 1))
        m = max(S)
        c[S] = B[S - {m}, m] * c[S - {m}]
        for e in S:
            D[S, e] = B[S - {e}, e] * c[S - {e}] - c[S]
    for S in reversed(SS[:-1]):
        h[S] = sum((h[S | {e}] * B[S, e] for e in set(range(k)) - S), sp.zeros(1, rho[S]))
    rhs = sum((math.factorial(len(S) - 1) * h[S] *
               sum((D[S, e] for e in S), sp.zeros(rho[S], 1)) for S in SS[1:]), sp.zeros(1, 1))
    lhs = u[full] - math.factorial(k) * c[full]
    assert rhs == lhs
    def K(S, e, f):
        return B[S | {e}, f] * B[S, e] - B[S | {f}, e] * B[S, f]
    count = 0
    for S in SS:
        for e, f, g in permutations(sorted(set(range(k)) - S), 3):
            left = (B[S | {e, f}, g] * K(S, e, f) + K(S | {f}, e, g) * B[S, f]
                    + B[S | {f, g}, e] * K(S, f, g))
            right = (K(S | {e}, f, g) * B[S, e] + B[S | {e, g}, f] * K(S, e, g)
                     + K(S | {g}, e, f) * B[S, g])
            assert left == right
            count += 1
    return {"k": k, "total_state_dimension": sum(rho.values()), "defect_value": int(lhs[0]),
            "defect_flow": "exact", "cube_orientations_checked": count}


if __name__ == "__main__":
    result = {"status": "all finite exact checks passed",
              "scope": "formula and indexing checks, not an asymptotic lower-bound proof",
              "centering": check_centering(), "gram": check_local_gram(),
              "legal_path": check_legal_path(), "pair_and_swap": check_pair_and_swap(),
              "flow_and_cube": check_defect_flow_and_cube()}
    destination = Path(__file__).with_name("results.json")
    destination.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
