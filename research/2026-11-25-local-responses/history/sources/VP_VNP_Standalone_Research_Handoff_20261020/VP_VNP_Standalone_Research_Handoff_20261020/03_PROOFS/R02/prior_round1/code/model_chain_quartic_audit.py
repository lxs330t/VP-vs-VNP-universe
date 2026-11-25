"""Independent Fischer/Riesz audit of the binary-quartic operator witness.

The oscillator implementation is loaded as the object under test.  The expected
projector is independently constructed from the five coefficient polynomials
J*c_j, with no use of the claimed multiplicity basis or 2x2 matrices.
"""
from fractions import Fraction as F
from math import factorial, prod
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
import runpy

orbits = list(combinations_with_replacement(range(5), 4))

def orbit_size(k):
    return factorial(4) // prod(factorial(t) for t in Counter(k).values())

def monomial_norm(k):
    return prod(factorial(4-j) * factorial(j) for j in k)

def metric(k):
    return F(monomial_norm(k), orbit_size(k))

def inner(u, v):
    return sum(u.get(k, 0) * v.get(k, 0) * metric(k) for k in orbits)

# Raw coefficient variables c_0,...,c_4, not binomial-normalized a,...,e.
J = {
    (0,2,4): F(1,6),
    (1,2,3): F(1,48),
    (0,3,3): F(-1,16),
    (1,1,4): F(-1,16),
    (2,2,2): F(-1,216),
}
riesz = []
norms = []
for j in range(5):
    phi = defaultdict(F)
    for k, c in J.items():
        phi[tuple(sorted(k + (j,)))] += c
    r = {k: c / monomial_norm(k) for k, c in phi.items()}
    riesz.append(r)
    norms.append(inner(r, r))

assert all(inner(riesz[i], riesz[j]) == 0 for i in range(5) for j in range(i))
constants = [1 / (norms[j] * factorial(4-j) * factorial(j)) for j in range(5)]
assert constants == [F(2985984, 7)] * 5

def expected_column(k):
    out = defaultdict(F)
    for r, nr in zip(riesz, norms):
        coefficient = r.get(k, 0) * metric(k) / nr
        for t, c in r.items():
            out[t] += coefficient * c
    return {t: c for t, c in out.items() if c}

source = Path(__file__).with_name('repr_binary_quartic.py')
with redirect_stdout(StringIO()):
    under_test = runpy.run_path(str(source))
actual_columns = under_test['Pcols']
for k in orbits:
    assert expected_column(k) == actual_columns[k], k

# Riesz evaluation identity: <r_j,p^4>=J(p)c_j exactly, for every p.
# Thus the expected projection gives C*|J(p)|^2*||p||_F^2.
print('PASS: all 70 exact oscillator columns equal the independently built J*c_j Riesz projector.')
print('Fischer Riesz norms:', [str(n) for n in norms])
print('Universal expectation constant:', constants[0])
print('The binomial-coordinate conventions and multiplicity-projector orientation are correct.')
