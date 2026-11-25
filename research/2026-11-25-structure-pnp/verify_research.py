"""Exact finite checks for SIY_Structure_PNP_20261125.md. General results rely on the written proofs."""
from itertools import combinations
from math import comb
import sympy as s


def annihilator(j, n=4):
    a = s.zeros(2**n)
    for idx in range(2**n):
        bits = [(idx >> (n - 1 - i)) & 1 for i in range(n)]
        if bits[j]:
            out = idx - 2 ** (n - 1 - j)
            a[out, idx] = (-1) ** sum(bits[:j])
    return a


a = [annihilator(j) for j in range(4)]
majoranas = []
for aj in a:
    majoranas.extend((aj + aj.T, s.I * (aj.T - aj)))

crossing = s.zeros(16, 1)
for index in (0, 5, 10, 15):
    crossing[index, 0] = s.Rational(1, 2)
magic = s.zeros(16, 1)
magic[0, 0] = magic[15, 0] = 1 / s.sqrt(2)

K = a[0].T * a[2].T - a[2] * a[0]
U = s.eye(16) - K / s.sqrt(2) + (1 - 1 / s.sqrt(2)) * K**2
assert K**3 == -K
assert s.simplify(U.H * U) == s.eye(16)
assert s.simplify(U * crossing - magic) == s.zeros(16, 1)

# The sixteen degree-0/1/2 Majorana states used in the source's finite-copy lemma.
sets = [()] + [(j,) for j in range(8)] + [
    (0, 1), (0, 2), (1, 2), (0, 4), (1, 4), (0, 6), (1, 6)
]
columns = []
for indices in sets:
    op = s.eye(16)
    for j in indices:
        op = op * majoranas[j]
    columns.append(op * magic)
F = s.Matrix.hstack(*columns)
assert s.simplify(F.H * F) == s.eye(16)

# The crossing has Pluecker defect 2; the signed crossing has defect zero.
def defect(sig):
    return sig[0] * sig[15] - sig[12] * sig[3] + sig[10] * sig[5] - sig[9] * sig[6]

C = [s.Integer(0)] * 16
for index in (0, 5, 10, 15):
    C[index] = s.Integer(1)
FC = C.copy()
FC[15] = -1
assert defect(C) == 2
assert defect(FC) == 0
assert all(C[i] == FC[i] + (2 if i == 15 else 0) for i in range(16))

# Independent integer coefficient checks for the Hermite flat map.
t = s.symbols("t")
for h in range(0, 7):
    sh = sum((-1)**k * comb(h+k, k) * comb(2*h+1, h-k) * t**(h+k+1)
             for k in range(h+1))
    assert sh.subs(t, 0) == 0
    assert sh.subs(t, 1) == 1
    for order in range(1, h+1):
        d = s.diff(sh, t, order)
        assert d.subs(t, 0) == d.subs(t, 1) == 0

