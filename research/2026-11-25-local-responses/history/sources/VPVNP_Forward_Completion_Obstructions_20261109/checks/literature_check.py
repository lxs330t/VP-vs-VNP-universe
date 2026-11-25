#!/usr/bin/env python3
"""Exact finite checks for output-observation camouflage; not a general lower-bound proof."""
import itertools
import json
from fractions import Fraction
from pathlib import Path

# H = K_{3,3}; nine independently typed edge groups, alphabet {0,1}.
edges = [(u,v) for u in range(3) for v in range(3,6)]
assignments = list(itertools.product(range(2), repeat=6))
# Number vertices little-endian, so assignment index gives sum phi(v)*2**v.
assignments.sort(key=lambda phi: sum(phi[v]*(2**v) for v in range(6)))
legal_words = [tuple(2*phi[u]+phi[v] for u,v in edges) for phi in assignments]
assert len(set(legal_words)) == 64

def target_eval(z):
    return sum(z**i for i in range(64))

# At group e=uv substitute X^(e)_(a,b) = t**(a*2**u+b*2**v).
# Every vertex has degree 3, so legal assignment index i evaluates to (t**3)**i.
points_t = [0,1,-1,2]
z_points = [t**3 for t in points_t]
c3 = Fraction(target_eval(8)-2241, 504)
coeffs = [Fraction(1), Fraction(32)-c3, Fraction(31), c3]

def sparse_eval(z):
    return sum(c*z**i for i,c in enumerate(coeffs))

assert all(sparse_eval(z) == target_eval(z) for z in z_points)
assert sparse_eval(27) != target_eval(27)
assert all(c != 0 for c in coeffs)
# Four legal words only, so all illegal coefficients vanish exactly.
sparse_coefficients = {legal_words[i]: coeffs[i] for i in range(4)}
legal_set = set(legal_words)
assert all(w in legal_set for w in sparse_coefficients)
assert len(sparse_coefficients)==4
r=4
k=len(edges)
state_budget=2+r*(k-1)
# A shared-source/shared-sink sum of four monomial paths has exactly this count.
assert state_budget==34

# ε-elimination identity for a scalar DAG and two variable transitions.
# Polynomial matrix entries checked symbolically, preserving remaining group type.
import sympy as sp
x,y = sp.symbols('x y')
A0=sp.zeros(6); A0[1,0]=2; A0[4,3]=3
Ax=sp.zeros(6); Ax[2,0]=5*x; Ax[2,1]=7*x
Ay=sp.zeros(6); Ay[3,2]=11*y; Ay[5,2]=13*y
A0[5,4]=17
I=sp.eye(6); Q=(I-A0).inv()
original=(I-A0-Ax-Ay).inv()[5,0]
rewritten=((I-Q*(Ax+Ay)).inv()*Q)[5,0]
assert sp.expand(original-rewritten)==0
assert original==10906*x*y

out={
    'graph':'K_3,3', 'alphabet':2, 'groups':k,
    'target_legal_coefficients':64,
    'sparse_legal_coefficients':4,
    'matching_evaluation_t':points_t,
    'sparse_coefficients':[str(c) for c in coeffs],
    'illegal_coefficients_all_zero':True,
    'disagrees_at_t_3':True,
    'typed_ABP_state_budget':state_budget,
    'epsilon_elimination_identity':True,
    'epsilon_example_output':str(original),
    'scope':'Finite exact checks only; neither an exact graph-target computation nor a lower-bound theorem.'
}
print(json.dumps(out,ensure_ascii=False,indent=2))
