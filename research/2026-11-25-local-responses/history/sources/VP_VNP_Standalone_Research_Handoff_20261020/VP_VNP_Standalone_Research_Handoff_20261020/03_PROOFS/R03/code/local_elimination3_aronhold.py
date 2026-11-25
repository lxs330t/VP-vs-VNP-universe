"""Construct normalized Aronhold invariants by exact Hessian-pencil algebra.

Works with a general ternary cubic and all ten independent coefficient
variables. No interpolation, floating arithmetic, or symbolic dependency.
The coefficient-ring identities are universal integer polynomial identities.
"""
from collections import defaultdict
from itertools import permutations, combinations
from pathlib import Path
import json
from fractions import Fraction
from math import factorial, prod

NVAR = 13
ZERO = (0,)*NVAR
mons = [(a, b, 3-a-b) for a in range(4) for b in range(4-a)]
def add(a, b, scale=1):
    out = defaultdict(int, a)
    for m, c in b.items(): out[m] += scale*c
    return {m: c for m, c in out.items() if c}
def mul(a, b):
    out = defaultdict(int)
    for u, c in a.items():
        for v, d in b.items():
            out[tuple(x+y for x,y in zip(u,v))] += c*d
    return {m: c for m,c in out.items() if c}
def scale(a, c): return {m: c*v for m,v in a.items() if c*v}
def diff(a, i):
    out = {}
    for m,c in a.items():
        if m[i]:
            n=list(m);n[i]-=1;out[tuple(n)]=c*m[i]
    return out
