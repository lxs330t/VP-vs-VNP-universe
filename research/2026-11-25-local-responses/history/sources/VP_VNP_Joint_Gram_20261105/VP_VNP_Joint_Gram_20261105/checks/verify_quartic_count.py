"""Enumerate degree-four standard monomials of squared point ideals.

This checks the independent-point calculation used in the joint ideal test;
semicontinuity and torus-fixed simultaneous limits are proved in the report.
"""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import json

results=[]
for N in range(1,9):
    for r in range(1,N+1):
        generators=[]
        for y in range(r,N):
            g=[0]*N;g[y]=1;generators.append(tuple(g))
        for i,j in combinations(range(r),2):
            g=[0]*N;g[i]=g[j]=1;generators.append(tuple(g))
        square_generators={tuple(a+b for a,b in zip(g,h))
                           for g,h in combinations_with_replacement(generators,2)}
        count=0
        for indices in combinations_with_replacement(range(N),4):
            m=tuple(indices.count(i) for i in range(N))
            belongs=any(all(a<=b for a,b in zip(g,m)) for g in square_generators)
            count+=int(not belongs)
        assert count==r*N
        results.append(dict(N=N,r=r,quotient_dimension=count,formula=r*N))
Path(__file__).with_name('quartic_count_checks.json').write_text(json.dumps(results,indent=2))
print(json.dumps(dict(all_checks_passed=True,case_count=len(results))))
