"""Exact coefficient checks for the C4 graph-label projection counterexample."""
import itertools
import json
import sympy as sp

n=2
k=4
edges=[(0,1),(2,1),(2,3),(0,3)]
letters=list(itertools.product(range(n),repeat=2))
indices=list(itertools.product(range(n*n),repeat=k))

def legal(t):
    at={}
    for e,a in enumerate(t):
        for v,label in zip(edges[e],letters[a]):
            if v in at and at[v]!=label: return 0
            at[v]=label
    return 1

T={t:legal(t) for t in indices}
M={t:int(all(a==0 for a in t)) for t in indices}
P={t:1 for t in indices}

def rank(coeff,S):
    S=list(S); C=[e for e in range(k) if e not in S]
    rows=list(itertools.product(range(n*n),repeat=len(S)))
    cols=list(itertools.product(range(n*n),repeat=len(C)))
    def v(a,b):
        t=[0]*k
        for e,x in zip(S,a): t[e]=x
        for e,x in zip(C,b): t[e]=x
        return coeff[tuple(t)]
    return sp.Matrix([[v(a,b) for b in cols] for a in rows]).rank()

def add(a,b): return {t:a[t]+b[t] for t in indices}

pi=list(range(k)); sigma=[1,2,3,0]
out=[]
projected_sum=2
for j in range(1,k):
    S=pi[:j]
    row={'j':j,'rank_m_plus_P':rank(add(M,P),S),
         'rank_T':rank(T,S),'rank_m_plus_T':rank(add(M,T),S),
         'sigma_rank_P':rank(P,sigma[:j]),'sigma_rank_T':rank(T,sigma[:j])}
    assert row['rank_m_plus_P']==2 and row['sigma_rank_P']==1
    assert row['rank_T']==4 and row['rank_m_plus_T']>=4
    projected_sum+=row['rank_m_plus_T']+row['sigma_rank_T']
    out.append(row)
print(json.dumps({'graph':'C4','n':n,'prefix_checks':out,
                  'original_hankel_sum':3*k-1,'projected_hankel_sum':projected_sum,
                  'status':'all exact checks passed'},indent=2))
