#!/usr/bin/env python3
"""Exact rational check of a graph-target high-order layer obstruction.
Graph K_{3,3}; group dimension n^2=4, n=2; m=2 common boundary vertices.
Checks all 64 legal coefficients, exact minimal supports, explicit one-sided
flows, full edge-space annihilation of a dual, and all proper W marginals.
No numerical tolerance is used; no claim about low-budget candidates.
"""
from itertools import product, combinations
from collections import defaultdict
import json
import sympy as s

n=2
verts=range(6)
edges=[(a,3+b) for a in range(3) for b in range(3)]
I=(0,1,2)
R=frozenset((3,7))  # (left1,right0), (left2,right1)
W=(1,2)
assign=list(product(range(n),repeat=6))
Jnodes=[frozenset(c) for j in (1,2) for c in combinations(range(3),j)]
types={J:R|frozenset(I[i] for i in J) for J in Jnodes}
eps=s.Rational(1,8)

def base(J,phi):
    if phi[0]!=0: return s.Rational(1,3)
    return {frozenset((0,)):s.Rational(1,4),frozenset((1,)):s.Rational(3,4),
            frozenset((2,)):s.S.Zero,frozenset((0,1)):s.S.Zero,
            frozenset((0,2)):s.Rational(1,4),frozenset((1,2)):s.Rational(3,4)}[J]

def chi(phi): return s.Integer((-1)**(phi[1]+phi[2]))
baseF={J:{ph:base(J,ph) for ph in assign} for J in Jnodes}
badF={J:dict(baseF[J]) for J in Jnodes}
for ph in assign:
    if ph[0]==0:
        badF[frozenset((0,))][ph]+=eps*chi(ph)
        badF[frozenset((1,))][ph]-=eps*chi(ph)

for j in (1,2):
    assert all(sum(badF[J][ph] for J in Jnodes if len(J)==j)==1 for ph in assign)
assert all(x>=0 for F in badF.values() for x in F.values())

# Complete row/column coordinate lists, compressed to legal partial patterns.
def coords(ph,S):
    return tuple((ph[edges[e][0]],ph[edges[e][1]]) for e in sorted(S))
allE=frozenset(range(9))
coordsets={}
for S in types.values():
    coordsets[S]=(sorted(set(coords(ph,S) for ph in assign)),
                  sorted(set(coords(ph,allE-S) for ph in assign)))
def flat(F,S):
    rows,cols=coordsets[S]
    ri={x:i for i,x in enumerate(rows)}; ci={x:i for i,x in enumerate(cols)}
    M=s.zeros(len(rows),len(cols))
    for ph,c in F.items(): M[ri[coords(ph,S)],ci[coords(ph,allE-S)]]+=c
    return M

def boundary(S):
    return {v for v in verts if any(v in edges[e] for e in S)
            and any(v in edges[e] for e in allE-S)}

ranks={}
Mbase={}; Mbad={}
for J,S in types.items():
    M0=flat(baseF[J],S); M1=flat(badF[J],S)
    r=M0.rank(); assert M1.rank()==r
    assert M0.row_join(M1).rank()==r
    assert M0.col_join(M1).rank()==r
    b=len(boundary(S)); active=n-1 if J in (frozenset((2,)),frozenset((0,1))) else n
    assert r==active*n**(b-1)
    assert set(W).issubset(boundary(S))
    ranks[''.join(str(i+1) for i in sorted(J))]={'boundary':b,'rank':r}
    Mbase[J]=M0; Mbad[J]=M1

edgepairs=[(J,K) for J in Jnodes if len(J)==1 for K in Jnodes if len(K)==2 and J<K]

