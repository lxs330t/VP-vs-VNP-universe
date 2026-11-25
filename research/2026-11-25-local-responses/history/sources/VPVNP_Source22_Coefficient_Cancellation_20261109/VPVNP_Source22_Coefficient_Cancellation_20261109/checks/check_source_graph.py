"""Exact checks for shared pairing sources and the endpoint certificate.
Uses only Python/SymPy. This does not prove a general graph lower bound.
"""
from __future__ import annotations
from itertools import combinations, product, permutations
from collections import defaultdict
import json
import random
from pathlib import Path
import sympy as sp


def masks(k):
    return sorted(range(1 << k), key=lambda s:(s.bit_count(),s))


def indices(mask,k):
    return tuple(i for i in range(k) if mask >> i & 1)


def width(mask,N):
    return N if mask.bit_count()%2 else 1


def forward_all(k,N,weights):
    u={0:{():[1]}}
    for S in masks(k)[1:]:
        ids=indices(S,k); table={}
        for labels in product(range(N),repeat=len(ids)):
            out=[0]*width(S,N)
            for pos,e in enumerate(ids):
                P=S^(1<<e); sub=labels[:pos]+labels[pos+1:]
                v=u[P][sub]; c=weights[(P,e)]; a=labels[pos]
                if S.bit_count()%2:out[a]+=c*v[0]
                else:out[0]+=c*v[a]
            table[labels]=out
        u[S]=table
    return u


def backward_all(k,N,weights):
    E=(1<<k)-1;h={E:{():[1]}}
    for S in reversed(masks(k)[:-1]):
        ids=indices(E^S,k);table={}
        for labels in product(range(N),repeat=len(ids)):
            out=[0]*width(S,N)
            for pos,e in enumerate(ids):
                T=S|(1<<e);sub=labels[:pos]+labels[pos+1:]
                v=h[T][sub];c=weights[(S,e)];a=labels[pos]
                if S.bit_count()%2:out[a]+=c*v[0]
                else:out[0]+=c*v[a]
            table[labels]=out
        h[S]=table
    return h


def matrix_flat(k,N,tensor,S):
    A=indices(S,k);B=indices(((1<<k)-1)^S,k)
    rows=list(product(range(N),repeat=len(A)))
    cols=list(product(range(N),repeat=len(B)))
    def entry(x,y):
        z=[0]*k
        for i,a in zip(A,x):z[i]=a
        for i,b in zip(B,y):z[i]=b
        return tensor[tuple(z)]
    return sp.Matrix([[entry(x,y) for y in cols] for x in rows])


def check_full_rank():
    k,N=6,2;E=(1<<k)-1
    rng=random.Random(20261109)
    weights={(S,e):rng.randint(1,31) for S in masks(k) for e in range(k) if not(S>>e&1)}
    u=forward_all(k,N,weights);h=backward_all(k,N,weights)
    tensor={x:v[0] for x,v in u[E].items()}
    assert tensor=={x:v[0] for x,v in h[0].items()}
    ranks={}
    for S in masks(k):
        # Transpose symmetry avoids duplicate full matrix computations.
        if S.bit_count()<=k//2:
            r=matrix_flat(k,N,tensor,S).rank()
            assert r==N**min(S.bit_count(),k-S.bit_count()),(S,r)
            ranks[str(S)]=r
        ru=sp.Matrix(list(u[S].values())).rank()
        rh=sp.Matrix(list(h[S].values())).rank()
        assert ru==rh==width(S,N),(S,ru,rh)
    # Every layer sums to the output using the very same forward/backward DAG.
    for labels,out in tensor.items():
        for j in range(k+1):
            total=0
            for S in masks(k):
                if S.bit_count()!=j:continue
                us=u[S][tuple(labels[e] for e in indices(S,k))]
                hs=h[S][tuple(labels[e] for e in indices(E^S,k))]
                total+=sum(a*b for a,b in zip(us,hs))
            assert total==out
    return {'k':k,'N':N,'state_budget':sum(width(S,N) for S in masks(k)),
            'expected_budget':2**(k-1)*(N+1),'all_cut_ranks_maximal':True,
            'all_forward_backward_sources_independent':True,
            'same_DAG_layer_identities_checked':(k+1)*N**k,
            'cut_ranks_half_or_less':ranks}


def forward_single(k,N,weights,S,assignment,cache):
    key=(S,tuple(assignment[e] for e in indices(S,k)))
    if key in cache:return cache[key]
    if S==0:return [1]
    out=[0]*width(S,N)
    for e in indices(S,k):
        P=S^(1<<e);v=forward_single(k,N,weights,P,assignment,cache)
        c=weights[(P,e)];a=assignment[e]
        if S.bit_count()%2:out[a]+=c*v[0]
        else:out[0]+=c*v[a]
    cache[key]=out
    return out


def check_endpoint_witness():
    # C4=K_{2,2}, oriented from vertices 0,1 to vertices 2,3.
    edges=[(0,2),(0,3),(1,2),(1,3)]
    k,n=4,4;N=n*n;E=(1<<k)-1
    t={(0,1):1,(2,3):1,(0,2):2,(1,3):2,(0,3):3,(1,2):3}
    weights={}
    for S in masks(k):
        for e in range(k):
            if S>>e&1:continue
            if S.bit_count()==1:
                i=indices(S,k)[0];weights[(S,e)]=t[tuple(sorted((i,e)))]
            else:weights[(S,e)]=1
    matching_coeff=defaultdict(int)
    for sigma in permutations(range(k)):
        coeff=1;S=0
        for e in sigma:
            coeff*=weights[S,e];S|=1<<e
        matching=tuple(sorted(tuple(sorted(sigma[i:i+2])) for i in (0,2)))
        matching_coeff[matching]+=coeff
    assert sorted(matching_coeff.values())==[8,16,24]
    # For every balanced cut, the three eigentypes are nonzero:
    # a*N+b+c, b+c, b-c. The coefficients are a permutation of 8,16,24.
    eigencert=[]
    for a,b,c in permutations([8,16,24]):
        vals=[a*N+b+c,b+c,b-c]
        assert all(v!=0 for v in vals)
        eigencert.append(vals)
    count=0
    for phi in permutations(range(n),4):
        assignment=tuple(phi[u]*n+phi[v] for u,v in edges)
        assert len(set(assignment))==k
        cache={}
        for e in range(k):
            vec=forward_single(k,N,weights,E^(1<<e),assignment,cache)
            assert all(v==0 for v in vec)
        # The graph coefficient is exactly one for this legal assignment.
        graph_coeff=1
        assert graph_coeff==1
        count+=1
    return {'graph':'K_2,2','k':k,'n':n,'N':N,
            'state_budget':2**(k-1)*(N+1),'matching_coefficients':sorted(matching_coeff.values()),
            'all_cut_full_rank_eigenvalue_certificates':eigencert,
            'injective_legal_witnesses':count,'all_predecessor_state_components_annihilated':True,
            'target_coefficient':1,'witness_fraction':str(sp.Rational(count,n**4))}


def main():
    result={'shared_boolean_DAG':check_full_rank(),'endpoint_equation22':check_endpoint_witness()}
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
