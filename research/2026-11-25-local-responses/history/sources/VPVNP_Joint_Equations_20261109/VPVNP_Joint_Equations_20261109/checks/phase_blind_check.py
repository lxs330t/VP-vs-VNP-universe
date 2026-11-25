"""Exact checks for literature.md; no numeric tolerance or inferred theorem."""

from itertools import chain, combinations
import json
from pathlib import Path
import sympy as sp


def powerset(items):
    return chain.from_iterable(combinations(items, r) for r in range(len(items) + 1))


lam = sp.symbols("lambda")
a = sp.Matrix([1, 1])
b = sp.Matrix([sp.Rational(1, 2), sp.Rational(1, 2)])
c = sp.Matrix([1, -1])
d = sp.Matrix([lam / 2, -lam / 2])
matrix = a * b.T + d * c.T
expected = sp.Matrix([[1 + lam, 1 - lam], [1 - lam, 1 + lam]]) / 2
assert matrix == expected
assert sp.factor(matrix.det()) == lam

arrows = {
    "s_x": a,
    "x_t": b,
    "s_y": c,
    "y_t": d,
}
choi_equal = {}
for name, coefficient in arrows.items():
    at_one = coefficient.subs(lam, 1)
    at_i = coefficient.subs(lam, sp.I)
    choi_equal[name] = at_one * at_one.conjugate().T == at_i * at_i.conjugate().T
assert all(choi_equal.values())

vertices = ("s", "x", "y", "t")
edges = (("s", "x"), ("x", "t"), ("s", "y"), ("y", "t"))
closed = []
for subset in powerset(vertices):
    selected = set(subset)
    if all(u not in selected or v in selected for u, v in edges):
        closed.append(list(subset))
assert len(closed) == 6

zero = sp.zeros(2)
d1 = sp.diag(1, 0)
d2 = sp.diag(0, 1)
d3 = sp.Matrix([[0, 1], [1, 0]])
blowup = sp.BlockMatrix([[zero, d1, d2], [-d1, zero, d3], [-d2, -d3, zero]]).as_explicit()
assert blowup.det() == 1

at_one = matrix.subs(lam, 1)
front_x = a * b.T
front_y = d.subs(lam, 1) * c.T
reynolds_x = sp.diag(*[front_x[j, j] for j in range(2)])
reynolds_y = sp.diag(*[front_y[j, j] for j in range(2)])
assert reynolds_x + reynolds_y == at_one
assert front_x.rank() + front_y.rank() == 2
assert reynolds_x.rank() + reynolds_y.rank() == 4

tau = sp.symbols("tau", nonzero=True)
diagonal_action = sp.diag(tau, 1)
orbit_x = diagonal_action * front_x * diagonal_action.inv()
orbit_y = diagonal_action * front_y * diagonal_action.inv()
assert sp.simplify(orbit_x + orbit_y - at_one) == sp.zeros(2)
leading_x = (tau * orbit_x).applyfunc(lambda expr: sp.limit(expr, tau, 0))
leading_y = (tau * orbit_y).applyfunc(lambda expr: sp.limit(expr, tau, 0))
assert leading_x + leading_y == sp.zeros(2)

report = {
    "matrix": str(matrix),
    "determinant": str(sp.factor(matrix.det())),
    "matrix_at_1": str(matrix.subs(lam, 1)),
    "matrix_at_i": str(matrix.subs(lam, sp.I)),
    "rank_at_1": matrix.subs(lam, 1).rank(),
    "rank_at_i": matrix.subs(lam, sp.I).rank(),
    "minimum_total_states_from_rank_lower_bound": 4,
    "per_arrow_full_letter_choi_equal": choi_equal,
    "successor_closed_subsets": closed,
    "skew_pencil_2x2_blowup_determinant": str(blowup.det()),
    "torus_reynolds_total_state_rank_before": 2 + front_x.rank() + front_y.rank(),
    "torus_reynolds_total_state_rank_after": 2 + reynolds_x.rank() + reynolds_y.rank(),
    "one_parameter_orbit_x": str(orbit_x),
    "one_parameter_orbit_y": str(orbit_y),
    "one_parameter_initial_sum": str(leading_x + leading_y),
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps(report, indent=2, ensure_ascii=False))
