from fractions import Fraction
from itertools import combinations
from math import factorial


def jucys_filter(n,k):
    identity=tuple(range(n))
    algebra={identity:Fraction(1)}
    roots=sorted(set(range(n-k-1,n-1)) | set(range(-k,k-1)))
    for c in roots:
        out={}
        for p,w in algebra.items():
            out[p]=out.get(p,0)-c*w
            for i in range(n-1):
                q=list(p)
                # Right multiplication by the transposition (i,n-1).
                q[i],q[n-1]=q[n-1],q[i]
                q=tuple(q)
                out[q]=out.get(q,0)+w
        algebra={p:w/Fraction(n-1-c) for p,w in out.items() if w}
    return {p:w*factorial(n) for p,w in algebra.items()},len(roots)


def check(n,k):
    weights,degree=jucys_filter(n,k)
    assert sum(weights.values())==factorial(n)
    assert degree<=3*k-1
    moved=max(sum(i!=p[i] for i in range(n)) for p in weights)
    assert moved<=3*k
    for h in range(k+1):
        marginals={}
        for I in combinations(range(n),h):
            for p,w in weights.items():
                key=(I,tuple(p[i] for i in I))
                marginals[key]=marginals.get(key,0)+w
        expected_count=factorial(n)//factorial(n-h)*factorial(n)//(factorial(h)*factorial(n-h))
        assert len(marginals)==expected_count
        assert all(w==factorial(n-h) for w in marginals.values())
    print('n=',n,'k=',k,'degree=',degree,'support=',len(weights),'max_moved=',moved,'PASS')


if __name__=='__main__':
    for nk in [(2,1),(3,1),(4,1),(5,2),(6,2),(6,3),(7,1),(7,2),(7,3)]:
        check(*nk)
