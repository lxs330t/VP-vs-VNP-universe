"""Exact checks accompanying the proved cubic same-budget model gap.

Proves parameter-Jacobian dominance of the projected 3-product ternary
cubic map by an explicit 10-dimensional tangent basis. Checks the Hesse
decomposition in Q[omega]/(omega^2+omega+1), and Weyl-counts the determinant
isotypic multiplicity in Sym^12(Sym^3 C^3).
"""
from collections import defaultdict
from itertools import permutations
from math import comb
from pathlib import Path
import json

def add(a, b, scale=1):
    out = defaultdict(int, a)
    for k, c in b.items():
        out[k] += scale*c
    return {k: c for k, c in out.items() if c}

def mul(a, b):
    out = defaultdict(int)
    for u, c in a.items():
        for v, e in b.items():
            out[tuple(x+y for x, y in zip(u, v))] += c*e
    return {k: c for k, c in out.items() if c}

xs = [{tuple(int(i == j) for i in range(3)): 1} for j in range(3)]
cube_mons = [(a, b, 3-a-b) for a in range(4) for b in range(4-a)]
s = add(add(xs[0], xs[1]), xs[2])
mixed = [a for a in cube_mons if max(a) < 3]
tangent_basis = [{a: 1} for a in mixed] + [mul(mul(s, s), x) for x in xs]
assert len(mixed) == 7
# The seven mixed monomials are pivots. Modulo these, the last three
# tangent vectors have their respective pure-cube coordinates equal to I3.
pure = [(3, 0, 0), (0, 3, 0), (0, 0, 3)]
assert [[p.get(a, 0) for a in pure] for p in tangent_basis[7:]] == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]

# Pair (a,b) represents a+b omega in Z[omega]/(omega^2+omega+1).
def omul(z, w):
    a, b = z
    c, d = w
    return (a*c-b*d, a*d+b*c-b*d)

def opmul(a, b):
    out = defaultdict(lambda: (0, 0))
    for u, c in a.items():
        for v, e in b.items():
            key = tuple(x+y for x, y in zip(u, v))
            f, g = out[key]
            h, i = omul(c, e)
            out[key] = (f+h, g+i)
    return {k: c for k, c in out.items() if c != (0, 0)}

exps = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
one = (1, 0)
omega = (0, 1)
omega2 = (-1, -1)
factors = [dict(zip(exps, (one, one, one))),
           dict(zip(exps, (one, omega, omega2))),
           dict(zip(exps, (one, omega2, omega)))]
product3 = opmul(opmul(factors[0], factors[1]), factors[2])
expected = {a: one for a in pure}
expected[(1, 1, 1)] = (-3, 0)
assert product3 == expected

# Coefficient weights of Sym^12(Sym^3 C^3). Dynamic programming over
# the ten cubic monomials gives exact multiplicities for all nearby weights.
D = 12
rho = (2, 1, 0)
lam = (12, 12, 12)
targets = {}
for perm in permutations(range(3)):
    wrho = tuple(rho[perm[i]] for i in range(3))
    target = tuple(lam[i]+rho[i]-wrho[i] for i in range(3))
    sign = (-1)**sum(perm[i] > perm[j] for i in range(3) for j in range(i+1, 3))
    targets[target] = sign
max_coord = [max(a[i] for a in targets) for i in range(3)]
dp = {(0, 0, 0, 0): 1}
for mon in cube_mons:
    nxt = defaultdict(int)
    for (count, a, b, c), ways in dp.items():
        for t in range(D-count+1):
            wt = (a+t*mon[0], b+t*mon[1], c+t*mon[2])
            if all(wt[i] <= max_coord[i] for i in range(3)):
                nxt[(count+t,)+wt] += ways
    dp = nxt
counts = {str(t): dp.get((D,)+t, 0) for t in targets}
multiplicity = sum(sign*dp.get((D,)+t, 0) for t, sign in targets.items())
assert multiplicity == 2

result = {
    'classification_proved_in_report': 'Exact homogeneous MC<=3 cubic iff p=ell Q with rank(Q)<=4',
    'N3_exact_class_dimension': 8,
    'N3_projected_class_closure_dimension': 10,
    'projected_full_rank_tangent_basis': '7 mixed cubics at xyz plus s^2 x,s^2 y,s^2 z at s^3',
    'tangent_rank_over_Q': 10,
    'Hesse_identity_exact_Zomega': 'prod_j=0,1,2 (x+omega^j y+omega^(2j) z)=x^3+y^3+z^3-3xyz',
    'Fermat3_exact_MC': 4,
    'Fermat3_projected_MC': 3,
    'discriminant_certificate_degree': 12,
    'discriminant_GL3_partition': [12, 12, 12],
    'det12_isotypic_multiplicity': multiplicity,
    'weyl_formula_weight_counts': counts,
    'ambient_12copy_dimension': comb(21, 12),
    'status': 'Finite exact calibration; no new permanent asymptotic lower bound',
}
path = Path(__file__).resolve().parents[1]/'results/local_elimination3_cubic_gap.json'
path.write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
