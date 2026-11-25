#!/usr/bin/env python3
"""Exact finite audits for the Round-5 permanent geometry branch.

Finite checks validate the displayed identities; they are not the proof of the
arbitrary-size dimension or circuit statements in agents/target5.md.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial, log2, floor
from pathlib import Path
import json


def add(p, q, scalar=1):
    z = dict(p)
    for mon, c in q.items():
        z[mon] = z.get(mon, 0) + scalar*c
        if not z[mon]:
            del z[mon]
    return z


def mul(p, q):
    z = defaultdict(int)
    for a, c in p.items():
        for b, d in q.items():
            z[tuple(sorted(a+b))] += c*d
    return {m:c for m,c in z.items() if c}


def var(name):
    return {(name,): 1}


ONE = {(): 1}


def permanent_poly(mat):
    if not mat:
        return ONE
    z = {}
    for sigma in permutations(range(len(mat))):
        term = ONE
        for i, j in enumerate(sigma):
            term = mul(term, mat[i][j])
        z = add(z, term)
    return z


def xie_identities():
    checked = 0
    for m in range(1, 5):
        y = [[var(f'y{i}_{j}') for j in range(m)] for i in range(m)]
        u = [var(f'u{i}') for i in range(m)]
        v = [var(f'v{j}') for j in range(m)]
        def p(a, b):
            return permanent_poly([[y[i][j] for j in b] for i in a])
        def bordered(a, b):
            z = p(a, b)
            for i in a:
                for j in b:
                    z = add(z, mul(mul(u[i], v[j]),
                        p(tuple(k for k in a if k != i), tuple(k for k in b if k != j))))
            mat = [[y[i][j] for j in b] + [u[i]] for i in a]
            mat.append([v[j] for j in b]+[ONE])
            assert z == permanent_poly(mat)
            return z
        for h in range(2, m+1):
            for a in combinations(range(m), h-1):
                for b in combinations(range(m), h):
                    lhs = {}
                    for j in b:
                        lhs = add(lhs, mul(v[j], bordered(a, tuple(k for k in b if k != j))))
                    mat = [[y[i][j] for j in b] for i in a] + [[v[j] for j in b]]
                    lhs = add(lhs, permanent_poly(mat), -1)
                    rhs = {}
                    for i in a:
                        for j, ell in combinations(b, 2):
                            term = mul(mul(mul(u[i], v[j]), v[ell]),
                                p(tuple(k for k in a if k != i),
                                  tuple(k for k in b if k not in (j,ell))))
                            rhs = add(rhs, term, 2)
                    assert lhs == rhs
                    checked += 1
    return checked


def border_supports():
    tested = 0
    dims = {}
    for k in range(2, 9):
        maximum = 0
        for a in range(1 << k):
            for b in range(1 << k):
                ua, vb = a.bit_count(), b.bit_count()
                valid = not ((ua >= 1 and vb >= 2) or (ua >= 2 and vb >= 1))
                if valid:
                    maximum = max(maximum, ua+vb)
                tested += 1
        assert maximum == k
        dims[str(k)] = maximum
    return tested, dims


def rank(mat):
    a = [list(map(Fraction, row)) for row in mat]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        v = a[r][j]
        a[r] = [x/v for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][j]:
                c = a[i][j]
                a[i] = [x-c*y for x,y in zip(a[i],a[r])]
        r += 1
        if r == len(a):
            break
    return r


def hessian_checks():
    out = []
    for n in range(2, 8):
        positions = [(i,j) for i in range(n) for j in range(n)]
        h = []
        for i,j in positions:
            row = []
            for k,ell in positions:
                row.append(factorial(n-2) if i != k and j != ell and {i,k} == {0,1} else 0)
            h.append(row)
        r = rank(h)
        assert r == 2*n
        out.append({'n':n,'rank':r,'transverse_rank':2*n,
                    'off_diagonal_block_det': factorial(n-2)**n * (n-1)*(-1)**(n-1)})
    return out


class Cyclotomic:
    """Integer arithmetic in Z[zeta_d] for d=2,3,4,5."""
    PHI = {2:[1,1],3:[1,1,1],4:[1,0,1],5:[1,1,1,1,1]}
    def __init__(self, d):
        self.d = d
        self.phi = self.PHI[d]
        self.degree = len(self.phi)-1
        self.zero = (0,)*self.degree
        self.one = self.integer(1)
        self.zeta = self.reduce([0,1])
    def integer(self, a):
        return (a,)+(0,)*(self.degree-1)
    def reduce(self, coeffs):
        a = list(coeffs)
        while len(a) > self.degree:
            c = a[-1]
            shift = len(a)-len(self.phi)
            for j,v in enumerate(self.phi):
                a[shift+j] -= c*v
            a.pop()
        return tuple(a+[0]*(self.degree-len(a)))
    def add(self, a,b):
        return tuple(x+y for x,y in zip(a,b))
    def mul(self,a,b):
        z=[0]*(2*self.degree-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                z[i+j] += x*y
        return self.reduce(z)
    def power(self,a,k):
        z=self.one
        for _ in range(k):
            z=self.mul(z,a)
        return z
    def permanent(self,a):
        n=len(a)
        # Ryser with exact arithmetic, including the empty permanent.
        ans=self.zero
        for mask in range(1<<n):
            term=self.one
            for row in a:
                s=self.zero
                for j in range(n):
                    if mask>>j&1:
                        s=self.add(s,row[j])
                term=self.mul(term,s)
            sign=(-1)**(n-mask.bit_count())
            ans=self.add(ans,tuple(sign*x for x in term))
        return ans


def block_minors():
    out=[]
    for b,t,d in [(2,2,2),(3,2,2),(2,3,3),(3,3,3),(2,4,4),(2,5,5)]:
        k=Cyclotomic(d)
        r=b*t
        columns=[]
        for h in range(b):
            for _ in range(t-d):
                columns.append([k.one if i//t==h else k.zero for i in range(r)])
        for h in range(1,b):
            for j in range(d):
                columns.append([k.one if i//t<h else
                    k.mul(k.integer(2),k.power(k.zeta,j)) if i//t==h else k.zero for i in range(r)])
        assert len(columns)==r-d
        theta=(-1)**(d+1)*2**d
        count=0
        for omitted in combinations(range(r),d):
            omitted_set=set(omitted)
            rows=[i for i in range(r) if i not in omitted_set]
            mat=[[col[i] for col in columns] for i in rows]
            actual=k.permanent(mat)
            blocks={i//t for i in omitted}
            expected=0
            if len(blocks)==1:
                h=next(iter(blocks))+1
                lam=theta**(b-1) if h==1 else theta**(b-h)*(1+theta)**(h-2)
                expected=lam*factorial(t-d)*factorial(t)**(b-1)
            assert actual==k.integer(expected),(b,t,d,omitted,actual,expected)
            count+=1
        out.append({'blocks':b,'rows_per_block':t,'degree':d,'checked_minors':count})
    return out


def matching_poly(t,s,d,excluded_rows=(),excluded_columns=()):
    rows=[i for i in range(t) if i not in excluded_rows]
    cols=[a for a in range(s) if a not in excluded_columns]
    if d<0:
        return {}
    if d==0:
        return ONE
    z={}
    for rr in combinations(rows,d):
        for cc in combinations(cols,d):
            mat=[[var(f'x{i}_{a}') for a in cc] for i in rr]
            z=add(z,permanent_poly(mat))
    return z


def derivative(poly, name):
    z={}
    for mon,c in poly.items():
        multiplicity=mon.count(name)
        if multiplicity:
            lst=list(mon)
            lst.remove(name)
            z=add(z,{tuple(lst):c*multiplicity})
    return z


def matching_recurrences():
    count=0
    for t,s,d in [(3,3,3),(4,3,3),(4,4,3),(4,4,4),(5,3,3)]:
        p=matching_poly(t,s,d)
        q=d-1
        for a in range(s):
            for i in range(t):
                rhs={}
                for r in range(q+1):
                    for jj in combinations([j for j in range(t) if j!=i],r):
                        term=matching_poly(t,s,q-r,excluded_rows=(i,)+jj)
                        for j in jj:
                            term=mul(term,var(f'x{j}_{a}'))
                        rhs=add(rhs,term,(-1)**r*factorial(r))
                assert derivative(p,f'x{i}_{a}')==rhs
                count+=1
    return count


def disjointness_ranks():
    out=[]
    for t in range(3,9):
        for d in range(3,t+1):
            for h in range(1,d):
                rows=list(combinations(range(t),h))
                cols=list(combinations(range(t),d-h))
                mat=[[int(not(set(a)&set(b))) for b in cols] for a in rows]
                actual=rank(mat)
                upper=min(comb(t,h),comb(t,d-h))
                assert actual==upper
                out.append({'t':t,'d':d,'h':h,'rank':actual})
    return out


def higher_jet_row_ranks():
    out=[]
    for n in range(2,11):
        for k in range(2,n+1):
            subsets=list(combinations(range(n),k-1))
            a=[[int(j not in ss) for j in range(n)] for ss in subsets]
            actual=rank(a)
            assert actual==n
            out.append({'n':n,'vanishing_rows_k':k,'rank_per_zero_row':actual,
                        'generic_transverse_jet_rank':n*k})
    return out


def parameter_table():
    out=[]
    # Powers n=2^ell avoid any uncertainty in the large integer n.
    for ell in [16,32,64,128,256,512,1024]:
        n=1<<ell
        lam=log2(ell)
        t=floor(ell-4*lam)
        d=floor(t/lam)
        if d<3:
            continue
        b=n//(2*t)
        s=n-b*t+d
        budget=sum(min(comb(t,h),comb(t,d-h)) for h in range(1,d))
        dimension=b*(s*(t-d+2)-budget)
        assert n==b*t+s-d and dimension>0
        # Numerical ratios are descriptive, identities/positivity above exact.
        out.append({'log2_n':ell,'t':t,'degree_d':d,'b':str(b),'s':str(s),
                    'slice_dimension_D':str(dimension),'gradient_degree_e':d-1,
                    'D_over_n_squared':float(Fraction(dimension,n*n)),
                    'log2_e_over_log2log2_n':log2(d-1)/lam})
    return out


def main():
    n_supports,support_dims=border_supports()
    out={
        'status':'passed',
        'scope':'Exact identities and finite calibrations, not finite proofs of arbitrary-size dimension statements.',
        'xie_cubic_identity_instances':xie_identities(),
        'xie_border_support_pairs':n_supports,
        'xie_border_support_dimensions':support_dims,
        'permanent_transverse_hessians':hessian_checks(),
        'root_of_unity_block_minors':block_minors(),
        'matching_derivative_recurrence_instances':matching_recurrences(),
        'matching_disjointness_matrix_ranks':disjointness_ranks(),
        'higher_jet_zero_row_incidence_ranks':higher_jet_row_ranks(),
        'asymptotic_block_parameter_table':parameter_table(),
    }
    path=Path(__file__).resolve().parents[1]/'results'/'target5.json'
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ['matching_disjointness_matrix_ranks','higher_jet_zero_row_incidence_ranks','asymptotic_block_parameter_table']},indent=2))
    print('disjointness rank instances:',len(out['matching_disjointness_matrix_ranks']))
    print('higher-jet incidence rank instances:',len(out['higher_jet_zero_row_incidence_ranks']))
    print('result:',path)


if __name__=='__main__':
    main()
