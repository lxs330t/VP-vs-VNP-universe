#!/usr/bin/env python3
"""Exact rational projected-MC3 quartic Jacobian; Python standard library only."""
import json, random, math
from fractions import Fraction
from pathlib import Path


def rref(matrix):
    A=[[Fraction(x) for x in row] for row in matrix]
    piv=[]; rr=0
    for c in range(len(A[0])):
        z=next((j for j in range(rr,len(A)) if A[j][c]),None)
        if z is None: continue
        A[rr],A[z]=A[z],A[rr]
        q=A[rr][c]; A[rr]=[x/q for x in A[rr]]
        for j in range(len(A)):
            if j!=rr and A[j][c]:
                q=A[j][c]; A[j]=[a-q*b for a,b in zip(A[j],A[rr])]
        piv.append(c);rr+=1
        if rr==len(A):break
    return A,piv

def det(matrix):
    A=[[Fraction(x) for x in row] for row in matrix];n=len(A);ans=Fraction(1)
    for c in range(n):
        z=next((j for j in range(c,n) if A[j][c]),None)
        if z is None:return Fraction(0)
        if z!=c:A[c],A[z]=A[z],A[c];ans=-ans
        q=A[c][c];ans*=q
        for j in range(c+1,n):
            f=A[j][c]/q
            for k in range(c+1,n):A[j][k]-=f*A[c][k]
    return ans

def run(N=3,seed=35,override_values=None):
    P=6*N+8
    names=['%s%d_%d'%(('L' if j%2==0 else 'M'),j//2+1,i) for j in range(6) for i in range(N)]+['b21','e21','b31','e31','b32','e32','k2','k3']
    rng=random.Random(seed);vals=override_values if override_values is not None else [rng.randint(-3,3) for _ in range(P)]
    zero=(0,)*N
    def add(A,B):
        C={e:list(c) for e,c in A.items()}
        for e,c in B.items():
            if e not in C:C[e]=[0]*(P+1)
            C[e]=[a+b for a,b in zip(C[e],c)]
        return C
    def mul(A,B):
        C={}
        for e,a in A.items():
            for f,b in B.items():
                g=tuple(x+y for x,y in zip(e,f))
                if sum(g)>4:continue
                if g not in C:C[g]=[0]*(P+1)
                C[g][0]+=a[0]*b[0]
                for j in range(1,P+1):C[g][j]+=a[j]*b[0]+a[0]*b[j]
        return C
    def param(j):
        a=[0]*(P+1);a[0]=vals[j];a[j+1]=1
        return {zero:a}
    forms=[]
    for j in range(6):
        A={}
        for i in range(N):
            e=tuple(int(k==i) for k in range(N));A[e]=next(iter(param(j*N+i).values()))
        forms.append(A)
    L1,M1,L2,M2,L3,M3=forms
    b21,e21,b31,e31,b32,e32,k2,k3=[param(j) for j in range(6*N,P)]
    q1,q2=mul(L1,M1),mul(L2,M2)
    A21=add(mul(e21,L2),mul(b21,M2));A32=add(mul(e32,L3),mul(b32,M3))
    p=mul(mul(mul(k2,b21),e21),mul(q1,q1))
    inside=add(mul(mul(A32,A21),q1),mul(mul(b31,e31),mul(q1,q1)))
    inside=add(inside,mul(add(mul(b31,e32),mul(b32,e31)),mul(q1,q2)))
    inside=add(inside,mul(mul(b32,e32),mul(q2,q2)))
    p=add(p,mul(k3,inside))
    h1=q1
    h2=mul(add(L2,mul(b21,h1)),add(M2,mul(e21,h1)))
    h3=mul(add(add(L3,mul(b31,h1)),mul(b32,h2)),add(add(M3,mul(e31,h1)),mul(e32,h2)))
    full=add(mul(k2,h2),mul(k3,h3))
    for e in set(p)|set(full):
        if sum(e)==4: assert p.get(e,[0]*(P+1))==full.get(e,[0]*(P+1))
    mons=sorted(p,reverse=True);J=[p[e][1:] for e in mons]
    _,piv=rref(J);rank=len(piv)
    _,rows=rref(list(map(list,zip(*[[row[c] for c in piv] for row in J]))))
    minor=[[J[r][c] for c in piv] for r in rows]
    determinant=det(minor)
    result={'N':N,'degree':4,'cost':3,'seed':seed,'coefficient_dimension':math.comb(N+3,4),'rank':rank,'formula_matches_direct_register_recursion':True,'parameter_order':names,'parameter_values':vals,'monomial_order':mons,'quartic_coefficients':[p[e][0] for e in mons],'jacobian':J,'pivot_columns':piv,'pivot_rows':rows,'minor_determinant':str(determinant)}
    path=Path('vp_round3/results/representation3_jacobian_N%d.json'%N);path.write_text(json.dumps(result,indent=2))
    print(json.dumps({k:v for k,v in result.items() if k not in ('jacobian','monomial_order','parameter_order','quartic_coefficients')},indent=2))
    return result
if __name__=='__main__':
    import sys
    N=int(sys.argv[1]) if len(sys.argv)>1 else 3
    baseforms=[[1,0,0],[0,1,0],[0,0,1],[1,1,1],[1,2,3],[0,0,0]]
    simple=[a for f in baseforms for a in (f+[0]*(N-3))]+[1,1,0,1,1,1,1,1] if N>=3 else None
    run(N,0 if N>=3 else 35,simple)
