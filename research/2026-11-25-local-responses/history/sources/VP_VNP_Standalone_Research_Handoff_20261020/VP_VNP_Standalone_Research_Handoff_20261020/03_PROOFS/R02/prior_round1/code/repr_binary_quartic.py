from fractions import Fraction as Q
from itertools import combinations_with_replacement
from collections import defaultdict
from math import factorial,prod
D=d=4
orbits=list(combinations_with_replacement(range(d+1),D))

def transfer(state,a,b):
    out=defaultdict(int)
    for i in range(2):
        if state[2*b+i]:
            t=list(state); t[2*a+i]+=1; t[2*b+i]-=1
            out[tuple(t)]+=state[2*b+i]
    return out

def transfer_dict(terms,a,b):
    out=defaultdict(int)
    for st,c in terms.items():
        for t,v in transfer(st,a,b).items():out[t]+=c*v
    return out

def apply_O(k):
    st=tuple(v for j in k for v in (d-j,j));out=defaultdict(int)
    for a in range(D):
        for b in range(D):
            if a==b:continue
            terms={st:1}
            for _ in range(2):terms=transfer_dict(terms,b,a)
            for _ in range(2):terms=transfer_dict(terms,a,b)
            for t,c in terms.items():
                assert all(t[2*j]+t[2*j+1]==d for j in range(D))
                out[tuple(sorted(t[2*j+1] for j in range(D)))]+=c
    return out

# polynomial Phi= a*(a*c*e + 2*b*c*d - a*d^2-b^2*e-c^3)
# coordinates a=c0,b=c1/4,c=c2/6,d=c3/4,e=c4
raw=[((0,0,2,4),Q(1,6)),((0,1,2,3),Q(2,4*6*4)),((0,0,3,3),Q(-1,16)),((0,1,1,4),Q(-1,16)),((0,2,2,2),Q(-1,216))]
h={k:c/Q(prod(factorial(4-j)*factorial(j) for j in k)) for k,c in raw}
Oh=defaultdict(Q)
for k,c in h.items():
    for t,v in apply_O(k).items():Oh[t]+=c*v
ratio={Oh[k]/v for k,v in h.items()};spill={k:v for k,v in Oh.items() if v and k not in h}


# eigen residual / two-dimensional HWV matrix independently derive via E_xy kernel
wt=[k for k in orbits if sum(k)==6];upper=[k for k in orbits if sum(k)==5]
# E_xy: move y to x in one color, matrix coefficients averaged orbits
rows=[]
for t in upper:
    row=[]
    for k in wt:
        terms=defaultdict(int)
        for a in range(D):
            if k[a]:
                v=list(k);v[a]-=1;terms[tuple(sorted(v))]+=k[a]
        row.append(Q(terms[t]))
    rows.append(row)

def nullspace(A,n):
    a=[r[:] for r in A]; piv=[];row=0
    for col in range(n):
        ids=[i for i in range(row,len(a)) if a[i][col]]
        if not ids:continue
        q=ids[0];a[row],a[q]=a[q],a[row];v=a[row][col];a[row]=[x/v for x in a[row]]
        for i in range(len(a)):
            if i!=row and a[i][col]:
                v=a[i][col];a[i]=[x-v*y for x,y in zip(a[i],a[row])]
        piv.append(col);row+=1
    out=[]
    for col in range(n):
        if col in piv:continue
        v=[Q(0)]*n;v[col]=1
        for i,p in enumerate(piv):v[p]=-a[i][col]
        out.append(v)
    return out
ker=nullspace(rows,len(wt));print('HWV dim',len(ker))
assert len(ker)==2
assert all(sum(r[j]*h.get(wt[j],0) for j in range(len(wt)))==0 for r in rows)

from collections import Counter

def orbit_size(k):
    return factorial(D)//prod(factorial(c) for c in Counter(k).values())
def metric(k):return Q(prod(factorial(4-j)*factorial(j) for j in k),orbit_size(k))
def inner(u,v):return sum(u.get(k,0)*v.get(k,0)*metric(k) for k in orbits)
v={k:int(c*331776) for k,c in h.items()};Ov=defaultdict(Q)
for k,c in v.items():
    for t,b in apply_O(k).items():Ov[t]+=c*b
nrm=inner(v,v);ev=inner(v,Ov)/nrm
print('norm v',nrm,'mean O',ev)
# Since exactly two eigenvalues on this HWV plane, spectral squared mass fractions
print('spectral mass at 1152',(Q(1584)-ev)/432,'at 1584',(ev-Q(1152))/432)

