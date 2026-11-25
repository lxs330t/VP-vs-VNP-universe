"""Exact finite certificates for smooth quartic linear restrictions of per_4.

All polynomial coefficients and ranks are integral/modular. Full rank modulo a
prime certifies full rank over Q. No floating-point assertion is used.
"""
from itertools import permutations
from collections import defaultdict
from math import comb
from pathlib import Path
import json
import random

PRIME = 1000003


def comps(n, k):
    if k == 1:
        yield (n,)
    else:
        for i in range(n + 1):
            for a in comps(n - i, k - 1):
                yield (i,) + a


def permanent(A):
    n = len(A)
    p = defaultdict(int)
    for sig in permutations(range(n)):
        a = [0] * 4
        c = 1
        for i, j in enumerate(sig):
            v, w = A[i][j]
            a[v] += 1
            c *= w
        p[tuple(a)] += c
    return {a: c for a, c in p.items() if c}


def derivatives(p):
    out = []
    for i in range(4):
        q = {}
        for a, c in p.items():
            if a[i]:
                b = list(a)
                b[i] -= 1
                q[tuple(b)] = c * a[i]
        out.append(q)
    return out


def polyadd(*ps):
    q = defaultdict(int)
    for p in ps:
        for a, c in p.items():
            q[a] += c
    return {a: c for a, c in q.items() if c}


def polyscale(p, c):
    return {a: c * x for a, x in p.items() if c * x}


def polymul(p, q):
    out = defaultdict(int)
    for a, x in p.items():
        for b, y in q.items():
            e = tuple(i + j for i, j in zip(a, b))
            if sum(e) <= 4:
                out[e] += x * y
    return {a: c for a, c in out.items() if c}


def random_mc3_quartic(rng):
    hs = []
    for i in range(3):
        ports = []
        for _ in range(2):
            linear = {}
            for j in range(4):
                a = tuple(int(k == j) for k in range(4))
                linear[a] = rng.randint(-2, 2)
            ports.append(polyadd(linear, *[polyscale(h, rng.randint(-2, 2)) for h in hs]))
        hs.append(polymul(*ports))
    p = polyadd(*[polyscale(h, rng.randint(-2, 2)) for h in hs])
    return {a: c for a, c in p.items() if sum(a) == 4}


def macaulay_rank(gs, degree, prime=PRIME):
    basis = list(comps(degree, 4))
    index = {a: i for i, a in enumerate(basis)}
    pivots = {}
    chosen = []
    pivot_order = []
    pivot_product = 1
    multipliers = list(comps(degree - 3, 4))
    for gi, g in enumerate(gs):
        for a in multipliers:
            row = [0] * len(basis)
            for b, c in g.items():
                row[index[tuple(x + y for x, y in zip(a, b))]] = c % prime
            for pi in sorted(pivots):
                if row[pi]:
                    f = row[pi]
                    r = pivots[pi]
                    row = [(x - f * y) % prime for x, y in zip(row, r)]
            pi = next((i for i, c in enumerate(row) if c), None)
            if pi is not None:
                pivot_product = pivot_product * row[pi] % prime
                pivot_order.append(pi)
                iv = pow(row[pi], -1, prime)
                pivots[pi] = [(x * iv) % prime for x in row]
                chosen.append([gi, list(a)])
    inversions = sum(a > b for i, a in enumerate(pivot_order) for b in pivot_order[i+1:])
    det = (-pivot_product if inversions % 2 else pivot_product) % prime
    return len(pivots), len(basis), chosen, det