def zeroG(): return {(J,K):{ph:s.S.Zero for ph in assign} for J,K in edgepairs}
# Separate exact incoming and outgoing solutions, coefficients allowed signed.
gplus=zeroG(); gminus=zeroG(); gbase=zeroG()
for ph in assign:
    for K in [J for J in Jnodes if len(J)==2]:
        incoming=[J for J in Jnodes if len(J)==1 and J<K and baseF[J][ph]!=0]
        if badF[K][ph]!=0:
            assert incoming
            gplus[(incoming[0],K)][ph]=badF[K][ph]
    for J in [J for J in Jnodes if len(J)==1]:
        outgoing=[K for K in Jnodes if len(K)==2 and J<K and baseF[K][ph]!=0]
        if badF[J][ph]!=0:
            assert outgoing
            gminus[(J,outgoing[0])][ph]=badF[J][ph]
    if ph[0]==0:
        gbase[(frozenset((0,)),frozenset((0,2)))][ph]=s.Rational(1,4)
        gbase[(frozenset((1,)),frozenset((1,2)))][ph]=s.Rational(3,4)
    else:
        for edge in edgepairs:gbase[edge][ph]=s.Rational(1,6)

# Exact D-membership: U_S on left and W_T on right.
def in_D(G,J,K):
    MS=flat(G,types[J]); MT=flat(G,types[K]); U=Mbase[J]; Wt=Mbase[K]
    return U.row_join(MS).rank()==U.rank() and Wt.col_join(MT).rank()==Wt.rank()
for gs in (gplus,gminus,gbase):
    for (J,K),G in gs.items(): assert in_D(G,J,K)
for K in [J for J in Jnodes if len(J)==2]:
    for ph in assign:
        assert sum(gplus[(J,K)][ph] for J in Jnodes if len(J)==1 and J<K)==badF[K][ph]
        assert sum(gbase[(J,K)][ph] for J in Jnodes if len(J)==1 and J<K)==baseF[K][ph]
for J in [J for J in Jnodes if len(J)==1]:
    for ph in assign:
        assert sum(gminus[(J,K)][ph] for K in Jnodes if len(K)==2 and J<K)==badF[J][ph]
        assert sum(gbase[(J,K)][ph] for K in Jnodes if len(K)==2 and J<K)==baseF[J][ph]

# Dual for each alpha: potential ell_phi at left1 and right13, others zero.
# To check annihilation on the COMPLETE D, multiply each source basis value,
# the unique physical coordinate, and each suffix basis value at phi.
duals=[]
for alpha in product(range(n),repeat=len(W)):
    ph=[0]*6
    for v,a in zip(W,alpha):ph[v]=a
    ph=tuple(ph)
    for J,K in edgepairs:
        diff=int(J==frozenset((0,)))-int(K==frozenset((0,2)))
        if not diff:continue
        S=types[J];T=types[K]
        rowsS,_=coordsets[S];_,colsT=coordsets[T]
        ri=rowsS.index(coords(ph,S));ci=colsT.index(coords(ph,allE-T))
        U=Mbase[J].columnspace();Wt=Mbase[K].rowspace()
        assert all(diff*u[ri]*w[ci]==0 for u in U for w in Wt)
    gap=badF[frozenset((0,))][ph]-badF[frozenset((0,2))][ph]
    assert gap==eps*chi(ph) and gap!=0
    duals.append({'alpha':alpha,'gap':str(gap)})

# All proper W marginals retain every OTHER vertex label; vanish exactly.
marginalchecks=0
for a in range(len(W)):
    for Q in combinations(W,a):
        kept=tuple(v for v in verts if v not in set(W)-set(Q))
        for J in Jnodes:
            marg=defaultdict(lambda:s.S.Zero)
            for ph in assign:marg[tuple(ph[v] for v in kept)]+=badF[J][ph]-baseF[J][ph]
            assert all(x==0 for x in marg.values())
            marginalchecks+=1

result={'graph':'K_3,3','n':n,'groups':9,'legal_coefficients':len(assign),
        'common_boundary_vertices':list(W),'m':len(W),'ranks':ranks,
        'internal_rank_sum':sum(x['rank'] for x in ranks.values()),
        'all_sources_equal':True,'all_node_coefficients_nonnegative':True,
        'all_single_sided_systems_pass':True,'base_is_compatible':True,
        'bad_has_full_edge_space_dual_obstruction':True,'duals':duals,
        'proper_marginal_node_checks':marginalchecks,
        'all_proper_marginals_identical':True,
        'scope':'actual graph target, high-budget candidate; not a lower-bound counterexample'}
print(json.dumps(result,ensure_ascii=False,indent=2))
