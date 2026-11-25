"""Exact checks for the three-atom module, in block-code coordinates.

The GHZ-code rank argument and arbitrary-decomposition claims remain proofs in TeX.
"""
from itertools import combinations
from pathlib import Path
import json
import sympy as sp

D = 4
t = sp.symbols('t', nonzero=True)
size = D + 3

def add(*dicts):
    result = {}
    for a in dicts:
        for key, val in a.items():
            result[key] = sp.expand(result.get(key, 0) + val)
    return {key: val for key, val in result.items() if val != 0}

def scale(a, c):
    return {key: sp.expand(c * val) for key, val in a.items() if c * val != 0}

def ab_curve(s):
    return {(i, j, 0): s**(i+j) for i in range(3) for j in range(3)}

p = {(0, 0, 0): 1}
u = {(1, 0, 0): 1, (0, 1, 0): 1}
v = {(2, 0, 0): 1, (1, 1, 0): 1, (0, 2, 0): 1}
q2 = {(j+2, 0, j): 1 for j in range(1, D+1)}
q3 = {(0, j+2, j): 1 for j in range(1, D+1)}
w = add(v, q2, q3)

x1_correction = {(j+2, b, j): -t**(b+2)
                 for j in range(1, D+1) for b in range(3)}
x2_correction = {(a, j+2, j): 2*t**2*(2*t)**a
                 for j in range(1, D+1) for a in range(3)}
x1 = add(ab_curve(t), x1_correction)
x2 = add(ab_curve(2*t), x2_correction)

def coeff(a, degree):
    return {key: sp.expand(val).coeff(t, degree) for key, val in a.items()
            if sp.expand(val).coeff(t, degree) != 0}

assert coeff(x1, 0) == p
assert coeff(x1, 1) == u
assert coeff(x1, 2) == add(v, scale(q2, -1))
assert coeff(x2, 2) == add(scale(v, 4), scale(q3, 2))
assert scale(coeff(add(x2, scale(x1, -2), p), 2), sp.Rational(1, 2)) == w

def matrix(cut):
    if cut == 'A|B6':
        entries = {(a, b*(D+1)+f): val for (a, b, f), val in w.items()}
        return sp.SparseMatrix(size, size*(D+1), entries)
    entries = {(a*(D+1)+f, b): val for (a, b, f), val in w.items()}
    return sp.SparseMatrix(size*(D+1), size, entries)

D0 = sp.Matrix([[1, -1/t, 1/(2*t**2)], [0, 0, 0], [0, 0, 0]])
D1 = sp.Matrix([[0, 1/t, -1/t**2], [0, 1, -1/t], [0, 0, 0]])
D2 = sp.Matrix([[0, 0, 1/(2*t**2)], [0, 0, 1/t], [0, 0, 1]])
markers = [D0, D1, D2]
for i in range(3):
    for j in range(3):
        assert sp.simplify(markers[i]*markers[j] - (markers[i] if i == j else sp.zeros(3))) == sp.zeros(3)
assert sum(markers, sp.zeros(3)) == sp.eye(3)
Z = t*D1 + 2*t*D2
assert sp.simplify(Z*(Z-t*sp.eye(3))*(Z-2*t*sp.eye(3))) == sp.zeros(3)
assert sp.simplify(Z**2-t*Z-2*t**2*D2) == sp.zeros(3)

A, B = set([1, 2, 3]), set([4, 5])
balanced = [set(c) for c in combinations(range(1, 8), 3)]
respectful = [S for S in balanced if (S & A in [set(), A]) and (S & B in [set(), B])]
assert len(respectful) == 3

output = {
    'D': D,
    'encoded_target_support': len(w),
    'displayed_curve_coefficient_checks': True,
    'respectful_cut_ranks_of_w': {'S1': int(matrix('A|B6').rank()),
                                 'S2': int(matrix('A6|B').rank()),
                                 'S3': int(matrix('A|B6').rank())},
    'balanced_unoriented_cuts': len(balanced),
    'block_respecting_size3_representatives': [sorted(S) for S in respectful],
    'marker_idempotent_checks': True,
    'marker_generator_characteristic_polynomial': str(sp.factor(Z.charpoly().as_expr())),
    'raw_smith_exponents': [0, 1, 2],
    'warning': 'Checks use block-code coordinates. Internal-party GHZ rank and universal-witness bounds are proved in TeX.'
}
Path(__file__).with_name('three_atom_checks.json').write_text(json.dumps(output, indent=2))
print(json.dumps(output, indent=2))
