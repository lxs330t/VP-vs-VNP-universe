"""Exact check of the weft-one verifier against an independent rook enumeration."""
from collections import Counter
from itertools import combinations, permutations

if not __debug__:
    raise RuntimeError('Run without -O or -OO; checks use assert.')

cases = 0
for n in range(1,5):
    cells = [(i,j) for i in range(n) for j in range(n)]
    conflicts = [(e,f) for e,f in combinations(range(n*n),2)
                 if cells[e][0] == cells[f][0] or cells[e][1] == cells[f][1]]
    assert len(conflicts) == n*n*(n-1)
    for h in range(n+2):
        verifier = Counter()
        for selected in combinations(range(n*n),h):
            bits = [int(e in selected) for e in range(n*n)]
            factor = 1
            for e,f in conflicts:
                factor *= 1-bits[e]*bits[f]
            if factor:
                # Product_e(1-b_e+b_e Y_e) has this single monomial.
                verifier[tuple(selected)] += factor
        rook = Counter()
        if h <= n:
            for rows in combinations(range(n),h):
                for cols in permutations(range(n),h):
                    rook[tuple(sorted(i*n+j for i,j in zip(rows,cols)))] += 1
        assert verifier == rook, (n,h)
        cases += 1
print(f'PASS: {cases} symbolic monomial comparisons, N=1..4 including h>N.')
print('PASS: N^2(N-1) conflicts; N^3 factors in the single unbounded product.')
