"""Exact shared-power pullbacks, multiplicity directions and capacity tests.

Only Python's standard library is used. Ranks are computed in torus-weight
blocks modulo a prime; the theoretical rank claims in the report are proved
symbolically (or explicitly attributed to Raicu--Sam--Weyman--Yang 2026).
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb, factorial, gcd
from fractions import Fraction
from pathlib import Path
import json

PRIME = 1000003


def poly_add(p, q, scale=1):
    r = dict(p)
    for e, c in q.items():
        r[e] = r.get(e, 0) + scale * c
        if not r[e]:
            del r[e]
    return r


def poly_mul(p, q):
    r = defaultdict(int)
    for e, c in p.items():
        for f, d in q.items():
            r[tuple(a + b for a, b in zip(e, f))] += c * d
    return {e: c for e, c in r.items() if c}


def coefficient_polys(a, b):
    """Coefficients of (sum_(j=0)^b z_j x^(b-j)y^j)^a."""
    zero = (0,) * (b + 1)
    result = [{zero: 1}]
    linear = [{tuple(int(i == j) for i in range(b + 1)): 1}
              for j in range(b + 1)]
    for _ in range(a):
        nxt = [{} for _ in range(len(result) + b)]
        for i, p in enumerate(result):
            for j, q in enumerate(linear):
                nxt[i + j] = poly_add(nxt[i + j], poly_mul(p, q))
        result = nxt
    return result


def rank_mod(rows, prime=PRIME):
    basis = {}
    for row in rows:
        r = {i: c % prime for i, c in row.items() if c % prime}
        while r:
            pivot = min(r)
            if pivot not in basis:
                inv = pow(r[pivot], prime - 2, prime)
                basis[pivot] = {j: c * inv % prime for j, c in r.items()}
                break
            factor = r[pivot]
            for j, c in basis[pivot].items():
                v = (r.get(j, 0) - factor * c) % prime
                if v:
                    r[j] = v
                elif j in r:
                    del r[j]
    return len(basis)


def compositions(n, k, prefix=()):
    if k == 1:
        yield prefix + (n,)
        return
    for j in range(n + 1):
        yield from compositions(n - j, k - 1, prefix + (j,))


def pullback_ranks(a, b, D):
    coeff = coefficient_polys(a, b)
    d = a * b
    by_weight = defaultdict(list)
    for inds in combinations_with_replacement(range(d + 1), D):
        q = {(0,) * (b + 1): 1}
        for i in inds:
            q = poly_mul(q, coeff[i])
        by_weight[sum(inds)].append(q)
    blocks = []
    total = 0
    for weight in sorted(by_weight):
        rows = by_weight[weight]
        monomials = sorted({e for p in rows for e in p})
        indices = {e: i for i, e in enumerate(monomials)}
        mat = [{indices[e]: c for e, c in p.items()} for p in rows]
        rank = rank_mod(mat)
        total += rank
        blocks.append({"weight": weight, "source_dimension": len(rows),
                       "target_dimension": len(monomials), "rank_mod": rank})
    source = comb(d + D, D)
    target = comb(a * D + b, b)
    assert total == min(source, target)
    return {"a": a, "b": b, "D": D, "degree": d,
            "source_dimension": source, "target_dimension": target,
            "rank_mod_prime": total, "kernel_dimension": source - total,
            "prime": PRIME, "weight_blocks": blocks}


def fall(n, r):
    return factorial(n) // factorial(n - r) if 0 <= r <= n else 0


def binary_product(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i + j] += a * b
    return out


def binary_tv(f, g, r):
    n, m = len(f) - 1, len(g) - 1
    if r > min(n, m):
        return []
    out = [0] * (n + m - 2 * r + 1)
    for i, a in enumerate(f):
        if not a:
            continue
        for j, b in enumerate(g):
            if not b:
                continue
            target = i + j - r
            if not 0 <= target < len(out):
                continue
            factor = sum((-1) ** t * comb(r, t) * fall(n - i, r - t)
                         * fall(i, t) * fall(m - j, t) * fall(j, r - t)
                         for t in range(r + 1))
            out[target] += a * b * factor
    return out


def K(s, f):
    c1 = binary_product(f, binary_tv(f, f, 2 * s))
    c2 = binary_tv(f, binary_tv(f, f, 2 * s - 2), 2)
    return [(2 * s - 1) * b - s * (s + 1) ** 2 * a
            for a, b in zip(c1, c2)]


def binary_power(f, a):
    out = [1]
    for _ in range(a):
        out = binary_product(out, f)
    return out


def transvectant_factor(s, i):
    p = [0] * (2 * s + 1)
    p[s] = 1
    out = binary_tv(p, p, 2 * i)
    actual = out[2 * s - 2 * i]
    numerator = ((-1) ** i * factorial(s) ** 2 * factorial(2 * i)
                 * factorial(2 * s - i))
    denominator = factorial(i) * factorial(s - i) ** 2 * factorial(2 * s - 2 * i)
    assert numerator % denominator == 0
    expected = numerator // denominator
    assert actual == expected != 0
    assert sum(c != 0 for c in out) == 1
    return actual


def formal_tv(f, g, r):
    n, m = len(f) - 1, len(g) - 1
    out = [{} for _ in range(n + m - 2 * r + 1)]
    for i, p in enumerate(f):
        for j, q in enumerate(g):
            target = i + j - r
            if not 0 <= target < len(out):
                continue
            factor = sum((-1) ** t * comb(r, t) * fall(n - i, r - t)
                         * fall(i, t) * fall(m - j, t) * fall(j, r - t)
                         for t in range(r + 1))
            if factor:
                out[target] = poly_add(out[target], poly_mul(p, q), factor)
    return out


def metric_block(s):
    """U(2)-invariant Fischer Gram on the displayed two HW covariants.

    Raw coefficient coordinate c_i has Gaussian variance binom(2s,i).
    Thus ||c^alpha||²=alpha! product_i binom(2s,i)^alpha_i.
    """
    n = 2 * s
    c = [{tuple(int(i == j) for i in range(n + 1)): 1} for j in range(n + 1)]
    f1 = poly_mul(c[0], formal_tv(c, c, n)[0])
    B = formal_tv(c, c, n - 2)
    f2 = poly_add(poly_mul(c[0], B[2]), {}, 0)
    f2 = {e: 2 * n * (n - 1) * v for e, v in f2.items()}
    f2 = poly_add(f2, poly_mul(c[1], B[1]), -6 * (n - 1))
    f2 = poly_add(f2, poly_mul(c[2], B[0]), 24)

    def inner(p, q):
        out = 0
        for e, v in p.items():
            if e in q:
                weight = 1
                for i, a in enumerate(e):
                    weight *= factorial(a) * comb(n, i) ** a
                out += v * q[e] * weight
        return out

    H = [[inner(p, q) for q in (f1, f2)] for p in (f1, f2)]
    common = 0
    for row in H:
        for entry in row:
            common = gcd(common, abs(entry))
    G = [[v // common for v in row] for row in H]
    assert G[0][0] * G[1][1] - G[0][1] ** 2 > 0
    k = [-s * (s + 1) ** 2, 2 * s - 1]
    divisor = gcd(*k)
    k = [v // divisor for v in k]
    kh = [sum(k[i] * G[i][j] for i in range(2)) for j in range(2)]
    denominator = sum(k[j] * kh[j] for j in range(2))
    P = [[Fraction(k[i] * kh[j], denominator) for j in range(2)] for i in range(2)]
    for i in range(2):
        for j in range(2):
            assert sum(P[i][a] * P[a][j] for a in range(2)) == P[i][j]
            assert sum(G[i][a] * P[a][j] for a in range(2)) == sum(P[a][i] * G[a][j] for a in range(2))
    ratio = Fraction(s * (s + 1) ** 2, 2 * s - 1)
    for j in range(2):
        assert P[0][j] + ratio * P[1][j] == 0
    return {"s": s, "basis": ["[x^(2s)] C1", "[x^(2s)] C2"],
            "Gram_common_factor": str(common), "reduced_Gram": G,
            "kernel_coordinates": k,
            "projector": [[str(v) for v in row] for row in P],
            "actual_rank_on_displayed_pair": 1,
            "pair_is_entire_multiplicity_space": s // 3 + 1 == 2}


def multivariate_factor_pullback(N, s, D):
    """Actual beta map with L,M parameter labels kept identical on reuse."""
    z0 = (0,) * (2 * N)
    x0 = (0,) * N
    quadratic = defaultdict(dict)
    for i in range(N):
        for j in range(N):
            x = tuple(int(t == i) + int(t == j) for t in range(N))
            z = tuple(int(t == i) + int(t == N + j) for t in range(2 * N))
            quadratic[x] = poly_add(quadratic[x], {z: 1})
    power = {x0: {z0: 1}}
    for _ in range(s):
        nxt = defaultdict(dict)
        for x, p in power.items():
            for y, q in quadratic.items():
                t = tuple(a + b for a, b in zip(x, y))
                nxt[t] = poly_add(nxt[t], poly_mul(p, q))
        power = dict(nxt)
    physical = sorted(power)
    blocks = defaultdict(list)
    for inds in combinations_with_replacement(range(len(physical)), D):
        q = {z0: 1}
        for i in inds:
            q = poly_mul(q, power[physical[i]])
        weight = tuple(sum(physical[i][t] for i in inds) for t in range(N))
        blocks[weight].append(q)
    total = 0
    block_summary = []
    for weight in sorted(blocks):
        polynomials = blocks[weight]
        monomials = sorted({e for p in polynomials for e in p})
        index = {e: i for i, e in enumerate(monomials)}
        rows = [{index[e]: c for e, c in p.items()} for p in polynomials]
        rank = rank_mod(rows)
        total += rank
        block_summary.append({"weight": weight, "source": len(rows),
                              "rank_mod": rank})
    W_dimension = comb(N + 2 * s - 1, 2 * s)
    M = comb(N + s * D - 1, s * D)
    expected = comb(M + 1, 2)
    assert total == expected
    return {"N": N, "s": s, "D": D,
            "source_dimension": comb(W_dimension + D - 1, D),
            "symmetric_bidegree_target_dimension": expected,
            "rank_mod_prime": total, "prime": PRIME,
            "weight_blocks": block_summary}


def differential_operator_checks():
    out = []
    for a, b in ((2, 2), (3, 2), (2, 3), (2, 4), (4, 4)):
        d = a * b
        g = [(-1) ** j * (j + 1) for j in range(b + 1)]
        p = binary_power(g, a)
        matrix = [[((d + b) * j - b * (r + 1)) * p[r - j + 1]
                   if 0 <= r - j + 1 <= d else 0
                   for j in range(b + 1)] for r in range(d + b - 1)]
        rank = rank_mod([{j: v for j, v in enumerate(row) if v} for row in matrix])
        assert rank == b
        assert all(sum(row[j] * g[j] for j in range(b + 1)) == 0 for row in matrix)
        out.append({"a": a, "b": b, "matrix_shape": [d + b - 1, b + 1],
                    "power_locus_rank": rank, "kernel_checked_exactly": True})
    # The displayed cubic coefficient equations at a=b=2.
    n = 4
    c = [{tuple(int(i == j) for i in range(n + 1)): 1} for j in range(n + 1)]
    mat = [[{e: ((n + 2) * j - 2 * (r + 1)) * v for e, v in c[r - j + 1].items()}
            if 0 <= r - j + 1 <= n else {} for j in range(3)] for r in range(5)]
    minors = []
    from itertools import combinations, permutations
    for rows in combinations(range(5), 3):
        det = {}
        for perm in permutations(range(3)):
            sign = (-1) ** sum(perm[i] > perm[j] for i in range(3) for j in range(i + 1, 3))
            term = {(0,) * 5: 1}
            for i in range(3):
                term = poly_mul(term, mat[rows[i]][perm[i]])
            det = poly_add(det, term, sign)
        minors.append(det)
    indices = {e: i for i, e in enumerate(sorted({e for p in minors for e in p}))}
    rank = rank_mod([{indices[e]: v for e, v in p.items()} for p in minors])
    assert rank == 7
    fermat_minor = sum(v for e, v in minors[1].items() if not sum(e[1:4]))
    assert fermat_minor == -256
    out.append({"a": 2, "b": 2, "number_of_maximal_minors": 10,
                "span_dimension_mod_prime": rank,
                "Fermat_quartic_rows_0_1_3_minor": fermat_minor})
    return out


def main():
    factors = {}
    for s in range(1, 17):
        factors[str(s)] = [str(transvectant_factor(s, i)) for i in range(s + 1)]

    covariants = []
    for s in range(3, 13):
        for quadratic in ([1, 2, 3], [2, -3, 1], [0, 1, 0], [1, 0, 0]):
            assert all(c == 0 for c in K(s, binary_power(quadratic, s)))
        fermat = [1] + [0] * (2 * s - 1) + [1]
        val = K(s, fermat)
        expected = 6 * s * s * (s - 2) * factorial(2 * s) ** 2
        assert val == [expected * c for c in fermat]
        covariants.append({"s": s, "source_multiplicity": s // 3 + 1,
                           "actual_rank": 1, "kernel_multiplicity": s // 3,
                           "Fermat_scalar": str(expected)})

    extra_gate = []
    for k in range(3, 7):
        a = 2 ** (k - 2)
        s = 2 * a
        f = binary_power([1, 0, 0, 0, 1], a)
        value = K(s, f)
        nonzero = [(i, str(c)) for i, c in enumerate(value) if c]
        assert nonzero
        extra_gate.append({"k": k, "degree": 2 ** k, "budget": k + 1,
                           "target": "(x^4+y^4)^(2^(k-2))",
                           "K_nonzero_coefficients": nonzero})

    cases = [(2, 2, 2), (3, 2, 2), (4, 2, 2), (6, 2, 2),
             (2, 2, 3), (3, 2, 3), (4, 2, 3), (6, 2, 3),
             (2, 3, 3), (2, 3, 4), (3, 3, 3), (2, 4, 4), (4, 4, 4)]
    ranks = [pullback_ranks(*case) for case in cases]
    result = {"scope": "Exact polynomial formulas; finite-field rank regressions, not proof by sampling.",
              "quadratic_block_factors": factors,
              "cubic_multiplicity_blocks": covariants,
              "one_extra_gate_counterexamples": extra_gate,
              "exact_Fischer_blocks": [metric_block(s) for s in (3, 4, 6)],
              "all_N_actual_image_checks": [multivariate_factor_pullback(*case)
                                             for case in ((3, 2, 2), (3, 2, 3),
                                                          (3, 3, 2), (3, 3, 3))],
              "differential_operator_checks": differential_operator_checks(),
              "Foulkes_Howe_rank_checks": ranks,
              "theorem_dependency": "Raicu--Sam--Weyman--Yang arXiv:2602.15175v1 Theorem 1.4"}
    path = Path(__file__).resolve().parents[1] / "results/representation4_shared_powers.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"passed": True, "rank_cases": len(ranks),
                      "covariant_cases": len(covariants), "extra_gate_cases": len(extra_gate),
                      "output": str(path)}, indent=2))


if __name__ == "__main__":
    main()
