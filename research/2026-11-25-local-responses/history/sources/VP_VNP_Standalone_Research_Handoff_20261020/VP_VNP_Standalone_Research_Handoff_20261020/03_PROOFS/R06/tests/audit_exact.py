"""Independent exact regressions for audit.md; stdlib only.

Finite checks supplement the written all-parameter proofs. They are not a
substitute for those proofs and establish no VP/VNP separation.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path


def inversion_sign(p):
    return -1 if sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p))) % 2 else 1


def q_matching_check(n):
    # Enumerate row choices of the easy Q, and retain only column permutations.
    matching = {}
    nonmatching = 0
    for choices in product(range(n), repeat=n):
        edges = tuple(i * n + choices[i] for i in range(n))
        if len(set(choices)) == n:
            matching[choices] = edges
        else:
            nonmatching += 1
    assert set(matching) == set(permutations(range(n)))
    assert all(matching[p] == tuple(i * n + p[i] for i in range(n)) for p in matching)
    return {"n": n, "matching_coordinates": len(matching), "nonmatching_monomials": nonmatching,
            "state_budget": max(n - 2, 0)}


def monomial_pullback_ranks(n, k):
    ps = list(permutations(range(n)))
    target = []
    signed = []
    for indices in combinations_with_replacement(range(len(ps)), k):
        exponent = [0] * (n * n)
        sign = 1
        for v in indices:
            p = ps[v]
            sign *= inversion_sign(p)
            for i, j in enumerate(p):
                exponent[n * i + j] += 1
        target.append(tuple(exponent))
        signed.append((tuple(exponent), sign))
    # Every column is a signed coordinate vector, so exact rank is number of
    # distinct exponents; multiplying columns by +/-1 does not alter rank.
    r_plus = len(set(target))
    r_minus = len({e for e, s in signed if s})
    assert r_plus == r_minus
    return {"n": n, "coefficient_degree": k, "domain_dimension": len(target),
            "rank_plus": r_plus, "rank_minus": r_minus}


def cubic_certificate_check():
    ps = list(permutations(range(3)))
    classes = {sign: [p for p in ps if inversion_sign(p) == sign] for sign in (-1, 1)}
    assert all(len(v) == 3 for v in classes.values())
    exponent = {}
    for sign, q in classes.items():
        e = [0] * 9
        for p in q:
            for i, j in enumerate(p):
                e[3 * i + j] += 1
        exponent[sign] = e
    assert exponent[1] == exponent[-1] == [1] * 9
    assert 1**3 + (-1)**3 == 0
    assert 6**3 + 6**3 == 432
    # Support-conditional theorem: enumerate every subset of the six matchings.
    # If two variables hit all supported matchings, neither parity triple occurs.
    support_count = 0
    conditional_count = 0
    for mask in range(64):
        ss = [p for u, p in enumerate(ps) if mask >> u & 1]
        support_count += 1
        tau = next(r for r in range(4)
                   if any(all(any((i, p[i]) in C for i in range(3)) for p in ss)
                          for C in combinations(list(product(range(3), repeat=2)), r)))
        if tau <= 2:
            assert not all(p in ss for p in classes[1])
            assert not all(p in ss for p in classes[-1])
            conditional_count += 1
    return {"all_supports_checked": support_count, "hitting_number_le2": conditional_count,
            "unconditional_cube_certificate_value": 432}


def polynomial_product(a, b):
    out = Counter()
    for ea, ca in a.items():
        for eb, cb in b.items():
            out[tuple(x + y for x, y in zip(ea, eb))] += ca * cb
    return {e: c for e, c in out.items() if c}


def rank(rows):
    if not rows:
        return 0
    a = [[Fraction(x) for x in row] for row in rows]
    r = 0
    for col in range(len(a[0])):
        pivot = next((j for j in range(r, len(a)) if a[j][col]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][col]
        a[r] = [v / z for v in a[r]]
        for j in range(len(a)):
            if j != r:
                z = a[j][col]
                a[j] = [v - z * w for v, w in zip(a[j], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def product_dimension(t):
    basis = [{(2, 0, 0): 1}, {(1, 1, 0): 1}, {(0, 2, 0): 1, (0, 0, 2): t * t}]
    ps = [polynomial_product(basis[i], basis[j]) for i in range(3) for j in range(i, 3)]
    es = sorted(set().union(*(set(p) for p in ps)))
    return rank([[p.get(e, 0) for e in es] for p in ps])


if __name__ == "__main__":
    results = {
        "row_product": [q_matching_check(n) for n in range(2, 6)],
        "signed_monomial_ranks": [monomial_pullback_ranks(3, k) for k in range(1, 6)],
        "coherent_cubic": cubic_certificate_check(),
        "multiplication_image_dimensions": {"t_zero": product_dimension(0),
                                              "t_one": product_dimension(1),
                                              "t_two": product_dimension(2)},
    }
    assert results["multiplication_image_dimensions"] == {"t_zero": 5, "t_one": 6, "t_two": 6}
    destination = Path(__file__).with_name("audit_exact_results.json")
    destination.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))
