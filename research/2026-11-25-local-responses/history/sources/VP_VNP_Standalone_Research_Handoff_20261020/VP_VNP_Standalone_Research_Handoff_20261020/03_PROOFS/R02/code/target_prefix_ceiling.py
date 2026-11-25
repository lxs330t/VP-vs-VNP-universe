"""Exact checks for the uncosted prefix-ideal hierarchy's saturation.

The proof is in agents/target_scaled.md.  These are finite calibration checks,
not a claim that the permanent has a polynomial-size arithmetic circuit.
"""

from collections import Counter
from itertools import permutations
import json
from pathlib import Path


def ceil_log2(n):
    return (n - 1).bit_length()


def prefix_power(d, m, s):
    numerator = d - (1 << (m - s))
    if numerator <= 0:
        return 0
    denominator = (1 << s) - 1
    return (numerator + denominator - 1) // denominator


def permanent_flags(n):
    r = n * (n - 1) // 2 + 1
    h = ceil_log2(n)
    m = r - 1 + h
    powers = [prefix_power(n, m, s) for s in range(1, m + 1)]
    assert all(x == 0 for x in powers[:r - 1])
    assert all(x in (0, 1) for x in powers[r - 1:])
    return {"n": n, "variables": n * n, "generators": r,
            "budget": m, "nonzero_prefixes": sum(bool(x) for x in powers),
            "max_power": max(powers)}


def rank_mod(matrix, prime=1000003):
    a = [[x % prime for x in row] for row in matrix]
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inverse = pow(a[r][c], -1, prime)
        a[r] = [x * inverse % prime for x in a[r]]
        for i in range(r + 1, len(a)):
            scale = a[i][c]
            if scale:
                a[i] = [(x - scale * y) % prime for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def sign_quadric_basis(n):
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    # Audit-agent improvement: fix sign_0=+1 and flip at most two others.
    flips = [()] + [(i,) for i in range(1, n)] + [
        (i, j) for i in range(1, n) for j in range(i + 1, n)]
    rows = []
    for flip in flips:
        signs = [-1 if i in flip else 1 for i in range(n)]
        rows.append([1] + [signs[i] * signs[j] for i, j in pairs])
    assert len(rows) == len(pairs) + 1
    assert rank_mod(rows) == len(rows)
    # Check explicit cofactor reconstruction: no exponential sign search.
    by_flip = dict(zip(flips, rows))
    recovered = {}
    for i in range(1, n):
        for j in range(i + 1, n):
            vector = [by_flip[(i, j)][k] - by_flip[(i,)][k] -
                      by_flip[(j,)][k] + by_flip[()][k]
                      for k in range(len(rows))]
            expected = [0] * len(rows)
            expected[1 + pairs.index((i, j))] = 4
            assert vector == expected
            recovered[(i, j)] = [x // 4 for x in vector]
    for i in range(1, n):
        vector = [(a - b) // 2 for a, b in zip(by_flip[()], by_flip[(i,)])]
        for j in range(1, n):
            if j != i:
                key = tuple(sorted((i, j)))
                vector = [a - b for a, b in zip(vector, recovered[key])]
        expected = [0] * len(rows)
        expected[1 + pairs.index((0, i))] = 1
        assert vector == expected
    return {"n": n, "rank_over_Q": len(rows), "number_of_split_quadrics": len(rows)}


def laplace_support(n):
    full = Counter(tuple(i * n + sigma[i] for i in range(n))
                   for sigma in permutations(range(n)))
    grouped = Counter()
    for j in range(n):
        for k in range(n):
            if j == k:
                continue
            remaining = [a for a in range(n) if a not in (j, k)]
            for sigma in permutations(remaining):
                monomial = (j, n + k) + tuple((i + 2) * n + sigma[i]
                                              for i in range(n - 2))
                grouped[monomial] += 1
    assert grouped == full
    assert all(x == 1 for x in grouped.values())
    return {"n": n, "checked_monomials": len(full)}


def universal_flags(variables, degree):
    generators = variables * (variables + 1) // 2
    m = generators - 1 + ceil_log2(degree)
    for s in range(1, m + 1):
        power = prefix_power(degree, m, s)
        if s < generators:
            assert power == 0
        else:
            assert 2 * power <= degree
    return m


def main():
    permanent = [permanent_flags(n) for n in range(2, 61)]
    laplace = [laplace_support(n) for n in range(2, 8)]
    for variables in range(1, 9):
        for degree in range(2, 65):
            universal_flags(variables, degree)
    result = {"status": "all exact assertions passed",
              "interpretation": "uncosted prefix hierarchy is polynomial-budget vacuous; no circuit upper bound follows",
              "permanent_flag_checks": permanent,
              "sign_quadric_basis_checks": [sign_quadric_basis(n) for n in range(2, 21)],
              "laplace_support_checks": laplace,
              "universal_flag_instances": 8 * 63}
    out = Path(__file__).resolve().parents[1] / "results" / "target_prefix_ceiling.json"
    out.write_text(json.dumps(result, indent=2))
    print(json.dumps({"status": result["status"],
                      "permanent_n_range": [2, 60],
                      "laplace_support_checks": laplace,
                      "universal_flag_instances": result["universal_flag_instances"]}, indent=2))


if __name__ == "__main__":
    main()
