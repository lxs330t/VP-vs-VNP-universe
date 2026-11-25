"""Exact three-star graph target check: separate directions feasible, joint impossible."""
from itertools import product
from fractions import Fraction
import json
import sympy as sp

n=2
coords=list(product(range(n),repeat=2))
labels=list(product(range(n*n),repeat=3))
rows={a:i for i,a in enumerate(labels)}
left=[(0,),(1,),(2,)]
right=[(0,1),(0,2),(1,2)]
# label 0 is special, label 1 is spread over all active types
lc={left[0]:(sp.Rational(1,4),sp.Rational(1,3)),left[1]:(sp.Rational(3,4),sp.Rational(1,3)),left[2]:(0,sp.Rational(1,3))}
rc={right[0]:(0,sp.Rational(1,3)),right[1]:(sp.Rational(3,4),sp.Rational(1,3)),right[2]:(sp.Rational(1,4),sp.Rational(1,3))}

def coeff(weights,word):
    cs=[coords[w][0] for w in word]
    return weights[cs[0]] if len(set(cs))==1 else 0

def F(weights):return sp.Matrix([coeff(weights,w) for w in labels])

def flat(vec,S):
    S=tuple(S); C=tuple(i for i in range(3) if i not in S)
    rl=list(product(range(4),repeat=len(S)));cl=list(product(range(4),repeat=len(C)))
    def at(x,y):
        w=[0]*3
        for i,a in zip(S,x):w[i]=a
        for i,a in zip(C,y):w[i]=a
        return vec[rows[tuple(w)]]
    return sp.Matrix([[at(x,y) for y in cl]for x in rl])

cols=[]; edata=[]
for li,S in enumerate(left):
  for tj,T in enumerate(right):
    if not set(S)<set(T):continue
    e=next(iter(set(T)-set(S)));c=next(iter(set(range(3))-set(T)))
    for a in range(n):
      if not lc[S][a]:continue
      for b in range(n):
        if not rc[T][b]:continue
        for z in range(4):
          v=sp.Matrix([int(coords[w[S[0]]][0]==a and coords[w[c]][0]==b and w[e]==z) for w in labels])
          col=sp.zeros(6*64,1)
          col[li*64:(li+1)*64,0]=v
          col[(3+tj)*64:(4+tj)*64,0]=v
          cols.append(col);edata.append((S,T,a,b,z))
M=sp.Matrix.hstack(*cols)
b=sp.Matrix.vstack(*[F(lc[S])for S in left],*[F(rc[T])for T in right])
Mout=M[:3*64,:];Min=M[3*64:,:]
bout=b[:3*64,:];bin=b[3*64:,:]
# one legal full vertex assignment has all center and leaves equal to 0.
lam=sp.zeros(1,6*64)
lam[0,rows[(0,0,0)]]=1
lam[0,(3+right.index((0,2)))*64+rows[(0,0,0)]]=-1
assert lam*M==sp.zeros(1,M.cols)
assert (lam*b)[0]==-sp.Rational(1,2)
franks={str(S):flat(F(lc[S]),S).rank() for S in left}
franks.update({str(T):flat(F(rc[T]),T).rank() for T in right})
p=F((1,1))
assert sum([F(lc[S]) for S in left],sp.zeros(64,1))==p
assert sum([F(rc[T]) for T in right],sp.zeros(64,1))==p
out={
 'graph':'3-star, physical dimensions 4, n=2',
 'target_support_count':sum(int(v!=0) for v in p),
 'all_target_legal_coefficients':1,
 'node_ranks':franks,
 'source_sink_inclusive_candidate_budget':2+sum(franks.values()),
 'edge_coefficient_unknowns':M.cols,
 'forward_rank':Min.rank(),'forward_augmented_rank':Min.row_join(bin).rank(),
 'backward_rank':Mout.rank(),'backward_augmented_rank':Mout.row_join(bout).rank(),
 'joint_rank':M.rank(),'joint_augmented_rank':M.row_join(b).rank(),
 'joint_homogeneous_kernel_dimension':M.cols-M.rank(),
 'dual_annihilates_every_edge_column':True,'dual_gap':str((lam*b)[0]),
}
assert out['forward_rank']==out['forward_augmented_rank']
assert out['backward_rank']==out['backward_augmented_rank']
assert out['joint_augmented_rank']==out['joint_rank']+1
# Repair the color-0 transport: same supports, swap only the two nonzero targets' weights.
rcgood={right[0]:rc[right[0]],right[1]:(sp.Rational(1,4),sp.Rational(1,3)),right[2]:(sp.Rational(3,4),sp.Rational(1,3))}
bgood=sp.Matrix.vstack(*[F(lc[S])for S in left],*[F(rcgood[T])for T in right])
assert M.row_join(bgood).rank()==M.rank()
out['same_support_repaired_rhs_feasible']=True
# Explicit scalar flows for the repaired RHS: color 0 follows the two isolated edges,
# color 1 uses each of the six incidences with coefficient 1/6.
G={}
for S in left:
  for T in right:
    if not set(S)<set(T):continue
    c0=sp.Rational(1,4) if S==(0,) and T==(0,2) else sp.Rational(3,4) if S==(1,) and T==(1,2) else 0
    G[S,T]=F((c0,sp.Rational(1,6)))
for S in left:assert sum([v for (A,T),v in G.items() if A==S],sp.zeros(64,1))==F(lc[S])
for T in right:assert sum([v for (S,B),v in G.items() if B==T],sp.zeros(64,1))==F(rcgood[T])
out['explicit_repaired_legal_edge_flow_verified']=True
print(json.dumps(out,indent=2))
