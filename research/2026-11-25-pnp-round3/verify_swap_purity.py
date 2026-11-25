"""Finite checks for Round 3; requires Python 3 and NumPy."""
from itertools import combinations, product
from fractions import Fraction
from collections import defaultdict
from math import factorial
import numpy as np

def test_graph(n, edges):
    edges=list(edges)
    deg=[sum(v in e for e in edges) for v in range(n)]
    D=max(deg,default=0)
    p=Fraction(1,1+2**D)
    valid=[a for a in range(1<<n) if all(not(a>>u&1 and a>>v&1) for u,v in edges)]
    Z=len(valid)
    checked=0
    for s in range(1,(1<<n)-1):
        if not ((n+2)//3<=s.bit_count()<=2*n//3): continue
        cross=[(u,v) if s>>u&1 else (v,u) for u,v in edges if (s>>u&1)!=(s>>v&1)]
        matched=[]
        adj=set(tuple(sorted(e)) for e in edges)
        for e in cross:
            if all(all(x!=y and tuple(sorted((x,y))) not in adj for x in e for y in f) for f in matched):
                matched.append(e)
        m=len(matched)
        S=[v for v in range(n) if s>>v&1]; T=[v for v in range(n) if not s>>v&1]
        def pack(a,vs): return sum((a>>v&1)<<i for i,v in enumerate(vs))
        M=np.zeros((1<<len(S),1<<len(T)),dtype=np.int64)
        for a in valid: M[pack(a,S),pack(a,T)]=1
        purity_num=int(np.sum((M@M.T)**2))
        swap=sum(1 for a in valid for b in valid if all(not((x>>u&1) and (x>>v&1)) for x in [(a&s)|(b&~s),(b&s)|(a&~s)] for u,v in edges))
        assert purity_num==swap
        bound=(1-p*p)**m
        assert Fraction(purity_num,Z**2)<=bound
        surviving=[(a,b) for a in valid for b in valid]
        for u,v in matched:
            bad=sum(1 for a,b in surviving if (a>>u&1) and (b>>v&1))
            assert Fraction(bad,len(surviving))>=p*p
            surviving=[(a,b) for a,b in surviving if not ((a>>u&1) and (b>>v&1)) and not ((b>>u&1) and (a>>v&1))]
        assert Fraction(len(surviving),Z*Z)<=bound
        for a,b in product(range(1<<m),repeat=2):
            x=sum(((a>>i)&1)<<u for i,(u,v) in enumerate(matched))
            y=sum(((b>>i)&1)<<v for i,(u,v) in enumerate(matched))
            assert M[pack(x,S),pack(y,T)]==int((a&b)==0)
        checked+=1
    return checked

def coefficient(n,edges,ws):
    clauses=[[(u,0,1),(v,0,1)] for u,v in edges]
    deg=[sum(v in e for e in edges) for v in range(n)]
    clauses += [[(v,0,ws[v][0]),(v,1,ws[v][1]*2**deg[v])] for v in range(n)]
    occ=[]; byvar=[[] for v in range(n)]; cids=[]
    for c in clauses:
        ci=[]
        for v,truth,w in c:
            o=len(occ);occ.append((v,truth,w));byvar[v].append(o);ci.append(o)
        cids.append(ci)
    L=len(occ);m=len(clauses);q=2*L
    factors=[]
    for o,(v,truth,w) in enumerate(occ):
        cyc=byvar[v]; nxt=cyc[(cyc.index(o)+1)%len(cyc)]
        factors.append([(o,2*o,1),(nxt,2*o+1,1)])
    for c,os in enumerate(cids):
        factors.append([(L+c,2*o+occ[o][1],occ[o][2]) for o in os if occ[o][2]])
    for h in range(L-m):
        factors.append([(L+m+h,z,1) for z in range(q)])
    d={(0,0):1}
    for f in factors:
        e=defaultdict(int)
        for (y,z),val in d.items():
            for i,j,w in f:
                if not(y>>i&1 or z>>j&1):
                    e[y|1<<i,z|1<<j]+=val*w
        d=e
    return d.get(((1<<q)-1,)*2,0),factorial(L-m)*2**len(edges)

if __name__ == "__main__":
    gs=[(4,[(0,1),(2,3)]),(5,[(i,(i+1)%5) for i in range(5)]),(6,[(i,j) for i in range(3) for j in range(3,6)]),(7,[(i,(i+1)%7) for i in range(7)]+[(0,3),(1,4),(2,5)]),(6,list(combinations(range(6),2)))]
    counts=[test_graph(n,e) for n,e in gs]
    assert sum(counts)==196
    print("Balanced cuts:", counts, "PASS")
    counts=[]
    for n,edges in [(1,[]),(2,[(0,1)]),(3,[(0,1),(1,2)])]:
        c=0
        for ws in product([(1,0),(0,1),(1,1),(0,0),(2,3)],repeat=n):
            x,k=coefficient(n,edges,ws)
            z=sum(np.prod([ws[i][a[i]] for i in range(n)]).item() for a in product([0,1],repeat=n) if all(not(a[u] and a[v]) for u,v in edges))
            assert x==k*z
            c+=1
        counts.append(c)
    assert sum(counts)==155
    print("Weight inputs:", counts, "PASS")
