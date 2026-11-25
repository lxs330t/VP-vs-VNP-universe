"""Exact finite-field ranks of canonical product (Foulkes--Howe) maps.
For q(x)=prod_{a=1}^d ell_a(x), rows are coefficients of parameter
monomials, modulo S_d row symmetry; columns are degree-D monomials
in the coefficient vector q.  Full column rank modulo a prime proves
full column rank over Q; a deficiency is only an upper-bound witness
when combined with a separate characteristic-zero dimension bound.
Uses NumPy integer modular arithmetic, never floating-point rank.
"""
from itertools import product,combinations_with_replacement
from collections import defaultdict
from math import comb
from pathlib import Path
import numpy as np
import json
N=3;P=1000003

def weak_compositions(total,n):
 if n==1:
  yield(total,);return
 for a in range(total+1):
  for rest in weak_compositions(total-a,n-1):yield(a,)+rest

def make_matrix(d,D):
 mons=list(weak_compositions(d,N));mi={v:i for i,v in enumerate(mons)}
 parammons=list(weak_compositions(D,N));pi={v:i for i,v in enumerate(parammons)}
 cols=list(combinations_with_replacement(range(len(mons)),D))
 rows=list(combinations_with_replacement(range(len(parammons)),d));ri={v:i for i,v in enumerate(rows)}
 terms=[[] for _ in mons]
 for assignment in product(range(N),repeat=d):
  alpha=tuple(assignment.count(i) for i in range(N));terms[mi[alpha]].append(assignment)
 mat=np.zeros((len(rows),len(cols)),dtype=np.int64)
 for j,col in enumerate(cols):
  accum=defaultdict(int)
  for choices in product(*(terms[k] for k in col)):
   exps=[]
   for a in range(d):
    exps.append(pi[tuple(sum(ch[a]==i for ch in choices) for i in range(N))])
   accum[ri[tuple(sorted(exps))]]+=1
  for i,c in accum.items():mat[i,j]=c%P
 return mat

def modular_rank(a):
 a=a.copy();nr,nc=a.shape;r=0
 for j in range(nc):
  hits=np.flatnonzero(a[r:,j])
  if not hits.size:continue
  p=r+int(hits[0])
  if p!=r:a[[r,p]]=a[[p,r]]
  inv=pow(int(a[r,j]),P-2,P)
  a[r,j:]=(a[r,j:]*inv)%P
  ids=np.flatnonzero(a[r+1:,j])+r+1
  if ids.size:
   factors=a[ids,j].copy()
   a[ids,j:]=(a[ids,j:]-factors[:,None]*a[r,j:][None,:])%P
  r+=1
  if r==nr:break
 return r

def main():
 results=[]
 for d,D,expected in [(3,3,220),(3,4,680),(4,3,680)]:
  mat=make_matrix(d,D);rank=modular_rank(mat)
  assert rank==expected,(d,D,mat.shape,rank)
  result={'N':N,'physical_degree_d':d,'certificate_degree_D':D,'shape':list(mat.shape),'rank_mod_prime':rank,'prime':P,'kernel_dim_upper_bound_over_Q':mat.shape[1]-rank,'full_column_rank_over_Q':rank==mat.shape[1]}
  if (d,D)==(3,4):
   # Full row rank and source dimension force rank=680 over Q.
   assert rank==mat.shape[0]
   result['rank_over_Q']=rank
   result['kernel_dim_over_Q']=mat.shape[1]-rank
   result['known_characteristic_zero_kernel_module']='S_(7,3,2)(C^3), dimension35 (classical Brill equations)'
  print(result,flush=True);results.append(result)
 Path(__file__).parents[1].joinpath('results/operator_chow_foulkes.json').write_text(json.dumps(results,indent=2)+'\n')

if __name__=='__main__':
 main()