assert inner(v,Ov)==inner(Ov,v)
# Check minimal polynomial on v exactly
O2v=defaultdict(Q)
for k,c in Ov.items():
    for t,b in apply_O(k).items():O2v[t]+=c*b
assert all(O2v[k]-2736*Ov[k]+1824768*v.get(k,0)==0 for k in orbits)
print('minimal polynomial residual exact zero')
from itertools import permutations
from functools import lru_cache

@lru_cache(None)
def apply_pattern(k,pattern):
    labels=sorted(set(x for pair in pattern for x in pair));n=len(labels)
    st=tuple(v for j in k for v in (d-j,j));out=defaultdict(int)
    for assignment in permutations(range(D),n):
        lab=dict(zip(labels,assignment));terms={st:1}
        for a,b in reversed(pattern):terms=transfer_dict(terms,lab[a],lab[b])
        for t,c in terms.items():
            assert all(t[2*j]+t[2*j+1]==d for j in range(D))
            out[tuple(sorted(t[2*j+1] for j in range(D)))]+=c
    return dict(out)

def apply_lin_pattern(vec,pattern):
    out=defaultdict(Q)
    for k,c in vec.items():
        if c:
            for t,b in apply_pattern(k,pattern).items():out[t]+=c*b
    return {k:c for k,c in out.items() if c}

def add(u,v,a=Q(1),b=Q(1)):
    return {k:a*u.get(k,0)+b*v.get(k,0) for k in set(u)|set(v) if a*u.get(k,0)+b*v.get(k,0)}
u=add(Ov,v,Q(1,36),Q(-33))
assert inner(v,u)==0 and inner(u,u)==11*inner(v,v)
patterns={
'cycle3':((0,1),(1,2),(2,0)),
'pairpair':((0,1),(1,0),(0,2),(2,0)),
'cycle6':((0,1),(0,1),(1,2),(1,2),(2,0),(2,0)),
'cross6':((0,1),(1,0),(0,2),(2,0),(0,1),(1,0)),
'overlap6':((0,1),(1,2),(2,0),(0,2),(2,1),(1,0)),
}

for name,pat in patterns.items():
    Qv=apply_lin_pattern(v,pat);Qu=apply_lin_pattern(u,pat)
    a=inner(v,Qv)/inner(v,v);c=inner(u,Qv)/inner(u,u)
    b=inner(v,Qu)/inner(v,v);e=inner(u,Qu)/inner(u,u)
    assert not add(Qv,add(v,u,a,c),1,-1)
    assert not add(Qu,add(v,u,b,e),1,-1)
    print(name,'matrix',[[a,b],[c,e]],'hermitian?',b==11*c)
# Exact ideal projector on lambda=(10,6): spectral orientation is essential.
Omat=((Q(1188),Q(396)),(Q(36),Q(1548)))
Qmat=((Q(1782),Q(-198)),(Q(-18),Q(1218)))
P=tuple(tuple((Omat[i][j]+2*Qmat[i][j]-(3984 if i==j else 0))/768 for j in range(2)) for i in range(2))
assert P==((Q(1),Q(0)),(Q(0),Q(0)))
print('exact multiplicity projector',P)
# A noncommuting pair, unlike a scalar spectral function of O.
comm=tuple(tuple(sum(Omat[i][k]*Qmat[k][j]-Qmat[i][k]*Omat[k][j] for k in range(2)) for j in range(2)) for i in range(2))
print('commutator [O,Q]',comm)
# Full 70-dimensional verification, using orbit-average basis with Fischer metric.
@lru_cache(None)
def E(k,raising):
    out=defaultdict(int)
    for a in range(D):
        c=k[a] if raising else d-k[a]
        if c:
            t=list(k);t[a]+= -1 if raising else 1
            out[tuple(sorted(t))]+=c
    return dict(out)

def apply_sparse(vec,op):
    out=defaultdict(Q)
    for k,c in vec.items():
        if c:
            for t,b in op(k).items():out[t]+=c*b
    return {k:c for k,c in out.items() if c}
@lru_cache(None)
def C2(k):
    out=defaultdict(int);w=sum(k);out[k]=(16-w)**2+w*w
    for raising in [True,False]:
        for t,c in E(k,raising).items():
            for u,b in E(t,not raising).items():out[u]+=c*b
    return dict(out)

C2vals=[]
for w in range(9):
    mult=sum(sum(k)==w for k in orbits)-sum(sum(k)==w-1 for k in orbits)
    if mult:C2vals.append(((16-w)*(17-w)+w*(w-1),mult))
print('Casimir eigenvalues with highest-weight multiplicities',C2vals)
assert dict(C2vals)=={272:1,212:1,188:1,168:2,140:2,128:1}

