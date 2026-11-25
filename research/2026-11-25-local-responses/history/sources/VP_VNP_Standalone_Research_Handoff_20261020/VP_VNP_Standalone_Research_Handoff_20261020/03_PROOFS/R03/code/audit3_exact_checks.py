"""Independent exact Round3 audit. Standard library only.
Proofs are in agents/audit3.md; finite arithmetic checks are not substitutes.
"""
from pathlib import Path
import json
from itertools import permutations

ROOT=Path(__file__).resolve().parents[1]
N=3
zero=(0,)*N

def clean(p): return {e:c for e,c in p.items() if c}
def add(*ps):
    r={}
    for p in ps:
        for e,c in p.items(): r[e]=r.get(e,0)+c
    return clean(r)
def scale(p,c): return clean({e:c*v for e,v in p.items()})
def mul(p,q):
    r={}
    for e,c in p.items():
        for f,d in q.items():
            g=tuple(a+b for a,b in zip(e,f));r[g]=r.get(g,0)+c*d
    return clean(r)
def powp(p,k):
    r={tuple(0 for _ in next(iter(p))):1}
    for _ in range(k):r=mul(r,p)
    return r

def deriv(p,j):
    r={}
    for e,c in p.items():
        if e[j]:
            f=list(e);f[j]-=1;r[tuple(f)]=c*e[j]
    return r

def mons(n,d):
    if n==1:return [(d,)]
    return [(a,)+e for a in range(d,-1,-1) for e in mons(n-1,d-a)]

def rank_minor_mod(M,p):
    A=[[x%p for x in row] for row in M];n=len(A);m=len(A[0]);k=0;cols=[];orig=list(range(n));rows=[];det=1;sgn=1
    for j in range(m):
        i=next((i for i in range(k,n) if A[i][j]),None)
        if i is None:continue
        if i!=k:A[i],A[k]=A[k],A[i];orig[i],orig[k]=orig[k],orig[i];sgn=-sgn
        a=A[k][j];det=det*a%p;z=pow(a,-1,p)
        A[k]=[v*z%p for v in A[k]]
        for i in range(k+1,n):
            b=A[i][j]
            if b:A[i]=[(v-b*w)%p for v,w in zip(A[i],A[k])]
        rows.append(orig[k]);cols.append(j);k+=1
        if k==n:break
    return {'rank':k,'pivot_columns':cols,'pivot_original_rows':rows,'minor_determinant_mod':sgn*det%p,'prime':p}

x,y,z=[{tuple(int(j==k) for j in range(N)):1} for k in range(N)]
q=mul(x,y);q2=mul(z,add(x,y,z));A=add(x,y,scale(z,2));B=add(x,scale(y,2),scale(z,3))
p=add(mul(mul(q,A),B),powp(q,2),mul(q,q2),powp(q2,2))
# Parameters reproduce representation3's independent domination witness.
h1=q
h2=mul(add(z,h1),add(x,y,z,h1))
h3=mul(add(B,h2),add(h1,h2))
full=add(h2,h3)
assert {e:c for e,c in full.items() if sum(e)==4}==p
# All degree-seven monomials are in the gradient ideal: explicit full-row-rank minor.
outmons=mons(3,7);multmons=mons(3,4);grad=[deriv(p,j) for j in range(3)]
M=[]
for e in outmons:
    row=[]
    for g in grad:
        for b in multmons:
            a=tuple(u-v for u,v in zip(e,b))
            row.append(g.get(a,0) if min(a)>=0 else 0)
    M.append(row)
