"""Exact U(9) irrep weights in the three-copy cubic det/per examples.

Uses color gl_3 Casimirs on colored Bargmann polynomials, with exact integers.
The known multiplicity-free plethysm is used as an input, independently of this
finite operator calculation.  No claim of a circuit-complexity lower bound.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import permutations
from math import factorial, prod
from pathlib import Path
import json
from target_wick_moments import parity, polynomial

N = 9
D = 3


def add_into(q, p, scalar=1):
    for a, c in p.items():
        q[a] += scalar * c


def clean(p):
    return {a: c for a, c in p.items() if c}


def F(p, a, b, shift=0):
    q = defaultdict(int)
    if shift:
        add_into(q, p, shift)
    for alpha, coeff in p.items():
        for i in range(N):
            ib = i * D + b
            if alpha[ib]:
                beta = list(alpha)
                beta[ib] -= 1
                beta[i * D + a] += 1
                q[tuple(beta)] += coeff * alpha[ib]
    return clean(q)


def C2(p):
    q = defaultdict(int)
    for a in range(D):
        for b in range(D):
            add_into(q, F(F(p, b, a), a, b))
    return clean(q)


def Capelli3(p):
    q = defaultdict(int)
    for sigma in permutations(range(D)):
        term = p
        for col in reversed(range(D)):
            row = sigma[col]
            term = F(term, row, col, D - col - 1 if row == col else 0)
        add_into(q, term, parity(sigma))
    return clean(q)


def inner(p, q):
    if len(p) > len(q):
        p, q = q, p
    return sum(c * q.get(a, 0) * prod(factorial(i) for i in a)
               for a, c in p.items())


def initial(signed):
    p0 = polynomial(3, signed=signed)
    result = {(0,) * (N * D): 1}
    for col in range(D):
        q = {}
        for a, c in result.items():
            for beta, e in p0.items():
                alpha = list(a)
                for i, occupation in enumerate(beta):
                    alpha[i * D + col] += occupation
                q[tuple(alpha)] = c * e
        result = q
    return result


def solve(A, b):
    rows = [[Fraction(x) for x in row] + [Fraction(y)] for row, y in zip(A, b)]
    for j in range(len(rows)):
        pivot = next(i for i in range(j, len(rows)) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        factor = rows[j][j]
        rows[j] = [x / factor for x in rows[j]]
        for i in range(len(rows)):
            if i != j and rows[i][j]:
                factor = rows[i][j]
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[j])]
    return [row[-1] for row in rows]


def record(signed):
    p = initial(signed)
    c2p = C2(p)
    c2sq_p = C2(c2p)
    cap = Capelli3(p)
    moments = [inner(p, p), inner(p, c2p), inner(c2p, c2p),
               inner(c2p, c2sq_p), inner(p, cap)]
    # lambda: (9), (7,2), (6,3), (5,2,2), (4,4,1).
    c2_eig = [99, 67, 57, 39, 39]
    cap_eig = [0, 0, 0, 42, 30]
    matrix = [[x ** k for x in c2_eig] for k in range(4)] + [cap_eig]
    norms = solve(matrix, moments)
    weights = [x / moments[0] for x in norms]
    assert all(x >= 0 for x in weights)
    assert sum(weights) == 1
    expected_top = Fraction(61, 2520) if not signed else Fraction(1, 42)
    assert weights[0] == expected_top
    # Independent mixed/higher operator-moment checks, beyond the five equations
    # used to solve for weights.
    assert inner(c2p, cap) == 39 * moments[4]
    assert inner(cap, cap) == sum(w * x * x for w, x in zip(norms, cap_eig))
    output = dict(kind='determinant' if signed else 'permanent',
                  integer_moments= moments,
                  irrep_weights={str(lam): str(w) for lam, w in zip(
                      [(9,), (7, 2), (6, 3), (5, 2, 2), (4, 4, 1)], weights)},
                  support_sizes=[len(p), len(c2p), len(c2sq_p), len(cap)])
    print(output, flush=True)
    return output


if __name__ == '__main__':
    results = [record(False), record(True)]
    path = Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(results, indent=2))
    print('Exact checks passed:', path)
