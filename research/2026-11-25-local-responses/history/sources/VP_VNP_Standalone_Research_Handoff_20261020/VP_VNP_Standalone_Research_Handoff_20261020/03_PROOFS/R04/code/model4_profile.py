#!/usr/bin/env python3
"""Exact finite checks for model4.md, standard library only."""
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
import json


def add(*polys):
    out = defaultdict(int)
    for p in polys:
        for a, c in p.items():
            out[a] += c
    return {a:c for a,c in out.items() if c}


def scale(p, c):
    return {a:c*v for a,v in p.items() if c*v}


def mul(p, q):
    out = defaultdict(int)
    for a,c in p.items():
        for b,z in q.items():
            out[tuple(i+j for i,j in zip(a,b))] += c*z
    return {a:c for a,c in out.items() if c}


def power(p, n):
    N = len(next(iter(p)))
    out = {(0,)*N:1}
    while n:
        if n & 1:
            out = mul(out,p)
        n //= 2
        if n:
            p = mul(p,p)
    return out


def var(N, i):
    return {tuple(int(j==i) for j in range(N)):1}


def derivative(p, i):
    out = {}
    for a,c in p.items():
        if a[i]:
            b = list(a)
            b[i] -= 1
            out[tuple(b)] = c*a[i]
    return out


def exact_rank(rows):
    if not rows:
        return 0
    A = [[Fraction(x) for x in row] for row in rows]
    r = 0
    for col in range(len(A[0])):
        pivot = next((i for i in range(r,len(A)) if A[i][col]),None)
        if pivot is None:
            continue
        A[r],A[pivot] = A[pivot],A[r]
        v=A[r][col]
        A[r]=[z/v for z in A[r]]
        for i in range(r+1,len(A)):
            if A[i][col]:
                z=A[i][col]
                A[i]=[a-z*b for a,b in zip(A[i],A[r])]
        r += 1
        if r == len(A):
            break
    return r


def derivative_rank(p, N):
    ds = [derivative(p,i) for i in range(N)]
    mons = sorted(set().union(*(set(q) for q in ds)))
    return exact_rank([[q.get(a,0) for q in ds] for a in mons])


