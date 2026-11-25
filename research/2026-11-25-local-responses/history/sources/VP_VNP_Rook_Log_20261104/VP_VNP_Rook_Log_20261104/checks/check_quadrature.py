"""Exact finite checks of signed determinant quadrature and its moment constraints.

Uses only the Python standard library. These checks supplement, not replace,
the general proof. No floating-point rank claims are used.
"""
from collections import defaultdict, Counter
from itertools import combinations, permutations
from math import comb, factorial

def parity(p):
    return -1 if sum(p[i] > p[j] for i in range(len(p))
                     for j in range(i+1, len(p))) % 2 else 1

def matching_terms(n, I, J):
    for p in permutations(range(len(J))):
        edges = tuple(I[i]*n+J[p[i]] for i in range(len(I)))
        mask = sum(1 << e for e in edges)
        yield edges, mask, parity(p)

def check_coefficients(n, k):
    # Coefficient of each Z monomial, as a sparse Fourier polynomial in signs.
    coefficients = defaultdict(lambda: defaultdict(int))
    square_targets = set()
    for I in combinations(range(n), k):
        for J in combinations(range(n), k):
            terms = list(matching_terms(n, I, J))
            for E, a, s in terms:
                square_targets.add(tuple(sorted(E+E)))
                for F, b, t in terms:
                    coefficients[tuple(sorted(E+F))][a ^ b] += s*t
    max_abs = 0
    moment_masks = set()
    for monomial, terms in coefficients.items():
        terms = {u:c for u,c in terms.items() if c}
        assert len(terms) == 1
        mask, coefficient = next(iter(terms.items()))
        max_abs = max(max_abs, abs(coefficient))
        if monomial in square_targets:
            assert (mask, coefficient) == (0, 1)
        else:
            assert mask != 0
            assert abs(coefficient) >= 2
            assert abs(coefficient) & (abs(coefficient)-1) == 0
            moment_masks.add(mask)
    assert max_abs <= 2**(k//2)
    assert len(coefficients) <= (factorial(n)//factorial(n-k))**2
    print(f"Coefficient/moment check n={n}, k={k}: "
          f"{len(coefficients)} monomials, {len(moment_masks)} nonzero characters; PASS")
    return moment_masks

def derangements(j):
    return sum(all(p[i] != i for i in range(j))
               for p in permutations(range(j)))

def support_ball(n, r):
    result = [tuple(range(n))]
    for j in range(2, r+1):
        for S in combinations(range(n), j):
            for p in permutations(S):
                if any(a == b for a,b in zip(S,p)):
                    continue
                pi = list(range(n))
                for a,b in zip(S,p):
                    pi[a] = b
                result.append(tuple(pi))
    return result

def check_padding(n, k, masks=None):
    r = k//2
    family = support_ball(n, r)
    expected = sum(comb(n,j)*derangements(j) for j in range(r+1))
    assert len(family) == expected
    full_masks = [sum(1 << (i*n+p[i]) for i in range(n)) for p in family]
    for a,pi in enumerate(family):
        for b,rho in enumerate(family):
            D = [i for i in range(n) if pi[i] != rho[i]]
            assert len(D) <= k
            if a == b:
                assert full_masks[a] == full_masks[b]
                continue
            K = D + [i for i in range(n) if i not in D][:k-len(D)]
            assert set(pi[i] for i in K) == set(rho[i] for i in K)
            small = 0
            for i in K:
                small ^= 1 << (i*n+pi[i])
                small ^= 1 << (i*n+rho[i])
            assert small == full_masks[a] ^ full_masks[b]
            assert small != 0
            if masks is not None:
                assert small in masks
    print(f"Permutation-anticover Gram check n={n}, k={k}: "
          f"D={expected}; PASS")

if __name__ == "__main__":
    for n,k in [(2,1),(2,2),(3,2),(3,3),(4,2),(4,3),(4,4),(5,4),(6,4)]:
        masks = check_coefficients(n,k)
        check_padding(n,k,masks)
    check_padding(8,6)
    for n in [16,32,64,128,256,1024]:
        k = (n-1).bit_length()
        r = k//2
        ds = [1, 0]
        for j in range(2,r+1):
            ds.append((j-1)*(ds[-1]+ds[-2]))
        D = sum(comb(n,j)*ds[j] for j in range(r+1))
        assert D >= max(1, factorial(n)//factorial(n-r)//3)
        print(f"Log-window lower-count sample: n={n}, k={k}, D={D}")
    print("ALL EXACT STRUCTURAL CHECKS PASSED")
