"""Exact three-copy projector for binary-quartic two-multiplication outputs.
Standard-library only; all checks use Fraction arithmetic.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from collections import defaultdict,Counter
from math import factorial,prod
from functools import lru_cache
from pathlib import Path
import json
D=3;d=4
basis=list(combinations_with_replacement(range(d+1),D))

def orbit_size(k):return factorial(D)//prod(factorial(v) for v in Counter(k).values())
def metric(k):return Q(prod(factorial(d-j)*factorial(j) for j in k),orbit_size(k))
def inner(v,w):return sum(v.get(k,0)*w.get(k,0)*metric(k) for k in basis)
def add(v,w,a=Q(1),b=Q(1)):
    return {k:a*v.get(k,0)+b*w.get(k,0) for k in set(v)|set(w) if a*v.get(k,0)+b*w.get(k,0)}
@lru_cache(None)
def E(k,raising):
    out=defaultdict(int)
    for a in range(D):
        c=k[a] if raising else d-k[a]
        if c:
            t=list(k);t[a]+=-1 if raising else 1;out[tuple(sorted(t))]+=c
    return dict(out)
@lru_cache(None)
def C2(k):
    out=defaultdict(int);w=sum(k);out[k]=(d*D-w)**2+w*w
    for raising in [True,False]:
        for t,c in E(k,raising).items():
            for u,b in E(t,not raising).items():out[u]+=c*b
    return dict(out)
def apply(v,op):
    out=defaultdict(Q)
    for k,c in v.items():
        for t,b in op(k).items():out[t]+=c*b
    return {k:c for k,c in out.items() if c}
Cvals=[]
for w in range(d*D//2+1):
    mult=sum(sum(k)==w for k in basis)-sum(sum(k)==w-1 for k in basis)
    if mult:Cvals.append((((d*D-w)*(d*D-w+1)+w*(w-1)),mult))
assert Cvals==[(156,1),(112,1),(96,1),(84,1),(72,1)]

def projector(vec):
    out=vec
    for c,_ in Cvals:
        if c!=96:out=add(apply(out,C2),out,Q(1,96-c),Q(-c,96-c))
    return out
cols={k:projector({k:Q(1)}) for k in basis}
assert len(basis)==35
assert sum(cols[k].get(k,0) for k in basis)==7
for k,col in cols.items():assert apply(col,lambda j:cols[j])==col
for a in basis:
    for b in basis:assert cols[a].get(b,0)*metric(b)==cols[b].get(a,0)*metric(a)

def pure_copy(coeff):
    return {k:Q(orbit_size(k))*prod(coeff[j] for j in k) for k in basis if prod(coeff[j] for j in k)}
def conv(v,w):
    z=[Q(0)]*(len(v)+len(w)-1)
    for i,x in enumerate(v):
        for j,y in enumerate(w):z[i+j]+=x*y
    return z

def norm_form(coeff):return sum(c*c*factorial(d-j)*factorial(j) for j,c in enumerate(coeff))
# Every arbitrary quadratic square, not just linear-form squares.
for quadratic in [[1,2,3],[1,0,1],[2,-7,3],[Q(2,3),Q(-1,4),Q(5,7)]]:
    square=conv(quadratic,quadratic)
    assert not projector(pure_copy(square))
# Full symbolic verification in quadratic coefficients: parameter polynomial spans.
span_by_param=defaultdict(lambda:defaultdict(Q))
# square quartic coefficient polys indexed by exponents of (a,b,c).
u=[{(1,0,0):Q(1)},{(0,1,0):Q(1)},{(0,0,1):Q(1)}]
def poly_mul(a,b):
    out=defaultdict(Q)
    for x,c in a.items():
        for y,e in b.items():out[tuple(i+j for i,j in zip(x,y))]+=c*e
    return dict(out)
sq=[defaultdict(Q) for _ in range(5)]
for i,a in enumerate(u):
    for j,b in enumerate(u):
        for m,c in poly_mul(a,b).items():sq[i+j][m]+=c
for k in basis:
    pol={(0,0,0):Q(1)}
    for j in k:pol=poly_mul(pol,sq[j])
    for m,c in pol.items():span_by_param[m][k]+=orbit_size(k)*c
assert len(span_by_param)==28
for vec in span_by_param.values():assert not projector(vec)
# Source span rank exactly28, prove by exact elimination.
mat=[[v.get(k,Q(0)) for k in basis] for v in span_by_param.values()]
rank=0
for j in range(len(basis)):
    ids=[i for i in range(rank,len(mat)) if mat[i][j]]
    if not ids:continue
    mat[rank],mat[ids[0]]=mat[ids[0]],mat[rank]
    f=mat[rank][j];mat[rank]=[x/f for x in mat[rank]]
    for i in range(rank+1,len(mat)):
        if mat[i][j]:
            f=mat[i][j];mat[i]=[x-f*y for x,y in zip(mat[i],mat[rank])]
    rank+=1
assert rank==28

target=[Q(1),Q(0),Q(0),Q(0),Q(1)]
t= pure_copy(target);At=projector(t)
norm=inner(t,t);value=inner(t,At)
assert value==inner(At,At)>0
assert norm==48**3
print('35D projector: exact rank7, idempotent, Fischer Hermitian')
print('All quadratic squares: exact symbolic coefficient span rank28, annihilated')
print('p=x^4+y^4: norm^6=',norm,'expectation=',value,'normalized=',value/norm)
# The forbidden direction is a classical degree-three sextic covariant.
# Define raw coefficients for T=Jacobian(p,Hessian(p)).
# Symbolic x,y polynomial dictionaries are unnecessary for this calibration;
# target Hessian=144 x²y² and Jacobian=1152xy(x⁴-y⁴).
assert value/norm==Q(1,5)
summary={
 'dimension':35,'copy_count':3,'quartic_degree':4,
 'sector_lambda':[9,3],'Casimir_eigenvalue':96,
 'Casimir_spectrum':Cvals,
 'projector_rank':7,'quadratic_square_copy_span_rank':rank,
 'all_quadratic_squares_symbolically_annihilated':True,
 'target':'x^4+y^4','target_Fischer_norm_squared':'48',
 'target_copy_norm_squared':str(norm),
 'target_unnormalized_expectation':str(value),
 'target_normalized_expectation':str(value/norm),
 'arithmetic':'exact Fraction arithmetic',
 'cost_model':'At most two binary multiplication gates; free arbitrary linear combinations; homogeneous quartic output in two variables.',
 'limitation':'Every binary quartic has a three-multiplication circuit by factorization; no asymptotic VP lower bound.',
}
Path(__file__).with_name('repr_cost2_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
# Independent covariant realization T(p)=Jacobian(p,Hessian(p)).
def scale_poly(pol,c):return {k:c*v for k,v in pol.items() if c*v}
def add_poly(a,b,c=Q(1),e=Q(1)):
    return {k:c*a.get(k,0)+e*b.get(k,0) for k in set(a)|set(b) if c*a.get(k,0)+e*b.get(k,0)}
def conv_poly(a,b):
    z=[{} for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]=add_poly(z[i+j],poly_mul(x,y))
    return z
pvars=[]
for i in range(5):
    m=[0]*5;m[i]=1;pvars.append({tuple(m):Q(1)})
pdx=[scale_poly(pvars[i],4-i) for i in range(4)]
pdy=[scale_poly(pvars[i+1],i+1) for i in range(4)]
pdxx=[scale_poly(pvars[i],(4-i)*(3-i)) for i in range(3)]
pdyy=[scale_poly(pvars[i+2],(i+2)*(i+1)) for i in range(3)]
pdxy=[scale_poly(pvars[i+1],(3-i)*(i+1)) for i in range(3)]
ha=conv_poly(pdxx,pdyy);hb=conv_poly(pdxy,pdxy)
hess=[add_poly(x,y,1,-1) for x,y in zip(ha,hb)]
hdx=[scale_poly(hess[i],4-i) for i in range(4)]
hdy=[scale_poly(hess[i+1],i+1) for i in range(4)]
ta=conv_poly(pdx,hdy);tb=conv_poly(pdy,hdx)
tcov=[add_poly(x,y,1,-1) for x,y in zip(ta,tb)]
riesz=[]
for tj in tcov:
    vec={}
    for exponents,coefficient in tj.items():
        k=tuple(j for j,e in enumerate(exponents) for _ in range(e))
        vec[k]=coefficient/Q(prod(factorial(d-j)*factorial(j) for j in k))
    riesz.append(vec)
assert riesz[0]=={(0,0,3):Q(1,12),(0,1,2):Q(-1,4),(1,1,1):Q(1,6)}
assert inner(riesz[0],riesz[0])==20
for k in basis:
    out=defaultdict(Q)
    for j,rj in enumerate(riesz):
        Tjk=rj.get(k,0)*metric(k)
        nj=factorial(6-j)*factorial(j)
        for t,c in rj.items():out[t]+=Tjk*nj*c
    out={t:c for t,c in out.items() if c}
    assert out=={t:14400*c for t,c in cols[k].items()}
print('Covariant identity T†T=14400 P_(9,3): exact in all35 columns')
summary['covariant']='T(p)=Jacobian(p,Hessian(p))'
summary['covariant_norm_identity']='T†T=14400 P_(9,3)'
summary['highest_coefficient_Riesz_norm_squared']='20'
Path(__file__).with_name('repr_cost2_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
