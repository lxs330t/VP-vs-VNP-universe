#!/usr/bin/env python3
"""Root checks of the normalized critical-jet interface; exact rationals only.

These finite checks corroborate the general proof and do not establish a
circuit lower bound. Uses the small polynomial engine in model_exact.py.
"""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json
from model_exact import add, mul, scale, matmul, transpose


def var(j, n):
    e = [0] * n
    e[j] = 1
    return {tuple(e): Q(1)}


def series_product(a, b, d):
    c = [{} for _ in range(d + 1)]
    for i in range(len(a)):
        for j in range(len(b)):
            if i + j <= d:
                c[i + j] = add(c[i + j], mul(a[i], b[j]))
    return c


def scalar_jet(d=8):
    # A = (b*x + e*x^2)*y + y^2/2 + h*x*y^2/2 + c*y^3/3.
    b, e, h, c = [var(j, 4) for j in range(4)]
    y = [{} for _ in range(d + 1)]
    y[1] = scale(b, -1)
    for r in range(2, d + 1):
        out = mul(h, y[r - 1])
        if r == 2:
            out = add(out, e)
        for u in range(1, r):
            out = add(out, mul(c, mul(y[u], y[r - u])))
        y[r] = scale(out, -1)
    yy = series_product(y, y, d)
    yyy = series_product(yy, y, d)
    value = []
    records = []
    for r in range(d + 1):
        residual = dict(y[r])
        if r == 1: residual = add(residual, b)
        if r == 2: residual = add(residual, e)
        if r >= 1: residual = add(residual, mul(h, y[r-1]))
        residual = add(residual, mul(c, yy[r]))
        assert not residual
        v = scale(yy[r], Q(1, 2))
        if r >= 1: v = add(v, mul(b, y[r - 1]))
        if r >= 2: v = add(v, mul(e, y[r - 2]))
        if r >= 1: v = add(v, scale(mul(h, yy[r - 1]), Q(1, 2)))
        v = add(v, scale(mul(c, yyy[r]), Q(1, 3)))
        value.append(v)
        if r >= 1:
            yd = max(map(sum, y[r]), default=0)
            assert yd <= 2 * r - 1
            # Set e=h=0. The remaining Catalan coefficient is nonzero.
            sp = {ex: co for ex, co in y[r].items() if not ex[1] and not ex[2]}
            cat = Q(comb(2*(r-1), r-1), r)
            assert sp == {(r, 0, 0, r-1): -cat}
            vd = max(map(sum, v), default=0)
            if r >= 2:
                assert vd == 2 * r - 2
                spv = {ex: co for ex, co in v.items() if not ex[1] and not ex[2]}
                catv = Q(comb(2*(r-2), r-2), r-1)
                assert spv == {(r, 0, 0, r-2): -catv/r}
            records.append({"physical_degree": r, "branch_parameter_degree": yd,
                            "value_parameter_degree": vd})
    return records


def normalization():
    # All entries are polynomials in theta. No specializations or divisions.
    zero = {}; one = {(0,): Q(1)}; theta = var(0, 1)
    Dinv = [[one, zero], [theta, one]]
    D = [[one, zero], [scale(theta, -1), one]]
    R = [[theta, one], [one, mul(theta, theta)]]
    H = matmul(matmul(transpose(Dinv), R), Dinv)
    S = [[zero for _ in range(4)] for _ in range(4)]
    K = [[zero for _ in range(4)] for _ in range(4)]
    expected = [[zero for _ in range(4)] for _ in range(4)]
    for i in range(2):
        for j in range(2):
            S[i][j] = Dinv[i][j]
            S[i+2][j] = scale(H[i][j], Q(1, 2))
            S[i+2][j+2] = one if i == j else zero
            K[i][j] = R[i][j]
            K[i][j+2] = scale(D[j][i], -1)
            K[i+2][j] = scale(D[i][j], -1)
            expected[i][j+2] = scale(one, -1) if i == j else zero
            expected[i+2][j] = scale(one, -1) if i == j else zero
    assert matmul(matmul(transpose(S), K), S) == expected
    return "S(theta)^T K(theta) S(theta) = [[0,-I],[-I,0]] over Q[theta]"


def main():
    result = {"status": "all exact normalized-jet checks passed",
              "scope": "finite corroboration; general proofs in report and model/audit branches",
              "scalar_full_normalized_cubic": scalar_jet(),
              "polynomial_family_hyperbolic_normalization": normalization()}
    out = Path(__file__).with_name("normalized_jet_exact_results.json")
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(result["status"])


if __name__ == "__main__":
    main()
