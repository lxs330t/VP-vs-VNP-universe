#!/usr/bin/env python3
"""Exact, dependency-free finite checks for the eta completion report.

These checks verify examples and normalizations. The asymptotic statements
are justified by the mathematical proofs, not by these finite computations.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial


def partitions(n, bound=None):
    if n == 0:
        yield ()
        return
    for first in range(min(n, bound or n), 0, -1):
        for rest in partitions(n-first, first):
            yield (first,) + rest


def specht_dim(shape):
    hooks = 1
    for i, row in enumerate(shape):
        for j in range(row):
            hooks *= row-j + sum(other > j for other in shape[i+1:])
    return factorial(sum(shape)) // hooks


def response_rank(n, k):
    return sum(specht_dim(lam)**2 for lam in partitions(n) if lam[0] >= n-k)


def sign(sigma):
    return (-1)**sum(sigma[i] > sigma[j]
                     for i in range(len(sigma)) for j in range(i+1, len(sigma)))


def spectral_design(n, k):
    """w=n! P(L) delta_id, using exact integer numerators throughout."""
    assert 0 <= k <= n-1
    swaps = list(combinations(range(n), 2))
    c = len(swaps)
    v = {tuple(range(n)): 1}
    denominator = 1
    roots = []
    for h in range(1, k+1):
        roots.extend(range(h*(n-h+1), h*n+1))
    for root in roots:
        nxt = defaultdict(int)
        for sigma, value in v.items():
            nxt[sigma] += (root-c)*value
            for a, b in swaps:
                tau = tuple(b if x == a else a if x == b else x for x in sigma)
                nxt[tau] += value
        v = {sigma: value for sigma, value in nxt.items() if value}
        denominator *= root
    w = {sigma: F(factorial(n)*value, denominator) for sigma, value in v.items()}
    assert len(roots) == (k**3+2*k)//3
    assert all(sum(x != i for i, x in enumerate(sigma)) <= 2*len(roots)
               for sigma in w)
    return w


def marginal_check(w, n, k):
    total = 0
    for h in range(k+1):
        for rows in combinations(range(n), h):
            sums = defaultdict(F)
            for sigma, value in w.items():
                sums[tuple(sigma[i] for i in rows)] += value
            for cols in permutations(range(n), h):
                assert sums[cols] == factorial(n-h), (n,k,rows,cols,sums[cols])
                total += 1
    return total


def monomial(sigma, X):
    v = 1
    for i, j in enumerate(sigma):
        v *= X[i][j]
    return v


def evaluate(w, X):
    return sum(value*monomial(sigma, X) for sigma, value in w.items())


def permanent(X):
    return sum(monomial(sigma, X) for sigma in permutations(range(len(X))))


def determinant(X):
    return sum(sign(sigma)*monomial(sigma, X) for sigma in permutations(range(len(X))))


def pmul(a, b, cutoff=None):
    d = len(a)+len(b)-2
    if cutoff is not None:
        d = min(d, cutoff)
    out = [0]*(d+1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i+j <= d:
                out[i+j] += x*y
    return out


def rook(X, h):
    n = len(X)
    total = 0
    for rows in combinations(range(n), h):
        for cols in permutations(range(n), h):
            v = 1
            for i, j in zip(rows, cols):
                v *= X[i][j]
            total += v
    return total


def response_coefficients(w, X, a, k):
    out = [F(0)]*(k+1)
    for sigma, value in w.items():
        p = [1]
        for i, j in enumerate(sigma):
            p = pmul(p, [a, X[i][j]], k)
        for h, x in enumerate(p):
            out[h] += value*x
    return out


def cycle_type(sigma):
    seen, lengths = set(), []
    for i in range(len(sigma)):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j)
            length += 1
            j = sigma[j]
        if length > 1:
            lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def cycle_pattern(mu):
    out = []
    offset = 0
    for length in mu:
        out.extend(offset+(j+1)%length for j in range(length))
        offset += length
    return tuple(out)


def cycle_aut(mu):
    count = defaultdict(int)
    for a in mu:
        count[a] += 1
    out = 1
    for a, m in count.items():
        out *= a**m*factorial(m)
    return out


def clique_cycle_value(X, mu):
    n, r = len(X), sum(mu)
    pi = cycle_pattern(mu)
    diagonal = 1
    for i in range(n):
        diagonal *= X[i][i]
    value = F(0)
    for phi in permutations(range(n), r):
        term = F(1)
        for a in range(r):
            term *= F(X[phi[a]][phi[pi[a]]], X[phi[a]][phi[a]])
        value += term
    return value*diagonal/cycle_aut(mu)


def test_polarization(w, X, k):
    n, m = len(X), len(X)-k
    numerator = F(0)
    for tail in product((-1, 1), repeat=m-1):
        eps = (1,)+tail
        common = [sum(eps[i]*X[k+i][j] for i in range(m)) for j in range(n)]
        Y = X[:k] + [common]*m
        numerator += product_scalar(eps)*evaluate(w, Y)
    result = numerator / (2**(m-1)*factorial(m))
    assert result == permanent(X)


def product_scalar(xs):
    out = 1
    for x in xs:
        out *= x
    return out


def poly_det_identity(A):
    n = len(A)
    out = [0]*(n+1)
    for sigma in permutations(range(n)):
        p = [sign(sigma)]
        for i, j in enumerate(sigma):
            p = pmul(p, [A[i][j], int(i == j)])
        for j, v in enumerate(p):
            out[j] += v
    return out


def modular_rank(A, p=1000003):
    A = [[v % p for v in row] for row in A]
    m, n = len(A), len(A[0])
    pivot_row = 0
    for col in range(n):
        pivot = next((i for i in range(pivot_row, m) if A[i][col]), None)
        if pivot is None:
            continue
        A[pivot_row], A[pivot] = A[pivot], A[pivot_row]
        inv = pow(A[pivot_row][col], -1, p)
        for j in range(col, n):
            A[pivot_row][j] = A[pivot_row][j]*inv % p
        for i in range(pivot_row+1, m):
            factor = A[i][col]
            if factor:
                for j in range(col, n):
                    A[i][j] = (A[i][j]-factor*A[pivot_row][j]) % p
        pivot_row += 1
        if pivot_row == m:
            break
    return pivot_row


def main():
    print('Exact checks: eta completion costs, 2026-10-31')
    print('All scalar comparisons use integers or fractions; finite checks are not asymptotic proofs.')
    designs = {}
    for n, k in [(3,1),(4,1),(5,2),(6,2),(6,3),(8,1)]:
        w = spectral_design(n, k)
        designs[n,k] = w
        conditions = marginal_check(w, n, k)
        grouped = defaultdict(set)
        for sigma, value in w.items():
            grouped[cycle_type(sigma)].add(value)
        assert all(len(values) == 1 for values in grouped.values())
        print(f'PASS spectral filter n={n}, k={k}: support={len(w)}, marginal conditions={conditions}, central weights')
    for n,k in [(5,2),(6,2),(6,3)]:
        X = [[(3*i+5*j+2*i*j+1)%13-5 for j in range(n)] for i in range(n)]
        coefficients = response_coefficients(designs[n,k], X, F(2,3), k)
        for h in range(k+1):
            assert coefficients[h] == F(2,3)**(n-h)*factorial(n-h)*rook(X,h)
        test_polarization(designs[n,k], X, k)
        print(f'PASS forced matching responses and sign polarization n={n}, k={k}')
    n,k = 5,3
    X = [[(i+2)*(j+1)+i-j for j in range(n)] for i in range(n)]
    coeff = [0]*(k+1)
    for rows in combinations(range(n), k):
        for cols in permutations(range(n), k):
            p = [1]
            for i,j in zip(rows,cols):
                p = pmul(p,[X[i][j],1])
            for d,v in enumerate(p):
                coeff[d] += v
    for h in range(k+1):
        assert coeff[k-h] == comb(n-h,k-h)**2*factorial(k-h)*rook(X,h)
    print('PASS one highest matching response recovers the complete lower prefix')
    n = 5
    X = [[F((i+1)*(j+2)+int(i==j), i+j+1) for j in range(n)] for i in range(n)]
    for mu in [(),(2,),(3,),(2,2),(4,),(3,2),(5,)]:
        direct = sum(monomial(s,X) for s in permutations(range(n)) if cycle_type(s)==mu)
        assert direct == clique_cycle_value(X,mu)
    print('PASS cycle-type polynomials = divided multicolored-clique substitutions, including automorphism factors')
    for n,k in [(3,0),(3,1),(4,1),(4,2),(5,2)]:
        perms = list(permutations(range(n)))
        rows = []
        for I in combinations(range(n), k):
            for J in permutations(range(n), k):
                rows.append([int(all(s[i]==j for i,j in zip(I,J))) for s in perms])
        actual = modular_rank(rows)
        expected = response_rank(n,k)
        assert actual == expected
        print(f'PASS marginal incidence rank n={n}, k={k}: {actual} (exact mod 1000003, agrees with characteristic-zero formula)')
    for n in range(3,11):
        assert factorial(n)-response_rank(n,n-3) == comb(2*n,n)//(n+1)
    print('PASS Catalan completion dimensions n=3,...,10')
    for n,b,r in [(6,1,2),(7,2,2),(8,3,2),(7,4,2),(8,3,3),(5,4,1)]:
        sizes = [n//b + int(i<n%b) for i in range(b)]
        U = [[(i+1)**j for j in range(r)] for i in range(n)]
        A = [[sum(U[i][q]*U[j][q] for q in range(r)) for j in range(n)] for i in range(n)]
        p, start = [1], 0
        for length in sizes:
            block = [row[start:start+length] for row in A[start:start+length]]
            p = pmul(p, poly_det_identity(block))
            start += length
        actual = next(i for i,value in enumerate(p) if value)
        expected = max(n-r*b,0)
        assert actual == expected
        print(f'PASS sharp rank propagation n={n}, blocks={b}, rank={r}: order={actual}')
    H = [[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]]
    c = F(factorial(4), determinant(H))
    w = {s: c*sign(s)*monomial(s,H) for s in permutations(range(4))}
    marginal_check(w,4,1)
    failures = 0
    for rows in combinations(range(4),2):
        for cols in permutations(range(4),2):
            value = sum(v for s,v in w.items() if all(s[i]==j for i,j in zip(rows,cols)))
            failures += value != factorial(2)
    assert failures > 0
    print(f'PASS determinant-twist calibration: all rank-one values/first responses correct; {failures} second marginals fail')
    print('ALL CHECKS PASSED')


if __name__ == '__main__':
    main()
