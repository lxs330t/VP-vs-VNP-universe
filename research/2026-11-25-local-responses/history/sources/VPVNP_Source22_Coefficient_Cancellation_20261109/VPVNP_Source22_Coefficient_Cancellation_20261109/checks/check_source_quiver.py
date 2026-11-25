"""Exact checks for source-space statements. Only standard library and SymPy.
Not a proof of any universal circuit lower bound.
"""
from itertools import product
from collections import defaultdict
from fractions import Fraction
import json
import sympy as sp


def sparse_rank(columns):
    # Exact Gaussian elimination over Q in sparse columns.
    pivots={}
    for raw in columns:
        c={i:Fraction(v) for i,v in raw.items() if v}
        while c:
            i=min(c)
            if i not in pivots:
                q=c[i]; pivots[i]={j:v/q for j,v in c.items()}; break
            q=c[i]
            for j,v in pivots[i].items():
                val=c.get(j,Fraction(0))-q*v
                if val: c[j]=val
                elif j in c: del c[j]
    return len(pivots)


def canonical_columns(H,T,n):
    T=tuple(T)
    vertices=sorted(set(sum(([u,v] for u,v in H),[])))
    deg={v:sum(v in e for e in H) for v in vertices}
    q={v:sum(v in H[e] for e in T) for v in vertices}
    B=[v for v in vertices if 0<q[v]<deg[v]]
    C=[v for v in vertices if q[v]==deg[v]]
    cols=[]
    for alpha in product(range(n),repeat=len(B)):
        col=defaultdict(int); fixed=dict(zip(B,alpha))
        for beta in product(range(n),repeat=len(C)):
            labels=dict(fixed);labels.update(zip(C,beta))
            key=tuple(a for e in T for a in (labels[H[e][0]],labels[H[e][1]]))
            col[key]+=1
        cols.append(dict(col))
    return cols,B,C,q,deg


def graph_check(H,T,n):
    T=tuple(sorted(T)); dom=[]
    can,B,C,q,deg=canonical_columns(H,T,n)
    for e in T:
        prev=[f for f in T if f!=e]
        cols,*_=canonical_columns(H,prev,n)
        for ab in product(range(n),repeat=2):
            for col in cols:
                lifted={}
                for key,val in col.items():
                    d={f:key[2*i:2*i+2] for i,f in enumerate(prev)};d[e]=ab
                    full=tuple(a for f in T for a in d[f]);lifted[full]=val
                dom.append(lifted)
    rank=sparse_rank(dom)
    r=n**len(B)
    B2=[v for v in B if q[v]==2]
    expected=r*((len(T)-1)+(n-1)*(sum(deg[v]-1 for v in C)+len(B2)))
    assert len(dom)-rank==expected
    assert sparse_rank(dom+can)==rank
    return {'T':T,'n':n,'boundary':len(B),'closed':len(C),'boundary_degree_two':len(B2),
            'source_rank':r,'domain_dimension':len(dom),'image_rank':rank,
            'kernel_dimension':len(dom)-rank,'formula':expected}


def ghz_check(n):
    keys=list(product(range(n),repeat=3)); idx={x:i for i,x in enumerate(keys)}
    cols=[]; projected=[]
    for j in range(n):
        cols.append({idx[0,0,j]:1,idx[0,1,j]:1})
        projected.append({idx[0,0,j]:1})
    for i in range(2,n):
        for j in range(n):
            c={idx[i,i,j]:1};cols.append(c);projected.append(c)
    for j in range(n):
        c={idx[1,j,1]:1,idx[0,j,0]:-1};cols.append(c);projected.append(c)
    p={idx[i,i,i]:1 for i in range(n)}
    rank=sparse_rank(cols);prank=sparse_rank(projected)
    assert rank==prank==n*n
    assert sparse_rank(cols+[p])==rank
    assert sparse_rank(projected+[p])==prank+1
    bad=set(idx[k] for k in keys if len(set(k))!=1)
    br=sparse_rank([{i:v for i,v in c.items() if i in bad} for c in cols])
    pbr=sparse_rank([{i:v for i,v in c.items() if i in bad} for c in projected])
    assert br==pbr==n*n-n+1
    ell={idx[1,1,1]:1,idx[0,1,0]:1}
    assert all(sum(v*ell.get(i,0) for i,v in c.items())==0 for c in projected)
    assert sum(v*ell.get(i,0) for i,v in p.items())==1
    return {'n':n,'optimal_total_states':2*n+2,'last_domain_dimension':n*n,'last_kernel':0,
            'legal_image_dimension_before_and_after':n-1,'bad_image_rank_before_and_after':br,
            'original_endpoint_feasible':True,'projected_endpoint_feasible':False,'dual_gap':1}


def bilinear_check(a,b):
    m=a+b
    Z=sp.Matrix(a,b,lambda i,j:sp.Symbol(f'z_{i}_{j}'))
    x=sp.Matrix(sp.symbols(f'x0:{m}'));y=sp.Matrix(sp.symbols(f'y0:{m}'))
    h1=y[:a,0]+Z*y[a:,0]
    h2=x[a:,0]-Z.T*x[:a,0]
    out=(x[:a,0].T*h1)[0]+(y[a:,0].T*h2)[0]
    assert sp.expand(out-(x.T*y)[0])==0
    assert h1.jacobian(y[:a,0])==sp.eye(a)
    assert h2.jacobian(x[a:,0])==sp.eye(b)
    return {'a':a,'b':b,'optimal_states':m+2,'forward_parameter_dimension':a*b,
            'all_parameter_backward_rank':True}

if __name__=='__main__':
    H=[(i,j) for i in range(3) for j in range(3,6)]
    cases=[(0,),(0,1),(0,3),(0,4),(0,1,2),(0,1,3,4),(0,1,2,3,4),(0,1,2,3,4,5),tuple(range(9))]
    result={'canonical_graph':[graph_check(H,T,2) for T in cases],
            'ghz_minimal_sources':[ghz_check(n) for n in (2,3,4)],
            'bilinear':[bilinear_check(a,b) for a,b in ((1,1),(2,3),(3,3))]}
    print(json.dumps(result,indent=2))
