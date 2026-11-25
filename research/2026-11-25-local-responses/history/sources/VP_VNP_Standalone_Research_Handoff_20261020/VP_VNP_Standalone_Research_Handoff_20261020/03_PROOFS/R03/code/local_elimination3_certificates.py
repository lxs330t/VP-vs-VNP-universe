"""Exact low-case certificates for the rank-two gate ideal.

No symbolic-algebra dependency. All polynomial coefficients are integers.
Checks a general ternary symbolic Brill pullback and constructive sum-rank
minor certificates on exact integer matrices. These are calibrations, not
new asymptotic VP lower bounds.
"""
from collections import defaultdict
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import json

NV = 12  # physical x,y,z; six C entries; three linear-form coefficients
ZERO = (0,) * NV

def clean(p):
    return {a: c for a, c in p.items() if c}

def const(c):
    return {} if not c else {ZERO: c}

def var(i):
    a = [0] * NV
    a[i] = 1
    return {tuple(a): 1}

def add(a, b, scale=1):
    c = defaultdict(int, a)
    for k, v in b.items():
        c[k] += scale * v
    return clean(c)

def scale(a, c):
    return {k: v*c for k, v in a.items() if v*c}

def mul(a, b):
    c = defaultdict(int)
    for u, v in a.items():
        for s, t in b.items():
            c[tuple(i+j for i, j in zip(u, s))] += v*t
    return clean(c)

def power(a, n):
    out = const(1)
    for _ in range(n):
        out = mul(out, a)
    return out

def deriv(a, i):
    out = defaultdict(int)
    for mon, c in a.items():
        if mon[i]:
            dst = list(mon)
            dst[i] -= 1
            out[tuple(dst)] += c*mon[i]
    return clean(out)

def parity(p):
    return (-1)**sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))

def detpol(a):
    out = {}
    for p in permutations(range(len(a))):
        term = const(parity(p))
        for i, j in enumerate(p):
            term = mul(term, a[i][j])
        out = add(out, term)
    return out

def physical_coefficient(p, alpha):
    return {mon: c for mon, c in p.items() if mon[:3] == alpha}

xs = [var(i) for i in range(3)]
cs = [var(i) for i in range(3, 9)]
bs = [var(i) for i in range(9, 12)]
C = [[cs[0], cs[1], cs[2]], [cs[1], cs[3], cs[4]], [cs[2], cs[4], cs[5]]]
ell = {}
q = {}
for i in range(3):
    ell = add(ell, mul(bs[i], xs[i]))
    for j in range(3):
        q = add(q, mul(C[i][j], mul(xs[i], xs[j])))
p = mul(ell, q)
Hp = detpol([[deriv(deriv(p, i), j) for j in range(3)] for i in range(3)])
detC = detpol(C)
# b^T adj(C) b, with the transposed cofactor convention.
gamma = {}
for i in range(3):
    for j in range(3):
        rows = [r for r in range(3) if r != j]
        cols = [r for r in range(3) if r != i]
        minor = detpol([[C[r][s] for s in cols] for r in rows])
        gamma = add(gamma, mul(mul(bs[i], bs[j]), minor), (-1)**(i+j))
rhs_hessian = add(scale(mul(gamma, p), -8), scale(mul(detC, power(ell, 3)), 32))
assert Hp == rhs_hessian

gradient_term_counts = []
for i in range(3):
    lhs = add(mul(p, deriv(Hp, i)), mul(Hp, deriv(p, i)), -1)
    Cx_i = {}
    for j in range(3):
        Cx_i = add(Cx_i, mul(C[i][j], xs[j]))
    rhs = scale(mul(mul(detC, power(ell, 3)), add(mul(q, bs[i]), mul(ell, Cx_i), -1)), 64)
    assert lhs == rhs
    gradient_term_counts.append(len(lhs))

# Every coefficient pair of p wedge H(p) has its explicit det(C) factor.
mons3 = [(a, b, 3-a-b) for a in range(4) for b in range(4-a)]
pc = [physical_coefficient(p, a) for a in mons3]
hc = [physical_coefficient(Hp, a) for a in mons3]
ec = [physical_coefficient(power(ell, 3), a) for a in mons3]
wedge_nonzero = 0
for i, j in combinations(range(10), 2):
    # Physical degrees must be removed before multiplying coefficient polynomials.
    def strip(poly):
        return {ZERO[:3]+mon[3:]: c for mon, c in poly.items()}
    lhs = add(mul(strip(pc[i]), strip(hc[j])), mul(strip(pc[j]), strip(hc[i])), -1)
    rhs = scale(mul(detC, add(mul(strip(pc[i]), strip(ec[j])), mul(strip(pc[j]), strip(ec[i])), -1)), 32)
    assert lhs == rhs
    wedge_nonzero += bool(lhs)

