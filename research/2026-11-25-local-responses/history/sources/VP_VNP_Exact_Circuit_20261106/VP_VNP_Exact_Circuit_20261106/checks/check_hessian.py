"""Small exact checks; proofs are in hessian_segre_audit_zh.md."""
from itertools import product
import sympy as sp


def hessian(edges, n, point):
    vertices = sorted({v for edge in edges for v in edge})
    k = len(edges)
    out = sp.zeros(k*n*n)
    for values in product(range(n), repeat=len(vertices)):
        phi = dict(zip(vertices, values))
        indices = [e*n*n + phi[u]*n + phi[v] for e, (u, v) in enumerate(edges)]
        weights = [point[e][phi[u]][phi[v]] for e, (u, v) in enumerate(edges)]
        for e in range(k):
            for f in range(e+1, k):
                val = 1
                for g in range(k):
                    if g != e and g != f:
                        val *= weights[g]
                out[indices[e], indices[f]] += val
                out[indices[f], indices[e]] += val
    return out


def check():
    n=2
    J=[[1]*n for _ in range(n)]
    I=[[int(i==j) for j in range(n)] for i in range(n)]
    graphs={
        "cycle4": ([('a','x'),('a','y'),('b','y'),('b','x')], [0,1,2,3]),
        "cycle6_chord3_K33": (
            [('a','x'),('b','x'),('b','y'),('c','y'),('c','z'),('a','z'),
             ('a','y'),('b','z'),('c','x')], list(range(6))),
        "cycle4_tail": ([('a','x'),('a','y'),('b','y'),('b','x'),('b','z')],list(range(4))),
    }
    for name,(edges,cycle) in graphs.items():
        k=len(edges)
        deg={}
        for u,v in edges:
            deg[u]=deg.get(u,0)+1
            deg[v]=deg.get(v,0)+1
        at_ones=hessian(edges,n,[J]*k)
        predicted=k+(n-1)*sum(d for d in deg.values() if d>=2)
        assert at_ones.rank()==predicted
        point=[I if e in cycle else J for e in range(k)]
        at_cycle=hessian(edges,n,point)
        coord=[e*n*n+a for e in cycle for a in range(n*n)]
        principal=at_cycle.extract(coord,coord)
        assert principal.rank()==len(cycle)*n*n
        print(name, {"N":k*n*n,"rank_all_ones":predicted,
                    "rank_cycle_point":at_cycle.rank(),
                    "rank_cycle_principal":principal.rank()}, "PASS")

if __name__=='__main__':
    check()
