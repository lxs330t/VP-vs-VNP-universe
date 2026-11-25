#!/usr/bin/env python3
"""Exact finite checks for Round 7 representation branch. Standard library only.

The general theorems are proved in agents/representation.md; these checks are
independent finite calibrations, not substitutes for those proofs.
"""
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import json


def subsets(n, k):
    return [sum(1 << i for i in t) for t in combinations(range(n), k)]


def basis(n):
    return [(i, j) for k in range(n + 1)
            for i in subsets(n, k) for j in subsets(n, k)]


def shuffle_sign(i, k):
    inversions = sum(1 for a in range(i.bit_length()) if (i >> a) & 1
                     for b in range(k.bit_length()) if (k >> b) & 1 and a > b)
    return -1 if inversions % 2 else 1


def multiply(a, b, determinant):
    i, j = a
    k, l = b
    if i & k or j & l:
        return 0, None
    sign = shuffle_sign(i, k) * shuffle_sign(j, l) if determinant else 1
    return sign, (i | k, j | l)


def sign_perm(p):
    return -1 if sum(p[i] > p[j] for i in range(len(p))
                     for j in range(i + 1, len(p))) % 2 else 1


def coefficient(p):
    n = len(p)
    cyclic = all((p[i] - i) % n == (p[0] - 0) % n for i in range(n))
    return int(cyclic) + 2 * sign_perm(p)


def square_coefficients(a, determinant):
    n = len(a)
    out = {}
    for i in range(n):
        for j in range(n):
            for k in range(n):
                for l in range(n):
                    s, b = multiply((1 << i, 1 << j),
                                    (1 << k, 1 << l), determinant)
                    if s:
                        out[b] = out.get(b, 0) + s * a[i][j] * a[k][l]
    return out


def is_permanental_zero(a):
    n = len(a)
    return all(a[i][j] * a[k][l] + a[i][l] * a[k][j] == 0
               for i, k in combinations(range(n), 2)
               for j, l in combinations(range(n), 2))


def classified_permanental_zero(a):
    n = len(a)
    rows = {i for i in range(n) for j in range(n) if a[i][j]}
    cols = {j for i in range(n) for j in range(n) if a[i][j]}
    if len(rows) <= 1 or len(cols) <= 1:
        return True
    if len(rows) == len(cols) == 2:
        i, k = sorted(rows)
        j, l = sorted(cols)
        return a[i][j] * a[k][l] + a[i][l] * a[k][j] == 0
    return False


def completion_rank_check(n):
    tested = 0
    witnesses = {}
    for shift in range(n):
        cyc = [(i + shift) % n for i in range(n)]
        for i, k in combinations(range(n), 2):
            j, l = cyc[i], cyc[k]
            remaining_rows = [r for r in range(n) if r not in (i, k)]
            remaining_cols = [c for c in range(n) if c not in (j, l)]
            first = None
            det_witness = None
            for vals in permutations(remaining_cols):
                p = [None] * n
                p[i], p[k] = j, l
                for row, col in zip(remaining_rows, vals):
                    p[row] = col
                q = p[:]
                q[i], q[k] = l, j
                v = (coefficient(p), coefficient(q))
                if first is None:
                    first = v
                elif first[0] * v[1] - first[1] * v[0]:
                    det_witness = first[0] * v[1] - first[1] * v[0]
                    break
            assert det_witness is not None, (n, shift, i, k)
            witnesses[str(det_witness)] = witnesses.get(str(det_witness), 0) + 1
            tested += 1
    return {"cyclic_edge_pairs_checked": tested,
            "nonzero_completion_minor_counts": witnesses}


def main():
    results = {"arithmetic": "exact Python integers; no numerical ranks"}
    sizes = []
    for n in range(2, 8):
        b = basis(n)
        assert len(b) == comb(2 * n, n)
        for k in range(n + 1):
            assert sum(i.bit_count() == k for i, j in b) == comb(n, k)**2
            for i, j in (v for v in b if v[0].bit_count() == k):
                forward_count = sum(not (i & (1 << r)) and not (j & (1 << c))
                                    for r in range(n) for c in range(n))
                backward_count = sum(bool(i & (1 << r)) and bool(j & (1 << c))
                                     for r in range(n) for c in range(n))
                assert forward_count == (n - k)**2
                assert backward_count == k**2
            if k < n:
                for row in range(n):
                    for col in range(n):
                        rank = sum(not (i & (1 << row)) and not (j & (1 << col))
                                   for i, j in b if i.bit_count() == k)
                        assert rank == comb(n - 1, k)**2
        sizes.append({"n": n, "Hilbert": [comb(n, k)**2 for k in range(n + 1)],
                      "total": len(b)})
    results["canonical_operator_profiles"] = sizes

    assoc_checks = 0
    for n in (2, 3):
        b = basis(n)
        for determinant in (False, True):
            for a, c, d in product(b, repeat=3):
                s1, v1 = multiply(a, c, determinant)
                if s1:
                    s2, v2 = multiply(v1, d, determinant)
                    lhs = (s1 * s2, v2) if s2 else (0, None)
                else:
                    lhs = (0, None)
                t1, w1 = multiply(c, d, determinant)
                if t1:
                    t2, w2 = multiply(a, w1, determinant)
                    rhs = (t1 * t2, w2) if t2 else (0, None)
                else:
                    rhs = (0, None)
                assert lhs == rhs
                assoc_checks += 1
    results["associativity_triples_checked"] = assoc_checks

    square_checks = 0
    for n in range(2, 7):
        for seed in range(5):
            a = [[((i + 2) * (j + 3) + seed * (i - j + 2)) % 7 - 3
                  for j in range(n)] for i in range(n)]
            for determinant in (False, True):
                out = square_coefficients(a, determinant)
                for i, k in combinations(range(n), 2):
                    for j, l in combinations(range(n), 2):
                        expected = 2 * (a[i][j] * a[k][l]
                                        + (-1 if determinant else 1)
                                        * a[i][l] * a[k][j])
                        assert out[((1 << i) | (1 << k),
                                    (1 << j) | (1 << l))] == expected
                square_checks += 1
    results["square_operator_formula_checks"] = square_checks

    exhaustive = []
    for n in (2, 3):
        zero_count = 0
        matrices = 0
        for entries in product((-1, 0, 1), repeat=n*n):
            a = [entries[i*n:(i+1)*n] for i in range(n)]
            actual = is_permanental_zero(a)
            assert actual == classified_permanental_zero(a)
            zero_count += actual
            matrices += 1
        exhaustive.append({"n": n, "matrices": matrices,
                           "permanental_zero_matrices": zero_count})
    results["square_zero_cone_support_classification"] = exhaustive

    results["full_support_easy_control_completion_ranks"] = {
        str(n): completion_rank_check(n) for n in range(4, 9)}
    # Verify full output support for the first feasible examples.
    results["full_support_coefficient_values"] = {}
    for n in range(4, 8):
        values = {coefficient(p) for p in permutations(range(n))}
        assert 0 not in values
        results["full_support_coefficient_values"][str(n)] = sorted(values)

    # Diagonal sign rescaling on a 2x3 rectangle cannot turn all determinants
    # into permanents. This finite check supplements the scalar-ratio proof.
    admissible = []
    for v in product((-1, 1), repeat=6):
        if all(v[j] * v[3+l] == -v[l] * v[3+j]
               for j, l in combinations(range(3), 2)):
            admissible.append(v)
    assert not admissible
    results["diagonal_sign_rescaling_2x3_solutions"] = 0
    results["status"] = "all checks passed"
    out = Path(__file__).with_name("representation_exact_results.json")
    out.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
