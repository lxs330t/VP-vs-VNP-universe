"""Exact checks for the fixed-node layer obstruction and the all-cut counterexample.

All arithmetic is rational. The 64 cuts on the active six vertices exhaust
the 1024 cuts of the full Boolean middle layer after ignoring zero vertices.
"""
from itertools import product, combinations
from functools import lru_cache
import json
import sympy as sp


def vec(poly, n=2, k=4):
    basis=list(product(range(n),repeat=k))
    return sp.Matrix([poly.get(t,0) for t in basis])


def factor_poly(poly, subset, n, k=4):
    left=list(product(range(n),repeat=len(subset)))
    comp=tuple(i for i in range(k) if i not in subset)
    right=list(product(range(n),repeat=len(comp)))
    mat=sp.zeros(len(left),len(right))
    for a,x in enumerate(left):
        for b,y in enumerate(right):
            t=[None]*k
            for i,z in zip(subset,x):t[i]=z
            for i,z in zip(comp,y):t[i]=z
            mat[a,b]=poly.get(tuple(t),0)
    U=mat.columnspace()
    W=[x.T for x in mat.rowspace()]
    return U,W,mat.rank()


def lift_edge(U, W, subset, target, n, k=4):
    e=next(iter(set(target)-set(subset)))
    comp=tuple(i for i in range(k) if i not in target)
    bases=list(product(range(n),repeat=k))
    lut_l={a:i for i,a in enumerate(product(range(n),repeat=len(subset)))}
    lut_r={a:i for i,a in enumerate(product(range(n),repeat=len(comp)))}
    cols=[]
    for u in U:
        for a in range(n):
            for w in W:
                cols.append(sp.Matrix([
                    u[lut_l[tuple(t[i] for i in subset)]]
                    * w[lut_r[tuple(t[i] for i in comp)]]
                    if t[e]==a else 0 for t in bases
                ]))
    return sp.Matrix.hstack(*cols) if cols else sp.zeros(n**k,0)


def candidate(lam=0, flagged=False):
    k=4
    m0=(0,0,0,0);m1=(0,0,0,1)
    p={m0:2,m1:2}
    F={S:{} for j in range(k+1) for S in combinations(range(k),j)}
    F[()]=p.copy();F[(0,1,2,3)]=p.copy()
    F[(0,)]={m0:1,m1:lam}
    F[(1,)]={m0:1}
    F[(2,)]={m1:2-lam}
    F[(0,1)]={m0:1}
    F[(1,2)]={m1:1}
    F[(0,2)]={m0:1,m1:1}
    F[(0,1,3)]=F[(0,1)].copy()
    F[(1,2,3)]=F[(1,2)].copy()
    F[(0,2,3)]=F[(0,2)].copy()
    if flagged:
        for S in F:
            F[S][(2,2,2,2)]=sp.Rational(1,sp.binomial(4,len(S)))
    return F


def build_layer(F, j=1, n=2):
    rows=list(combinations(range(4),j))
    cols=list(combinations(range(4),j+1))
    facts={S:factor_poly(F[S],S,n) for S in F}
    edges=[];spaces=[]
    for S in rows:
        for T in cols:
            if set(S).issubset(T):
                E=lift_edge(facts[S][0],facts[T][1],S,T,n)
                if E.cols:
                    edges.append((S,T));spaces.append(E)
    H=n**4;D=sum(E.cols for E in spaces)
    A=sp.zeros(len(cols)*H,D);C=sp.zeros(len(rows)*H,D)
    off=0
    for (S,T),E in zip(edges,spaces):
        A[cols.index(T)*H:(cols.index(T)+1)*H,off:off+E.cols]=E
        C[rows.index(S)*H:(rows.index(S)+1)*H,off:off+E.cols]=E
        off+=E.cols
    target_A=sp.Matrix.vstack(*(vec(F[T],n) for T in cols))
    target_C=sp.Matrix.vstack(*(vec(F[S],n) for S in rows))
    return rows,cols,edges,spaces,A,C,target_A,target_C,facts


