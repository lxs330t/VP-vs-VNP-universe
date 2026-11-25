#!/usr/bin/env python3
"""Exact regressions for the Wick/Laguerre/OU intertwiner; stdlib only."""
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import json


def add(p, q):
    r = dict(p)
    for a, c in q.items():
        r[a] = r.get(a, Q(0)) + c
        if not r[a]:
            del r[a]
    return r


def scale(p, c):
    return {a: c * v for a, v in p.items() if c * v}


def mul(p, q):
    r = {}
    for a, ca in p.items():
        for b, cb in q.items():
            ab = tuple(x + y for x, y in zip(a, b))
            r[ab] = r.get(ab, Q(0)) + ca * cb
    return {a: c for a, c in r.items() if c}


def power(p, j, n):
    r = {(0,) * n: Q(1)}
    for _ in range(j):
        r = mul(r, p)
    return r


def delta(p):
    r = {}
    for a, c in p.items():
        for i, e in enumerate(a):
            if e >= 2:
                b = list(a)
                b[i] -= 2
                b = tuple(b)
                r[b] = r.get(b, Q(0)) + c * e * (e - 1)
    return {a: c for a, c in r.items() if c}


def euler(p):
    return {a: c * sum(a) for a, c in p.items() if sum(a)}


def wick(p):
    r, term, j = {}, p, 0
    while term:
        r = add(r, scale(term, Q((-1) ** j, 2 ** j * factorial(j))))
        term, j = delta(term), j + 1
    return r


def ou(p):
    return add(euler(p), scale(delta(p), -1))


def gen_binom(z, j):
    r = Q(1)
    for i in range(j):
        r *= (z - i) / (i + 1)
    return r


def harmonic(n, l):
    """Re (x_1+i x_2)^l, a nonzero exact harmonic polynomial."""
    p = {}
    for j in range(l // 2 + 1):
        a = (l - 2 * j, 2 * j) + (0,) * (n - 2)
        p[a] = Q((-1) ** j * comb(l, 2 * j))
    return p


def main():
    checked = []
    for n in (2, 3, 4, 5):
        q = {tuple(2 if i == j else 0 for i in range(n)): Q(1)
             for j in range(n)}
        for l in range(6):
            h = harmonic(n, l)
            assert not delta(h)
            for j in range(6):
                p = mul(power(q, j, n), h)
                alpha = Q(n, 2) + l - 1
                lag = {}
                for t in range(j + 1):
                    ct = Q((-1) ** t, factorial(t) * 2 ** t)
                    ct *= gen_binom(j + alpha, j - t)
                    lag = add(lag, scale(power(q, t, n), ct))
                expected = scale(mul(h, lag), (-2) ** j * factorial(j))
                w = wick(p)
                assert w == expected, (n, l, j, "Laguerre")
                assert ou(w) == scale(w, l + 2 * j), (n, l, j, "OU")
                assert ou(w) == wick(euler(p)), (n, l, j, "intertwiner")
                # The sl2 commutator [Delta,Q]=4 Euler+2N.
                lhs = add(delta(mul(q, p)), scale(mul(q, delta(p)), -1))
                rhs = add(scale(euler(p), 4), scale(p, 2 * n))
                assert lhs == rhs, (n, l, j, "commutator")
                checked.append({"N": n, "harmonic_degree": l, "radial_order": j,
                                "OU_eigenvalue": l + 2 * j})
    out = {"status": "PASS", "arithmetic": "exact rational",
           "cases": len(checked),
           "identities": ["Wick-Laguerre", "OU eigenfunction", "L W = W Euler",
                          "[Delta,Q]=4Euler+2N"], "checked": checked}
    path = Path(__file__).resolve().parents[1] / "results/root_wick_bridge.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"status": out["status"], "cases": len(checked),
                      "result": str(path)}))


if __name__ == "__main__":
    main()
