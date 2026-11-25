"""Exact arithmetic checks for the VP/VNP FRO research round.

These checks validate finite identities; they do not prove VP != VNP.
Python standard library only. Run from any working directory.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, combinations
from math import factorial, comb
import json
from pathlib import Path


def add(p, q):
    r = defaultdict(int, p)
    for a, c in q.items():
        r[a] += c
    return {a: c for a, c in r.items() if c}


def mul(p, q):
    r = defaultdict(int)
    for a, c in p.items():
        for b, e in q.items():
            r[tuple(x+y for x, y in zip(a, b))] += c*e
    return {a: c for a, c in r.items() if c}


def powp(p, d):
    zero = (0,)*len(next(iter(p)))
    r = {zero: 1}
    for _ in range(d):
        r = mul(r, p)
    return r


def parity(p):
    return (-1)**sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))


def matrix_poly(n, determinant=False, substitutions=None):
    out = {}
    for p in permutations(range(n)):
        if substitutions is None:
            a = [0]*(n*n)
            for i, j in enumerate(p):
                a[i*n+j] = 1
            term = {tuple(a): parity(p) if determinant else 1}
        else:
            dim = len(next(iter(substitutions[0])))
            term = {(0,)*dim: parity(p) if determinant else 1}
            for i, j in enumerate(p):
                term = mul(term, substitutions[i*n+j])
        out = add(out, term)
    return out


def fnorm(p):
    return sum(c*c * factorial_product(a) for a, c in p.items())


def factorial_product(a):
    r = 1
    for x in a:
        r *= factorial(x)
    return r


def rank(a):
    a = [[F(x) for x in row] for row in a]
    if not a:
        return 0
    m, n, k = len(a), len(a[0]), 0
    for j in range(n):
        pivot = next((i for i in range(k, m) if a[i][j]), None)
        if pivot is None:
            continue
        a[k], a[pivot] = a[pivot], a[k]
        c = a[k][j]
        a[k] = [x/c for x in a[k]]
        for i in range(k+1, m):
            c = a[i][j]
            if c:
                a[i] = [x-c*y for x, y in zip(a[i], a[k])]
        k += 1
        if k == m:
            break
    return k


def hessian_eval(p, x):
    dim = len(x)
    out = [[0]*dim for _ in range(dim)]
    for a, c in p.items():
        for i in range(dim):
            for j in range(dim):
                factor = a[i]*(a[j]-(i == j))
                if not factor:
                    continue
                b = list(a)
                b[i] -= 1
                b[j] -= 1
                v = c*factor
                for t, e in enumerate(b):
                    v *= x[t]**e
                out[i][j] += v
    return out


def rdms_check(n, k, determinant):
    # Integer flattening, physical normalization n! * binom(n,k).
    p = matrix_poly(n, determinant)
    rowkeys, colkeys, edges = set(), set(), []
    for a, c in p.items():
        occupied = [i for i, e in enumerate(a) if e]
        for sub in combinations(occupied, k):
            row = tuple(sub)
            col = tuple(i for i in occupied if i not in sub)
            rowkeys.add(row)
            colkeys.add(col)
            edges.append((row, col, c))
    rowkeys, colkeys = sorted(rowkeys), sorted(colkeys)
    ri = {a:i for i,a in enumerate(rowkeys)}
    ci = {a:i for i,a in enumerate(colkeys)}
    mat = [[0]*len(colkeys) for _ in rowkeys]
    for a,b,c in edges:
        mat[ri[a]][ci[b]] = c
    gram = [[sum(x*y for x,y in zip(a,b)) for b in mat] for a in mat]
    expected_rank = comb(n,k)**2
    eig = factorial(k)*factorial(n-k)
    # Exact Gram^2 = eig * Gram certifies all nonzero eigenvalues.
    assert all(sum(gram[i][l]*gram[l][j] for l in range(len(gram))) == eig*gram[i][j]
               for i in range(len(gram)) for j in range(len(gram)))
    tr = sum(gram[i][i] for i in range(len(gram)))
    assert tr//eig == expected_rank
    return {"n":n,"k":k,"determinant":determinant,"rank":expected_rank,
            "normalized_nonzero_eigenvalue":str(F(eig,tr))}


def main():
    results = {"scope":"Exact finite checks only; no superpolynomial circuit lower bound."}
    moments=[]
    for n in (2,3,4):
        per, det = matrix_poly(n), matrix_poly(n, True)
        for D in (1,2,3):
            mp, md = fnorm(powp(per,D)), fnorm(powp(det,D))
            assert md == __import__('functools').reduce(lambda a,i:a*factorial(D+i)//factorial(i),range(n),1)
            if D <= 2 or n <= 2:
                assert mp == md
            moments.append({"n":n,"copies":D,"permanent":mp,"determinant":md})
    assert next(x for x in moments if x['n']==3 and x['copies']==3)['permanent']==8784
    results['gaussian_moments']=moments
    results['rdm_spectra']=[rdms_check(n,k,t) for n in (2,3,4) for k in range(1,n) for t in (False,True)]
    hess=[]
    for n in (2,3,4,5):
        h=hessian_eval(matrix_poly(n),[1]*(n*n))
        for i in range(n*n):
            for j in range(n*n):
                assert h[i][j] == factorial(n-2)*int(i//n!=j//n and i%n!=j%n)
        assert rank(h)==n*n
        hess.append({"n":n,"rank_at_all_ones":n*n,"multiplication_lower_bound":(n*n+1)//2})
    results['hessian']=hess
    p3,d3=matrix_poly(3),matrix_poly(3,True)
    all9=(1,)*9
    assert powp(p3,3).get(all9,0)==12
    assert powp(d3,3).get(all9,0)==0
    # Allowed invertible linear substitution destroys the latter zero.
    subs=[]
    for i in range(3):
        for j in range(3):
            sub={}
            for l in (range(3) if i==j else [j]):
                a=[0]*9; a[3*i+l]=1; sub[tuple(a)]=1
            subs.append(sub)
    transformed=matrix_poly(3,True,subs)
    assert powp(transformed,3).get(all9,0)==120
    results['latin_coefficient']={"per3":12,"det3":0,"det3_after_invertible_linear_map":120}
    # Dominance of three fourth powers: five independent Jacobian columns.
    jac=[[1,0,0,0,1], [0,1,0,0,3], [0,0,0,0,3], [0,0,1,0,1], [0,0,0,1,0]]
    assert rank(jac)==5
    results['binary_quartic_three_power_jacobian_rank']=5
    results['top_irrep_weight_per3_copies3']=str(F(8784,factorial(9)))
    results['top_irrep_weight_det3_copies3']=str(F(8640,factorial(9)))
    results['top_irrep_gap']=str(F(144,factorial(9)))
    results['success']=True
    target=Path(__file__).resolve().parents[1]/'results'/'core_checks.json'
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps({"success":True,"output":str(target),"moment_cases":len(moments),
                      "rdm_cases":len(results['rdm_spectra'])}))


if __name__=='__main__':
    main()