def exact_base():
    data=[]
    cut_checked=0
    for lam in [sp.Integer(0),sp.Integer(1),sp.Rational(1,2)]:
        F=candidate(lam)
        rows,cols,edges,spaces,A,C,y,z,facts=build_layer(F)
        M=A.col_join(C);rhs=y.col_join(z)
        s=sp.Matrix.hstack(*spaces)
        D=M.cols
        kp=D-A.rank();km=D-C.rank();both=D-M.rank()
        obs=(D-s.rank())-kp-km+both
        assert A.row_join(y).rank()==A.rank()
        assert C.row_join(z).rank()==C.rank()
        feasible=M.row_join(rhs).rank()==M.rank()
        assert feasible==(lam==1)
        assert (kp,km,both,obs)==(3,0,0,1)
        active=[('L',S) for S in rows if facts[S][2]]+[('R',T) for T in cols if facts[T][2]]
        cache={}
        for bits in product([0,1],repeat=len(active)):
            picked={v for v,b in zip(active,bits) if b}
            cross=tuple(i for i,(S,T) in enumerate(edges)
                        if (('L',S) in picked)!=(('R',T) in picked))
            if cross not in cache:
                W=sp.Matrix.hstack(*(spaces[i] for i in cross)) if cross else sp.zeros(16,0)
                cache[cross]=W.T.nullspace()
            d=sp.zeros(16,1)
            for side,S in picked:d+=(1 if side=='L' else -1)*vec(F[S])
            assert all((a.T*d)[0]==0 for a in cache[cross])
            cut_checked+=1
        f0=sp.zeros(1,16);f1=sp.zeros(1,16)
        f0[0,0]=1;f1[0,1]=1
        phi={S:sp.zeros(1,16) for S in rows}
        psi={T:sp.zeros(1,16) for T in cols}
        phi[(0,)]=f0-f1;phi[(1,)]=f0
        psi[(0,1)]=f0
        assert all((phi[S]-psi[T])*E==sp.zeros(1,E.cols)
                   for (S,T),E in zip(edges,spaces))
        gap=sum((phi[S]*vec(F[S]))[0] for S in rows)-sum((psi[T]*vec(F[T]))[0] for T in cols)
        assert gap==1-lam
        data.append({'lambda':str(lam),'states':sum(f[2] for f in facts.values()),
                     'edge_dimension':D,'incoming_rank':A.rank(),'outgoing_rank':C.rank(),
                     'total_sum_rank':s.rank(),'joint_rank':M.rank(),
                     'joint_augmented_rank':M.row_join(rhs).rank(),
                     'K_plus':kp,'K_minus':km,'joint_kernel':both,
                     'obstruction_dimension':obs,'dual_gap':str(gap),'feasible':feasible,
                     'all_64_distinct_cuts_pass':True})
    return {'cases':data,'exact_distinct_cut_checks':cut_checked,
            'full_Boolean_layer_cuts_per_case':1024}


def flagged():
    F=candidate(0,True)
    rows,cols,edges,spaces,A,C,y,z,facts=build_layer(F,n=3)
    assert all(facts[S][2]>0 for S in F)
    assert sum(f[2] for f in facts.values())==25
    for j in range(5):
        assert sum((vec(F[S],3) for S in F if len(S)==j),sp.zeros(81,1))==vec(F[()],3)
    f0=sp.zeros(1,81);f1=sp.zeros(1,81)
    f0[0,0]=1;f1[0,1]=1
    phi={S:sp.zeros(1,81) for S in rows};psi={T:sp.zeros(1,81) for T in cols}
    phi[(0,)]=f0-f1;phi[(1,)]=f0;psi[(0,1)]=f0
    assert all((phi[S]-psi[T])*E==sp.zeros(1,E.cols)
               for (S,T),E in zip(edges,spaces))
    gap=sum((phi[S]*vec(F[S],3))[0] for S in rows)-sum((psi[T]*vec(F[T],3))[0] for T in cols)
    assert gap==1
    # The two-sided one-node containments are independently verified at every layer.
    local_checks=0
    for j in range(4):
        rr,cc,ee,ss,*_=build_layer(F,j,n=3)
        for side,nodes in [('out',rr),('in',cc)]:
            for V in nodes:
                selected=[E for (S,T),E in zip(ee,ss) if (S if side=='out' else T)==V]
                M=sp.Matrix.hstack(*selected) if selected else sp.zeros(81,0)
                assert M.row_join(vec(F[V],3)).rank()==M.rank()
                local_checks+=1
    return {'physical_dimension':3,'all_16_types_nonzero':True,'native_ranks':{
        ''.join(str(i+1) for i in S) or 'empty':f[2] for S,f in facts.items()},
        'states':25,'middle_edge_parameter_dimension':sum(E.cols for E in spaces),
        'all_layer_sums_equal':True,'two_sided_local_checks':local_checks,
        'dual_annihilates_every_middle_edge':True,'dual_gap':str(gap)}


def cubic_cycle():
    rows=range(3);cols=range(3)
    es=[(i,j) for i in rows for j in cols if i!=j]
    M=sp.zeros(6,6)
    for e,(i,j) in enumerate(es):M[i,e]=1;M[3+j,e]=1
    assert M.rank()==5
    return {'middle_graph':'K_3,3 minus the diagonal (six-cycle)',
            'scalar_incidence_rank':5,'formula_E_dimension':'6*d^3',
            'formula_joint_rank':'5*d^3','formula_joint_kernel':'d^3',
            'fixed_node_state_budget':'6*d+2','global_optimality_claimed':False}


if __name__=='__main__':
    print(json.dumps({'base':exact_base(),'all_types_nonzero_extension':flagged(),
                      'cubic_fixed_node_freedom':cubic_cycle()},ensure_ascii=False,indent=2))
