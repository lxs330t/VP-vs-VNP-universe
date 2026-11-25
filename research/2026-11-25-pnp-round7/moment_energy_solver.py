"""Exact correlation-order/energy-moment solver for Boolean quadratic systems.

Polynomials use Round 6's packed coefficient convention: constant, linear bits,
then pair coefficients in lexicographic order.  All computation is exact.
The solver enumerates low *constraint-parity* correlations; it does not assert
that F2 quadratic degree equals real input-Walsh degree.

The runtime is polynomial times sum_{j<=min(2s,m)} binom(m,j), where s is the
number of distinct attained energies H=sum_i q_i.  Although s <= m+1, this
correlation count can be exponential.  Prony/Hankel and Christoffel methods
are classical; this file provides their explicit quadratic-Gauss interface.
"""
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from math import comb, factorial
from pathlib import Path
import sys


_backend = Path(__file__).resolve().parent.parent / "2026-11-25-pnp-round6"
if not _backend.is_dir():
    raise ImportError("This module requires the sibling Round 6 solver directory")
sys.path.insert(0, str(_backend))
from quadratic_fourier_solver import (  # noqa: E402
    encode_polynomial as encode, evaluate, gauss_sum, monomial_masks,
)


def rref(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return a, []
    pivots, row = [], 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        scale = a[row][col]
        a[row] = [v / scale for v in a[row]]
        for i in range(len(a)):
            if i != row and a[i][col]:
                scale = a[i][col]
                a[i] = [v - scale * w for v, w in zip(a[i], a[row])]
        pivots.append(col)
        row += 1
        if row == len(a):
            break
    return a, pivots


def nullspace(matrix):
    a, pivots = rref(matrix)
    n = len(matrix[0]) if matrix else 0
    basis = []
    for free in range(n):
        if free not in pivots:
            v = [Fraction(0)] * n
            v[free] = Fraction(1)
            for j, p in enumerate(pivots):
                v[p] = -a[j][free]
            basis.append(v)
    return basis


def solve_linear(matrix, rhs):
    n = len(matrix[0]) if matrix else 0
    a, pivots = rref([list(row) + [b] for row, b in zip(matrix, rhs)])
    if n in pivots:
        return None
    out = [Fraction(0)] * n
    for i, p in enumerate(pivots):
        out[p] = a[i][-1]
    return out


def polynomial_value(coefficients, x):
    out = Fraction(0)
    for c in reversed(coefficients):
        out = out * x + c
    return out


class EnergyMoments:
    def __init__(self, equations, n):
        if not isinstance(n, int) or n < 0:
            raise ValueError('n must be nonnegative')
        self.qs, self.n = tuple(equations), n
        size = len(monomial_masks(n))
        if any(not isinstance(q, int) or q < 0 or q.bit_length() > size for q in self.qs):
            raise ValueError('invalid quadratic encoding')
        self.m = len(self.qs)
        self.levels = []
        self.gauss_calls = 0

    def ensure_levels(self, degree):
        for j in range(len(self.levels), min(degree, self.m) + 1):
            total = 0
            for subset in combinations(range(self.m), j):
                q = 0
                for i in subset:
                    q ^= self.qs[i]
                total += gauss_sum(q, self.n)
                self.gauss_calls += 1
            self.levels.append(Fraction(total, 1 << self.n))

    def moments(self, degree):
        self.ensure_levels(degree)
        factorial_moments = []
        for a in range(min(degree, self.m) + 1):
            value = sum(((-1) ** j) * comb(self.m - j, a - j) * self.levels[j]
                        for j in range(a + 1)) / (1 << a)
            factorial_moments.append(value * factorial(a))
        # x^r = sum_a S(r,a) (x)_a.
        stirling = [1]
        result = [Fraction(1)]
        for r in range(1, degree + 1):
            nxt = [0] * (r + 1)
            for a in range(1, r + 1):
                nxt[a] = (stirling[a - 1] if a - 1 < len(stirling) else 0)
                if a < len(stirling):
                    nxt[a] += a * stirling[a]
            stirling = nxt
            result.append(sum(stirling[a] * factorial_moments[a]
                              for a in range(min(r, self.m) + 1)))
        return result

    def gram(self, k):
        mu = self.moments(2 * k)
        return [[mu[a + b] for b in range(k + 1)] for a in range(k + 1)]

    def christoffel(self, k):
        """Return lambda_k(0) and an exact minimizing coefficient vector."""
        matrix = self.gram(k)
        for z in nullspace(matrix):
            if z[0]:
                p = [x / z[0] for x in z]
                return Fraction(0), p
        e0 = [Fraction(int(i == 0)) for i in range(k + 1)]
        v = solve_linear(matrix, e0)
        if v is None or v[0] <= 0:
            raise ArithmeticError('invalid PSD Gram solve')
        return 1 / v[0], [x / v[0] for x in v]


@dataclass(frozen=True)
class EnergyResult:
    satisfiable: bool
    count: int
    support: tuple
    probabilities: tuple
    annihilator: tuple
    support_size: int
    max_constraint_order: int
    gauss_calls: int


def solve_energy(equations, n):
    oracle = EnergyMoments(equations, n)
    for k in range(1, oracle.m + 2):
        matrix = oracle.gram(k)
        kernel = nullspace(matrix)
        if not kernel:
            continue
        if len(kernel) != 1 or not kernel[0][-1]:
            raise ArithmeticError('first singular Gram has wrong nullity/degree')
        g = tuple(x / kernel[0][-1] for x in kernel[0])
        support = tuple(e for e in range(oracle.m + 1) if polynomial_value(g, e) == 0)
        if len(support) != k:
            raise ArithmeticError('annihilator roots do not match support size')
        mu = oracle.moments(k - 1)
        weights = solve_linear([[e ** j for e in support] for j in range(k)], mu)
        if weights is None or any(w <= 0 for w in weights) or sum(weights) != 1:
            raise ArithmeticError('invalid recovered positive distribution')
        p0 = weights[support.index(0)] if 0 in support else Fraction(0)
        count = p0 * (1 << n)
        if count.denominator != 1:
            raise ArithmeticError('noninteger solution count')
        return EnergyResult(bool(p0), int(count), support, tuple(weights), g,
                            k, min(2 * k, oracle.m), oracle.gauss_calls)
    raise ArithmeticError('finite energy distribution did not close')


def restrict_first(q, n, bit):
    """Pin variable 0; keep original variables 1..n-1 in that order."""
    if n == 0 or bit not in (0, 1):
        raise ValueError('invalid pinning')
    mons = []
    for j, mask in enumerate(monomial_masks(n)):
        if not ((q >> j) & 1):
            continue
        if mask & 1 and bit == 0:
            continue
        mask >>= 1
        mons.append(tuple(i for i in range(n - 1) if mask & (1 << i)))
    return encode(n - 1, mons)


def find_witness(equations, n):
    """Self-reduce; restriction cannot add new attained energy values."""
    original = tuple(equations)
    qs = original
    if not solve_energy(qs, n).satisfiable:
        return None
    witness = 0
    for original_i in range(n):
        trial = tuple(restrict_first(q, n - original_i, 0) for q in qs)
        if solve_energy(trial, n - original_i - 1).satisfiable:
            qs = trial
        else:
            witness |= 1 << original_i
            qs = tuple(restrict_first(q, n - original_i, 1) for q in qs)
    if any(evaluate(q, witness, n) for q in original):
        raise ArithmeticError('witness lift failed')
    return witness
