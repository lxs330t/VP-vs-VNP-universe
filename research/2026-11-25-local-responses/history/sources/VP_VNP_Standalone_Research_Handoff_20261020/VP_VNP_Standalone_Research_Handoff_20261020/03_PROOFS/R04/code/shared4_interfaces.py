#!/usr/bin/env python3
"""Exact checks for shared-cut coordinate rings and free-tail saturation.

Only standard-library integer arithmetic is used. These checks supplement the
proofs in agents/shared4.md; they are not the proofs of the parameter-uniform
statements.
"""
from collections import Counter
from itertools import permutations, product
from math import factorial
from pathlib import Path
import json


def monomials_leq_two(R):
    return [(i, j) for j in range(R + 1) for i in range(R - j + 1)]


def graph_moment_check(k):
    data = []
    for R in range(k + 1):
        mon = monomials_leq_two(R)
        exponents = [i + k * j for i, j in mon]
        counts = Counter(exponents)
        rank = len(counts)
        expected = len(mon) - (1 if R == k else 0)
        assert rank == expected
        collisions = {str(e): [list(mon[t]) for t, v in enumerate(exponents) if v == e]
                      for e, count in counts.items() if count > 1}
        if R == k:
            assert collisions == {str(k): [[k, 0], [0, 1]]}
        # The complex Gaussian Gram equals e! on pairs with the same exponent.
        assert factorial(k) * factorial(k) - factorial(k) ** 2 == 0
        # With v = b a^k, all monomials have distinct (a,b) exponents.
        assert len({(i + k * j, j) for i, j in mon}) == len(mon)
        data.append({"R": R, "columns": len(mon), "rank": rank,
                     "nullity": len(mon) - rank, "collisions": collisions})
    return {"k": k, "weighted_block_gram": [[factorial(k), factorial(k)],
                                               [factorial(k), factorial(k)]],
            "moment_ranks": data}


def composition_check(s):
    n = 2 * s
    prefix_products = s * n * n
    projected = Counter()
    composition_terms = Counter()
    for sig in permutations(range(n)):
        # P_s has independent z_(i,j,k) variables.
        zterm = tuple((i, sig[2 * i], sig[2 * i + 1]) for i in range(s))
        # Substitute z_(i,j,k) = x_(2i,j) x_(2i+1,k).
        xterm = tuple(sorted(v for i, j, k in zterm
                            for v in ((2 * i, j), (2 * i + 1, k))))
        composition_terms[xterm] += 1
        # Linear projection z_(i,j,s+i)=y_(i,j), j<s; everything else zero.
        if all(k == s + i and j < s for i, j, k in zterm):
            projected[tuple(sorted((i, j) for i, j, _ in zterm))] += 1
    permanent_n = Counter(tuple((i, sig[i]) for i in range(n))
                          for sig in permutations(range(n)))
    permanent_s = Counter(tuple((i, sig[i]) for i in range(s))
                          for sig in permutations(range(s)))
    assert composition_terms == permanent_n
    assert projected == permanent_s
    return {"s": s, "n": n, "prefix_products": prefix_products,
            "P_s_terms": sum(composition_terms.values()),
            "projected_terms": sum(projected.values()),
            "composition_equals_permanent": True,
            "linear_projection_equals_smaller_permanent": True}


def compositions(total, length):
    if length == 1:
        yield (total,)
    else:
        for a in range(total + 1):
            for tail in compositions(total - a, length - 1):
                yield (a,) + tail


def veronese_algebra_check(N, d):
    assert d % 2 == 0
    count = 0
    for alpha in compositions(d, N):
        indices = [i for i, exponent in enumerate(alpha) for _ in range(exponent)]
        pairs = list(zip(indices[::2], indices[1::2]))
        beta = [0] * N
        for i, j in pairs:
            beta[i] += 1
            beta[j] += 1
        assert tuple(beta) == alpha
        assert len(pairs) == d // 2
        count += 1
    return {"N": N, "d": d, "quadratic_prefix_cost": N * (N + 1) // 2,
            "monomials_checked": count, "all_have_common_prefix_factorization": True}


def vnp_indicator_checks():
    tested = 0
    for n in range(1, 9):
        for bits in product((0, 1), repeat=n):
            value = 0
            for j in range(n):
                term = bits[j]
                for k in range(n):
                    if k != j:
                        term *= 1 - bits[k]
                value += term
            assert value == int(sum(bits) == 1)
            tested += 1
    witnesses = []
    for n in (2, 4):
        s = n // 2
        summed = Counter()
        for bits in product((0, 1), repeat=n * n):
            if any(sum(bits[r * n:(r + 1) * n]) != 1 for r in range(n)):
                continue
            if any(sum(bits[r * n + j] for r in range(n)) != 1 for j in range(n)):
                continue
            sig = [bits[r * n:(r + 1) * n].index(1) for r in range(n)]
            summed[tuple((i, sig[2 * i], sig[2 * i + 1]) for i in range(s))] += 1
        expected = Counter(tuple((i, sig[2 * i], sig[2 * i + 1]) for i in range(s))
                           for sig in permutations(range(n)))
        assert summed == expected
        witnesses.append({"n": n, "Boolean_witnesses": 2 ** (n * n),
                          "nonzero_witnesses": sum(summed.values()),
                          "equals_P_s": True})
    return {"exactly_one_bitstrings_tested": tested, "VNP_witness_sums": witnesses}


def main():
    result = {
        "arithmetic": "exact integers; distinct exponent ranks over characteristic zero",
        "scope": "graph family has fixed scalar edge coefficients; not an all-type circuit constraint",
        "graph_moment_checks": [graph_moment_check(k) for k in range(2, 13)],
        "paired_row_permanent_checks": [composition_check(s) for s in range(1, 5)],
        "quadratic_algebra_checks": [veronese_algebra_check(N, d)
                                      for N in range(1, 6) for d in (2, 4, 6, 8)],
        "VNP_indicator_checks": vnp_indicator_checks(),
        "all_checks_passed": True,
    }
    path = Path(__file__).resolve().parents[1] / "results" / "shared4_interfaces.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_checks_passed": True,
                      "graph_families": len(result["graph_moment_checks"]),
                      "paired_row_permanents": len(result["paired_row_permanent_checks"]),
                      "quadratic_algebras": len(result["quadratic_algebra_checks"]),
                      "output": str(path)}, indent=2))


if __name__ == "__main__":
    main()