cert=rank_minor_mod(M,1009)
assert cert['rank']==len(outmons)==36
# Independent exact five-product Fermat circuit, using pairs for complex coefficients.
def cadd(a,b):return (add(a[0],b[0]),add(a[1],b[1]))
def cmul(a,b):return (add(mul(a[0],b[0]),scale(mul(a[1],b[1]),-1)),add(mul(a[0],b[1]),mul(a[1],b[0])))
X2=powp(x,2);Y2=powp(y,2);Z2=powp(z,2)
H4=cmul((X2,Y2),(X2,scale(Y2,-1)))
F=add(H4[0],powp(Z2,2));assert not H4[1]
assert F==add(powp(x,4),powp(y,4),powp(z,4))
# Explicit border degeneration, denominator cleared, in Q[x,y,z,u].
a,b,c,u=[{tuple(int(j==k) for j in range(4)):1} for k in range(4)]
U2=powp(u,2);U4=powp(u,4);Q=add(mul(a,c),scale(powp(b,2),-1));R=add(powp(c,2),mul(U4,powp(a,2)))
Ap=add(powp(add(c,mul(U2,a)),2),scale(mul(U2,powp(b,2)),-2))
Am=add(powp(add(c,scale(mul(U2,a),-1)),2),scale(mul(U2,powp(b,2)),2))
assert mul(add(Ap,scale(Am,-1)),add(Ap,Am))==scale(mul(U2,mul(Q,R)),8)
# Exact determinant of twice the symmetric pencil matrix.
A={(1,0):1};B={(0,1):1};O={}
Mat=[[O,O,A],[O,scale(A,-2),O],[A,O,scale(B,2)]]
def polydet(Mat):
    out={};n=len(Mat)
    for pi in permutations(range(n)):
        term={(0,0):1}
        for i,j in enumerate(pi):term=mul(term,Mat[i][j])
        sign=(-1)**sum(pi[i]>pi[j] for i in range(n) for j in range(i+1,n))
        out=add(out,scale(term,sign))
    return out
assert polydet(Mat)==scale(powp(A,3),2)
# Principal-minor pitfall, integer matrix.
C=[[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0]]
def intdet(M):
    n=len(M);v=0
    for pi in permutations(range(n)):
        term=(-1)**sum(pi[i]>pi[j] for i in range(n) for j in range(i+1,n))
        for i,j in enumerate(pi):term*=M[i][j]
        v+=term
    return v
principal=[intdet([[C[i][j] for j in range(4) if j!=skip] for i in range(4) if i!=skip]) for skip in range(4)]
nonprincipal=intdet([[C[i][j] for j in (0,1,3)] for i in (0,1,2)])
assert principal==[0]*4 and nonprincipal==-1 and intdet(C)==1
result={
 'projected_smooth_witness':{
  'monomial_order':outmons,
  'quartic_terms':[{'exponent':e,'coefficient':c} for e,c in sorted(p.items(),reverse=True)],
  'full_circuit_nonzero_degrees':sorted(set(map(sum,full))),
  'gradient_macaulay_matrix_shape':[len(M),len(M[0])],
  'gradient_macaulay_certificate':cert,
  'gradient_macaulay_matrix':M,
  'consequence':'Gradient ideal contains every degree7 monomial; affine critical locus is {0}. Full3-product output has higher components; its quartic projection is smooth.'},
 'exact_border_calibration':{'polynomial':'(xz-y^2)z^2','exact_cost':4,'homogeneous_border_cost':3,'cleared_denominator_degeneration_verified':True,'twice_pencil_matrix_determinant':'2a^3'},
 'principal_minor_counterexample':{'principal3minors':principal,'nonprincipal3minor':nonprincipal,'determinant4':intdet(C)},
 'exact_fermat_upper_bound':{'products':5,'quartic': 'x^4+y^4+z^4','identity_verified':True},
 'lower_bound_status':'Proof, not finite check: every exact homogeneous quartic of nonscalar MC<=4 is reducible. Together with smooth plane Fermat, this gives exact MC=5.',
 'minor_certificate_status':'A full-rank minor modulo1009 certifies characteristic-zero full row rank.'}
path=ROOT/'results/audit3_exact_checks.json';path.write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='projected_smooth_witness'},indent=2))
print('Projected witness critical-locus certificate:',{k:v for k,v in result['projected_smooth_witness'].items() if k not in ('gradient_macaulay_matrix','quartic_terms','monomial_order')})
