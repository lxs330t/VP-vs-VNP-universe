#!/usr/bin/env python3
"""Exact finite-field regressions for Round 4 target and capacity formulas.

The general statements are proved in agents/target4.md. Modular ranks certify
nonzero minors over Q; structural upper bounds are proved separately.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, ceil, log2
from pathlib import Path
import json

P = 1000003

def rank_mod(rows, prime=P):
    basis = {}
    for source in rows:
        v = {j: x % prime for j, x in enumerate(source) if x % prime}
        while v:
            j = min(v)
            if j not in basis:
                inv = pow(v[j], -1, prime)
                basis[j] = {i: x * inv % prime for i, x in v.items()}
                break
            c = v[j]
            for i, x in basis[j].items():
                y = (v.get(i, 0) - c*x) % prime
                if y:
                    v[i] = y
                else:
                    v.pop(i, None)
    return len(basis)

def sign(p):
    return (-1)**sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))

def det_per_terms(n, determinant=False):
    return {tuple(n*i+p[i] for i in range(n)): sign(p) if determinant else 1
            for p in permutations(range(n))}

def derivatives(n, determinant=False):
    terms = det_per_terms(n, determinant)
    ans = []
    for k in range(n+1):
        polys = defaultdict(lambda: defaultdict(int))
        for mon, c in terms.items():
            for sub in combinations(mon, k):
                left = tuple(v for v in mon if v not in sub)
                polys[sub][left] += c
        columns = sorted({mon for f in polys.values() for mon in f})
        rows = [[f.get(mon, 0) for mon in columns] for f in polys.values()]
        observed = rank_mod(rows)
        expected = comb(n, k)**2
        assert observed == expected
        ans.append(dict(n=n, k=k, determinant=determinant, rank=observed, expected=expected))
    return ans

def row_flattening(n, k, determinant=False):
    terms = det_per_terms(n, determinant)
    left = sorted({tuple(v for v in mon if v//n < k) for mon in terms})
    right = sorted({tuple(v for v in mon if v//n >= k) for mon in terms})
    entry = {(tuple(v for v in mon if v//n < k),tuple(v for v in mon if v//n >= k)):c
             for mon,c in terms.items()}
    observed = rank_mod([[entry.get((l,r),0) for r in right] for l in left])
    assert observed == comb(n,k)
    return dict(n=n,k=k,determinant=determinant,rank=observed)

def walsh(n, k):
    assignments = list(product(range(n), repeat=k))
    signs = list(product((-1,1), repeat=n))
    rows = [[__import__('math').prod(s[j] for j in col) for col in assignments] for s in signs]
    observed = rank_mod(rows)
    expected = sum(comb(n,j) for j in range(k+1) if j%2==k%2)
    assert observed == expected
    for cols in combinations(range(n),k):
        target = set(cols)
        for a_index,a in enumerate(assignments):
            numerator=sum(__import__('math').prod(s[j] for j in cols)*rows[s_index][a_index]
                          for s_index,s in enumerate(signs))
            expected_coeff = int(len(set(a)) == k and set(a) == target)
            assert numerator == 2**n*expected_coeff
    return dict(n=n,k=k,rank=observed,expected=expected)

def compositions(total, length):
    if length == 1:
        yield (total,)
    else:
        for first in range(total+1):
            for tail in compositions(total-first,length-1):
                yield (first,)+tail

def gaussian_cat(N,a):
    basis=list(compositions(a,N))
    mat=[]
    for alpha in basis:
        row=[]
        for beta in basis:
            v=tuple(x+y for x,y in zip(alpha,beta))
            if any(x%2 for x in v):
                row.append(0)
            else:
                gamma=tuple(x//2 for x in v)
                entry=factorial(a)
                for x in gamma:
                    entry *= factorial(2*x)//factorial(x)
                # Check moment identity with exact rational arithmetic.
                moment=Fraction(1)
                for x in gamma:
                    moment *= Fraction(factorial(2*x),2**x*factorial(x))
                assert entry == factorial(a)*2**a*moment
                row.append(entry)
        mat.append(row)
    observed=rank_mod(mat)
    assert observed == comb(N+a-1,a)
    # Verify exact Fischer eigenvectors q^j Re(x1+i*x2)^(a-2j).
    eigenchecks=[]
    for j in range(a//2+1):
        degree=a-2*j
        vec=defaultdict(int)
        for gamma in compositions(j,N):
            qcoeff=factorial(j)
            for g in gamma:
                qcoeff//=factorial(g)
            for r in range(0,degree+1,2):
                alpha=list(2*g for g in gamma)
                alpha[0]+=degree-r
                alpha[1]+=r
                vec[tuple(alpha)]+=qcoeff*comb(degree,r)*(-1)**(r//2)
        eig=Fraction(2**a*factorial(a),factorial(j))
        for t in range(j):
            eig*=Fraction(N,2)+a-j+t
        for i,alpha in enumerate(basis):
            denom=__import__('math').prod(factorial(x) for x in alpha)
            actual=Fraction(sum(mat[i][b]*vec.get(beta,0) for b,beta in enumerate(basis)),denom)
            assert actual == eig*vec.get(alpha,0)
        eigenchecks.append(dict(j=j,harmonic_degree=degree,eigenvalue=str(eig)))
    bounds=[]
    for k in range(1,2*a):
        c=ceil(k/2)
        B=2**k*comb(N+a-c-1,a-c)
        lower=Fraction(observed,B)
        simple=Fraction(N,a)**c/2**k
        assert lower >= simple
        bounds.append(dict(k=k,c=c,lower=str(lower),simplified_lower=str(simple)))
    return dict(N=N,a=a,cat_rank=observed,expected=comb(N+a-1,a),bounds=bounds,eigenchecks=eigenchecks)

def imm(w,d,mask):
    terms={}
    for interior in product(range(w),repeat=d-1):
        inds=(0,)+interior+(0,)
        mon=tuple((j,inds[j],inds[j+1]) for j in range(d))
        left=tuple(v for v in mon if mask[v[0]])
        right=tuple(v for v in mon if not mask[v[0]])
        terms[(left,right)]=1
    left=sorted({l for l,r in terms})
    right=sorted({r for l,r in terms})
    observed=rank_mod([[terms.get((l,r),0) for r in right] for l in left])
    transitions=sum(mask[i] != mask[i+1] for i in range(d-1))
    assert observed == w**transitions
    return dict(w=w,d=d,mask=list(map(int,mask)),transitions=transitions,rank=observed)

def cyclic_pencil(n):
    coefficients=defaultdict(int)
    det_coefficients=defaultdict(int)
    for p in permutations(range(n)):
        if all(p[i] in (i,(i+1)%n) for i in range(n)):
            ydegree=sum(p[i] != i for i in range(n))
            coefficients[ydegree] += 1
            det_coefficients[ydegree] += sign(p)
    assert dict(coefficients) == {0:1,n:1}
    assert dict(det_coefficients) == {0:1,n:(-1)**(n-1)}
    return dict(n=n,per=dict(coefficients),det=dict(det_coefficients))

def main():
    out={"modulus":P,"status":"pass"}
    out["derivatives"]=[x for n in range(2,6) for det in (False,True) for x in derivatives(n,det)]
    out["row_flattening"]=[row_flattening(n,k,det) for n in range(2,7) for k in range(1,n) for det in (False,True)]
    out["walsh"]=[walsh(n,k) for n in range(2,6) for k in range(1,n+1)]
    out["gaussian_catalecticants"]=[gaussian_cat(N,a) for N in range(2,6) for a in range(1,5)]
    out["imm"]=[imm(2,d,mask) for d in range(2,7) for mask in product((False,True),repeat=d)]
    out["cyclic_pencils"]=[cyclic_pencil(n) for n in range(3,9)]
    n=1024; N=n*n; a=n//2; k=ceil(log2(n)); c=ceil(k/2)
    lo=Fraction(N,a)**c/2**k
    out["same_scale_easy_family"]={"n":n,"N":N,"degree":2*a,"k":k,"strength_lower_bound":str(lo),
                                    "HMC_upper_bound":ceil(N/2)+(a.bit_length()-1)}
    dest=Path(__file__).resolve().parents[1]/"results"/"target4_exact_checks.json"
    dest.write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps({"status":"pass","output":str(dest),"families":{key:len(value) for key,value in out.items() if isinstance(value,list)}}))

if __name__ == "__main__":
    main()
