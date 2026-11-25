"""Exact checks for the auxiliary-quadratic sector.

Report: report/VP_VNP_R08.pdf, Sections 2 and 3 (normal form, ABP
representation, degree/Hankel bounds, inertia, and the finite-jet caveat).
These finite instances audit signs, transposes, indices, and sharp examples;
they do not prove the general statements. Run code/reproduce_all.py to save
all four groups of exact results under the package's validation directory.
"""

if not __debug__:
    raise RuntimeError("Run without -O/-OO; these exact checks require assert.")

import json
import sympy as sp

x, y = sp.symbols("x y")
checks = []

for m in range(1, 9):
    reversal = sp.zeros(m)
    jordan = sp.zeros(m)
    for i in range(m):
        reversal[i, m - 1 - i] = 1
        if i + 1 < m:
            jordan[i, i + 1] = 1
    e1 = sp.eye(m)[:, 0]
    pencil = reversal * (sp.eye(m) - x * jordan)
    source = sp.I * sp.sqrt(2) * x**2 * e1
    value = sp.expand(-(source.T * pencil.inv() * source)[0] / 2)
    assert pencil == pencil.T
    assert sp.expand(pencil.det() - reversal.det()) == 0
    assert sp.expand(value - x ** (m + 3)) == 0
    transition = x * jordan
    moments = [
        sp.expand((source.T * transition**k * reversal * source)[0])
        for k in range(2 * m + 1)
    ]
    assert all(v == 0 for k, v in enumerate(moments) if k != m - 1)
    assert moments[m - 1] == -2 * x ** (m + 3)
    hankel = sp.Matrix(m, m, lambda i, j: moments[i + j])
    assert hankel.rank() == m
    assert sp.expand(
        hankel.det()
        - (-1) ** (m * (m - 1) // 2) * moments[m - 1] ** m
    ) == 0
    eigs = reversal.eigenvals()
    npos, nneg = eigs.get(sp.Integer(1), 0), eigs.get(sp.Integer(-1), 0)
    assert min(npos, nneg) == m // 2
    checks.append({"case": "sharp_monomial", "M": m, "degree": m + 3,
                   "value": str(value), "Hankel_rank": m,
                   "inertia": [int(npos), int(nneg)]})

    if m >= 2:
        em = sp.eye(m)[:, m - 1]
        mixed_source = x**2 * (e1 + em)
        mixed_moments = [
            sp.expand((mixed_source.T * transition**k * reversal * mixed_source)[0])
            for k in range(2 * m + 1)
        ]
        mixed_value = sp.expand(-sum(mixed_moments) / 2)
        mixed_hankel = sp.Matrix(m, m, lambda i, j: mixed_moments[i + j])
        assert mixed_hankel.rank() == m
        assert sp.degree(mixed_value, x) == m + 3
        assert mixed_value == -x**4 - x ** (m + 3) / 2
        checks.append({"case": "inhomogeneous_value", "M": m,
                       "value": str(mixed_value), "Hankel_rank": m})

# An affine-edge ABP with 5 vertices. Vertex 0 has value 1.
edge_weights = {(0, 1): x, (1, 2): y, (2, 3): x + y,
                (3, 4): x - y, (0, 3): x + 1, (1, 4): y + 2}
q = 4
W, c = sp.zeros(q), sp.zeros(q, 1)
for (u, v), weight in edge_weights.items():
    if u == 0:
        c[v - 1, 0] += weight
    else:
        W[v - 1, u - 1] += weight
D = sp.eye(q) - W
target = sp.eye(q)[:, q - 1]
p = sp.expand((target.T * D.inv() * c)[0])
K = sp.BlockMatrix([[sp.zeros(q), -D.T], [-D, sp.zeros(q)]]).as_explicit()
b = target.col_join(c)
critical_y = -K.inv() * b
assert sp.expand(-(b.T * K.inv() * b)[0] / 2 - p) == 0
assert sp.simplify(K.det()) == (-1) ** q

# Two affine changes of auxiliary coordinates eliminate source orders 0 and 1.
K0 = K.subs({x: 0, y: 0})
K1 = K - K0
b0 = b.subs({x: 0, y: 0})
y0 = -K0.inv() * b0
b_after_constant = b + K * y0
t = sp.symbols("t")
b1 = b_after_constant.applyfunc(
    lambda f: sp.expand(f.subs({x: t*x, y: t*y}, simultaneous=True)).coeff(t, 1)
)
y1 = -K0.inv() * b1
shift = y0 + y1
Q = sp.simplify(b + K * shift)
a_tilde = sp.expand((b.T * shift)[0] + (shift.T * K * shift)[0] / 2)
for entry in Q:
    assert all(sum(deg) == 2 for deg, coeff in sp.Poly(entry, x, y).terms() if coeff)
assert sp.Poly(a_tilde, x, y).total_degree() <= 3
assert sp.expand(a_tilde - (Q.T * K.inv() * Q)[0] / 2 - p) == 0
T = -K0.inv() * K1
assert sp.simplify(T.T * K0 - K0 * T) == sp.zeros(2*q)
d = sp.Poly(p, x, y).total_degree()
truncated = a_tilde - sum((Q.T * T**k * K0.inv() * Q)[0]
                         for k in range(d - 3)) / 2
assert sp.expand(truncated - p) == 0
checks.append({"case": "affine_ABP_and_normalization", "vertices": q + 1,
               "auxiliaries": 2*q, "degree": d, "value": str(p),
               "determinant_of_Hessian": str(K.det()),
               "normalized_pure_part": str(a_tilde),
               "normalized_quadratic_source": list(map(str, Q))})

# A single auxiliary state can have nonzero homogeneous components of every degree.
jet_value = -x**4 / (2 * (1 - x))
for d in range(4, 21):
    coeff = sp.series(jet_value, x, 0, d + 1).removeO().coeff(x, d)
    assert coeff == -sp.Rational(1, 2)
checks.append({"case": "jet_counterexample", "M": 1,
               "checked_degrees": [4, 20], "complete_value": str(jet_value)})

print(json.dumps({"status": "all exact checks passed", "checks": checks},
                 ensure_ascii=False, indent=2))
