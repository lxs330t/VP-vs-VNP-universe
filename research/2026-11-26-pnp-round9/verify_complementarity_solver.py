"""Independent exact round-trip and supported-decision checks."""
from itertools import product
from random import Random
import json
from rank_core import Clause,preprocess,all_solutions,rank,parity
from complementarity_solver import normalize_critical,solve_affine_clauses
from complementarity_scc import complementary

COUNTS={'critical_targets':0,'normalization_points':0,'immediate_SAT':0,
        'SAT':0,'UNSAT':0,'UNKNOWN':0,'full_preprocessing_instances':0}

def audit(clauses,n,critical=True):
    truths=all_solutions(clauses,n)
    if critical:
        nf,point=normalize_critical(clauses,n)
        if nf is None:
            assert point in truths
            COUNTS['immediate_SAT']+=1
        else:
            for z in range(1<<n):
                w=nf.encode(z)
                assert parity(w&nf.constant_vector)
                assert nf.original_point(w)==z
                assert complementary(nf.matrix,w)==(z in truths)
                if z in truths:assert nf.lift(w)==z
                COUNTS['normalization_points']+=1
        COUNTS['critical_targets']+=1
    answer=solve_affine_clauses(clauses,n)
    COUNTS[answer['status']]+=1
    if answer['status']=='SAT':assert answer['witness'] in truths
    elif answer['status']=='UNSAT':assert not truths
    COUNTS['full_preprocessing_instances']+=1

def constants(rows,bits):
    return [Clause(p,((bits>>(2*i))&1,(bits>>(2*i+1))&1)) for i,p in enumerate(rows)]

def critical(rows,n):
    if rank(a for p in rows for a in p)!=n:return False
    t=len(rows)
    return all(rank(a for i,p in enumerate(rows) if bits>>i&1 for a in p)>=bits.bit_count()
               for bits in range(1,(1<<t)-1))

def main():
    rng=Random(731)
    for bits in range(4):audit(constants([(0,0)],bits),0)
    for rows in product(list(product(range(2),repeat=2)),repeat=2):
        if critical(rows,1):
            for bits in range(16):audit(constants(rows,bits),1)
    accepted=0
    while accepted<70:
        rows=[tuple(rng.randrange(4) for _ in range(2)) for _ in range(3)]
        if not critical(rows,2):continue
        for bits in range(64):audit(constants(rows,bits),2)
        accepted+=1
    for n in range(3,7):
        accepted=0
        while accepted<35:
            rows=[tuple(rng.randrange(1<<n) for _ in range(2)) for _ in range(n+1)]
            if not critical(rows,n):continue
            for _ in range(5):audit(constants(rows,rng.randrange(1<<(2*(n+1)))),n)
            accepted+=1
    for n in range(1,7):
        for _ in range(90):
            t=rng.randrange(1,9)
            rows=[tuple(rng.randrange(1<<n) for _ in range(2)) for _ in range(t)]
            audit(constants(rows,rng.randrange(1<<(2*t))),n,critical=False)
    # Collective forbidden-subspace covers from the proof notes.
    audit([Clause((v,v<<3)) for v in range(1,8)],6)
    result={'status':'PASS','arithmetic':'exact F2','counts':COUNTS,
            'scope':'all normalized points per tested critical target; all original witnesses checked'}
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