def Plambda(vec):
    out=vec
    for c,_ in C2vals:
        if c!=140:out=add(apply_sparse(out,C2),out,Q(1,140-c),Q(-c,140-c))
    return out

def witness(vec):
    oval=apply_sparse(vec,apply_O)
    qval=apply_lin_pattern(vec,patterns['pairpair'])
    return Plambda(add(add(oval,qval,1,2),vec,Q(1,768),Q(-3984,768)))

Pcols={k:witness({k:Q(1)}) for k in orbits}
assert sum(Pcols[k].get(k,0) for k in orbits)==5
for a in orbits:
    for b in orbits:
        assert Pcols[a].get(b,0)*metric(b)==Pcols[b].get(a,0)*metric(a)
for k,col in Pcols.items():
    assert apply_sparse(col,lambda j:Pcols[j])==col
print('full projector: dimension70, rank5, idempotent, Fischer self-adjoint EXACT')

def pure_copy(coeff):
    return {k:Q(orbit_size(k))*prod(coeff[j] for j in k) for k in orbits if prod(coeff[j] for j in k)}

def fourth_linear(a,b):return [Q(factorial(4),factorial(j)*factorial(4-j))*a**(4-j)*b**j for j in range(5)]
for a,b,c,e,sgn in [(2,3,1,-2,-1),(1,0,0,1,1),(1,2,3,4,-3),(-2,7,4,1,Q(1,5))]:
    l=fourth_linear(a,b);m=fourth_linear(c,e)
    coeff=[x+sgn*y for x,y in zip(l,m)]
    assert not witness(pure_copy(coeff))
print('four two-power points, including cancellation: projector output EXACT zero')
q=[Q(1),Q(0),Q(-2),Q(0),Q(1)]
q4=pure_copy(q);Aq4=witness(q4)
normq=inner(q4,q4);expq=inner(q4,Aq4)
assert expq==inner(Aq4,Aq4)>0
print('q=(x+y)^2(x-y)^2: norm^8',normq,'projector expectation',expq,'normalized',expq/normq)
qmono=[Q(0),Q(0),Q(1),Q(0),Q(0)]
qmono4=pure_copy(qmono)
print('x²y² normalized expectation',inner(qmono4,witness(qmono4))/inner(qmono4,qmono4))
# Equivalent four-color disjoint-pair realization.
Rpattern=((0,1),(1,0),(2,3),(3,2))
def Rop(vec):return {k:c/4 for k,c in apply_lin_pattern(vec,Rpattern).items()}
assert Rop(v)=={k:432*c for k,c in v.items()}
assert Rop(u)=={k:816*c for k,c in u.items()}
for k in orbits:
    e={k:Q(1)}
    alt=Plambda(add(e,Rop(e),Q(816,384),Q(-1,384)))
    assert alt==Pcols[k]
print('four-color realization P140*(816 I-R)/384: EXACT same full projector')

# Normalization from the Riesz vector of aJ and Schur's lemma.
riesz_norm=Q(10752,331776**2)
TTstar=24*riesz_norm
assert TTstar==Q(7,2985984)
constant=1/TTstar
assert constant*Q(64,729)*64==expq

import json
from pathlib import Path
summary={
 'status':'All assertions use exact Fraction arithmetic; no floating-point comparisons.',
 'dimension':70,'projector_rank':5,
 'sector_lambda':[10,6],'sector_casimir':140,
 'C2_spectrum':C2vals,
 'v_norm_squared':'10752','metric_v_u':['10752','118272'],
 'O_matrix':[[str(x) for x in r] for r in Omat],
 'Q_matrix':[[str(x) for x in r] for r in Qmat],
 'R_matrix':[['432','0'],['0','816']],
 'ideal_projection_v_spectral_mass_O':['11/12','1/12'],
 'J_q':'-8/27','q_Fischer_norm_squared':'64',
 'q_four_copy_norm_squared':str(normq),
 'q_unnormalized_projector_expectation':str(expq),
 'q_normalized_projector_expectation':str(expq/normq),
 'Riesz_aJ_norm_squared':str(riesz_norm),
 'TTstar_scalar':str(TTstar),
 'identity_constant':str(constant),
 'zero_two_power_test_points':4,
 'full_matrix_checks':['self-adjoint in Fischer metric','idempotent','trace=rank=5','two equivalent balanced-word formulas'],
 'limitation':'Restricted Waring-rank<=2 obstruction; not an unrestricted arithmetic-circuit lower bound.',
}
summary_path=Path(__file__).with_name('repr_binary_quartic_summary.json')
summary_path.write_text(json.dumps(summary,indent=2)+'\n')
print('JSON summary:',summary_path)
