"""Deterministic binary complementarity with symmetric or activated SCCs.

All returned basis vectors are actual complementary solutions, not merely
arbitrary vectors in their span. Unsupported matrices return None.
"""
from collections import deque
from candidate_hole import nonzero_null_vector
from paired_diagonal import paired_diagonal_witness

def parity(x):
    return x.bit_count()&1

def complementary(A,x):
    return all(not(x>>i&1) or not parity(row&x) for i,row in enumerate(A))

def select_basis(vectors):
    pivots={};original=[]
    for v in vectors:
        x=v
        while x:
            p=x.bit_length()-1
            if p not in pivots:
                pivots[p]=x;original.append(v);break
            x^=pivots[p]
    return original

def symmetric_basis(A):
    """Basis of span K(A), with every basis element itself in K(A)."""
    n=len(A)
    if any(((A[i]>>j)^(A[j]>>i))&1 for i in range(n) for j in range(n)):
        raise ValueError('matrix is not symmetric')
    d=sum(((A[i]>>i)&1)<<i for i in range(n))
    out=[1<<i for i in range(n) if not(d>>i&1)]
    remaining=set(range(n))
    while remaining:
        root=min(remaining);remaining.remove(root);C=[root]
        for i in C:
            for j in sorted(remaining):
                if A[i]>>j&1:
                    remaining.remove(j);C.append(j)
        loops=[i for i in C if d>>i&1]
        if len(loops)<=1:continue
        root=loops[0]
        parents={root:None};q=deque([root])
        while q:
            i=q.popleft()
            for j in C:
                if j not in parents and A[i]>>j&1:
                    parents[j]=i;q.append(j)
        for end in loops[1:]:
            path=[];v=end
            while v is not None:
                path.append(v);v=parents[v]
            path.reverse();last=0
            for pos in range(1,len(path)):
                if d>>path[pos]&1:
                    out.append(sum(1<<j for j in path[last:pos+1]));last=pos
    result=select_basis(out)
    assert all(complementary(A,x) for x in result)
    return result

def strongly_connected_components(A):
    n=len(A)
    reach=[row|(1<<i) for i,row in enumerate(A)]
    for k in range(n):
        for i in range(n):
            if reach[i]>>k&1:reach[i]|=reach[k]
    remaining=set(range(n));Cs=[]
    while remaining:
        i=min(remaining)
        C=[j for j in sorted(remaining) if reach[i]>>j&1 and reach[j]>>i&1]
        remaining.difference_update(C);Cs.append(C)
    return Cs

def scc_symmetric_basis(A):
    """Return actual-solution basis, or None for an unsupported zero-field SCC.

    The historical name is retained. A nonsymmetric SCC is supported whenever
    an actual downstream solution creates a nonzero incoming affine field.
    """
    n=len(A);Cs=strongly_connected_components(A)
    processed=set();basis=[]
    while Cs:
        C=next(C for C in Cs if all(not(A[i]>>j&1) or j in processed or j in C
                                    for i in C for j in range(n)))
        Cs.remove(C)
        B=[sum(((A[i]>>j)&1)<<k for k,j in enumerate(C)) for i in C]
        def embed(x):return sum(((x>>k)&1)<<j for k,j in enumerate(C))
        symmetric=all(not(((A[i]>>j)^(A[j]>>i))&1) for i in C for j in C)
        driving=None
        for y in basis:
            h=sum(parity(A[i]&y)<<k for k,i in enumerate(C))
            if h:
                driving=(y,h);break
        if symmetric:
            new=[embed(x) for x in symmetric_basis(B)]
        elif driving is None:
            return None
        else:
            y,h=driving;upper_basis=[];new=[]
            while len(upper_basis)<len(C):
                e=nonzero_null_vector(upper_basis,len(C))
                answer=paired_diagonal_witness(B,h,e,verify=False)
                x=answer['vector']
                upper_basis.append(x)
                new.append(embed(x)^(y if answer['shift'] else 0))
        if symmetric and driving is not None:
            y,h=driving
            shifted=[row^(((h>>k)&1)<<k) for k,row in enumerate(B)]
            new.extend(embed(x)^y for x in symmetric_basis(shifted))
        basis=select_basis(basis+new)
        processed.update(C)
        assert all(complementary(A,x) for x in basis)
    return basis

def solve(A,e):
    basis=scc_symmetric_basis(A)
    if basis is None:return {'status':'UNKNOWN','reason':'unsupported zero-field nonsymmetric SCC'}
    witness=next((x for x in basis if parity(x&e)),None)
    return {'status':'SAT' if witness is not None else 'UNSAT',
            'witness':witness,'solution_span_basis':basis}

if __name__=='__main__':
    import json
    from random import Random
    exhaustive=0;unsupported=0;random_cases=0
    for n in range(1,5):
        for bits in range(1<<(n*n)):
            A=[(bits>>(n*i))&((1<<n)-1) for i in range(n)]
            basis=scc_symmetric_basis(A)
            if basis is None:
                unsupported+=1;continue
            K=[x for x in range(1<<n) if complementary(A,x)]
            assert len(basis)==len(select_basis(K))
            assert len(select_basis(basis+K))==len(basis)
            assert all(complementary(A,x) for x in basis)
            exhaustive+=1
    rng=Random(913)
    for n in range(5,13):
        for trial in range(100):
            A=[sum((rng.random()<0.14)<<j for j in range(n)) for i in range(n)]
            basis=scc_symmetric_basis(A)
            if basis is None:continue
            K=[x for x in range(1<<n) if complementary(A,x)]
            assert len(select_basis(basis+K))==len(basis)==len(select_basis(K))
            random_cases+=1
    print(json.dumps({'status':'PASS','exhaustive_dimensions':[1,2,3,4],
                      'accepted_matrices':exhaustive,'unsupported_matrices':unsupported,
                      'additional_random_dimensions':[5,6,7,8,9,10,11,12],
                      'additional_accepted_random_matrices':random_cases},indent=2))
