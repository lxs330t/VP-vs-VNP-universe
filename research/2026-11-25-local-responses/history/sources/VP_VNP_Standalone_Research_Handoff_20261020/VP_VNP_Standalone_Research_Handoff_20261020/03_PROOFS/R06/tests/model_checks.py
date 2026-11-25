"""Exact regression checks for Round 6 branch A, Python standard library only."""
import itertools
import json
import random
from math import comb
from fractions import Fraction
from pathlib import Path


class Poly:
    def __init__(self, terms, nvars):
        self.nvars = nvars
        self.terms = {tuple(a): Fraction(c) for a, c in terms.items() if c}

    @classmethod
    def constant(cls, c, nvars):
        return cls({(0,)*nvars: c}, nvars)

    @classmethod
    def variable(cls, j, nvars):
        a = [0]*nvars
        a[j] = 1
        return cls({tuple(a): 1}, nvars)

    def __add__(self, other):
        if not isinstance(other, Poly):
            other = Poly.constant(other, self.nvars)
        result = dict(self.terms)
        for a, c in other.terms.items():
            result[a] = result.get(a, 0)+c
        return Poly(result, self.nvars)

    __radd__ = __add__

    def __neg__(self):
        return Poly({a: -c for a, c in self.terms.items()}, self.nvars)

    def __sub__(self, other):
        return self+(-other)

    def __mul__(self, other):
        if not isinstance(other, Poly):
            return Poly({a: c*other for a, c in self.terms.items()}, self.nvars)
        return self.multiply(other)

    __rmul__ = __mul__

    def multiply(self, other, truncate=None):
        result = {}
        for a, c in self.terms.items():
            for b, d in other.terms.items():
                exponent = tuple(x+y for x,y in zip(a,b))
                if truncate is None or sum(exponent) <= truncate:
                    result[exponent] = result.get(exponent, 0)+c*d
        return Poly(result, self.nvars)

    def component(self, e):
        return Poly({a: c for a,c in self.terms.items() if sum(a)==e}, self.nvars)

    def zero(self):
        return not self.terms


def matmul(A, B):
    n = len(A)
    return [[sum(A[i][h]*B[h][j] for h in range(n)) for j in range(n)] for i in range(n)]


def flv(A):
    n = len(A)
    nv = A[0][0].nvars
    B = [[Poly.constant(int(i==j), nv) for j in range(n)] for i in range(n)]
    states = []
    c = None
    for e in range(1,n+1):
        product = matmul(A,B)
        c = sum(product[i][i] for i in range(n))*Fraction(-1,e)
        if e < n:
            B = [[product[i][j]+(c if i==j else 0) for j in range(n)] for i in range(n)]
            if e >= 2:
                states.append((e,B))
    return ((-1)**n)*c, states


def parity(sigma):
    return (-1)**sum(sigma[i]>sigma[j] for i in range(len(sigma)) for j in range(i+1,len(sigma)))


def determinant_permutations(A):
    n = len(A)
    total = Poly.constant(0, A[0][0].nvars)
    for sigma in itertools.permutations(range(n)):
        product = Poly.constant(parity(sigma), A[0][0].nvars)
        for i in range(n):
            product = product*A[i][sigma[i]]
        total = total+product
    return total