def canonical_macaulay_det(gs, prime=PRIME):
    """One prescribed degree-220 metapolynomial, no chosen minor needed.

    A degree-9 monomial in four variables has some exponent >= 3. Pick
    the first such index i and use x^(alpha-3e_i) partial_i p as its row.
    """
    basis = list(comps(9, 4))
    index = {a: i for i, a in enumerate(basis)}
    M = []
    for a in basis:
        i = next(i for i in range(4) if a[i] >= 3)
        b = list(a)
        b[i] -= 3
        row = [0] * len(basis)
        for c, w in gs[i].items():
            row[index[tuple(x + y for x, y in zip(b, c))]] = w % prime
        M.append(row)
    det = 1
    for j in range(len(M)):
        r = next((r for r in range(j, len(M)) if M[r][j]), None)
        if r is None:
            return 0
        if r != j:
            M[r], M[j] = M[j], M[r]
            det = -det % prime
        z = M[j][j]
        det = det * z % prime
        iv = pow(z, -1, prime)
        for r in range(j + 1, len(M)):
            if M[r][j]:
                f = M[r][j] * iv % prime
                for c in range(j, len(M)):
                    M[r][c] = (M[r][c] - f * M[j][c]) % prime
    return det


def main():
    assert PRIME > 1 and all(PRIME % i for i in range(2, int(PRIME ** 0.5) + 1))
    rng = random.Random(20261016)
    cases = []
    # Keep the first row unweighted; subsequent weights break the special
    # singularities of the ordinary circulant/Latin-square restriction.
    for trial in range(40):
        if trial == 0:
            ws = [[1] * 4 for _ in range(4)]
        else:
            ws = [[1] * 4] + [[rng.choice([-2, -1, 1, 2]) for j in range(4)] for i in range(3)]
        A = [[(i ^ j, ws[i][j]) for j in range(4)] for i in range(4)]
        p = permanent(A)
        gs = derivatives(p)
        rank, dim, chosen, det = macaulay_rank(gs, 9)
        rec = {"trial": trial, "weights": ws, "degree9_rank": rank, "degree9_dim": dim,
               "smooth_certified": rank == dim}
        cases.append(rec)
        if rank == dim:
            winner = {**rec, "polynomial": [[list(a), c] for a, c in sorted(p.items())],
                      "prime": PRIME, "independent_columns": chosen,
                      "selected_minor_determinant_mod_prime": det,
                      "canonical_macaulay_determinant_mod_prime": canonical_macaulay_det(gs),
                      "ranks": [[t, *macaulay_rank(gs, t)[:2]] for t in range(3, 10)]}
            break
    else:
        raise AssertionError("No smooth restriction found")
    result = {"method": "Full Macaulay gradient-ideal rank in degree 9 modulo a prime implies smooth over C",
              "cases": cases, "winner": winner}
    # A second displayed restriction permits the completely prescribed square
    # Macaulay determinant, rather than selecting a minor by elimination.
    canonical_weights = [[1, 1, 1, 1], [2, 1, 2, -2], [1, 2, 2, -2], [1, 2, -2, -2]]
    canonical_p = permanent([[(i ^ j, canonical_weights[i][j]) for j in range(4)] for i in range(4)])
    canonical_det = canonical_macaulay_det(derivatives(canonical_p))
    assert canonical_det == 115117
    result["canonical_certificate_target"] = {
        "weights": canonical_weights,
        "polynomial": [[list(a), c] for a, c in sorted(canonical_p.items())],
        "prime": PRIME, "degree_in_output_coefficients": 220,
        "determinant_mod_prime": canonical_det,
        "row_rule": "For each degree9 monomial alpha, choose first i with alpha_i>=3; row is x^(alpha-3e_i) partial_i p"}
    calibrations = []
    for t in range(10):
        p = random_mc3_quartic(rng)
        det = canonical_macaulay_det(derivatives(p))
        assert det == 0
        calibrations.append({"random_projected_MC3_case": t, "determinant_mod_prime": det})
    fermat = {tuple(4 * int(i == j) for i in range(4)): 1 for j in range(4)}
    fdet = canonical_macaulay_det(derivatives(fermat))
    assert fdet == pow(4, 220, PRIME)
    result["calibrations"] = {"MC3": calibrations, "Fermat4_determinant_mod_prime": fdet}
    target = Path(__file__).resolve().parents[1] / "results/target3_smooth_slice.json"
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"trials": len(cases), "winner": {
        k: v for k, v in winner.items() if k != "independent_columns"},
        "canonical_certificate_target": result["canonical_certificate_target"],
        "calibrations": result["calibrations"]}, indent=2))


if __name__ == "__main__":
    main()
