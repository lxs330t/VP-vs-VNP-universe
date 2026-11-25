"""Exact sparse checks for the explicit four-party balanced-rank degeneration.
The rank=6 and border-rank=3 lower bounds are mathematical proofs, not inferred
from numerical optimization. This script independently expands the tensors and
checks the degeneration, Gram formula, norms, and all three flattening spectra.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import numpy as np
import sympy as sp

D=9
local_dim=2+3*D
pairs=list(combinations(range(4),2))
neighbors={i:[j for j in range(4) if j!=i] for i in range(4)}
def windex(i,j,a): return 2+neighbors[i].index(j)*D+a
def basis(i,a): return {(tuple(a if h==i else None for h in range(4))):F(1)}
def add(*xs):
    out={}
    for x in xs:
        for key,c in x.items(): out[key]=out.get(key,F(0))+c
    return {key:c for key,c in out.items() if c}
def scale(c,x): return {key:c*v for key,v in x.items() if c*v}
def mul(a,b):
    out={}
    for ka,ca in a.items():
        for kb,cb in b.items():
            assert all(x is None or y is None for x,y in zip(ka,kb))
            key=tuple(x if x is not None else y for x,y in zip(ka,kb))
            out[key]=out.get(key,F(0))+ca*cb
    return {key:c for key,c in out.items() if c}
def dot(a,b): return sum((v*b.get(key,F(0)) for key,v in a.items()),F(0))
x={i:basis(i,0) for i in range(4)}
y={i:basis(i,1) for i in range(4)}
P={}
for i,j in pairs:
    P[i,j]=add(*(mul(basis(i,windex(i,j,a)),basis(j,windex(j,i,a))) for a in range(D)))
d12=add(mul(x[0],y[1]),scale(-1,mul(y[0],x[1])))
d13=add(mul(y[0],x[2]),scale(-1,mul(x[0],y[2])))
d23=add(mul(x[1],y[2]),scale(-1,mul(y[1],x[2])))
s34=add(mul(x[2],y[3]),mul(y[2],x[3]))
s24=add(mul(x[1],y[3]),mul(y[1],x[3]))
s14=add(mul(x[0],y[3]),mul(y[0],x[3]))
roots=[(d12,P[0,1],P[2,3],s34),(d13,P[0,2],P[1,3],s24),(d23,P[1,2],P[0,3],s14)]
T=add(*(add(mul(d,pc),mul(p,s)) for d,p,pc,s in roots))
Q=add(*(mul(p,pc) for d,p,pc,s in roots))
L=[mul(d,s) for d,p,pc,s in roots]
assert not add(*L)
assert dot(T,T)==12*D
assert dot(Q,Q)==3*D*D
assert dot(T,Q)==0
assert {v for v in T.values()}=={F(-1),F(1)}
assert len(T)==12*D
out={"D":D,"local_dimension":local_dim,"target_support_size":len(T),
     "target_norm_squared":int(dot(T,T)),
     "error_norm_squared":int(dot(Q,Q)),
     "target_error_inner_product":int(dot(T,Q)),
     "all_leading_inner_products":[[str(dot(a,b)) for b in L] for a in L],
     "gram_checks":[],"flattening_checks":[]}
def sr(q): return sp.Rational(q.numerator,q.denominator)
for t in [F(1,3),F(1,10),F(1,100)]:
    xs=[mul(add(d,scale(t,p)),add(pc,scale(1/t,s))) for d,p,pc,s in roots]
    assert add(*xs)==add(T,scale(t,Q))
    H=sp.Matrix([[sr(dot(a,b)) for b in xs] for a in xs])
    raw=sp.Matrix([sr(dot(a,T)) for a in xs])
    chi=sp.simplify((raw.T*H.inv()*raw)[0]/(12*D))
    want=sp.Rational(1)/(1+sp.Rational(D)*sr(t*t)/4)
    assert chi==want
    c2=F(4)/(t*t)+4*D+D*D*t*t
    for i in range(3):
        assert dot(xs[i],xs[i])==c2
        for j in range(i):
            assert dot(xs[i],xs[j])==-F(2)/(t*t)
    out["gram_checks"].append({"t":str(t),"chi_exact":str(chi),
        "target_formula_exact":str(want),"all_exact_checks_passed":True})
for S in [(0,1),(0,2),(0,3)]:
    Sc=tuple(i for i in range(4) if i not in S)
    rowkeys=sorted({tuple(key[i] for i in S) for key in T})
    colkeys=sorted({tuple(key[i] for i in Sc) for key in T})
    ri={key:i for i,key in enumerate(rowkeys)}
    ci={key:i for i,key in enumerate(colkeys)}
    mat=np.zeros((len(rowkeys),len(colkeys)))
    for key,v in T.items():
        mat[ri[tuple(key[i] for i in S)],ci[tuple(key[i] for i in Sc)]]=float(v)
    s=np.linalg.svd(mat,compute_uv=False)
    spectrum=np.sort(s[s>1e-9]**2)
    expected=np.sort(np.array([1.]*(8*D)+[2.*D]*2))
    assert len(spectrum)==len(expected)
    err=float(np.max(np.abs(spectrum-expected)))
    assert err<1e-10
    out["flattening_checks"].append({"cut":[i+1 for i in S],
        "compressed_shape":list(mat.shape),"rank":len(spectrum),
        "max_spectrum_error":err,"largest_normalized_weight":float(spectrum[-1]/(12*D))})
delta=sp.symbols("delta",positive=True)
G=sp.eye(3)
for i in range(3):
    for j in range(3):
        if i!=j: G[i,j]=-2/(delta+2)**2
ones=sp.ones(3,1)
symbolic=sp.simplify((4*delta/(3*(delta+2)**2))*(ones.T*G.inv()*ones)[0])
assert sp.simplify(symbolic-4/(delta+4))==0
out["symbolic_gram_formula"]=str(symbolic)
out["all_checks_passed"]=True
p=Path(__file__).with_name("border_example_checks.json")
p.write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
print(json.dumps(out,indent=2,ensure_ascii=False))
