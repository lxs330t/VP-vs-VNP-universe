"""Deterministic witnesses across a nonzero binary diagonal perturbation.

Uses the critical-core all-but-one cover; no PIT or SAT oracle is used.
"""
from candidate_hole import construct_cover
from rank_core import Clause,parity

def strong(A):
    n=len(A)
    if n<1:return False
    for root in range(n):
        seen=1<<root
        while True:
            expanded=seen
            for i,row in enumerate(A):
                if seen>>i&1:expanded|=row
            if expanded==seen:break
            seen=expanded
        if seen!=(1<<n)-1:return False
    return True

def complementary(A,x):
    return all(not(x>>i&1) or not parity(row&x) for i,row in enumerate(A))

def paired_diagonal_witness(A,h,e,*,verify=True):
    """Return {'vector':x,'shift':b} with e.x=1 and x in K(A+b diag h)."""
    n=len(A)
    if not n or h<=0 or h>>n or e<=0 or e>>n:
        raise ValueError('nonzero n-bit h and e are required')
    if any(row<0 or row>>n for row in A):raise ValueError('invalid matrix')
    if verify and not strong(A):raise ValueError('matrix digraph must be strongly connected')
    pivot=(e&-e).bit_length()-1
    offset=1<<pivot
    columns=tuple((1<<j)|(((e>>j)&1)<<pivot) for j in range(n) if j!=pivot)
    clauses=[];constants=0
    for i,row in enumerate(A):
        first=sum(((col>>i)&1)<<j for j,col in enumerate(columns))
        second=sum(parity(row&col)<<j for j,col in enumerate(columns))
        c0=1^((offset>>i)&1);c1=1^parity(row&offset)
        clauses.append(Clause((first,second),(c0,c1)))
        constants|=c0<<(2*i);constants|=c1<<(2*i+1)
    flip=sum(((h>>i)&1)<<(2*i+1) for i in range(n))
    cover=construct_cover(clauses,n-1)
    assert cover.decode_constants(constants)[1]!=cover.decode_constants(constants^flip)[1]
    for shifted in (0,1):
        z=cover.witness_for_constants(constants^(flip if shifted else 0))
        if z is None:continue
        x=offset
        for j,col in enumerate(columns):
            if z>>j&1:x^=col
        matrix=tuple(row^((((h>>i)&1) if shifted else 0)<<i) for i,row in enumerate(A))
        assert parity(e&x) and complementary(matrix,x)
        return {'vector':x,'shift':shifted}
    raise AssertionError('two distinct targets cannot both equal the candidate')
