"""Independent exact Casimir witness for quartics of multiplication cost <=2."""
from fractions import Fraction as Q
from math import factorial, prod
from itertools import combinations_with_replacement
from collections import Counter, defaultdict

D, d = 3, 4
orbits = list(combinations_with_replacement(range(d+1), D))

def size(k):
    return factorial(D) // prod(factorial(c) for c in Counter(k).values())

def metric(k):
    return Q(prod(factorial(d-j) * factorial(j) for j in k), size(k))

def E(k, up):
    result = defaultdict(int)
    for a in range(D):
        c = k[a] if up else d-k[a]
        if c:
            t = list(k)
            t[a] += -1 if up else 1
            result[tuple(sorted(t))] += c
    return result

def casimir(k):
    result = defaultdict(int)
    w = sum(k)
    result[k] = (d*D-w)**2 + w*w
    for up in (True, False):
        for t, a in E(k, up).items():
            for u, b in E(t, not up).items():
                result[u] += a*b
    return result

def apply(v, op):
    result = defaultdict(Q)
    for k, a in v.items():
        for t, b in op(k).items():
            result[t] += a*b
    return {k: a for k, a in result.items() if a}

def add(u, v, a=Q(1), b=Q(1)):
    return {k: a*u.get(k,0) + b*v.get(k,0)
            for k in set(u) | set(v)
            if a*u.get(k,0) + b*v.get(k,0)}

def project_9_3(v):
    for c in (156,112,84,72):
        v = add(apply(v,casimir), v, Q(1,96-c), Q(-c,96-c))
    return v

def inner(u, v):
    return sum(u.get(k,0) * v.get(k,0) * metric(k) for k in orbits)

columns = {k: project_9_3({k: Q(1)}) for k in orbits}
assert sum(columns[k].get(k,0) for k in orbits) == 7
for k, col in columns.items():
    assert project_9_3(col) == col
for a in orbits:
    for b in orbits:
        assert columns[a].get(b,0)*metric(b) == columns[b].get(a,0)*metric(a)

# p=x^4+y^4, in the orbit-average basis.
q = {k: Q(size(k)) for k in orbits if all(i in (0,4) for i in k)}
p = project_9_3(q)
assert inner(p,p) == inner(q,p) == Q(110592,5)
assert inner(q,q) == 110592
assert inner(p,p)/inner(q,q) == Q(1,5)

# Exact symbolic annihilation of ALL binary quadratic squares.  Coefficients of
# (a*x^2+b*x*y+c*y^2)^2 as polynomials in a,b,c are represented by dictionaries.
coeffs = [
    {(2,0,0):Q(1)},
    {(1,1,0):Q(2)},
    {(0,2,0):Q(1),(1,0,1):Q(2)},
    {(0,1,1):Q(2)},
    {(0,0,2):Q(1)},
]

def multiply(u,v):
    result = defaultdict(Q)
    for a,c in u.items():
        for b,e in v.items():
            result[tuple(x+y for x,y in zip(a,b))] += c*e
    return {a:c for a,c in result.items() if c}

symbolic_result = defaultdict(lambda:defaultdict(Q))
for k in orbits:
    polynomial = {(0,0,0):Q(size(k))}
    for j in k:
        polynomial = multiply(polynomial, coeffs[j])
    for t,c in columns[k].items():
        for alpha,b in polynomial.items():
            symbolic_result[t][alpha] += c*b
assert all(c == 0 for poly in symbolic_result.values() for c in poly.values())

print('PASS: rank-7 Casimir projector is idempotent and Fischer self-adjoint on all 35 dimensions.')
print('PASS: projector annihilates every binary quadratic square, by symbolic parameter coefficients.')
print('PASS: normalized expectation on x^4+y^4 is exactly 1/5.')
