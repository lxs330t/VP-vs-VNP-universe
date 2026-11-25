"""Exact example: polynomial critical value, no finite critical point at the target centre.

This audits why the centre-shift argument needs Laurent coefficients; it does
not prove the general algebraic-geometric transfer theorem. Requires SymPy.
"""
import sympy as s

if not __debug__:
    raise RuntimeError('Run without -O or -OO; checks use assert.')

x, u, v, t, z, U = s.symbols('x u v t z U')
A = x**3 + (x-1)*u*v + u
grad = s.Matrix([s.diff(A, u), s.diff(A, v)])
H = s.hessian(A, (u, v))
assert grad.subs({x:0, u:0, v:1}) == s.zeros(2, 1)
assert H.subs(x, 0).det() != 0
assert s.simplify(A.subs({u:0, v:1/(1-x)}) - x**3) == 0
# At x = 1 the first gradient equation is 1 = 0 for every finite u,v.
assert grad[0].subs(x,1) == 1
assert H.subs(x,1).det() == 0

for h in range(7):
    # The unique chosen branch is (u,v)=(0,-1/(t+zU)).
    vt = -sum((-z*U)**j/t**(j+1) for j in range(h+1))
    substitution = {x:1+t+z*U, u:0, v:vt}
    residual = grad.subs(substitution, simultaneous=True)
    assert all(s.expand(residual[i]).coeff(z,j) == 0
               for i in range(2) for j in range(h+1))
    value = s.expand(A.subs(substitution, simultaneous=True))
    for j in range(h+1):
        recovered = s.expand(value.coeff(z,j)).subs(t,0)
        expected = s.expand((1+z*U)**3).coeff(z,j)
        assert recovered == expected

print('PASS: regular seed at x=0; complete value P=x^3; no finite stationary point at x=1.')
print('PASS: divergent auxiliary v=-1/(t+zU), orders h=0..6, and all recovered jets at x=1.')

