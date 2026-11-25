"""Exact interaction-order calibration in Sym^3(Sym^4 C^2).
All calculations use rational arithmetic; no numerical eigenvectors.
Shows the rank-seven P_(9,3) cannot be written as any compressed
sum of operators on at most two output copies, even allowing
arbitrary local matrices before U(2)/S3 averaging.
"""
from fractions import Fraction as Q
from functools import lru_cache
from collections import defaultdict, Counter
from itertools import combinations_with_replacement, combinations
from math import factorial,prod
from pathlib import Path
import json
D=3;d=4
basis=list(combinations_with_replacement(range(d+1),D))

def add(v,w,a=Q(1),b=Q(1)):
 return {k:a*v.get(k,0)+b*w.get(k,0) for k in set(v)|set(w) if a*v.get(k,0)+b*w.get(k,0)}
def apply(v,op):
 out=defaultdict(Q)
 for k,c in v.items():
  for t,b in op(k).items():out[t]+=c*b
 return {k:c for k,c in out.items() if c}
def Eordered(k,pair,raising):
 out=defaultdict(int)
 for a in pair:
  c=k[a] if raising else d-k[a]
  if c:
   t=list(k);t[a]+=-1 if raising else 1;out[tuple(t)]+=c
 return dict(out)
def Cpair_ordered(k,pair):
 out=defaultdict(int);w=sum(k[a] for a in pair);n=2*d
 out[k]=(n-w)**2+w*w
 for raising in [True,False]:
  for t,c in Eordered(k,pair,raising).items():
   for u,b in Eordered(t,pair,not raising).items():out[u]+=c*b
 return dict(out)
@lru_cache(None)
def sum_pair_C(k,power):
 out=defaultdict(int)
 for pair in combinations(range(D),2):
  v={k:1}
  for _ in range(power):v=apply(v,lambda t:Cpair_ordered(t,pair))
  for t,c in v.items():out[tuple(sorted(t))]+=c
 return dict(out)
@lru_cache(None)
def Cglobal(k):
 out=defaultdict(int);w=sum(k);n=d*D
 out[k]=(n-w)**2+w*w
 for raising in [True,False]:
  for t,c in Eordered(k,range(D),raising).items():
   for u,b in Eordered(t,range(D),not raising).items():out[tuple(sorted(u))]+=c*b
 return dict(out)
sectors=[(12,0),(10,2),(9,3),(8,4),(6,6)]
Cvals=[a*(a+1)+b*(b-1) for a,b in sectors]

def projector(v,lam):
 ev=Cvals[sectors.index(lam)]
 for c in Cvals:
  if c!=ev:v=add(apply(v,Cglobal),v,Q(1,ev-c),Q(-c,ev-c))
 return v
# Local commutant basis consists of I, sum C_ab, sum C_ab^2.
# Sym^2(Sym^4 C2) has three multiplicity-free U2 irreps, so all
# pair-invariant operators are degree <=2 polynomials in pair Casimir.
rows=[]
for lam in sectors:
 P={k:projector({k:Q(1)},lam) for k in basis}
 rank=sum(P[k].get(k,0) for k in basis)
 assert rank==lam[0]-lam[1]+1
 row=[Q(1)]
 for power in [1,2]:
  trace=sum(apply(P[k],lambda t:sum_pair_C(t,power)).get(k,0) for k in basis)
  eig=trace/rank;row.append(eig)
  for k,v in P.items():
   assert apply(v,lambda t:sum_pair_C(t,power))=={t:eig*c for t,c in v.items() if eig*c}
 rows.append(row)

def rank_q(mat):
 mat=[list(map(Q,row)) for row in mat];r=0
 for j in range(len(mat[0])):
  hit=next((i for i in range(r,len(mat)) if mat[i][j]),None)
  if hit is None:continue
  mat[r],mat[hit]=mat[hit],mat[r]
  z=mat[r][j];mat[r]=[x/z for x in mat[r]]
  for i in range(len(mat)):
   if i!=r and mat[i][j]:
    z=mat[i][j];mat[i]=[a-z*b for a,b in zip(mat[i],mat[r])]
  r+=1
 return r
aug=[row+[Q(lam==(9,3))] for lam,row in zip(sectors,rows)]
assert rank_q(rows)==3
assert rank_q(aug)==4
# A left-null relation gives an independently checkable obstruction.
# Solve rows transpose null by standard exact RREF.
def null_q(mat):
 a=[list(map(Q,row)) for row in mat];nr=len(a);nc=len(a[0]);r=0;piv=[]
 for j in range(nc):
  hit=next((i for i in range(r,nr) if a[i][j]),None)
  if hit is None:continue
  a[r],a[hit]=a[hit],a[r];z=a[r][j];a[r]=[x/z for x in a[r]]
  for i in range(nr):
   if i!=r and a[i][j]:
    z=a[i][j];a[i]=[x-z*y for x,y in zip(a[i],a[r])]
  piv.append(j);r+=1
  if r==nr:break
 out=[]
 for j in range(nc):
  if j in piv:continue
  v=[Q(0)]*nc;v[j]=1
  for i,k in enumerate(piv):v[k]=-a[i][j]
  out.append(v)
 return out
relations=null_q(list(zip(*rows)))
assert any(v[2] for v in relations)
result={
 'space':'Sym^3(Sym^4 C^2)','dimension':len(basis),
 'sectors':[list(lam) for lam in sectors],
 'local_commutant_eigenvalue_rows':[[str(c) for c in row] for row in rows],
 'columns':['identity','sum_pair_Casimir','sum_pair_Casimir_squared'],
 'local_span_rank':rank_q(rows),'augmented_with_target_projector_rank':rank_q(aug),
 'left_null_relations':[[str(c) for c in row] for row in relations],
 'conclusion':'P_(9,3) is not compressed two-copy-local; exactly three-copy-local on this D=3 space.',
 'arithmetic':'exact rational',
 'limitation':'Finite interaction-order calibration, not a scalable arithmetic lower bound.'}
print(json.dumps(result,indent=2))
Path(__file__).parents[1].joinpath('results/operator_locality_quartic.json').write_text(json.dumps(result,indent=2)+'\n')
