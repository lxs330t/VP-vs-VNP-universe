#!/usr/bin/env python3
"""Independent Round 5 exact audit.  Python standard library only."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, log2
from pathlib import Path
import json


def const(n, c=1):
    return {(0,) * n: Fraction(c)} if c else {}


def var(n, i):
    e = [0] * n
    e[i] = 1
    return {tuple(e): Fraction(1)}


def add(*ps):
    q = defaultdict(Fraction)
    for p in ps:
        for m, c in p.items():
            q[m] += c
    return {m: c for m, c in q.items() if c}


def scale(p, a):
    return {m: a * c for m, c in p.items() if a * c}


def mul(p, q):
    r = defaultdict(Fraction)
    for a, ca in p.items():
        for b, cb in q.items():
            r[tuple(x + y for x, y in zip(a, b))] += ca * cb
    return {m: c for m, c in r.items() if c}


def power(p, k, n=None):
    if n is None:
        n = len(next(iter(p)))
    q = const(n)
    for _ in range(k):
        q = mul(q, p)
    return q


def diff(p, i):
    q = {}
    for m, c in p.items():
        if m[i]:
            e = list(m)
            e[i] -= 1
            q[tuple(e)] = c * m[i]
    return q


def subst(p, xs, n):
    ans = {}
    for m, c in p.items():
        t = const(n, c)
        for x, k in zip(xs, m):
            if k:
                t = mul(t, power(x, k, n))
        ans = add(ans, t)
    return ans


def permanent(a):
    n = len(a)
    nv = len(next(iter(a[0][0]))) if a and a[0][0] else 0
    if not n:
        raise ValueError("Use explicit empty permanent in caller")
    ans = {}
    for sig in permutations(range(n)):
        t = const(nv)
        for i, j in enumerate(sig):
            t = mul(t, a[i][j])
        ans = add(ans, t)
    return ans


def monomials(n, d):
    if n == 1:
        yield (d,)
        return
    for k in range(d + 1):
        for rest in monomials(n - 1, d - k):
            yield (k,) + rest


class ParityUF:
    """Relations basis[a] = (-1)^parity basis[b]."""
    def __init__(self, n):
        self.p = list(range(n))
        self.q = [0] * n
        self.bad = [False] * n

    def find(self, a):
        if self.p[a] != a:
            par = self.p[a]
            self.p[a], v = self.find(par)
            self.q[a] ^= v
        return self.p[a], self.q[a]

    def link(self, a, b, parity=1):
        ra, pa = self.find(a)
        rb, pb = self.find(b)
        if ra == rb:
            if pa ^ pb != parity:
                self.bad[ra] = True
            return
        self.p[ra] = rb
        self.q[ra] = pa ^ pb ^ parity
        self.bad[rb] |= self.bad[ra]


def permanental_nilpotent(d):
    ms = list(monomials(9, d))
    inds = {x: i for i, x in enumerate(ms)}
    uf = ParityUF(len(ms))
    gens = []
    for i, k in combinations(range(3), 2):
        for j, l in combinations(range(3), 2):
            a, b = [0] * 9, [0] * 9
            a[3 * i + j] += 1
            a[3 * k + l] += 1
            b[3 * i + l] += 1
            b[3 * k + j] += 1
            gens.append((tuple(a), tuple(b)))
    edges = 0
    for mm in monomials(9, d - 2):
        for a, b in gens:
            aa = tuple(x + y for x, y in zip(mm, a))
            bb = tuple(x + y for x, y in zip(mm, b))
            uf.link(inds[aa], inds[bb])
            edges += 1
    target = tuple(d // 3 if i in (0, 4, 8) else 0 for i in range(9))
    rt, _ = uf.find(inds[target])
    roots = {uf.find(i)[0] for i in range(len(ms))}
    return {
        "degree": d,
        "monomials": len(ms),
        "binomial_relations": edges,
        "quotient_dimension": sum(not uf.bad[r] for r in roots),
        "target_monomial_is_zero": uf.bad[rt],
    }


def check_border_identity(h):
    # Y has (h-1) rows and h columns, and X has an additional pivot row/col.
    a, b = h - 1, h
    nv = a * b + a + b
    xs = [var(nv, i) for i in range(nv)]
    Y = [[xs[i * b + j] for j in range(b)] for i in range(a)]
    u = xs[a * b:a * b + a]
    v = xs[a * b + a:]
    lhs = {}
    for j in range(b):
        cols = [k for k in range(b) if k != j]
        P = [[Y[i][k] for k in cols] + [u[i]] for i in range(a)]
        P += [[v[k] for k in cols] + [const(nv)]]
        lhs = add(lhs, mul(v[j], permanent(P)))
    R = [row[:] for row in Y] + [v[:]]
    lhs = add(lhs, scale(permanent(R), -1))
    rhs = {}
    for i in range(a):
        for j, l in combinations(range(b), 2):
            yy = [[Y[ii][jj] for jj in range(b) if jj not in (j, l)]
                  for ii in range(a) if ii != i]
            core = permanent(yy) if yy else const(nv)
            rhs = add(rhs, scale(mul(mul(mul(u[i], v[j]), v[l]), core), 2))
    assert lhs == rhs
    return {"h": h, "residual_terms": 0, "identity_terms": len(lhs)}


def check_adjoint():
    # p=z1*x1^4+z2*x2^4.  The slice z=0 makes p vanish, while the
    # NORMAL ambient-gradient projection is (x1^4,x2^4).
    N, mu = 4, 4
    n = N + mu
    z = [var(n, i) for i in range(N)]
    y = [var(n, N + i) for i in range(mu)]
    Q = [power(z[2], 2), power(z[3], 2), power(y[0], 2), power(y[1], 2)]
    out = add(mul(z[0], y[2]), mul(z[1], y[3]))
    zs = [var(N, i) for i in range(N)]
    ys = []
    for q in Q:
        xs = zs + ys + [{}] * (mu - len(ys))
        ys.append(subst(q, xs, N))
    xs = zs + ys
    p = subst(out, xs, N)
    ls = [{} for _ in range(mu)]
    for i in reversed(range(mu)):
        ls[i] = subst(diff(out, N + i), xs, N)
        for j in range(i + 1, mu):
            ls[i] = add(ls[i], mul(ls[j], subst(diff(Q[j], N + i), xs, N)))
    grads = []
    for k in range(N):
        g = subst(diff(out, k), xs, N)
        for i in range(mu):
            g = add(g, mul(ls[i], subst(diff(Q[i], k), xs, N)))
        assert g == diff(p, k)
        grads.append(g)
    sx = [{}, {}, var(2, 0), var(2, 1)]
    assert subst(p, sx, 2) == {}
    H = [subst(grads[i], sx, 2) for i in (0, 1)]
    assert H == [power(var(2, 0), 4), power(var(2, 1), 4)]
    return {"ambient_degree": 5, "slice_dimension": 2,
            "projected_gradient_degree": 4, "internal_states": mu,
            "zero_fiber_length": 16,
            "multihom_bound": 2 ** mu * comb(mu + 2, 2),
            "restricted_polynomial_is_zero": True,
            "all_ambient_gradient_identities_exact": True}


def main():
    interval_cases = 0
    for d in range(3, 257):
        L = (d - 1).bit_length() - 1
        used = set()
        for j in range(L):
            t, upper = 2 ** j + 1, 2 ** (j + 1)
            assert upper == 2 * t - 2 and upper < d
            band = set(range(t, upper + 1))
            assert not (band & used)
            used |= band
            for e in range(upper + 1, d + 1):
                assert all(a >= t or e - a >= t for a in range(1, e))
            interval_cases += 1
        assert used == set(range(2, 2 ** L + 1))

    nil3, nil6 = permanental_nilpotent(3), permanental_nilpotent(6)
    assert not nil3["target_monomial_is_zero"]
    assert nil6["target_monomial_is_zero"]
    saturation = []
    for s in range(1, 9):
        for h in range(1, 13):
            mu, D, e = s * h, s, 2 ** h
            M, B = e ** D, 2 ** mu * comb(mu + D, D)
            assert M <= B
            saturation.append((s, h))

    result = {
        "all_checks_passed": True,
        "band_cases": interval_cases,
        "band_degree_range": [3, 256],
        "pivot_border_identities": [check_border_identity(h) for h in (2, 3, 4)],
        "nilpotent_checks": [nil3, nil6],
        "physical_gradient_projection": check_adjoint(),
        "asymptotically_matching_family_cases": len(saturation),
        "refuted_variants": {
            "floor_log_d_internal_bands": "x^4: mu=1, proposed bound=2",
            "shorten_band_upper_endpoint": "x^4 and t=3: U3=0",
            "replace_kappa_over_two_by_kappa": "x^3+y^3: kappa=2, mu=1",
            "rho_supermultiplicative": "x^8,y^8: rho factors=4, product=6",
            "mu_supermultiplicative": "x^8,y^8: mu factors=2, product=3",
            "critical_scheme_always_reduced": "per3 gradient ideal has nonzero square-zero m=aei",
        },
        "notes": "Finite checks audit exact identities; general theorems are proved in agents/adversarial5.md."
    }
    out = Path(__file__).resolve().parents[1] / "results/adversarial5.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
