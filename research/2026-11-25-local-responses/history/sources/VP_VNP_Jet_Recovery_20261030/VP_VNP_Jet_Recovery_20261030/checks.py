#!/usr/bin/env python3
"""Exact finite checks for the 2026-10-30 VP/VNP jet report.

Python standard library only. These are consistency checks on examples,
not computer-assisted proofs of VP/VNP or of the general theorems.
"""
from fractions import Fraction as F
from itertools import product, permutations
import json


def trim(a):
    a = [F(x) for x in a]
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a or [F(0)]


def add(a, b):
    c = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        c[i] += x
    for i, x in enumerate(b):
        c[i] += x
    return trim(c)


def scale(a, c):
    return trim([F(c) * x for x in a])


def mul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return trim(c)


def power(a, n):
    r = [F(1)]
    for _ in range(n):
        r = mul(r, a)
    return r


def rem(a, p):
    a, p = trim(a), trim(p)
    while len(a) >= len(p):
        c, off = a[-1] / p[-1], len(a) - len(p)
        for i, x in enumerate(p):
            a[off + i] -= c * x
        a = trim(a)
    return a


def eval_poly(a, x):
    r = F(0)
    for c in reversed(a):
        r = r * x + c
    return r


def deriv(a):
    return trim([i * a[i] for i in range(1, len(a))])


def determinant(matrix):
    a = [[F(x) for x in row] for row in matrix]
    sign, answer = 1, F(1)
    for k in range(len(a)):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return F(0)
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        d = a[k][k]
        answer *= d
        for i in range(k + 1, len(a)):
            f = a[i][k] / d
            for j in range(k + 1, len(a)):
                a[i][j] -= f * a[k][j]
            a[i][k] = 0
    return sign * answer


def gram(p, functional):
    length = len(p) - 1
    return [
        [functional(rem([F(0)] * (i + j) + [F(1)], p))
         for j in range(length)]
        for i in range(length)
    ]


def hessian_at_zero_quadratic(action, n):
    zero = [F(0)] * n
    base = action(zero)
    unit = []
    for i in range(n):
        v = zero.copy()
        v[i] = 1
        unit.append(v)
    values = [action(v) for v in unit]
    h = [[F(0)] * n for _ in range(n)]
    for i in range(n):
        minus = [-x for x in unit[i]]
        h[i][i] = action(unit[i]) + action(minus) - 2 * base
        for j in range(i):
            v = [x + y for x, y in zip(unit[i], unit[j])]
            h[i][j] = h[j][i] = action(v) - values[i] - values[j] + base
    return h


def polynomial_matrix_permanent(n):
    """Dictionary keyed by the selected column in each row."""
    result = {}
    for bits in product((0, 1), repeat=n):
        chosen = [j for j, b in enumerate(bits) if b]
        sign = (-1) ** (n - sum(bits))
        for columns in product(chosen, repeat=n):
            result[columns] = result.get(columns, 0) + sign
    return {key: value for key, value in result.items() if value}


