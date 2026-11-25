"""Exact complete degree-four equation space for ternary cubic products.
Builds H(p)=det(Hess p), and the45 coefficients of p wedge H(p).
Proves these equations have rank35 and annihilate the680-dimensional
four-copy span of products of3 linearforms, hence give its full kernel.
Integer identities are checked directly; rank lower bounds use F_p.
"""
from itertools import combinations_with_replacement,permutations
from collections import defaultdict
from pathlib import Path
import json
import numpy as np
from operator_chow_foulkes import weak_compositions,make_matrix,modular_rank,P
N=3;d=3;D=4
xmons=list(weak_compositions(d,N));xindex={a:i for i,a in enumerate(xmons)}
meta=list(combinations_with_replacement(range(len(xmons)),D));metaindex={a:i for i,a in enumerate(meta)}

def pol_add(a,b,scale=1):
 out=defaultdict(int,a)
 for k,c in b.items():out[k]+=scale*c
 return {k:c for k,c in out.items() if c}
def pol_mul(a,b):
 out=defaultdict(int)
 for (x,m),c in a.items():
  for (y,n),e in b.items():out[(tuple(a+b for a,b in zip(x,y)),tuple(sorted(m+n)))]+=c*e
 return {k:c for k,c in out.items() if c}
p={ (alpha,(i,)):1 for i,alpha in enumerate(xmons)}
def derivative(pol,i):
 out={}
 for (x,m),c in pol.items():
  if x[i]:
   y=list(x);y[i]-=1;out[(tuple(y),m)]=c*x[i]
 return out
hess=[[derivative(derivative(p,i),j) for j in range(N)] for i in range(N)]
H={}
for perm in permutations(range(N)):
 inv=sum(perm[i]>perm[j] for i in range(N) for j in range(i+1,N));sgn=(-1)**inv
 term={((0,)*N,()):1}
 for i,j in enumerate(perm):term=pol_mul(term,hess[i][j])
 H=pol_add(H,term,sgn)
Hcoeff=[{} for _ in xmons]
for (x,m),c in H.items():Hcoeff[xindex[x]][m]=c
B=[];pairs=[]
for i in range(len(xmons)):
 for j in range(i+1,len(xmons)):
  row=np.zeros(len(meta),dtype=np.int64)
  for m,c in Hcoeff[j].items():row[metaindex[tuple(sorted((i,)+m))]]+=c
  for m,c in Hcoeff[i].items():row[metaindex[tuple(sorted((j,)+m))]]-=c
  B.append(row);pairs.append((i,j))
