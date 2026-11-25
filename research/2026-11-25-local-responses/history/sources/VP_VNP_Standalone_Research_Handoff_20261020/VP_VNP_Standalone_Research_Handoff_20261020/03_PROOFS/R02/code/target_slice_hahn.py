"""Exact target-side calibrations for the VP/VNP FRO programme, Round 2.

Only Python standard-library integers/Fractions are used.  The checks do not
claim a new circuit lower bound.  They verify the slice-disjointness spectral
dictionary, root-of-unity permanent block coefficients, and a finite Fock
annihilator model for a smooth cubic gradient slice.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial
import json
from pathlib import Path


def rank_mod(matrix, prime=1000003):
    if not matrix:
        return 0
    a = [[int(x) % prime for x in row] for row in matrix]
    nr, nc = len(a), len(a[0])
    r = 0
    for c in range(nc):
        pivot = next((i for i in range(r, nr) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        scale = pow(a[r][c], -1, prime)
        a[r] = [(x * scale) % prime for x in a[r]]
        for i in range(r + 1, nr):
            if a[i][c]:
                scale = a[i][c]
                a[i] = [(x - scale * y) % prime for x, y in zip(a[i], a[r])]
        r += 1
        if r == nr:
            break
    return r


def rank_q(matrix):
    if not matrix:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    nr, nc = len(a), len(a[0])
    r = 0
    for c in range(nc):
        pivot = next((i for i in range(r, nr) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        scale = a[r][c]
        a[r] = [x / scale for x in a[r]]
        for i in range(r + 1, nr):
            if a[i][c]:
                scale = a[i][c]
                a[i] = [x - scale * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == nr:
            break
    return r


def phi(subset, j):
    ans = 1
    for a in range(j):
        ans *= int(2 * a in subset) - int(2 * a + 1 in subset)
    return ans


def slice_checks():
    records = []
    for t in range(2, 9):
        for h in range(1, t):
            for k in range(1, t - h + 1):
                hs = [frozenset(x) for x in combinations(range(t), h)]
                ks = [frozenset(x) for x in combinations(range(t), k)]
                mat = [[int(not s.intersection(i)) for i in ks] for s in hs]
                expected_rank = min(comb(t, h), comb(t, k))
                # Full rank modulo a prime certifies full rank over Q as well.
                assert rank_mod(mat) == expected_rank
                eigen = []
                for j in range(min(h, k) + 1):
                    vh = [phi(s, j) for s in hs]
                    vk = [phi(i, j) for i in ks]
                    dh = [sum(a * b for a, b in zip(row, vk)) for row in mat]
                    c = (-1) ** j * comb(t - h - j, k - j)
                    assert dh == [c * x for x in vh]
                    # Independent transpose and norm checks.
                    dtk = [sum(mat[a][b] * dh[a] for a in range(len(hs)))
                           for b in range(len(ks))]
                    sigma2 = comb(t - h - j, k - j) * comb(t - k - j, h - j)
                    assert dtk == [sigma2 * x for x in vk]
                    assert sum(x * x for x in vh) == 2 ** j * comb(t - 2 * j, h - j)
                    assert sum(x * x for x in vk) == 2 ** j * comb(t - 2 * j, k - j)
                    # Johnson Laplacian has harmonic-order eigenvalue j(t-j+1).
                    vals = dict(zip(ks, vk))
                    for s, value in vals.items():
                        lap = 0
                        for a in s:
                            for b in range(t):
                                if b not in s:
                                    neighbor = frozenset((s - {a}) | {b})
                                    lap += value - vals[neighbor]
                        assert lap == j * (t - j + 1) * value
                    mult = comb(t, j) - (comb(t, j - 1) if j else 0)
                    eigen.append({"j": j, "sigma_squared": sigma2,
                                  "multiplicity": mult})
                records.append({"t": t, "h": h, "k": k,
                                "rank": expected_rank, "eigenvalues": eigen})
    return records


# Q(zeta_3), represented exactly by a+b*zeta, zeta^2=-1-zeta.
def cadd(x, y):
    return x[0] + y[0], x[1] + y[1]


def cmul(x, y):
    a, b = x
    c, d = y
    return a * c - b * d, a * d + b * c - b * d


def cscale(x, c):
    return c * x[0], c * x[1]


def cper(a):
    out = (0, 0)
    for sigma in permutations(range(len(a))):
        term = (1, 0)
        for i, j in enumerate(sigma):
            term = cmul(term, a[i][j])
        out = cadd(out, term)
    return out


def root_of_unity_blocks():
    records = []
    d = 3
    zeta = [(1, 0), (0, 1), (-1, -1)]
    for b, t in [(2, 3), (3, 3), (2, 4)]:
        r = b * t
        cols = []
        for h in range(b):
            for _ in range(t - d):
                cols.append([(int(i // t == h), 0) for i in range(r)])
        for h in range(1, b):
            for j in range(d):
                col = []
                for i in range(r):
                    block = i // t
                    col.append((1, 0) if block < h else
                               cscale(zeta[j], 2) if block == h else (0, 0))
                cols.append(col)
        u = [[col[i] for col in cols] for i in range(r)]
        theta = 8
        lambdas = [theta ** (b - 1)] + [theta ** (b - h) * (1 + theta) ** (h - 2)
                                                       for h in range(2, b + 1)]
        factor = factorial(t - d) * factorial(t) ** (b - 1)
        distribution = Counter()
        for omitted in combinations(range(r), d):
            omitted_blocks = {i // t for i in omitted}
            kept = [i for i in range(r) if i not in omitted]
            value = cper([u[i] for i in kept])
            expected = (factor * lambdas[next(iter(omitted_blocks))], 0) \
                if len(omitted_blocks) == 1 else (0, 0)
            assert value == expected
            distribution[str(value)] += 1
        records.append({"blocks": b, "rows_per_block": t, "degree": d,
                        "lambdas": lambdas, "minor_distribution": dict(distribution),
                        "checked_minors": comb(r, d)})
    return records


def exponents(total, variables=3):
    if variables == 1:
        return [(total,)]
    return [(a,) + rem for a in range(total + 1)
            for rem in exponents(total - a, variables - 1)]


def fock_hilbert(lam, max_degree=8):
    out = []
    for q in range(max_degree + 1):
        source = exponents(q)
        if q < 2:
            out.append(len(source))
            continue
        dest = exponents(q - 2)
        di = {a: i for i, a in enumerate(dest)}
        mat = [[0] * len(source) for _ in range(3 * len(dest))]
        for j, alpha in enumerate(source):
            for i in range(3):
                if alpha[i] >= 2:
                    beta = list(alpha)
                    beta[i] -= 2
                    mat[i * len(dest) + di[tuple(beta)]][j] += alpha[i] * (alpha[i] - 1)
                others = [s for s in range(3) if s != i]
                s, t = others
                if alpha[s] and alpha[t]:
                    beta = list(alpha)
                    beta[s] -= 1
                    beta[t] -= 1
                    mat[i * len(dest) + di[tuple(beta)]][j] += lam * alpha[s] * alpha[t]
        out.append(len(source) - rank_q(mat))
    if lam in (0, 1):
        assert out == [1, 3, 3, 1, 0, 0, 0, 0, 0]
    if lam == -1:
        assert out == [1] + [3] * max_degree
    return out


def main():
    result = {
        "slice_spectral_checks": slice_checks(),
        "root_of_unity_checks": root_of_unity_blocks(),
        "fock_hesse_gradient_kernel_by_degree": {
            str(lam): fock_hilbert(lam) for lam in (0, 1, -1)},
        "status": "All assertions passed. No new general circuit lower bound claimed."
    }
    out = Path(__file__).resolve().parents[1] / "results" / "target_slice_hahn.json"
    out.write_text(json.dumps(result, indent=2))
    print(json.dumps({"slice_instances": len(result["slice_spectral_checks"]),
                      "root_of_unity_checks": result["root_of_unity_checks"],
                      "fock_hesse_gradient_kernel_by_degree":
                          result["fock_hesse_gradient_kernel_by_degree"],
                      "status": result["status"]}, indent=2))


if __name__ == "__main__":
    main()