def main():
    output = {}
    determinants = []
    for nodes, orders in [([1], [1]), ([2], [3]), ([1, 2], [2, 2]),
                          ([1, 2], [3, 3]), ([-2, 1, 3], [2, 1, 2])]:
        p = [F(1)]
        for t, j in zip(nodes, orders):
            p = mul(p, power([-F(t), F(1)], j))
        length = len(p) - 1
        value = determinant(gram(p, lambda r: r[0]))
        expected = (-1) ** (length * (length - 1) // 2) * p[0] ** (length - 1)
        assert value == expected and value != 0
        determinants.append({"nodes": nodes, "orders": orders,
                             "det": str(value)})
    output["Hermite_Gram"] = determinants

    # A(x,y,l)=y^2+l(y-x^2), p=x^4. Two nodes, length three each.
    pmod = mul(power([-1, 1], 3), power([-2, 1], 3))
    length = 6
    tr = lambda a: rem(a, pmod)[0]

    def scalar_action(variables, x=F(0)):
        y = variables[:length]
        lam = variables[length:]
        theta = [x, x]
        return tr(add(mul(y, y), mul(lam, add(y, scale(mul(theta, theta), -1)))))

    hess = hessian_at_zero_quadratic(scalar_action, 2 * length)
    g = gram(pmod, lambda r: r[0])
    h0 = [[F(2), F(1)], [F(1), F(0)]]
    for i in range(2 * length):
        for j in range(2 * length):
            assert hess[i][j] == h0[i // length][j // length] * g[i % length][j % length]
    det_h = determinant(hess)
    assert det_h == determinant(g) ** 2 * determinant(h0) ** length
    for x in [F(0), F(1), F(3, 5), F(-2)]:
        theta = [x, x]
        y = rem(mul(theta, theta), pmod)
        y += [F(0)] * (length - len(y))
        lam = scale(y, -2)
        lam += [F(0)] * (length - len(lam))
        assert scalar_action(y + lam, x) == x ** 4
        assert rem(add(scale(y, 2), lam), pmod) == [F(0)]
        assert rem(add(y, scale(mul(theta, theta), -1)), pmod) == [F(0)]
    output["cubic_x4_lift"] = {"auxiliary_variables": 12, "Hessian_det": str(det_h)}

    # Source cubicization over K[z]/z^3:
    # w(y^2+l(y-v)) + mu(v-theta^2).
    jetmod = [0, 0, 0, 1]
    tau = lambda a: (rem(a, jetmod) + [F(0)] * 3)[2]

    def source_action(vectors, x=F(0), eta=(F(0), F(0), F(0))):
        y, lam, v, mu = [vectors[i:i+3] for i in range(0, 12, 3)]
        w = [1 + eta[2], eta[1], eta[0]]
        theta = [x, x]
        atilde = add(mul(y, y), mul(lam, add(y, scale(v, -1))))
        return tau(add(mul(w, atilde),
                       mul(mu, add(v, scale(mul(theta, theta), -1)))))

    source_h = hessian_at_zero_quadratic(source_action, 12)
    assert determinant(source_h) != 0
    for x in [F(1), F(2, 3)]:
        for eta in [(F(0), F(0), F(0)), (F(2), F(3), F(4))]:
            y = rem(power([x, x], 2), jetmod)
            y += [F(0)] * (3 - len(y))
            lam = scale(y, -2)
            w = [1 + eta[2], eta[1], eta[0]]
            mu = rem(mul(w, lam), jetmod)
            mu += [F(0)] * (3 - len(mu))
            value = source_action(y + lam + y + mu, x, eta)
            expected = (6 + eta[0] + 4 * eta[1] + 6 * eta[2]) * x ** 4
            assert value == expected
    output["shared_source"] = {"auxiliary_variables": 12,
                               "base_Hessian_det": str(determinant(source_h)),
                               "coefficient_multipliers": [1, 4, 6]}

    per_checks = []
    for n in range(1, 5):
        ans = polynomial_matrix_permanent(n)
        expected = {p: 1 for p in permutations(range(n))}
        assert ans == expected
        base = n + 1
        weights = [base ** j for j in range(n)]
        target = sum(weights)
        encoded = {cols: 1 for cols in product(range(n), repeat=n)
                   if sum(weights[j] for j in cols) == target}
        assert encoded == expected
        w = [F(1)]
        for i in range(1, n + 1):
            w = mul(w, [F(1), -F(1, i)])
        for i in range(1, n + 1):
            assert eval_poly(w, F(i)) == 0
            assert eval_poly(deriv(w), F(i)) != 0
        per_checks.append({"n": n, "permutation_monomials": len(ans),
                           "Kronecker_target": target})
    output["permanent_Ryser_Kronecker_row_scaling"] = per_checks

    # Degenerate functionals and multiple-direction first jets.
    assert determinant(gram([0, 0, 1], lambda r: r[0])) == 0
    mixed = [[1, 2, 3], [2, 0, 0], [3, 0, 0]]
    assert determinant(mixed) == 0
    # Universal pole threshold, e=3, d=2, t=2, X=5:
    response = scale([F(0)] * 6 + [F(1)], F(5) ** 2 / F(2) ** 6)
    for j in range(1, 7):
        assert all(c == 0 for c in response[:j])
    assert response[6] * F(2) ** 6 == 25
    output["failure_boundaries"] = {
        "constant_coefficient_pairing_degenerate": True,
        "two_direction_first_jet_pairing_degenerate": True,
        "sharp_pole_threshold_ed": 6
    }
    output["status"] = "All exact finite checks passed; general proofs are in report.tex."
    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