def parity(p): return (-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
def hess(a): return [[diff(diff(a,i),j) for j in range(3)] for i in range(3)]
def mixed_det(U,V,k):
    out={}
    for p in permutations(range(3)):
        for useV in combinations(range(3),k):
            term={ZERO:parity(p)}
            for i,j in enumerate(p):term=mul(term,V[i][j] if i in useV else U[i][j])
            out=add(out,term)
    return out
def divide_physical_coefficient(poly, alpha, coeff_index, scalar):
    out={}
    for m,c in poly.items():
        if m[:3]==alpha:
            assert m[3+coeff_index]>=1 and c%scalar==0
            n=list(m);n[:3]=[0,0,0];n[3+coeff_index]-=1
            out[tuple(n)]=c//scalar
    return out
def evaluate_coeff(poly, coeff):
    out=0
    for m,c in poly.items():
        assert m[:3]==(0,0,0)
        value=c
        for a,b in zip(m[3:],coeff):value*=b**a
        out+=value
    return out

p={a+tuple(int(i==j) for i in range(10)):1 for j,a in enumerate(mons)}
U=hess(p)
H=mixed_det(U,U,0)
V=hess(H)
K1=mixed_det(U,V,1)
chosen=mons.index((3,0,0))
S=divide_physical_coefficient(K1,(3,0,0),chosen,12)
assert K1==scale(mul(S,p),12)
K2=mixed_det(U,V,2)
Tnumerator=add(K2,scale(mul(S,H),12))
T=divide_physical_coefficient(Tnumerator,(3,0,0),chosen,48)
assert Tnumerator==scale(mul(T,p),48)
K3=mixed_det(U,V,3)
assert K3==add(scale(mul(mul(S,S),p),48),scale(mul(T,H),-16))
F1=mul(mul(S,S),S)
F2=mul(T,T)
D=add(F1,F2,-1)
xyz=[int(a==(1,1,1)) for a in mons]
fermat=[int(max(a)==3) for a in mons]
assert evaluate_coeff(S,xyz)==1
assert evaluate_coeff(T,xyz)==1
assert evaluate_coeff(S,fermat)==0
assert evaluate_coeff(T,fermat)==-5832
assert evaluate_coeff(D,xyz)==0
assert evaluate_coeff(D,fermat)==-34012224

# Hesse-family evaluations at many integer points are redundant with the
# proved symbolic identities, but verify normalization and signs.
hesse_checks=[]
for a,b in [(1,0),(0,1),(1,1),(1,-3),(2,5),(-2,3)]:
    coeff=[a*int(max(alpha)==3)+b*int(alpha==(1,1,1)) for alpha in mons]
    sv=b*(b**3-216*a**3)
    tv=b**6+540*a**3*b**3-5832*a**6
    dv=-1728*a**3*(b**3+27*a**3)**3
    assert evaluate_coeff(S,coeff)==sv
    assert evaluate_coeff(T,coeff)==tv
    assert evaluate_coeff(D,coeff)==dv
    hesse_checks.append({'a':a,'b':b,'S':sv,'T':tv,'Delta_normalized':dv})

root=Path(__file__).resolve().parents[1]/'results'
result={
    'general_cubic_coefficient_order':[list(a) for a in mons],
    'integer_symbolic_variables':NVAR,
    'S_coefficient_degree':4,'T_coefficient_degree':6,
    'normalized_discriminant_coefficient_degree':12,
    'S_sparse_terms':len(S),'T_sparse_terms':len(T),'Delta_sparse_terms':len(D),
    'universal_identity_K1':'[lambda^2 mu]H(lambda p+mu H)=12S p',
    'universal_identity_K2':'[lambda mu^2]H(lambda p+mu H)=48T p-12S H',
    'universal_identity_K3':'H(H)=48S^2 p-16T H',
    'exact_MC3_invariant_evaluation_image':'span((1,1)) in basis (S^3,T^2)',
    'exact_MC3_kernel_covector':[1,-1],
    'projected_MC3_two_point_evaluation_matrix':[[1,1],[0,34012224]],
    'projected_two_point_determinant':34012224,
    'warning':'Basis S^3,T^2 is not Fischer orthonormal; use the exact Riesz Gram below',
    'hesse_normalization_checks':hesse_checks,
    'status':'Exact finite multiplicity orientation; no asymptotic VP separation'
}
# Exact Riesz Gram on the two invariant directions for the natural Fischer
# metric on cubic monomials and its induced normalized symmetric tensor
# metric. This is a 2x2 calculation from sparse polynomials, not an ambient
# 293930-dimensional matrix construction.
single_metric=[prod(factorial(a) for a in alpha) for alpha in mons]
F=[F1,F2]
G=[[Fraction(0) for _ in range(2)] for _ in range(2)]
for beta in set(F1)|set(F2):
    occupation=beta[3:]
    weight=Fraction(prod(factorial(t) for t in occupation),
                    factorial(12)*prod(g**t for g,t in zip(single_metric,occupation)))
    for i in range(2):
        for j in range(2):G[i][j]+=F[i].get(beta,0)*F[j].get(beta,0)*weight
assert G[0][0]*G[1][1]>G[0][1]**2
delta_riesz_norm=G[0][0]+G[1][1]-2*G[0][1]
fermat_norm=18
fermat_projector_weight=Fraction(34012224**2,fermat_norm**12)/delta_riesz_norm
assert 0<fermat_projector_weight<=1
A=[[Fraction(64,281),Fraction(-217,281)],
   [Fraction(-64,281),Fraction(217,281)]]
for i in range(2):
    for j in range(2):
        assert sum(A[i][k]*A[k][j] for k in range(2))==A[i][j]
        assert sum(G[i][k]*A[k][j] for k in range(2))==sum(A[k][i]*G[k][j] for k in range(2))
        assert A[i][j]==Fraction(1 if i==0 else -1)*(G[0][j]-G[1][j])/delta_riesz_norm
assert [sum(A[i][j]*[217,64][j] for j in range(2)) for i in range(2)]==[0,0]
result.update({
    'Riesz_Gram_Fischer_in_basis_Scubed_Tsquared':[[str(v) for v in row] for row in G],
    'discriminant_Riesz_norm_squared':str(delta_riesz_norm),
    'Fermat_discriminant_rank1_projector_weight':str(fermat_projector_weight),
    'discriminant_projector_matrix_in_Riesz_basis':[[str(v) for v in row] for row in A],
    'exact_MC3_allowed_physical_image_vector_Riesz_coordinates':[217,64],
    'metric_convention':'Fischer <x^alpha,x^alpha>=alpha!; induced normalized Sym^12 tensor metric',
    'operator_identity':'A=|v_Delta><v_Delta|/||v_Delta||^2, exactMC3 annihilator in det^12 multiplicity2 block'
})
(root/'local_elimination3_aronhold.json').write_text(json.dumps(result,indent=2)+'\n')
def sparse(poly):return [{'exponents':list(m[3:]),'coefficient':c} for m,c in sorted(poly.items())]
(root/'local_elimination3_aronhold_polynomials.json').write_text(json.dumps({'coefficient_order':[list(a) for a in mons],'S':sparse(S),'T':sparse(T),'Delta':sparse(D)},separators=(',',':'))+'\n')
print(json.dumps(result,indent=2))
