"""Exact sanity checks for the Round 6 quadratic Fourier note.

This finite test is not a proof of the quantified theorems.  It tests independent
enumeration against symplectic Gauss evaluation, affine reduction, fiber counts,
and the code-to-polar-rank embedding.  Standard library only.
"""
from itertools import combinations
import json
from pathlib import Path
import random


def monomials(n):
    return [0] + [1 << i for i in range(n)] + [
        (1 << i) | (1 << j) for i, j in combinations(range(n), 2)
    ]


def evaluate(q, x, mons):
    return sum(bool((q >> j) & 1) and (x & a) == a
               for j, a in enumerate(mons)) & 1


def rank(vectors):
    basis = {}
    for v in vectors:
        while v:
            p = v.bit_length() - 1
            if p in basis:
                v ^= basis[p]
            else:
                basis[p] = v
                break
    return len(basis)


def gauss(q, n):
    """Return the exact integer sum of (-1)^q, by symplectic elimination."""
    mons = monomials(n)
    ev = lambda x: evaluate(q, x, mons)
    c = ev(0)
    polar = lambda x, y: ev(x ^ y) ^ ev(x) ^ ev(y) ^ c
    remaining = [1 << i for i in range(n)]
    phase = c
    pairs = 0
    while True:
        pair = next(((i, j) for i, j in combinations(range(len(remaining)), 2)
                     if polar(remaining[i], remaining[j])), None)
        if pair is None:
            if any(ev(v) ^ c for v in remaining):
                return 0
            return (-1 if phase else 1) * (1 << (n - pairs))
        i, j = pair
        u, v = remaining[i], remaining[j]
        phase ^= (ev(u) ^ c) & (ev(v) ^ c)
        remaining = [w ^ (u if polar(w, v) else 0)
                     ^ (v if polar(w, u) else 0)
                     for k, w in enumerate(remaining) if k not in pair]
        pairs += 1


def polar_rank(q, n):
    mons = monomials(n)
    ev = lambda x: evaluate(q, x, mons)
    c = ev(0)
    return rank([sum((ev((1 << i) ^ (1 << j)) ^ ev(1 << i)
                      ^ ev(1 << j) ^ c) << j for j in range(n))
                 for i in range(n)])


def affine_solve(equations, n):
    """Input (linear coefficient bitmask, rhs), output x0 and kernel basis."""
    rows = []
    for a, b in equations:
        rows.append(a | (b << n))
    pivot_cols = []
    p = 0
    for col in range(n):
        k = next((k for k in range(p, len(rows)) if rows[k] & (1 << col)), None)
        if k is None:
            continue
        rows[p], rows[k] = rows[k], rows[p]
        for k in range(len(rows)):
            if k != p and rows[k] & (1 << col):
                rows[k] ^= rows[p]
        pivot_cols.append(col)
        p += 1
    if any((a & ((1 << n) - 1)) == 0 and (a >> n) for a in rows):
        return None
    x0 = sum(((rows[j] >> n) & 1) << col for j, col in enumerate(pivot_cols))
    basis = []
    for free in range(n):
        if free not in pivot_cols:
            v = 1 << free
            for j, col in enumerate(pivot_cols):
                v |= ((rows[j] >> free) & 1) << col
            basis.append(v)
    return x0, basis


def restrict(q, n, x0, basis):
    mons = monomials(n)
    ev = lambda x: evaluate(q, x, mons)
    c = ev(x0)
    out = c
    j = 1
    for v in basis:
        out |= (ev(x0 ^ v) ^ c) << j
        j += 1
    for u, v in combinations(basis, 2):
        out |= (ev(x0 ^ u ^ v) ^ ev(x0 ^ u) ^ ev(x0 ^ v) ^ c) << j
        j += 1
    return out


def reduce_affine(qs, n):
    """Polynomial preprocessing, retaining a bijection of assignment spaces."""
    while True:
        pivots, affine = {}, []
        for q in qs:
            while q >> (n + 1):
                p = q.bit_length() - 1
                if p in pivots:
                    q ^= pivots[p]
                else:
                    pivots[p] = q
                    break
            else:
                if q:
                    affine.append(((q >> 1) & ((1 << n) - 1), q & 1))
        qs = list(pivots.values())
        if not affine:
            return qs, n
        solution = affine_solve(affine, n)
        if solution is None:
            return None
        x0, basis = solution
        qs = [restrict(q, n, x0, basis) for q in qs]
        n = len(basis)


def count_fourier(qs, n):
    reduced = reduce_affine(qs, n)
    if reduced is None:
        return 0, 0
    qs, n = reduced
    d = len(qs)
    total = 0
    for mask in range(1 << d):
        q = 0
        for i in range(d):
            if mask >> i & 1:
                q ^= qs[i]
        total += gauss(q, n)
    assert total % (1 << d) == 0
    return total // (1 << d), d