# Check the elementary coefficient estimates on a finite range, independently
# of the symbolic proof in the report.
for k in range(1, 31):
    D = sum(comb(k, j)**2 * 7**j for j in range(k+1))
    B = sum(comb(4*k, k-2*q) for q in range(k//2+1))
    assert 8*B <= 9*comb(4*k, k)
    assert comb(4*k, k) * 27**k <= 256**k
    # Cauchy gives D*(k+1) >= (1+sqrt(7))**(2*k); exact sign test.
    assert s.sign(s.expand(D*(k+1) - (1+s.sqrt(7))**(2*k))) >= 0

print("PASS: exact crossing-to-GHZ Gaussian unitary; 16 Majorana columns orthonormal;")
print("PASS: ordinary/signed crossing Pluecker defects and 2-term correction;")
print("PASS: Hermite flattening coefficient identities h=0..6;")
print("PASS: coefficient inequalities k=1..30 (asymptotic argument is analytic).")
print("elementary exponential base =", s.N(27*(1+s.sqrt(7))**2/256, 16))

# Three-cut coefficient flattenings for the scalar Pluecker seed.
from itertools import product, permutations
from pathlib import Path
import json

x, y, u, v = s.symbols('x y u v')
variables = (x, y, u, v)
seed = ((v-x)*(u-y), (u-x)*(v-y), (x-y)*(u-v))
assert s.expand(seed[0]-seed[1]+seed[2]) == 0

def flatten(poly, left):
    right = [i for i in range(4) if i not in left]
    p = s.Poly(poly, *variables)
    result = s.zeros(4)
    for aidx, abits in enumerate(product((0, 1), repeat=2)):
        for bidx, bbits in enumerate(product((0, 1), repeat=2)):
            exps = [0]*4
            for i, bit in zip(left, abits): exps[i] = bit
            for i, bit in zip(right, bbits): exps[i] = bit
            result[aidx, bidx] = p.coeff_monomial(tuple(exps))
    return result

cut_ranks = [[flatten(p, left).rank() for left in [(0,1),(0,2),(0,3)]] for p in seed]
assert cut_ranks == [[4,4,1],[4,1,4],[1,4,4]]

# Exact recurrence identity; no asymptotic conclusion is inferred from samples.
x0 = s.symbols('x0')
xl = x0
for ell in range(8):
    assert s.expand(xl-((3*x0+6)*2**ell-6*ell-2*x0-6)) == 0
    xl = 2*xl+6*ell+2*x0

# Direct mixed-jet checks at one off-cube center and all two-bit cube points.
Fxy = x+x*y+y**2
h = 3
q = (x*x-x)/2
Gxy = s.expand(Fxy*(1-q)**(h+1))
for b in product((0,1), repeat=2):
    assert Gxy.subs(dict(zip((x,y),b))) == Fxy.subs(dict(zip((x,y),b)))
for i in range(h+1):
    for j in range(h+1-i):
        assert s.diff(Gxy,x,i,y,j).subs({x:2,y:s.Rational(1,3)}) == 0

h = 2
def smooth(z):
    return sum((-1)**j*comb(h+j,j)*comb(2*h+1,h-j)*z**(h+j+1) for j in range(h+1))
FH = s.expand(Fxy.subs({x:smooth(x),y:smooth(y)}, simultaneous=True))
for b in product((0,1), repeat=2):
    at = dict(zip((x,y),b))
    assert FH.subs(at) == Fxy.subs(at)
    for i in range(h+1):
        for j in range(h+1-i):
            if i+j:
                assert s.diff(FH,x,i,y,j).subs(at) == 0

# The new restricted determinant-sum certificate, checked with symbolic weights.
def parity(perm):
    return (-1)**sum(perm[i] > perm[j] for i in range(3) for j in range(i+1,3))

even = [p for p in permutations(range(3)) if parity(p)==1]
odd = [p for p in permutations(range(3)) if parity(p)==-1]

def det_coefficients(W):
    return [parity(p)*s.prod(W[i,p[i]] for i in range(3)) for p in even+odd]

def linear_certificate(coeff):
    u1,u2,u3,v1,v2,v3 = coeff
    return s.Matrix([[u1,v1,0],[0,u2,v2],[v3,0,u3]])

weights = s.Matrix(3,3,s.symbols('w0:9'))
coeff = det_coefficients(weights)
assert s.expand(s.prod(coeff[:3])+s.prod(coeff[3:])) == 0
assert s.expand(linear_certificate(coeff).det()) == 0
Mtarget = linear_certificate([1]*6)
Msource = linear_certificate(det_coefficients(s.ones(3)))
assert Mtarget.det()==2 and Mtarget.rank()==3 and Msource.rank()==2

tensor_ranks = []
for blocks in (1,2,3):
    target = s.kronecker_product(*([Mtarget]*blocks))
    source_matrix = s.kronecker_product(*([Msource]*blocks))
    assert target.rank() == 3**blocks
    assert source_matrix.rank() == 2**blocks
    tensor_ranks.append({'blocks':blocks,'target':3**blocks,'source_example':2**blocks})

# Exact two-term complex-weight representation of permanent_3.
omega = (-1+s.I*s.sqrt(3))/2
Womega = s.ones(3)
for i in range(3): Womega[i,i] = omega
c1 = (-1-omega)/(1-omega)
c2 = 2/(1-omega)
for a1,a2 in zip(det_coefficients(s.ones(3)),det_coefficients(Womega)):
    assert s.simplify(c1*a1+c2*a2-1) == 0

# Frobenius-isometric certificate and the stated robust constant.
assert (Mtarget*Mtarget.T/6).eigenvals() == {s.Rational(2,3):1,s.Rational(1,6):2}
renyi_sum = s.Rational(2,3)**s.Rational(3,2)+2*s.Rational(1,6)**s.Rational(3,2)
assert s.simplify(renyi_sum**2) == s.Rational(25,54)
assert s.simplify(1/(2*renyi_sum**2)) == s.Rational(27,25)

# An explicit failure of the source-rank bound under general linear substitutions.
z = s.Matrix(3,3,s.symbols('z0:9'))
row_product = s.Poly(s.prod(sum(z[i,j] for j in range(3)) for i in range(3)), *list(z))
general_source_coeff = [row_product.coeff_monomial(s.prod(z[i,p[i]] for i in range(3))) for p in even+odd]
assert general_source_coeff == [1]*6
assert linear_certificate(general_source_coeff).rank() == 3

verification = {
    'status':'PASS',
    'date':'2026-11-25',
    'arithmetic':'exact symbolic rational/algebraic arithmetic',
    'sympy_version':s.__version__,
    'checks':[
        'Four-mode Gaussian unitary maps crossing to GHZ magic state',
        'Sixteen Majorana columns are exactly orthonormal',
        'Ordinary/signed crossing defects and two-term correction',
        'Hermite endpoint identities for h=0..6',
        'Known Gaussian-rank coefficient inequalities for k=1..30',
        'Pluecker identity and all nine cut ranks',
        'Closed recurrence formula checked symbolically for eight levels',
        'Off-cube mixed jets vanish through total order three',
        'All two-bit cube mixed positive jets vanish through total order two',
        'Arbitrary symbolic weights obey the Birkhoff cubic',
        'Linear determinant certificate vanishes identically on every symbolic source',
        'Tensor-product witness ranks checked for one, two, and three blocks',
        'Exact complex two-determinant representation of permanent_3',
        'Robust rank bound singular spectrum and 27/25 constant',
        'General-linear-substitution counterexample violates the restricted source bound'
    ],
    'pluecker_cut_ranks':cut_ranks,
    'determinant_tensor_ranks':tensor_ranks,
    'scope':'Finite checks supplement the written analytic proofs; they do not establish asymptotic claims, literature priority, or P vs NP.',
    'lean_build_performed':False
}
report_path = Path(__file__).with_name('VERIFICATION.json')
# Keep the separately executed suite's record when refreshing these checks.
if report_path.exists():
    previous = json.loads(report_path.read_text())
    if 'weighted_determinant_suite' in previous:
        verification['weighted_determinant_suite'] = previous['weighted_determinant_suite']
report_path.write_text(json.dumps(verification,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(verification,ensure_ascii=False,indent=2))
