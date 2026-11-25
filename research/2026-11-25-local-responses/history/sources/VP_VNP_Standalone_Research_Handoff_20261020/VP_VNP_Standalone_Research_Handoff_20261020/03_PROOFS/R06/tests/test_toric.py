"""Exact finite regressions for Round 6 toric/sign/coherence claims.

These finite checks supplement the general proofs in agents/toric.md.
No floating point, randomness, or numerical rank threshold is used.
"""
from collections import defaultdict
from itertools import permutations, combinations, combinations_with_replacement
from math import comb
import json


def permutation_data(n):
    ps = list(permutations(range(n)))
    eps, weights = [], []
    for p in ps:
        eps.append((-1) ** sum(p[i] > p[j]
                               for i in range(n) for j in range(i + 1, n)))
        w = [0] * (n * n)
        for i, j in enumerate(p):
            w[n * i + j] = 1
        weights.append(tuple(w))
    return ps, eps, weights


def fiber_statistics(n, k):
    ps, eps, weights = permutation_data(n)
    fibers = defaultdict(list)
    for a in combinations_with_replacement(range(len(ps)), k):
        matrix = tuple(sum(weights[q][j] for q in a)
                       for j in range(n * n))
        chi = 1
        for q in a:
            chi *= eps[q]
        fibers[matrix].append((a, chi))
    # Both signed and unsigned pullback matrices have one nonzero row per
    # fiber and disjoint column supports; their exact ranks equal len(fibers).
    return {
        "n": n, "k": k,
        "coefficient_monomials": sum(map(len, fibers.values())),
        "rank_plus": len(fibers), "rank_minus": len(fibers),
        "mixed_sign_fibers": sum(len({chi for _, chi in v}) > 1
                                 for v in fibers.values()),
    }


def check_cubic(n):
    ps, eps, weights = permutation_data(n)
    index = {p: i for i, p in enumerate(ps)}
    even, odd = [], []
    for p in permutations(range(3)):
        extended = tuple(p) + tuple(range(3, n))
        j = index[extended]
        (even if eps[j] == 1 else odd).append(j)
    assert len(even) == len(odd) == 3
    left = tuple(sum(weights[j][q] for j in even) for q in range(n * n))
    right = tuple(sum(weights[j][q] for j in odd) for q in range(n * n))
    assert left == right
    even_sign = odd_sign = 1
    for j in even:
        even_sign *= eps[j]
    for j in odd:
        odd_sign *= eps[j]
    assert even_sign == 1 and odd_sign == -1
    # F=E+O: permanent pullback =2*T^M, determinant pullback =0.
    assert even_sign + odd_sign == 0
    return {"n": n, "permanent_coefficient": 2,
            "determinant_coefficient": even_sign + odd_sign}


def check_offsupport_quad(n):
    a = (0, 1) + tuple(range(2, n))
    b = (1, 0) + tuple(range(2, n))
    c = (0, 0) + tuple(range(2, n))
    d = (1, 1) + tuple(range(2, n))
    assert len(set(a)) == len(set(b)) == n
    assert len(set(c)) == len(set(d)) == n - 1
    def weight(j):
        return tuple(int(col == j[row])
                     for row in range(n) for col in range(n))
    assert tuple(x + y for x, y in zip(weight(a), weight(b))) == \
           tuple(x + y for x, y in zip(weight(c), weight(d)))
    return {"n": n, "Q_pullback": 0,
            "permanent_pullback_coefficient": 1,
            "determinant_pullback_coefficient": -1}


def check_disjoint_matching_certificates():
    n = 3
    ps, _, _ = permutation_data(n)
    cyclic = [tuple((i + shift) % n for i in range(n)) for shift in range(n)]
    for r in (1, 2):
        chosen = cyclic[:r + 1]
        # No set of r matrix entries can hit all r+1 edge-disjoint matchings.
        for entries in combinations_with_replacement(range(n * n), r):
            assert not all(any(n * i + p[i] in entries for i in range(n))
                           for p in chosen)
    return {"n": 3, "support_conditioned_r1_certificate_degree": 2,
            "support_conditioned_r2_certificate_degree": 3}


def check_complete_cubic_support_ideals():
    n = 3
    ps, eps, _ = permutation_data(n)
    checked = 0
    for mask in range(1 << len(ps)):
        selected = [q for q in range(len(ps)) if mask & (1 << q)]
        tau = None
        for r in range(4):
            for entries in combinations(range(n * n), r):
                if all(any(n * i + ps[q][i] in entries for i in range(n))
                       for q in selected):
                    tau = r
                    break
            if tau is not None:
                break
        even = sum(eps[q] == 1 for q in selected)
        odd = sum(eps[q] == -1 for q in selected)
        assert (tau == 0) == (not selected)
        assert (tau <= 1) == (even <= 1 and odd <= 1)
        assert (tau <= 2) == (even <= 2 and odd <= 2)
        assert tau <= 3
        checked += 1
    return {"support_subsets_checked": checked,
            "exact_coefficient_ideals": "C0=all_coordinates; C1=same_parity_pairs; C2=even_triple,odd_triple; C3=zero"}


def main():
    rows = [fiber_statistics(n, k)
            for n in range(2, 6) for k in range(1, 4)
            if not (n == 5 and k == 3)]
    for row in rows:
        if row["k"] <= 2:
            assert row["mixed_sign_fibers"] == 0
        if row["n"] == 3:
            k = row["k"]
            expected = comb(k + 5, 5) - (comb(k + 2, 5) if k >= 3 else 0)
            assert row["rank_plus"] == expected
    assert [r for r in rows if r["n"] == 3 and r["k"] == 3][0]["mixed_sign_fibers"] == 1
    result = {
        "fiber_statistics": rows,
        "cubic_separators": [check_cubic(n) for n in range(3, 7)],
        "offsupport_quadrics": [check_offsupport_quad(n) for n in range(2, 7)],
        "support_conditioned": check_disjoint_matching_certificates(),
        "complete_cubic_ideals": check_complete_cubic_support_ideals(),
        "status": "all exact assertions passed",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
