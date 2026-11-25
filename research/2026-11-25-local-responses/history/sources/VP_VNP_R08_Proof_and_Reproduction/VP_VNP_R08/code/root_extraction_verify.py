"""Exact checks for finite recovery of a regular scalar polynomial root.

Report: report/VP_VNP_R08.pdf, Section 4.6. These instances check the
2d-1 truncation boundary and the physical shift used for a multiple factor;
they do not prove the general lemma. Requires SymPy, as pinned in the
package's requirements.txt. Run code/reproduce_all.py to save the JSON
result under validation.
"""

if not __debug__:
    raise RuntimeError("Run without -O/-OO; these exact checks require assert.")

import json
import sympy as s

x, y, t = s.symbols('x y t')
rows = []

def trunc(f, degree):
    return s.expand(sum(
        coef*x**powers[0]
        for powers, coef in s.Poly(s.expand(f), x).terms()
        if powers[0] <= degree
    ))

def lagrange(P, degree, upper=None):
    G = y-P
    upper = 2*degree-1 if upper is None else upper
    ans = 0
    for m in range(1, upper+1):
        term = s.Poly(s.expand(G**m), y).coeff_monomial(y**(m-1))/m
        ans = trunc(ans+term, degree)
    return s.expand(ans)

def implicit_iteration(P, degree):
    phi = s.Integer(0)
    G = y-P
    for _ in range(degree+1):
        phi = trunc(G.subs(y, phi), degree)
    assert trunc(P.subs(y, phi), degree) == 0
    return phi

for P, degree, label in [
    (y-x-y*y, 6, 'Catalan: cutoff 2d-1 is attained'),
    ((1+x)*y-x-y*y, 6, 'mixed physical-state term'),
    (y-x-y*y-y**3, 5, 'quadratic and cubic feedback'),
    (y-x*y-x**3-y**3, 7, 'source starts at degree three'),
]:
    lhs = lagrange(P, degree)
    rhs = implicit_iteration(P, degree)
    ok = s.expand(lhs-rhs) == 0
    assert ok, (label, lhs, rhs)
    rows.append({'case': label, 'degree': degree, 'pass': ok,
                 'truncated_root': str(lhs)})

P = y-x-y*y
for degree in range(2, 7):
    missing = s.expand(lagrange(P, degree)-lagrange(P, degree, 2*degree-2))
    expected = s.catalan(degree-1)*x**degree
    assert missing == expected
    rows.append({'case': 'one-term-too-short loses Catalan coefficient',
                 'degree': degree, 'pass': True, 'lost_term': str(missing)})

# The original seed is singular even after removing the repeated factor.
# A generic physical shift restores a simple root without changing the
# polynomial being recovered after undoing that shift.
p = x*x+x
q = p+x
ann = (t-p)**2*(t-q)
P0 = s.diff(ann, t)
assert s.diff(P0,t).subs({x:0,t:0}) == 0
a = s.Integer(1)
b = p.subs(x,a)
c = s.diff(P0,t).subs({x:a,t:b})
assert c != 0
normalized = s.expand(P0.subs({x:x+a,t:y+b}, simultaneous=True)/c)
assert normalized.subs({x:0,y:0}) == 0
assert s.diff(normalized,y).subs({x:0,y:0}) == 1
phi = lagrange(normalized,2)
recovered = s.expand(phi.subs(x,x-a)+b)
assert recovered == p
rows.append({'case':'multiple factor, singular old seed, generic shift',
             'pass':True,'normalized_equation':str(normalized),
             'recovered_polynomial':str(recovered)})

print(json.dumps({'status': 'passed', 'checks': rows},
                 ensure_ascii=False, indent=2))