def closed_degree(m,E):
    if E==1:
        return 2**m
    if E%2==0:
        return 2**(m-E//2+1)
    return 3*2**(m-(E+1)//2)


def profile_checks():
    cases=[]
    for m in range(1,15):
        for E in range(1,2*m+1):
            best=-1
            opts=[]
            for b in range(1,m+1):
                for c in range(m-b+1):
                    for H in range(m-b-c+1):
                        if 2*b+c < E:
                            continue
                        degree=(c+2)*2**H
                        if degree>best:
                            best,opts=degree,[(b,c,H)]
                        elif degree==best:
                            opts.append((b,c,H))
            assert best==closed_degree(m,E),(m,E,best)
            cases.append({'m':m,'E':E,'max_degree':best,'optimizers':opts})
    return cases


def extremizer_checks():
    rows=[]
    for E in range(1,9):
        minimum=max(1,(E+1)//2)
        for m in range(minimum,minimum+3):
            if E==1:
                p=power(var(E,0),2**m)
            else:
                r=E//2
                q=add(*(mul(var(E,2*j),var(E,2*j+1)) for j in range(r)))
                p=power(q,2**(m-r)) if E%2==0 else power(mul(q,var(E,E-1)),2**(m-r-1))
            degree=max(map(sum,p))
            rank=derivative_rank(p,E)
            assert rank==E
            assert degree==closed_degree(m,E)
            rows.append({'E':E,'m':m,'degree':degree,'first_partial_rank':rank})
    return rows


def architecture_counts(N,m,d):
    R={1:N,**{e:m*(e//2) for e in range(2,d+1)}}
    pairs=[(a,e-a) for e in range(2,d+1) for a in range(1,e//2+1)]
    products=m*len(pairs)
    params=m*sum(R[a]+R[b] for a,b in pairs)+R[d]
    assert products==m*(d*d//4)
    return {'N':N,'m':m,'d':d,'products':products,'scalar_parameters':params}


def symbolic_trigrading():
    # Coefficient of x^4 in the N=1,m=1,d=4 universal architecture.
    # A=a0..a3; B=b0..b3; K=k0,k1.
    variables=[var(10,i) for i in range(10)]
    a0,a1,a2,a3,b0,b1,b2,b3,k0,k1=variables
    h2=mul(a0,a1)
    h3=mul(mul(a2,b0),h2)
    h4_13=mul(mul(a3,b1),h3)
    h4_22=mul(mul(b2,h2),mul(b3,h2))
    coeff=add(mul(k0,h4_13),mul(k1,h4_22))
    copies=[]
    for D in range(1,7):
        p=power(coeff,D)
        for a in p:
            grading=(sum(a[:4]),sum(a[4:8]),sum(a[8:]))
            assert grading==(4*D,2*D,D),grading
        copies.append({'D':D,'monomials':len(p),'trigrading':[4*D,2*D,D]})
    assert max(a[0] for a in coeff)==2
    return {'coefficient_terms':[{'exponents':a,'coefficient':c} for a,c in coeff.items()],
            'same_label_reuse':True,'copy_checks':copies}


def universal_embedding_check():
    gates=[
        (1,1,(1,1,0),(0,1,1)),
        (1,1,(1,0,-1),(1,2,0)),
        (1,2,(2,0,1),{0:1,1:-1}),
        (1,2,(1,3,0),{0:2,1:1}),
        (3,3,{2:1,3:1},{2:2,3:-1}),
        # Independent degree-four gate after a degree-six gate.
        (2,2,{0:1,1:2},{0:3,1:-1}),
        (2,4,{0:1,1:-1},{5:1}),
    ]
    original={}
    def linear(coeffs):
        return add(*(scale(var(3,i),c) for i,c in enumerate(coeffs)))
    def operand(degree,coeffs):
        return linear(coeffs) if degree==1 else add(*(scale(original[j],c) for j,c in coeffs.items()))
    for j,(a,b,left,right) in enumerate(gates):
        original[j]=mul(operand(a,left),operand(b,right))
    target=add(original[4],scale(original[6],3))
    m,d=len(gates),6
    assigned={}
    counters=Counter()
    for j,(a,b,left,right) in enumerate(gates):
        key=(a+b,a,b)
        assigned[j]=(*key,counters[key])
        counters[key]+=1
    selected={slot:j for j,slot in assigned.items()}
    universal={}
    def uoperand(degree,coeffs):
        return linear(coeffs) if degree==1 else add(*(scale(universal[assigned[j]],c) for j,c in coeffs.items()))
    for e in range(2,d+1):
        for a in range(1,e//2+1):
            b=e-a
            for k in range(m):
                slot=(e,a,b,k)
                if slot not in selected:
                    universal[slot]={}
                else:
                    j=selected[slot]
                    _,_,left,right=gates[j]
                    universal[slot]=mul(uoperand(a,left),uoperand(b,right))
    got=add(universal[assigned[4]],scale(universal[assigned[6]],3))
    assert got==target
    assert len(universal)==m*(d*d//4)
    return {'original_products':m,'universal_products':len(universal),
            'degree':max(map(sum,target)),'target_terms':len(target),
            'gate_degrees_original_order':[a+b for a,b,*_ in gates],
            'shared_registers_preserved':True,'exact_difference':0}


def main():
    profiles=profile_checks()
    result={'status':'PASS','arithmetic':'Python standard library; exact integers and Fractions',
            'degree_profile_cases':len(profiles),
            'profile_sample':[z for z in profiles if z['m']<=4],
            'extremizers':extremizer_checks(),
            'architecture_counts':[architecture_counts(3,5,d) for d in range(2,13)],
            'trigrading':symbolic_trigrading(),
            'universal_embedding':universal_embedding_check(),
            'false_dimension_relaxation':{'relaxed_dimensions':{'U2':3,'U4':1},
              'false_cost_claim':4,'coefficient_matrix_rank':exact_rank([[1,0,0],[0,1,0],[0,0,1]]),
              'single_product_rank_upper_bound':2,'target':'x^4+y^4+z^4'}}
    dest=Path(__file__).resolve().parents[1]/'results'/'model4_profile.json'
    dest.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'PASS','profile_cases':len(profiles),
                      'extremizer_cases':len(result['extremizers']),'output':str(dest)}))

if __name__=='__main__':
    main()
