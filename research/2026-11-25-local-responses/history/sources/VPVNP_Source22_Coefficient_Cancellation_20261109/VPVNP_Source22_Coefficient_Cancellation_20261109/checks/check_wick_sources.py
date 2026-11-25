from itertools import product, combinations
from collections import Counter
from math import comb
import json
import sympy as sp


def moment(labels):
    out=1
    for c in Counter(labels).values():
        if c%2:return 0
        for a in range(1,c,2):out*=a
    return out

def coeff_wick(S,M):
    return sp.Matrix([moment(a) for a in product(range(M),repeat=len(S))])

def sources(S,M):
    S=tuple(S)
    if not S:return sp.Matrix([[1]])
    if len(S)%2==0:return coeff_wick(S,M)
    cols=[]
    for j,i in enumerate(S):
        for a in range(M):
            cols.append(sp.Matrix([int(labels[j]==a)*moment(labels[:j]+labels[j+1:]) for labels in product(range(M),repeat=len(S))]))
    B=sp.Matrix.hstack(*cols)
    piv=B.rref()[1]
    return B[:,list(piv)]

def extend(S,e,U,M):
    T=tuple(sorted(S+(e,))); pos=T.index(e)
    rows=list(product(range(M),repeat=len(T)))
    smaller=list(product(range(M),repeat=len(S)))
    idx={a:j for j,a in enumerate(smaller)}
    cols=[]
    for a in range(M):
        for j in range(U.cols):
            cols.append(sp.Matrix([int(lab[pos]==a)*U[idx[lab[:pos]+lab[pos+1:]],j] for lab in rows]))
    return sp.Matrix.hstack(*cols) if cols else sp.zeros(M**len(T),0)

def run(k,M):
    assert k%2==0
    E=tuple(range(k)); src={}
    for d in range(k+1):
        for S in combinations(E,d):src[S]=sources(S,M)
    for T,U in src.items():
        if not T:continue
        incoming=[]
        for e in T:
            S=tuple(i for i in T if i!=e)
            incoming.append(extend(S,e,src[S],M))
        A=sp.Matrix.hstack(*incoming)
        assert A.row_join(U).rank()==A.rank(),(T,A.shape,U.shape)
    ranks=[]
    for j in range(k//2+1):
        S=E[:j];C=E[j:]
        A=sp.Matrix([[moment(a+b) for b in product(range(M),repeat=len(C))] for a in product(range(M),repeat=j)])
        rank=A.rank(); expected=comb(M+j-1,j)
        assert rank==expected,(j,rank,expected)
        ranks.append(rank)
    return {'k':k,'M':M,'source_dimensions_by_layer':[sum(U.cols for S,U in src.items() if len(S)==j) for j in range(k+1)],'actual_total':sum(U.cols for U in src.values()),'budget_bound':2**(k-1)+M*k*2**(k-2),'all_source_inclusions':True,'cut_ranks_through_middle':ranks,'expected_binomial_ranks':True}

if __name__=='__main__':
    print(json.dumps({'checks':[run(4,2),run(6,2)],'scope':'Exact finite checks of general symbolic proof; no target lower bound.'},indent=2))