def detint(a):
    """Fraction-free Bareiss with exact integer divisions."""
    n = len(a)
    if n == 0:
        return 1
    b = [row[:] for row in a]
    sign = 1
    old = 1
    for k in range(n-1):
        pivot = next((r for r in range(k, n) if b[r][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            b[k], b[pivot] = b[pivot], b[k]
            sign *= -1
        pvt = b[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                num = b[i][j]*pvt - b[i][k]*b[k][j]
                assert num % old == 0
                b[i][j] = num//old
        for i in range(k+1, n):
            b[i][k] = 0
        old = pvt
    return sign*b[-1][-1]

def constructive_certificate(m, seed):
    r = 2*m+1
    matrices = []
    for i in range(m):
        matrices.append([[((seed+11*i+3*min(a,b)+7*max(a,b)+a*b) % 13)-6 for b in range(r)] for a in range(r)])
    weights = [i+1-seed for i in range(m)]
    total = [[sum(weights[i]*matrices[i][a][b] for i in range(m)) for b in range(r)] for a in range(r)]
    lhs = detint(total)
    rhs = 0
    laplace_terms = 0
    nonzero_local_minor_terms = 0
    for owners in product(range(m), repeat=r):
        scalar = 1
        for owner in owners:
            scalar *= weights[owner]
        if not scalar:
            continue
        i = next(i for i in range(m) if owners.count(i) >= 3)
        K = [j for j in range(r) if owners[j] == i][:3]
        Kc = [j for j in range(r) if j not in K]
        mixed = [[matrices[owners[b]][a][b] for b in range(r)] for a in range(r)]
        for R in combinations(range(r), 3):
            Rc = [a for a in range(r) if a not in R]
            delta = detint([[matrices[i][a][b] for b in K] for a in R])
            tail = detint([[mixed[a][b] for b in Kc] for a in Rc])
            rhs += scalar*((-1)**(sum(R)+sum(K)))*delta*tail
            laplace_terms += 1
            nonzero_local_minor_terms += bool(delta*tail)
    assert lhs == rhs
    return {'m': m, 'minor_order': r, 'seed': seed, 'lhs': lhs, 'rhs': rhs,
            'laplace_terms': laplace_terms, 'nonzero_local_minor_terms': nonzero_local_minor_terms}

quadratic_checks = [constructive_certificate(m, seed) for m in (1, 2, 3) for seed in (2, 3)]
hilbert_checks = []
for s in range(1, 8):
    for t in range(0, 8):
        B = comb(s+t-1, t)
        dim = B*(B+1)//2
        # Degree <=2 has no 3-minor relations.
        if t <= 2:
            assert dim == comb(s*(s+1)//2+t-1, t)
        hilbert_checks.append({'s': s, 't': t, 'rank2_quotient_dimension': dim})

result = {
    'status': 'Exact calibrations; no asymptotic VP separation',
    'symbolic_integer_variable_count': NV,
    'general_ternary_hessian_identity': 'H(ell q)=-8(b^T adj(C)b)ell q+32det(C)ell^3',
    'hessian_expanded_monomials': len(Hp),
    'gradient_Brill_identity': 'p grad H-H grad p=64det(C)ell^3(qb-ell Cx)',
    'gradient_component_expanded_monomials': gradient_term_counts,
    'wedge_Brill_identity': '(ell q) wedge H(ell q)=32det(C)((ell q) wedge ell^3)',
    'all_wedge_coordinate_pairs_checked': 45,
    'nonzero_wedge_coordinate_pairs': wedge_nonzero,
    'quadratic_local_minor_certificate_checks': quadratic_checks,
    'hilbert_dimensions': hilbert_checks,
    'formal_bidegree': {'output_F_degree': 'D', 'pullback_C_degree': '(d-1)D',
                       'pullback_k_degree': 'D', 'minor_multiplier_C_degree': '(d-1)D-3'},
}
dest = Path(__file__).resolve().parents[1]/'results/local_elimination3_certificates.json'
dest.write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps({k: v for k, v in result.items() if k != 'hilbert_dimensions'}, indent=2))
