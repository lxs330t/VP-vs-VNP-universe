#!/usr/bin/env python3
"""Exact, dependency-free checks for centered_joint.md. No floating arithmetic."""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path
import json


def add(*polys):
    ans = defaultdict(Fraction)
    for p in polys:
        for a, c in p.items():
            ans[a] += c
    return {a: c for a, c in ans.items() if c}


def scale(p, s):
    return {a: s*c for a, c in p.items() if s*c}


def mul(p, q, leaf_count=None, cap=None):
    ans = defaultdict(Fraction)
    for a, ca in p.items():
        for b, cb in q.items():
            c = tuple(x+y for x, y in zip(a, b))
            if cap is None or sum(c[:leaf_count]) <= cap:
                ans[c] += ca*cb
    return {a: c for a, c in ans.items() if c}


def const(c, n):
    return {(0,)*n: Fraction(c)} if c else {}


def var(i, n):
    a = [0]*n
    a[i] = 1
    return {tuple(a): Fraction(1)}


def homogeneous(p, d, n=None):
    return {a: c for a, c in p.items() if sum(a if n is None else a[:n]) == d}


def power(p, k):
    n = len(next(iter(p)))
    ans = const(1, n)
    for _ in range(k):
        ans = mul(ans, p)
    return ans


def derivative(p, j):
    ans = {}
    for a, c in p.items():
        if a[j]:
            b = list(a)
            b[j] -= 1
            ans[tuple(b)] = c*a[j]
    return ans


def hessian(p):
    xx = derivative(derivative(p, 0), 0)
    yy = derivative(derivative(p, 1), 1)
    xy = derivative(derivative(p, 0), 1)
    return add(mul(xx, yy), scale(mul(xy, xy), -1))


def covariant(p):
    h = hessian(p)
    return add(mul(derivative(p, 0), derivative(h, 1)),
               scale(mul(derivative(p, 1), derivative(h, 0)), -1))


def eval_affine(coeff, values, n):
    return add(const(coeff[0], n),
               *(scale(p, c) for p, c in zip(values, coeff[1:])))


def centering_test():
    """Audit affine representation induction with exact cancellation/reuse."""
    n, m = 2, 5
    xs = [var(i, n) for i in range(n)]
    original, hs = [], []
    # Each representation is an affine coefficient vector in 1,x,h.
    reps = []
    basis = [const(1, n)] + xs
    for i in range(m):
        size = 1+n+i
        ac = [Fraction(((3*j+2*i) % 7)-3, 1+(j % 3)) for j in range(size)]
        bc = ac[:] if i == 3 else [Fraction(((5*j+i) % 9)-4, 1+(j % 2)) for j in range(size)]
        # Original program uses x and original g, including a repeated factor.
        u = eval_affine(ac, xs+original, n)
        v = eval_affine(bc, xs+original, n)
        original.append(mul(u, v))
        # Rewrite old g's in centered basis.
        ur = [Fraction(0)]*size
        vr = [Fraction(0)]*size
        for j in range(1+n):
            ur[j], vr[j] = ac[j], bc[j]
        for t, rep in enumerate(reps):
            for j, c in enumerate(rep):
                ur[j] += ac[1+n+t]*c
                vr[j] += bc[1+n+t]*c
        a0, c0 = ur[0], vr[0]
        uc, vc = ur[:], vr[:]
        uc[0] = vc[0] = 0
        up = add(*(scale(p, c) for p, c in zip(basis, uc)))
        vp = add(*(scale(p, c) for p, c in zip(basis, vc)))
        h = mul(up, vp)
        assert not h.get((0,)*n, 0)
        assert all(sum(a) >= 2 for a in h)
        hs.append(h)
        gr = [a0*vr[j]+c0*ur[j] for j in range(size)] + [Fraction(1)]
        gr[0] -= a0*c0
        reps.append(gr)
        basis.append(h)
        reconstructed = add(*(scale(p, c) for p, c in zip(basis, gr)))
        assert reconstructed == original[-1]
    return {"products": m, "all_exact_affine_reconstructions": True,
            "all_centered_orders_at_least_two": True,
            "last_output_degree": max(map(sum, original[-1]))}


