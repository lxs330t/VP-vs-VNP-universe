"""Exact finite checks for deficiency_one.md (standard library only).

No finite check substitutes for the proofs in that file.
"""
import json
from itertools import combinations
from random import Random
from complementarity_scc import symmetric_basis

def rank(vs):
    piv={}
    for x in vs:
        while x:
            p=x.bit_length()-1
            if p not in piv:
                piv[p]=x
                break
            x ^= piv[p]
    return len(piv)

def parity(x):
    return x.bit_count()&1

def complementary(A,x):
    return all(not(x>>i&1) or not parity(row&x) for i,row in enumerate(A))

def components(A):
    n=len(A);remaining=set(range(n));out=[]
    while remaining:
        root=min(remaining);remaining.remove(root);C=[root]
        for i in C:
            for j in list(remaining):
                if A[i]>>j&1:
                    remaining.remove(j);C.append(j)
        out.append(C)
    return out

def symmetric_witness(A,e):
    return next((x for x in symmetric_basis(A) if parity(x&e)),None)

def all_symmetric(n):
    pairs=[(i,j) for i in range(n) for j in range(i,n)]
    for bits in range(1<<len(pairs)):
        A=[0]*n
        for k,(i,j) in enumerate(pairs):
            if bits>>k&1:
                A[i]|=1<<j;A[j]|=1<<i
        yield A

def symmetric_suite():
    matrices=0;targets=0
    for n in range(1,6):
        for A in all_symmetric(n):
            K=[x for x in range(1<<n) if complementary(A,x)]
            actual_basis=symmetric_basis(A)
            d=sum(((A[i]>>i)&1)<<i for i in range(n))
            Cs=components(A)
            expected=n-sum(any(d>>i&1 for i in C) for C in Cs)
            assert rank(K)==expected,(A,K,expected)
            for C in Cs:
                mask=sum(1<<i for i in C)
                assert all(not parity(x&d&mask) for x in K)
            for e in range(1<<n):
                witness=next((x for x in actual_basis if parity(x&e)),None)
                exists=any(parity(e&x) for x in K)
                assert (witness is not None)==exists,(A,e,K,witness)
                if witness is not None:
                    assert parity(e&witness) and complementary(A,witness)
                targets+=1
            matrices+=1
    return {'exhaustive_dimensions':[1,2,3,4,5],
            'symmetric_matrices':matrices,'functional_targets':targets}

def rank_deficiency(planes):
    n=len(planes);best=0;maximizers=[]
    for bits in range(1<<n):
        vecs=[a for i,p in enumerate(planes) if bits>>i&1 for a in p]
        val=bits.bit_count()-rank(vecs)
        if val>best:best=val;maximizers=[bits]
        elif val==best:maximizers.append(bits)
    return best,maximizers

def test_controls():
    fano=[(v,v<<3) for v in range(1,8)]
    assert rank_deficiency(fano)==(1,[(1<<7)-1])
    assert not any(all(parity(a&z) or parity(b&z) for a,b in fano)
                   for z in range(1<<6))
    assert all(rank([*a,*b])==4 for a,b in combinations(fano,2))
    def gf4mul(a,b):
        x=0
        while b:
            if b&1:x^=a
            b>>=1;a<<=1
            if a&4:a^=7
        return x
    spread=[(1|(gf4mul(a,1)<<2),2|(gf4mul(a,2)<<2)) for a in range(4)]
    spread.append((4,8))
    assert set(a for u,v in spread for a in (u,v,u^v))==set(range(1,16))
    assert rank_deficiency(spread)==(1,[(1<<5)-1])
    assert not any(all(parity(a&z) or parity(b&z) for a,b in spread)
                   for z in range(1<<4))
    assert all(rank([*a,*b])==4 for a,b in combinations(spread,2))
    A=[5,3,6]
    assert [x for x in range(8) if complementary(A,x)]==[0,7]
    return {'fano':{'variables':6,'clauses':7,'maximum_deficiency':1},
            'spread':{'variables':4,'clauses':5,'maximum_deficiency':1},
            'nonsymmetric_cycle':{'matrix_rows':A,'solution_bitmasks':[0,7]}}

if __name__=='__main__':
    report={'symmetric_subclass':symmetric_suite(),'exact_controls':test_controls(),
            'status':'PASS','arithmetic':'exact F2 integer bit operations'}
    print(json.dumps(report,indent=2))
