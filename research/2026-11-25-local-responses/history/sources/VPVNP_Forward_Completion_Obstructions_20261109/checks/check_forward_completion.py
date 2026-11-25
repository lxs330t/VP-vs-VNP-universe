#!/usr/bin/env python3
"""Exact reconstruction and semantic compression of an incompatible node pairing.

Standalone: Python 3 + SymPy.  No imported project modules and no numerical rank tests.
The input is the M=3 four-group counterexample.  Its forward and backward local
conditions are feasible but its middle-layer joint equation is inconsistent.
The code constructs transitions from forward sources alone, calculates the actual
backward responses, compresses semantically, and checks the repaired exact flow.
"""
from itertools import product, combinations
from functools import lru_cache
import json
import sympy as sp

DIMS = (2,2,2,3)
E = tuple(range(4))
TYPES = [S for j in range(5) for S in combinations(E,j)]
FULL_TUPLES = list(product(*[range(d) for d in DIMS]))
H = len(FULL_TUPLES)
FULL_INDEX = {a:i for i,a in enumerate(FULL_TUPLES)}
X = [sp.symbols(f'x{e}_0:{DIMS[e]}') for e in E]
VARS = tuple(x for group in X for x in group)

@lru_cache(None)
def coords(S):
    return tuple(product(*[range(DIMS[e]) for e in S]))

@lru_cache(None)
def monomials(S):
    return tuple(sp.prod(X[e][a] for e,a in zip(S,alpha)) for alpha in coords(S))

@lru_cache(None)
def coordinate_indices(S):
    return {a:i for i,a in enumerate(coords(S))}


def complement(S):
    return tuple(e for e in E if e not in S)


def flat(v,S):
    C = complement(S)
    out=sp.zeros(len(coords(S)),len(coords(C)))
    ri,ci=coordinate_indices(S),coordinate_indices(C)
    for z,a in enumerate(FULL_TUPLES):
        out[ri[tuple(a[e] for e in S)],ci[tuple(a[e] for e in C)]]=v[z]
    return out


def coeff(expression,S):
    poly=sp.Poly(sp.expand(expression),*VARS)
    return sp.Matrix([poly.coeff_monomial(m) for m in monomials(S)])


def expression(vector,S):
    return sp.expand(sum((c*m for c,m in zip(vector,monomials(S))),sp.Integer(0)))


def coefficient_matrix(expressions,S):
    columns=[coeff(p,S) for p in expressions]
    return sp.Matrix.hstack(*columns) if columns else sp.zeros(len(coords(S)),0)


def basis(M):
    cols=M.columnspace()
    return sp.Matrix.hstack(*cols) if cols else sp.zeros(M.rows,0)


def zero_parameters_solve(A,Y):
    sol,params=A.gauss_jordan_solve(Y)
    return sol.subs({s:0 for s in params.free_symbols})


def original_family():
    normals=[sp.Matrix([[1,1,1]]),sp.Matrix([[1,2,3]]),sp.Matrix([[2,3,4]])]
    Js=[]
    for normal in normals:
        columns=[normal[0,2]*sp.eye(3)[:,i]-normal[0,i]*sp.eye(3)[:,2] for i in range(2)]
        Js.append(sp.Matrix.hstack(*columns))
    Rs=[sp.zeros(H,1) for _ in range(3)]
    for r,i in product(range(2),repeat=2):
        for w in range(3):
            Rs[0][FULL_INDEX[r,i,r,w]]+=Js[0][w,i]
            Rs[1][FULL_INDEX[r,r,i,w]]+=Js[1][w,i]
            Rs[2][FULL_INDEX[r,r,i,w]]+=Js[2][w,i]
    p=sum(Rs,sp.zeros(H,1))
    F={S:sp.zeros(H,1) for S in TYPES}
    F[()]=F[E]=p
    for e in range(3): F[(e,)]=p/3
    for S,R in zip([(0,1),(1,2),(0,2)],Rs):
        F[S]=R
        F[tuple(sorted(S+(3,)))]=R
    return F,p


def supports(F):
    left={S:basis(flat(F[S],S)) for S in TYPES}
    right={S:basis(flat(F[S],S).T) for S in TYPES}
    return left,right


def edge_space(S,e,left,right):
    T=tuple(sorted(S+(e,)))
    C=complement(T)
    U,W=left[S],right[T]
    out=sp.zeros(H,U.cols*DIMS[e]*W.cols)
    ri,ci=coordinate_indices(S),coordinate_indices(C)
    col=0
    for i,a,j in product(range(U.cols),range(DIMS[e]),range(W.cols)):
        for z,alpha in enumerate(FULL_TUPLES):
            if alpha[e]==a:
                out[z,col]=U[ri[tuple(alpha[q] for q in S)],i]*W[ci[tuple(alpha[q] for q in C)],j]
        col+=1
    return out