B=np.asarray(B,dtype=np.int64)
M=make_matrix(d,D)
assert not np.any(M@B.T)
rankM=modular_rank(M);rankB=modular_rank(B%P)
assert rankM==680 and rankB==35 and rankM+rankB==715
# Therefore ranks overQ exactly680 and35 from shape and annihilation.
# Evaluate p=x^3+y^3+z^3 in coefficientmonomial coordinates.
coeff=[int(sum(v>0 for v in alpha)==1) for alpha in xmons]
target=np.asarray([np.prod([coeff[j] for j in col],dtype=np.int64) for col in meta],dtype=np.int64)
val=B@target
assert max(abs(val))==216 and np.count_nonzero(val)==3
assert np.dot(val,val)==3*216**2
# Explicit witness x^3 coefficient wedge xyz Hessian coefficient.
i=xindex[(3,0,0)];j=xindex[(1,1,1)]
witness_index=pairs.index(tuple(sorted((i,j))))
assert abs(int(val[witness_index]))==216
result={'N':3,'degree':3,'copies':4,'ambient_dim':715,'product_copy_span_dim':680,'equation_count':45,'equation_rank_over_Q':35,'exact_integer_annihilation':True,'target':'x^3+y^3+z^3','target_nonzero_equations':int(np.count_nonzero(val)),'target_sum_raw_equation_squares':int(np.dot(val,val)),'target_explicit_witness_absolute_value':216,'module':'S_(7,3,2) C^3 (classical Brill module)','multiplication_model':'all circuits with <=2 multiplication gates, arbitrary free affine operations; degree3 component','limitation':'Fixedbudget calibration; no asymptotic VP lower bound.'}
print(json.dumps(result,indent=2))
Path(__file__).parents[1].joinpath('results/operator_chow_hessian.json').write_text(json.dumps(result,indent=2)+'\n')
# Natural Fischer metric and covariant operator identity.
from fractions import Fraction as Q
from collections import Counter
from math import factorial,prod
single=[prod(factorial(a) for a in alpha) for alpha in xmons]
orbit=[factorial(D)//prod(factorial(c) for c in Counter(col).values()) for col in meta]
prodmetric=[prod(single[j] for j in col) for col in meta]
gout=[single[i]*single[j] for i,j in pairs]
# Gram of covariant coordinate Riesz vectors.
G=[[Q(0) for _ in pairs] for _ in pairs]
for k,col in enumerate(meta):
 ids=np.flatnonzero(B[:,k])
 for i in ids:
  for j in ids:
   G[i][j]+=Q(int(B[i,k])*int(B[j,k]),orbit[k]*prodmetric[k])
C=[[G[i][j]*gout[j] for j in range(len(pairs))] for i in range(len(pairs))]
scalar=sum(C[i][i] for i in range(len(pairs)))/35
for i in range(len(pairs)):
 for j in range(len(pairs)):
  assert sum(C[i][k]*C[k][j] for k in range(len(pairs)))==scalar*C[i][j]
raw_cov_norm=sum(Q(int(val[i])**2)*gout[i] for i in range(len(pairs)))
input_copy_norm=Q(18**4)
normalized=raw_cov_norm/(scalar*input_copy_norm)
result.update({'covariant_operator_identity':f'B^dagger B={scalar} P_(7,3,2)','Fischer_output_target_norm_squared':str(raw_cov_norm),'target_copy_Fischer_norm_squared':str(input_copy_norm),'target_projector_normalized_expectation':str(normalized),'metric_convention':'Fischer on cubicmonomials; induced tensor metric on symmetricpowers; wedge e_i∧e_j norm²=||e_i||²||e_j||²; det² character norm1'})
assert normalized>0
print('Exact covariant operator identity scalar:',scalar,'; target normalized projector weight:',normalized)
Path(__file__).parents[1].joinpath('results/operator_chow_hessian.json').write_text(json.dumps(result,indent=2)+'\n')
# A rational linear restriction of the actual 3x3 permanent.
# [[x,y,z],[z,x,y],[-2y,z,x]] gives x^3-2y^3+z^3.
mat=[[(0,1),(1,1),(2,1)],[(2,1),(0,1),(1,1)],[(1,-2),(2,1),(0,1)]]
restricted=defaultdict(int)
for perm in permutations(range(3)):
 alpha=[0,0,0];c=1
 for i,j in enumerate(perm):
  a,b=mat[i][j];alpha[a]+=1;c*=b
 restricted[tuple(alpha)]+=c
restricted={a:c for a,c in restricted.items() if c}
assert restricted=={(3,0,0):1,(0,3,0):-2,(0,0,3):1}
coeff2=[restricted.get(alpha,0) for alpha in xmons]
target2=np.asarray([np.prod([coeff2[j] for j in col],dtype=np.int64) for col in meta],dtype=np.int64)
val2=B@target2
norm2=sum(Q(int(val2[i])**2)*gout[i] for i in range(len(pairs)))
weight2=norm2/(scalar*Q(36**4))
assert weight2==Q(1,18)
result.update({'permanent_restriction':'per([[x,y,z],[z,x,y],[-2y,z,x]])=x^3-2y^3+z^3','restricted_permanent_normalized_projector_weight':str(weight2),'restricted_permanent_explicit_witness_absolute_value':abs(int(val2[witness_index])),'actual_permanent_lower_bound':'MC(per_3)>=3 from this witness; weaker than Hessianrank bound, no asymptotic advance.'})
print('Rational permanent restriction: normalized projector weight',weight2)
Path(__file__).parents[1].joinpath('results/operator_chow_hessian.json').write_text(json.dumps(result,indent=2)+'\n')
