#!/usr/bin/env python3
"""Exact modular certificate that a four-variable per4 restriction is smooth.
Full Macaulay rank modp proves the same integer matrix has full rational rank;
its degree9 ideal part is all Sym9, excluding any projective critical point.
No floating-point calculations or probabilistic inference are used.
"""
from itertools import permutations
from pathlib import Path
import json,random,hashlib

def monomials(N,d):
    if N==1:return [(d,)]
    return [(i,)+tail for i in range(d,-1,-1) for tail in monomials(N-1,d-i)]

def add(A,B):
    C=dict(A)
    for e,a in B.items():C[e]=C.get(e,0)+a
    return {e:a for e,a in C.items() if a}

def mul(A,B):
    C={}
    for e,a in A.items():
        for f,b in B.items():
            g=tuple(x+y for x,y in zip(e,f));C[g]=C.get(g,0)+a*b
    return {e:a for e,a in C.items() if a}

def test(seed=131,p=1009):
    N=4;rng=random.Random(seed)
    entries=[[rng.randint(-1,1) for _ in range(N)] for _ in range(16)]
    basis1=monomials(N,1)
    A=[dict(zip(basis1,row)) for row in entries]
    P={};one={(0,)*N:1}
    for sigma in permutations(range(4)):
        Q=one
        for i,j in enumerate(sigma):Q=mul(Q,A[4*i+j])
        P=add(P,Q)
    grads=[]
    for i in range(N):
        G={}
        for e,a in P.items():
            if e[i]:
                f=list(e);f[i]-=1;G[tuple(f)]=a*e[i]
        grads.append(G)
    rows=monomials(N,9);rowidx={e:i for i,e in enumerate(rows)}
    multiples=monomials(N,6)
    columns=[]
    for G in grads:
        for m in multiples:
            col=[0]*len(rows)
            for e,a in G.items():
                f=tuple(x+y for x,y in zip(e,m));col[rowidx[f]]=a%p
            columns.append(col)
    pivbasis={};selected=[];detproduct=1;swaps=0
    for c,col0 in enumerate(columns):
        col=list(col0)
        for r in sorted(pivbasis):
            f=col[r]
            if f:col=[(a-f*b)%p for a,b in zip(col,pivbasis[r])]
        r=next((i for i,a in enumerate(col) if a),None)
        if r is not None:
            z=col[r];detproduct=detproduct*z%p
            inv=pow(z,-1,p);pivbasis[r]=[a*inv%p for a in col]
            selected.append(c)
        if len(selected)==len(rows):break
    # For full rank pivotrows are a permutation; determinant is product of pivots
    # times the sign of that row permutation.
    # Recover pivots in insertion order independently from selected-column elimination.
    basis2={};pivot_order=[];prod2=1
    for c in selected:
        col=list(columns[c])
        for r in sorted(basis2):
            f=col[r]
            if f:col=[(a-f*b)%p for a,b in zip(col,basis2[r])]
        r=next(i for i,a in enumerate(col) if a);pivot_order.append(r)
        z=col[r];prod2=prod2*z%p;iv=pow(z,-1,p);basis2[r]=[a*iv%p for a in col]
    inversions=sum(a>b for i,a in enumerate(pivot_order) for b in pivot_order[i+1:])
    determinant=(-prod2 if inversions%2 else prod2)%p
    result={'seed':seed,'prime':p,'matrix_entries_linear_coefficients':entries,'linear_monomial_order':basis1,'quartic_coefficients':[[list(e),a] for e,a in sorted(P.items(),reverse=True)],'macaulay_degree':9,'number_rows':len(rows),'number_columns':len(columns),'rank_mod_prime':len(selected),'selected_columns':selected,'pivot_row_order':pivot_order,'selected_minor_determinant_mod_prime':determinant,'matrix_sha256':hashlib.sha256(json.dumps(columns).encode()).hexdigest()}
    Path('vp_round3/results/representation3_per4_smooth_slice.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({k:v for k,v in result.items() if k not in ('selected_columns','pivot_row_order','quartic_coefficients')},indent=2))
    return result
if __name__=='__main__':test()