def joint_layer_status(F,j):
    left,right=supports(F)
    lowers=[S for S in TYPES if len(S)==j]
    uppers=[T for T in TYPES if len(T)==j+1]
    edata=[]
    for S in lowers:
        for e in E:
            if e not in S:
                T=tuple(sorted(S+(e,)))
                edata.append((S,T,edge_space(S,e,left,right)))
    width=sum(D.cols for S,T,D in edata)
    A=sp.zeros(len(uppers)*H,width)
    C=sp.zeros(len(lowers)*H,width)
    offset=0
    for S,T,D in edata:
        i,jj=lowers.index(S),uppers.index(T)
        C[i*H:(i+1)*H,offset:offset+D.cols]=D
        A[jj*H:(jj+1)*H,offset:offset+D.cols]=D
        offset+=D.cols
    minus=sp.Matrix.vstack(*[F[S] for S in lowers])
    plus=sp.Matrix.vstack(*[F[T] for T in uppers])
    J=C.col_join(A)
    rhs=minus.col_join(plus)
    return {
        'edge_parameter_count':width,
        'forward_rank':A.rank(),'forward_augmented_rank':A.row_join(plus).rank(),
        'backward_rank':C.rank(),'backward_augmented_rank':C.row_join(minus).rank(),
        'joint_rank':J.rank(),'joint_augmented_rank':J.row_join(rhs).rank(),
    }


def build_from_forward(F,p):
    U,_=supports(F)
    # Endpoint normalization is part of the construction, not an expected outcome.
    U[()]=sp.Matrix([[1]])
    U[E]=p
    r={S:U[S].cols for S in TYPES}
    desired={S:sp.Matrix([expression(U[S][:,i],S) for i in range(r[S])])
             if r[S] else sp.zeros(0,1) for S in TYPES}
    B={(S,e):sp.zeros(r[tuple(sorted(S+(e,)))],r[S])
       for S in TYPES for e in E if e not in S}
    forward_equations=0
    for T in TYPES[1:]:
        if r[T]==0: continue
        descriptions=[]; columns=[]
        for e in T:
            S=tuple(q for q in T if q!=e)
            for a,i in product(range(DIMS[e]),range(r[S])):
                descriptions.append((S,e,a,i))
                columns.append(coeff(X[e][a]*desired[S][i],T))
        A=sp.Matrix.hstack(*columns) if columns else sp.zeros(len(coords(T)),0)
        # This tests actual feasibility and computes an exact particular solution.
        sol=zero_parameters_solve(A,U[T])
        assert A*sol==U[T]
        for row,(S,e,a,i) in enumerate(descriptions):
            for target in range(r[T]):
                B[S,e][target,i]+=sol[row,target]*X[e][a]
        forward_equations+=r[T]
    return B,r,desired,forward_equations


def responses(B,r):
    u={S:sp.zeros(r[S],1) for S in TYPES}; u[()]=sp.Matrix([1])
    for T in TYPES[1:]:
        for e in T:
            S=tuple(q for q in T if q!=e)
            u[T]+=B[S,e]*u[S]
        u[T]=u[T].applyfunc(sp.expand)
    h={S:sp.zeros(1,r[S]) for S in TYPES}; h[E]=sp.Matrix([[1]])
    for S in reversed(TYPES[:-1]):
        for e in E:
            if e not in S:
                T=tuple(sorted(S+(e,)))
                h[S]+=h[T]*B[S,e]
        h[S]=h[S].applyfunc(sp.expand)
    return u,h


def compress(B,r,p_expr):
    history=[]
    while True:
        u,h=responses(B,r)
        assert sp.expand(u[E][0]-p_expr)==0
        assert sp.expand(h[()][0]-p_expr)==0
        event=None
        for S in TYPES[1:-1]:
            dim=r[S]
            if dim==0: continue
            Hmat=coefficient_matrix(list(h[S]),complement(S))
            rank=Hmat.rank()
            if rank<dim:
                Hbasis=basis(Hmat)
                Q=zero_parameters_solve(Hbasis,Hmat) if rank else sp.zeros(0,dim)
                P=zero_parameters_solve(Q,sp.eye(rank)) if rank else sp.zeros(dim,0)
                assert Hbasis*Q==Hmat and Q*P==sp.eye(rank)
                event=(S,'backward',dim,rank,P,Q)
                break
            Umat=coefficient_matrix(list(u[S]),S)
            rank=Umat.rank()
            if rank<dim:
                Ubasis=basis(Umat)
                coordinate=zero_parameters_solve(Ubasis,Umat) if rank else sp.zeros(0,dim)
                P=coordinate.T
                Q=zero_parameters_solve(P.T,sp.eye(rank)).T if rank else sp.zeros(0,dim)
                assert Ubasis*P.T==Umat and Q*P==sp.eye(rank)
                event=(S,'forward',dim,rank,P,Q)
                break
        if event is None:
            return B,r,u,h,history
        S,kind,before,after,P,Q=event
        for e in S:
            parent=tuple(q for q in S if q!=e)
            B[parent,e]=(Q*B[parent,e]).applyfunc(sp.expand)
        for e in E:
            if e not in S:
                B[S,e]=(B[S,e]*P).applyfunc(sp.expand)
        r[S]=after
        history.append({'type':list(S),'kind':kind,'before':before,'after':after})


