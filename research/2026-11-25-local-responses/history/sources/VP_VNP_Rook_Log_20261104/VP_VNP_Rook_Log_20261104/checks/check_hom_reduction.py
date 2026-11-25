from itertools import product
from fractions import Fraction
from math import comb, factorial, prod


def matching_value(A, k):
    dp = {0: 1}
    for row in A:
        new = dict(dp)
        for mask, val in dp.items():
            if mask.bit_count() >= k:
                continue
            for j, w in enumerate(row):
                if w and not (mask >> j) & 1:
                    nxt = mask | (1 << j)
                    new[nxt] = new.get(nxt, 0) + val * w
        dp = new
    return sum(v for m, v in dp.items() if m.bit_count() == k)


def tensor_value(edges, matrices, n):
    vertices = sorted(set(sum(([u,v] for u,v in edges), [])))
    ans = 0
    for vals in product(range(n), repeat=len(vertices)):
        phi = dict(zip(vertices, vals))
        ans += prod(matrices[e][phi[u]][phi[v]] for e,(u,v) in enumerate(edges))
    return ans


def clone_matrix(edges, matrices, q, eps, n):
    deg = {}
    for u,v in edges:
        deg[u] = deg.get(u, 0)+1
        deg[v] = deg.get(v, 0)+1
    left = sorted({u for u,v in edges})
    right = sorted({v for u,v in edges})
    rows = [(u,i,a) for u in left for i in range(n) for a in range(deg[u])]
    cols = [(v,j,b) for v in right for j in range(n) for b in range(deg[v])]
    A = []
    for u,i,a in rows:
        row=[]
        for v,j,b in cols:
            row.append(sum(eps[e]*matrices[e][i][j] for e,uv in enumerate(edges) if uv==(u,v))
                       if a < q[u] and b < q[v] else 0)
        A.append(row)
    return A


def recover_tensor(edges, matrices, n):
    k = len(edges)
    deg = {}
    for u,v in edges:
        deg[u] = deg.get(u, 0)+1
        deg[v] = deg.get(v, 0)+1
    vertices = sorted(deg)
    out=Fraction(0)
    queries=0
    for qs in product(*(range(1,deg[v]+1) for v in vertices)):
        q=dict(zip(vertices,qs))
        alpha=prod(Fraction((-1)**(q[v]-1)*comb(deg[v],q[v]),q[v]) for v in vertices)
        color_coeff=0
        for tail in product([-1,1],repeat=k-1):
            eps=(1,)+tail
            color_coeff += prod(eps)*matching_value(clone_matrix(edges,matrices,q,eps,n),k)
            queries+=1
        out += alpha*Fraction(color_coeff,2**(k-1))
    gamma=prod((-1)**(d-1)*factorial(d-1) for d in deg.values())
    return out/gamma,queries


def check():
    graphs = {
        'single': [('a','x')],
        'star2': [('a','x'),('a','y')],
        'path3': [('a','x'),('b','x'),('b','y')],
        'star3': [('a','x'),('a','y'),('a','z')],
        'double': [('a','x'),('a','x')],
        'parallel_tail': [('a','x'),('a','x'),('a','y')],
        'matching3': [('a','x'),('b','y'),('c','z')],
        'cycle4': [('a','x'),('a','y'),('b','x'),('b','y')],
    }
    for name,edges in graphs.items():
        n=2
        matrices = [[[((e+1)*3+i*2+j*5)%7-3 for j in range(n)] for i in range(n)] for e in range(len(edges))]
        direct=tensor_value(edges,matrices,n)
        recovered,queries=recover_tensor(edges,matrices,n)
        assert recovered==direct,(name,direct,recovered)
        print(name, 'edges=', len(edges), 'queries=', queries, 'exact_value=', direct, 'PASS')


if __name__=='__main__':
    check()
