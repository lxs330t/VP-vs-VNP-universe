"""Exact paired-diagonal oracle and nonsymmetric activation checks."""
from itertools import product
from random import Random
import json
from paired_diagonal import strong,paired_diagonal_witness,complementary
from complementarity_scc import scc_symmetric_basis,select_basis,solve

def main():
    rng=Random(4409);exhaustive=0;random_queries=0;activated=0
    for n in range(1,4):
        for bits in range(1<<(n*n)):
            A=[(bits>>(n*i))&((1<<n)-1) for i in range(n)]
            if not strong(A):continue
            for h in range(1,1<<n):
                for e in range(1,1<<n):
                    q=paired_diagonal_witness(A,h,e)
                    B=[row^((((h>>i)&1) if q['shift'] else 0)<<i) for i,row in enumerate(A)]
                    assert ((e&q['vector']).bit_count()&1) and complementary(B,q['vector'])
                    exhaustive+=1
    matrices=[[5,3,6],[sum(1<<((i+j)%7) for j in (0,1,2)) for i in range(7)]]
    for n in range(4,8):
        accepted=0
        while accepted<10:
            A=[rng.randrange(1<<n) for _ in range(n)]
            if not strong(A):continue
            matrices.append(A);accepted+=1
            for _ in range(4):
                h=rng.randrange(1,1<<n);e=rng.randrange(1,1<<n)
                q=paired_diagonal_witness(A,h,e)
                B=[row^((((h>>i)&1) if q['shift'] else 0)<<i) for i,row in enumerate(A)]
                assert ((e&q['vector']).bit_count()&1) and complementary(B,q['vector'])
                random_queries+=1
    for A in matrices:
        n=len(A)
        # A free downstream bit enters only the first upper equation.
        B=[row|((1<<n) if i==0 else 0) for i,row in enumerate(A)]+[0]
        basis=scc_symmetric_basis(B)
        assert basis is not None and len(basis)==n+1
        K=[x for x in range(1<<(n+1)) if complementary(B,x)]
        assert len(select_basis(K))==n+1
        assert all(complementary(B,x) for x in basis)
        activated+=1
    cyclic=matrices[1]
    assert not any((x.bit_count()&1) and complementary(cyclic,x) for x in range(1<<7))
    assert solve(cyclic,127)['status']=='UNKNOWN'
    print(json.dumps({'status':'PASS','exhaustive_strong_dimensions':[1,2,3],
                      'exhaustive_pair_queries':exhaustive,'additional_pair_queries':random_queries,
                      'activated_full_span_examples':activated,
                      'isolated_cyclic7_frontier':'UNSAT by exhaustive check, UNKNOWN from restricted solver'},indent=2))

if __name__=='__main__':main()