def check_main():
    F,p=original_family()
    p_expr=expression(p,E)
    old_ranks={S:flat(F[S],S).rank() for S in TYPES}
    old_total=sum(old_ranks.values())
    old_middle=joint_layer_status(F,1)
    assert old_middle['forward_rank']==old_middle['forward_augmented_rank']
    assert old_middle['backward_rank']==old_middle['backward_augmented_rank']
    assert old_middle['joint_augmented_rank']>old_middle['joint_rank']
    B,r,desired,num_fwd=build_from_forward(F,p)
    initial_u,initial_h=responses(B,r)
    assert all(initial_u[S]==desired[S] for S in TYPES)
    assert coeff(initial_u[E][0],E)==p
    initial_rank_of_backward={S:coefficient_matrix(list(initial_h[S]),complement(S)).rank() for S in TYPES}
    B,r,u,h,history=compress(B,r,p_expr)
    assert all(r[S]<=old_ranks[S] for S in TYPES)
    assert all(coefficient_matrix(list(u[S]),S).rank()==r[S] for S in TYPES)
    assert all(coefficient_matrix(list(h[S]),complement(S)).rank()==r[S] for S in TYPES)
    Fnew={S:coeff((h[S]*u[S])[0],E) for S in TYPES}
    assert Fnew[()]==Fnew[E]==p
    new_ranks={S:flat(Fnew[S],S).rank() for S in TYPES}
    assert new_ranks==r
    G={}
    for S in TYPES:
        for e in E:
            if e not in S:
                T=tuple(sorted(S+(e,)))
                G[S,e]=coeff((h[T]*B[S,e]*u[S])[0],E)
    for S in TYPES:
        if S:
            incoming=sum((G[tuple(q for q in S if q!=e),e] for e in S),sp.zeros(H,1))
            assert incoming==Fnew[S]
        if S!=E:
            outgoing=sum((G[S,e] for e in E if e not in S),sp.zeros(H,1))
            assert outgoing==Fnew[S]
    new_left,new_right=supports(Fnew)
    support_checks=0
    for (S,e),g in G.items():
        D=edge_space(S,e,new_left,new_right)
        assert D.rank()==D.cols
        assert D.row_join(g).rank()==D.rank()
        support_checks+=1
    repairs={S:F[S]-Fnew[S] for S in TYPES}
    repair_ranks={S:flat(repairs[S],S).rank() for S in TYPES}
    assert repairs[()]==repairs[E]==sp.zeros(H,1)
    for j in range(5):
        assert sum((F[S] for S in TYPES if len(S)==j),sp.zeros(H,1))==p
        assert sum((Fnew[S] for S in TYPES if len(S)==j),sp.zeros(H,1))==p
        assert sum((repairs[S] for S in TYPES if len(S)==j),sp.zeros(H,1))==sp.zeros(H,1)
    assert sum(repair_ranks.values())<=2*old_total
    # Check the two kinds of freedom were really exercised.
    assert history, 'Expected an actual semantic reduction, not a vacuous test.'
    assert any(F[S]!=Fnew[S] for S in TYPES)
    return {
      'physical_dimensions':DIMS,'full_coefficient_dimension':H,
      'original_node_ranks':{str(S):int(v) for S,v in old_ranks.items()},
      'original_total_rank':int(old_total),'original_middle_layer':old_middle,
      'forward_basis_equations_solved':int(num_fwd),
      'initial_backward_ranks':{str(S):int(v) for S,v in initial_rank_of_backward.items()},
      'compression_steps':history,
      'final_state_dimensions':{str(S):int(v) for S,v in r.items()},
      'final_total_rank':int(sum(r.values())),
      'repair_ranks':{str(S):int(v) for S,v in repair_ranks.items()},
      'repair_total_rank':int(sum(repair_ranks.values())),
      'repair_upper_bound':int(2*old_total),
      'every_forward_basis_realized':True,'output_preserved':True,
      'every_type_budget_nonincreasing':True,'both_sides_saturated':True,
      'all_incoming_outgoing_flow_equalities':True,
      'minimal_edge_support_checks':support_checks,
      'all_repair_layer_sums_zero':True,
      'pairing_changed':True,
      'computed_pairing_description':{
        'F_singleton_0_is_zero':Fnew[(0,)]==sp.zeros(H,1),
        'F_singleton_1_equals_original_F_01':Fnew[(1,)]==F[(0,1)],
        'F_singleton_2_equals_original_F_12_plus_F_02':Fnew[(2,)]==F[(1,2)]+F[(0,2)],
      },
      'final_output_coefficient_vector':[str(z) for z in Fnew[E]],
      'scope':'Exact reconstruction of this finite incompatible pairing; no assertion about general graph-target lower bounds.'
    }

if __name__=='__main__':
    print(json.dumps(check_main(),indent=2,ensure_ascii=False))