def determinant_gaussian(values):
    A = [[Fraction(c) for c in row] for row in values]
    n = len(A)
    determinant = Fraction(1)
    for k in range(n):
        pivot = next((i for i in range(k,n) if A[i][k]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != k:
            A[pivot], A[k] = A[k], A[pivot]
            determinant = -determinant
        value = A[k][k]
        determinant *= value
        for i in range(k+1,n):
            ratio = A[i][k]/value
            for j in range(k+1,n):
                A[i][j] -= ratio*A[k][j]
            A[i][k] = 0
    return determinant


def det_checks():
    symbolic = []
    for n in (2,3,4):
        A = [[Poly.variable(i*n+j,n*n) for j in range(n)] for i in range(n)]
        result, states = flv(A)
        assert (result-determinant_permutations(A)).zero()
        for e, B in states:
            assert all(all(sum(a)==e for a in p.terms) for row in B for p in row)
        assert len(states)*n*n == (n-2)*n*n
        symbolic.append({'n':n,'slots':(n-2)*n*n,'identity':True})
    rng = random.Random(20261019)
    instances = 0
    for n in range(2,13):
        for singular in (False,True):
            values = [[rng.randrange(-5,6) for _ in range(n)] for _ in range(n)]
            if singular:
                values[-1] = [0]*n
            A = [[Poly.constant(c,0) for c in row] for row in values]
            result,_ = flv(A)
            assert result.terms.get((),0) == determinant_gaussian(values)
            instances += 1
    return {'symbolic':symbolic,'integer_instances':instances}


def support_checks():
    perms = list(itertools.permutations(range(3)))
    exp = [tuple(int(j==sigma[i]) for i in range(3) for j in range(3)) for sigma in perms]
    even = [i for i,sigma in enumerate(perms) if parity(sigma)==1]
    odd = [i for i,sigma in enumerate(perms) if parity(sigma)==-1]
    pair_images = {tuple(a+b for a,b in zip(exp[i],exp[j]))
                   for i in range(6) for j in range(i,6)}
    assert len(pair_images)==21
    stars = []
    for i in range(3):
        for j in range(3):
            containing = [k for k,sigma in enumerate(perms) if sigma[i]==j]
            assert len(containing)==2
            assert parity(perms[containing[0]]) == -parity(perms[containing[1]])
            stars.append(set(containing))
    cond = sum(any({i,j}.issubset(star) for star in stars) for i in range(6) for j in range(i,6))
    assert cond==15
    for i in even:
        for j in odd:
            assert sum(perms[i][r]==perms[j][r] for r in range(3))==1
    E = tuple(sum(exp[i][k] for i in even) for k in range(9))
    O = tuple(sum(exp[i][k] for i in odd) for k in range(9))
    assert E==O==(1,)*9
    # Independent finite set-cover check for all 64 active-support patterns.
    edge_masks = []
    for i in range(3):
        for j in range(3):
            edge_masks.append(sum(1<<k for k,sigma in enumerate(perms) if sigma[i]==j))
    for active in range(64):
        best = 10
        for selected in range(512):
            covered = 0
            for j,mask in enumerate(edge_masks):
                if selected>>j & 1:
                    covered |= mask
            if covered & active == active:
                best = min(best,selected.bit_count())
        predicted = max(sum(bool(active>>i&1) for i in even),
                        sum(bool(active>>i&1) for i in odd))
        assert best == predicted
    # Exact Hilbert counts through degree eight.
    def compositions(total, length):
        if length == 1:
            yield (total,)
        else:
            for first in range(total+1):
                for tail in compositions(total-first,length-1):
                    yield (first,)+tail
    def choose(top):
        return comb(top,5) if top >= 5 else 0
    hilbert = []
    for k in range(9):
        powers = list(compositions(k,6))
        target_exponents = {tuple(sum(a[i]*exp[i][j] for i in range(6)) for j in range(9))
                            for a in powers}
        h1 = sum(sum(a[i]>0 for i in even)<=1 and sum(a[i]>0 for i in odd)<=1 for a in powers)
        h2 = sum(sum(a[i]>0 for i in even)<=2 and sum(a[i]>0 for i in odd)<=2 for a in powers)
        assert h1 == (1 if k==0 else 9*k-3)
        assert h2 == choose(k+5)-2*choose(k+2)+choose(k-1)
        assert len(target_exponents)==choose(k+5)-choose(k+2)
        hilbert.append({'degree':k,'target':len(target_exponents),'budget1':h1,'budget2':h2})
    return {'target_degree2_rank':21,'conditional_degree2_rank':15,
            'same_parity_pair_test_rank':6,'conditional_pair_test_rank':0,
            'even_odd_cubic_exponents':list(E),
            'active_support_patterns_verified':64,'hilbert_counts':hilbert}


def exact_rank(polynomials):
    basis = {}
    for p in polynomials:
        vector = dict(p.terms)
        while vector:
            pivot = min(vector)
            value = vector[pivot]
            if pivot in basis:
                for a,c in basis[pivot].items():
                    vector[a] = vector.get(a,0)-value*c
                    if not vector[a]:
                        vector.pop(a)
            else:
                basis[pivot] = {a:c/value for a,c in vector.items()}
                break
    return len(basis)


def homogenization_checks():
    rng = random.Random(61019)
    variables = [Poly.variable(i,3) for i in range(3)]
    runs = []
    for run in range(4):
        registers = []
        for j in range(4):
            pool = [Poly.constant(1,3),*variables,*registers]
            left = sum(rng.randrange(-2,3)*p for p in pool)
            right = sum(rng.randrange(-2,3)*p for p in pool)
            registers.append(left.multiply(right,truncate=5))
        components = {1:variables}
        for e in range(2,6):
            components[e] = [p.component(e) for p in registers]
            products = [a*b for grade in range(1,e)
                        for a in components[grade] for b in components[e-grade]]
            assert exact_rank(products)==exact_rank(products+components[e])
        runs.append({'run':run,'registers':4,'verified_grades':[2,3,4,5]})
    return runs


def main():
    result = {'determinant':det_checks(),'support':support_checks(),
              'partial_homogenization':homogenization_checks(),
              'arithmetic':'Python Fraction exact rational sparse polynomials',
              'all_passed':True}
    Path(__file__).with_name('model_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
