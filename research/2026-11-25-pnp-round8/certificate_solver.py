"""Exact sparse output-Walsh certificates for quadratic Boolean systems.

This is a verifier and a finite-dictionary optimizer, not a universal small
certificate search algorithm.  A failed threshold returns UNKNOWN.
"""
from fractions import Fraction as F
from pathlib import Path
import sys

_here = Path(__file__).resolve().parent
_research = _here.parent
if not (_research / '2026-11-25-pnp-round6').is_dir():
    _research = _here.parent / 'VP-vs-VNP-universe' / 'research'
sys.path.insert(0, str(_research / '2026-11-25-pnp-round6'))
sys.path.insert(0, str(_research / '2026-11-25-pnp-round7'))
from quadratic_fourier_solver import encode_polynomial, evaluate, gauss_sum
from moment_energy_solver import nullspace, solve_linear


def character(mask, target):
    return 1 - 2 * ((mask & target).bit_count() & 1)


class ActualCorrelation:
    def __init__(self, equations, n):
        self.equations, self.n = tuple(equations), n
        self.m = len(self.equations)
        self.cache = {0: F(1)}

    def __call__(self, mask):
        if mask < 0 or mask >= 1 << self.m:
            raise ValueError('invalid output character')
        if mask not in self.cache:
            phase = 0
            for i, q in enumerate(self.equations):
                if mask >> i & 1:
                    phase ^= q
            self.cache[mask] = F(gauss_sum(phase, self.n), 1 << self.n)
        return self.cache[mask]


def squared_norm(oracle, terms):
    return sum((F(a) * F(b) * oracle(s ^ t)
                for s, a in terms.items() for t, b in terms.items()), F(0))


def target_value(terms, target=0):
    return sum((F(a) * character(s, target) for s, a in terms.items()), F(0))


def verify_unsat_certificate(equations, n, terms, target=0, approximate=False):
    """Sound exact certificate check; False means UNKNOWN, not SAT.

    Exact mode requires zero actual squared norm and nonzero target value.
    Approximate mode uses the universal nonempty-fiber mass 2**(-n).
    """
    oracle = ActualCorrelation(equations, n)
    value = target_value(terms, target)
    norm = squared_norm(oracle, terms)
    if not value:
        return False
    if norm < 0:
        raise ArithmeticError('actual norm cannot be negative')
    return norm < value * value / (1 << n) if approximate else norm == 0


def dictionary_christoffel(equations, n, masks, target=0):
    """Minimize E[p(Q)**2] over this explicit dictionary with p(target)=1."""
    masks = tuple(masks)
    if not masks or len(set(masks)) != len(masks):
        raise ValueError('dictionary must be nonempty and have distinct characters')
    oracle = ActualCorrelation(equations, n)
    gram = [[oracle(s ^ t) for t in masks] for s in masks]
    v = [F(character(s, target)) for s in masks]
    for z in nullspace(gram):
        value = sum((a * b for a, b in zip(v, z)), F(0))
        if value:
            terms = {s: a / value for s, a in zip(masks, z) if a}
            return F(0), terms, gram
    a = solve_linear(gram, v)
    if a is None:
        raise ArithmeticError('target vector should lie in the Gram range')
    denominator = sum((x * y for x, y in zip(v, a)), F(0))
    if denominator <= 0:
        raise ArithmeticError('invalid positive Gram norm')
    terms = {s: c / denominator for s, c in zip(masks, a) if c}
    return 1 / denominator, terms, gram


def punctured_quadratic_map(m):
    """Q=(x_1,...,x_d,1+x.y), d=m-1, with image all nonzero outputs."""
    if m < 2:
        raise ValueError('m must be at least two')
    d, n = m - 1, 2 * (m - 1)
    qs = [encode_polynomial(n, [(i,)]) for i in range(d)]
    qs.append(encode_polynomial(n, [()] + [(i, d + i) for i in range(d)]))
    return tuple(qs), n


def coupled_chain_map(t, shift_hole=True):
    """Adjacent two-plane chain built from the Round 7 nonzero-label gadget."""
    if t < 1:
        raise ValueError('t must be positive')
    n = 3 * t
    first, second = [], []
    for i in range(t):
        x, y, z = 3 * i, 3 * i + 1, 3 * i + 2
        first.append(encode_polynomial(n, [(), (x, y)]))
        second.append(encode_polynomial(n, [(), (x, z), (y, z)]))
    qs = [first[0]]
    qs.extend(second[i-1] ^ first[i] for i in range(1, t))
    qs.append(second[-1])
    hole = sum(1 << i for i in range(1, t))
    if shift_hole:
        qs = [q ^ ((hole >> i) & 1) for i, q in enumerate(qs)]
    return tuple(qs), n, hole


def minimal_support_polynomial(support):
    """Ascending coefficients of the monic product over supplied distinct roots."""
    result = [1]
    for root in sorted(set(support)):
        nxt = [0] * (len(result) + 1)
        for i, coefficient in enumerate(result):
            nxt[i] -= root * coefficient
            nxt[i+1] += coefficient
        result = nxt
    return tuple(result)