def codeword(Grows, lam):
    return sum(((r & lam).bit_count() & 1) << j for j, r in enumerate(Grows))


def code_distance(Grows, k):
    return min(codeword(Grows, lam).bit_count() for lam in range(1, 1 << k))


def main():
    rng = random.Random(2026112506)
    report = dict(seed=2026112506, gauss_checks=0, fiber_count_checks=0,
                  pencil_rank_checks=0, code_embedding_checks=0,
                  certificate_padding_checks=0, isotropic_block_checks=0,
                  symbolic_rank_counterexample=False)
    for n in range(7):
        mons = monomials(n)
        for _ in range(100):
            q = rng.randrange(1 << len(mons))
            direct = sum((-1) ** evaluate(q, x, mons) for x in range(1 << n))
            assert direct == gauss(q, n)
            r = polar_rank(q, n)
            assert r % 2 == 0
            assert direct == 0 or abs(direct) == 1 << (n - r // 2)
            report['gauss_checks'] += 1
    for n in range(1, 7):
        mons = monomials(n)
        for m in range(1, 7):
            for _ in range(15):
                qs = [rng.randrange(1 << len(mons)) for _ in range(m)]
                direct = sum(all(evaluate(q, x, mons) == 0 for q in qs)
                             for x in range(1 << n))
                counted, d = count_fourier(qs, n)
                assert direct == counted
                assert d <= rank([q >> (n + 1) for q in qs])
                report['fiber_count_checks'] += 1
                rmin = n + 1
                for mask in range(1, 1 << m):
                    q = 0
                    for j in range(m):
                        if mask >> j & 1:
                            q ^= qs[j]
                    rmin = min(rmin, polar_rank(q, n))
                if rmin >= 2 * m:
                    outputs = {sum(evaluate(q, x, mons) << j for j, q in enumerate(qs))
                               for x in range(1 << n)}
                    assert len(outputs) == 1 << m
                if direct == 0:
                    assert rmin <= 2 * m - 2
                report['pencil_rank_checks'] += 1
    for k in range(1, 5):
        for _ in range(30):
            ell = k + 2
            G = [1 << i for i in range(k)] + [rng.randrange(1 << k) for _ in range(2)]
            mons = monomials(2 * ell)
            indices = {mon: j for j, mon in enumerate(mons)}
            qs = [sum(((g >> i) & 1) << indices[(1 << j) | (1 << (ell + j))]
                      for j, g in enumerate(G)) for i in range(k)]
            for lam in range(1, 1 << k):
                q = 0
                for i in range(k):
                    if lam >> i & 1:
                        q ^= qs[i]
                assert polar_rank(q, 2 * ell) == 2 * codeword(G, lam).bit_count()
                report['code_embedding_checks'] += 1
            for t in range(1, ell + 1):
                r = max(1, (k + t - 1) // t)
                m = r * t
                Gnew = G * r
                for i in range(k, m):
                    Gnew += [1 << i] * (r * (t + 1))
                if m <= 12:
                    actual = code_distance(Gnew, m)
                    expected = r * code_distance(G, k)
                    if m > k:
                        expected = min(expected, r * (t + 1))
                    assert actual == expected
                    assert (actual >= m) == (code_distance(G, k) >= t)
                    report['certificate_padding_checks'] += 1
    # Arbitrary affine D(w), quadratic a(w), and a fully isotropic u block.
    for _ in range(100):
        nw, nu, m = 3, 3, 3
        coeffs = [[rng.randrange(1 << (nw + 1)) for _ in range(nu)]
                  for _ in range(m)]
        aq = [rng.randrange(1 << len(monomials(nw))) for _ in range(m)]
        for w in range(1 << nw):
            rows = [sum((((c & 1) ^ (((c >> 1) & w).bit_count() & 1))) << j
                        for j, c in enumerate(row)) for row in coeffs]
            a = [evaluate(q, w, monomials(nw)) for q in aq]
            sol = affine_solve(list(zip(rows, a)), nu)
            expected = 0 if sol is None else 1 << (nu - rank(rows))
            actual = sum(all(((row & u).bit_count() & 1) == b
                             for row, b in zip(rows, a)) for u in range(1 << nu))
            assert actual == expected
            report['isotropic_block_checks'] += 1
    for z in (0, 1):
        assert rank([(z << 1) | z, (1 << 1) | z]) < 2
    # In F_4, alpha^2=alpha+1, so alpha^2+alpha=1.
    assert (3 ^ 2) == 1
    report['symbolic_rank_counterexample'] = True
    output = Path(__file__).with_name('quadratic_fourier_verification.json')
    output.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