def skeleton(m, d, include_intermediates=False):
    """Port-linear forms represented by formal leaf variables, no N needed."""
    leaf_count = 2*m
    edge_keys = [(i, e, t) for i in range(m) for e in range(2) for t in range(i)]
    edge_index = {key: leaf_count+j for j, key in enumerate(edge_keys)}
    root_start = leaf_count+len(edge_keys)
    n = root_start+m
    hs = []
    for i in range(m):
        factors = []
        for e in range(2):
            terms = [var(2*i+e, n)]
            for t in range(i):
                terms.append(mul(var(edge_index[i,e,t], n), hs[t], leaf_count, d))
            factors.append(add(*terms))
        hs.append(mul(*factors, leaf_count=leaf_count, cap=d))
    q = homogeneous(add(*(mul(var(root_start+i, n), h, leaf_count, d)
                          for i, h in enumerate(hs))), d, leaf_count)
    if include_intermediates:
        return q, edge_index, root_start, hs
    return q, edge_index, root_start


def flow_checks(m, d, D=1):
    q, edges, roots = skeleton(m, d)
    qD = power(q, D)
    nleaf = 2*m
    signatures = set()
    leaf_max = [0]*nleaf
    for a, c in qD.items():
        assert c > 0
        assert sum(a[:nleaf]) == d*D
        assert sum(a[nleaf:roots]) == (d-2)*D
        assert sum(a[roots:]) == D
        for i in range(m):
            occurrences = a[roots+i] + sum(a[idx] for (j,e,t),idx in edges.items() if t == i)
            for e in range(2):
                outgoing = sum(a[idx] for (j,ee,t),idx in edges.items() if j == i and ee == e)
                assert a[2*i+e] + outgoing == occurrences
        signatures.add(a[nleaf:])
        leaf_max = [max(v, z) for v, z in zip(leaf_max, a[:nleaf])]
    # Scalar exponents determine all leaf occupations uniquely.
    by_scalar = {}
    for a in qD:
        s, leaves = a[nleaf:], a[:nleaf]
        assert s not in by_scalar or by_scalar[s] == leaves
        by_scalar[s] = leaves
    return {"m":m, "d":d, "D":D, "monomials":len(qD),
            "scalar_flows":len(signatures), "leaf_coordinate_maxima":leaf_max,
            "trigrading_exact":True,"flow_conservation_exact":True,
            "scalar_flow_uniquely_fixes_leaves":True}


def prefix_marker_check(m, s, d):
    """Mark only first encounters with prefix atoms; tau=1 is original map."""
    nleaf = 2*m
    edge_keys = [(i,e,t) for i in range(m) for e in range(2) for t in range(i)]
    edges = {key:nleaf+j for j,key in enumerate(edge_keys)}
    roots = nleaf+len(edge_keys)
    tau_idx = roots+m
    n = tau_idx+1
    tau = var(tau_idx,n)
    original, marked = [], []
    for i in range(m):
        factors = []
        for e in range(2):
            prev = original if i<s else marked
            terms = [var(2*i+e,n)]
            for t in range(i):
                terms.append(mul(var(edges[i,e,t],n),prev[t],nleaf,d))
            factors.append(add(*terms))
        h = mul(*factors,leaf_count=nleaf,cap=d)
        if i<s:
            original.append(h)
            marked.append(mul(tau,h,nleaf,d))
        else:
            marked.append(h)
    qtau = homogeneous(add(*(mul(var(roots+i,n),h,nleaf,d)
                             for i,h in enumerate(marked))),d,nleaf)
    expected = max(0,(d-2**(m-s)+(2**s-2))//(2**s-1))
    actual_min = min((a[tau_idx] for a in qtau),default=None)
    assert actual_min is None or actual_min>=expected
    dropped = defaultdict(Fraction)
    for a,c in qtau.items():
        dropped[a[:tau_idx]] += c
    q,_,_ = skeleton(m,d)
    assert dict(dropped) == q
    return {"m":m,"s":s,"d":d,"predicted_ideal_power":expected,
            "minimum_prefix_occurrences":actual_min,"tau_one_exact":True,
            "universal_monomials":len(qtau)}


def specialize(p, values):
    ans = defaultdict(Fraction)
    for a,c in p.items():
        b = list(a)
        for j,v in values.items():
            c *= v**b[j]
            b[j] = 0
        ans[tuple(b)] += c
    return {a:c for a,c in ans.items() if c}


def local_compatibility_check(r=3):
    n = 2+2*r
    L,M = var(0,n),var(1,n)
    b = [var(2+j,n) for j in range(r)]
    e = [var(2+r+j,n) for j in range(r)]
    q = mul(L,M)
    A = [add(mul(L,e[j]),mul(M,b[j])) for j in range(r)]
    D = [add(mul(L,e[j]),scale(mul(M,b[j]),-1)) for j in range(r)]
    S = [[scale(add(mul(b[j],e[k]),mul(e[j],b[k])),Fraction(1,2))
          for k in range(r)] for j in range(r)]
    T = [[add(mul(A[j],A[k]),scale(mul(q,S[j][k]),-4))
          for k in range(r)] for j in range(r)]
    for j in range(r):
        for k in range(r):
            assert T[j][k] == mul(D[j],D[k])
    minors = 0
    for j in range(r):
        for jj in range(j+1,r):
            for k in range(r):
                for kk in range(k+1,r):
                    minor = add(mul(T[j][k],T[jj][kk]),
                                scale(mul(T[j][kk],T[jj][k]),-1))
                    assert not minor
                    minors += 1
    if r == 3:
        from itertools import permutations
        terms = []
        for perm in permutations(range(3)):
            inversions = sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
            terms.append(scale(mul(mul(S[0][perm[0]],S[1][perm[1]]),S[2][perm[2]]),
                               -1 if inversions%2 else 1))
        assert not add(*terms)
    return {"earlier_gates":r,"universal_outer_product_identity_exact":True,
            "rank_one_minors_zero":minors,"rank_S_at_most_two_exact":True}


def low_degree_recursion_check(m=4):
    _,edges,roots,hs = skeleton(m,4,include_intermediates=True)
    nleaf,n = 2*m,roots+m
    Q = [mul(var(2*i,n),var(2*i+1,n)) for i in range(m)]
    A = [[{} for _ in range(m)] for _ in range(m)]
    for i in range(m):
        for t in range(i):
            A[i][t] = add(mul(var(edges[i,1,t],n),var(2*i,n)),
                          mul(var(edges[i,0,t],n),var(2*i+1,n)))
    H3,H4 = [],[]
    for i in range(m):
        cubic = add(*(mul(A[i][t],Q[t]) for t in range(i)))
        H3.append(cubic)
        quartic = add(*(mul(A[i][t],H3[t]) for t in range(i)),
                      *(mul(mul(var(edges[i,0,t],n),var(edges[i,1,u],n)),
                             mul(Q[t],Q[u])) for t in range(i) for u in range(i)))
        H4.append(quartic)
        assert homogeneous(hs[i],3,nleaf) == cubic
        assert homogeneous(hs[i],4,nleaf) == quartic
    # Converse: any independently specified coefficients in suffix linear spans
    # can be used as e_it (L_i) and b_it (M_i), with all output k_i=1.
    desired = {}
    values = {roots+i:Fraction(1) for i in range(m)}
    for t in range(m):
        cofactor = {}
        for i in range(t+1,m):
            ce = Fraction(2*i-3*t+1,i+t+1)
            cb = Fraction(3*i+2*t-2,i+t+2)
            values[edges[i,1,t]],values[edges[i,0,t]] = ce,cb
            cofactor = add(cofactor,scale(var(2*i,n),ce),scale(var(2*i+1,n),cb))
        desired = add(desired,mul(Q[t],cofactor))
    universal,_,_ = skeleton(m,3)
    assert specialize(universal,values) == desired
    return {"products":m,"all_H3_and_H4_components_exact":True,
            "shared_b_e_retained":True,"cubic_flag_converse_exact":True}


def full_gate_rank_check(dimension=4):
    """All 3x3 minors of a symbolic split quadratic's symmetric matrix."""
    from itertools import permutations,combinations
    n = 2*dimension
    u = [var(j,n) for j in range(dimension)]
    v = [var(dimension+j,n) for j in range(dimension)]
    mat = [[scale(add(mul(u[j],v[k]),mul(v[j],u[k])),Fraction(1,2))
            for k in range(dimension)] for j in range(dimension)]
    count = 0
    for rows in combinations(range(dimension),3):
        for cols in combinations(range(dimension),3):
            terms = []
            for perm in permutations(range(3)):
                inversions = sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
                term = mul(mul(mat[rows[0]][cols[perm[0]]],mat[rows[1]][cols[perm[1]]]),
                           mat[rows[2]][cols[perm[2]]])
                terms.append(scale(term,-1 if inversions%2 else 1))
            assert not add(*terms)
            count += 1
    return {"extended_gate_dimension":dimension,"all_symbolic_3x3_minors_zero":count}


def binary_checks():
    x, y = var(0,2), var(1,2)
    u = add(scale(power(x,2),2), scale(mul(x,y),3), scale(power(y,2),5))
    det_hu = hessian(u)
    assert det_hu == const(31,2)  # [[4,3],[3,10]]
    records = []
    for t in (2,3,4,8):
        p = power(u,t)
        expected = scale(mul(det_hu, power(u,2*t-2)),t*t*(2*t-1))
        assert hessian(p) == expected
        assert covariant(p) == {}
        d = 2*t
        target = add(power(x,d),power(y,d))
        wanted = scale(add(mul(power(x,2*d-3),power(y,d-3)),
                           scale(mul(power(x,d-3),power(y,2*d-3)),-1)),
                       d**3*(d-1)**2*(d-2))
        assert covariant(target) == wanted
        records.append({"d":d,"quadratic_power_covariant_zero":True,
                        "target_covariant_nonzero":True})
    # Projection caveat coefficients, exact binomial expansion.
    projected = homogeneous(power(add(const(1,2),x),8),7)
    assert projected == scale(power(x,7),8)
    return {"covariants":records,"three_product_projection_example":"[(1+x)^8]_7=8x^7"}


def degree_gap_check(max_m=8):
    # Upper sets tracking all possible leading-degree patterns, treating affine
    # span cancellations conservatively: all degrees <= previous maximum are
    # allowed except when the maximum is uniquely greater than earlier max.
    # The theorem itself is proved in the note, not inferred from this check.
    for m in range(2,max_m+1):
        threshold = 3*2**(m-2)
        assert 2**(m-1)+2**(m-2) == threshold
        if m>2:
            assert 2*(3*2**(m-3)) == threshold
        assert threshold < 2**m
    return {"checked_m_through":max_m,"induction_arithmetic_exact":True}


def main():
    report = {"centering":centering_test(),
              "flows":[flow_checks(2,4,3),flow_checks(3,4,2),
                       flow_checks(3,6,1),flow_checks(3,8,1)],
              "prefix_powers":[prefix_marker_check(3,s,d)
                               for s in range(1,4) for d in range(2,9)],
              "low_degree_recursion":low_degree_recursion_check(),
              "local_compatibility":local_compatibility_check(),
              "full_gate_rank":full_gate_rank_check(),
              "binary":binary_checks(),"degree_gap":degree_gap_check()}
    output = Path(__file__).resolve().parents[1]/"results"/"centered_checks.json"
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))


if __name__ == "__main__":
    main()
