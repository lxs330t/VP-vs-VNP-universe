#!/usr/bin/env python3
"""Exact symbolic checks for Round-5 actual state/operator branch.

No floating-point identities. Finite checks supplement the accompanying proofs.
"""
from __future__ import annotations
import json
from math import comb
from pathlib import Path
import sympy as sp


def zero(expr):
    if isinstance(expr, sp.MatrixBase):
        return all(sp.cancel(v) == 0 for v in expr)
    return sp.cancel(expr) == 0


def forward_reverse(xs, ys, ps, q):
    """Actual triangular quadratic register realization and exact reverse AD."""
    pvec = sp.Matrix(ps)
    kvar = sp.eye(len(ys)) - pvec.jacobian(ys)
    qy = sp.Matrix([sp.diff(q, y) for y in ys])
    lam = kvar.T.inv() * qy
    w = sp.Matrix([sp.diff(q, x) for x in xs]) + pvec.jacobian(xs).T * lam
    subst = {}
    for y, p in zip(ys, ps):
        subst[y] = sp.expand(p.subs(subst, simultaneous=True))
    out = sp.expand(q.subs(subst, simultaneous=True))
    w_eval = w.subs(subst, simultaneous=True).applyfunc(sp.expand)
    return kvar, lam, w, subst, out, w_eval


def koszul(q, g):
    r = len(q)
    dim = 1 << r
    mat = sp.zeros(dim)
    for mask in range(dim):
        for i in range(r):
            sign = (-1) ** ((mask & ((1 << i) - 1)).bit_count())
            if mask & (1 << i):
                mat[mask ^ (1 << i), mask] += sign * q[i]
            else:
                mat[mask | (1 << i), mask] += sign * g[i]
    return mat


def exterior_map(a):
    """Lambda(A): source basis columns, target basis rows, bit-mask order."""
    rows, cols = a.shape
    ans = sp.zeros(1 << rows, 1 << cols)
    for src in range(1 << cols):
        js = [j for j in range(cols) if src & (1 << j)]
        for tgt in range(1 << rows):
            ii = [i for i in range(rows) if tgt & (1 << i)]
            if len(ii) != len(js):
                continue
            ans[tgt, src] = a.extract(ii, js).det() if ii else 1
    return ans


def main():
    checks = {}
    x, y, z, w = sp.symbols("x y z w")

    # Shared states: q=x^2+y^2, q^2, then output q^4; only two internals.
    u, v = sp.symbols("u v")
    kvar, lam, gradformal, sub, p, grad = forward_reverse(
        [x, y], [u, v], [x*x + y*y, u*u], v*v
    )
    checks["shared_q4_actual_gradient"] = zero(
        grad - sp.Matrix([sp.diff(p, x), sp.diff(p, y)])
    )
    checks["shared_q4_output"] = zero(p - (x*x+y*y)**4)
    ll = sp.Matrix(sp.symbols("lambda0:2"))
    f = sp.Matrix([u-x*x-y*y, v-u*u])
    a = kvar.T * ll - sp.Matrix([0, 2*v])
    jac = f.col_join(a).jacobian([u, v, *ll])
    checks["shared_graph_state_jacobian_det_one"] = zero(jac.det()-1)
    checks["cheap_power_nonzero_complex_critical_point"] = zero(
        grad.subs({x: 1, y: sp.I})
    )
    checks["line_fiber_degree_q4"] = sp.degree(grad[0].subs(y, 0), x) == 7

    # det_3 Laplace: exactly three degree-2 minor states.
    xx = sp.symbols("x0:9")
    mat = sp.Matrix(3, 3, xx)
    yy = sp.symbols("minor0:3")
    minor = [mat.minor_submatrix(0, j).det() for j in range(3)]
    outformal = sum((-1)**j * xx[j] * yy[j] for j in range(3))
    kd, ld, wdformal, sd, pd, wd = forward_reverse(xx, yy, minor, outformal)
    det = mat.det()
    checks["det3_actual_output"] = zero(pd-det)
    checks["det3_all_nine_gradient_cofactors"] = zero(
        wd-sp.Matrix([sp.diff(det, a) for a in xx])
    )
    checks["det3_forward_det_one"] = zero(kd.det()-1)

    # Rational program with a cancelled pole x=0; target (x^2+y^2)^2.
    rr = sp.Matrix(sp.symbols("r0:5"))
    ff = sp.Matrix([
        rr[0]-x*x,
        rr[1]-y*y,
        rr[2]-(rr[0]+rr[1])**2,
        rr[3]-x*rr[2],
        x*rr[4]-rr[3],
    ])
    kk = ff.jacobian(rr)
    oo = rr[4]
    lrat = kk.T.inv()*sp.Matrix([sp.diff(oo, a) for a in rr])
    wrat = sp.Matrix([sp.diff(oo, a) for a in [x,y]])-ff.jacobian([x,y]).T*lrat
    srat = {
        rr[0]:x*x, rr[1]:y*y,
        rr[2]:(x*x+y*y)**2,
        rr[3]:x*(x*x+y*y)**2,
        rr[4]:(x*x+y*y)**2,
    }
    wrat = wrat.subs(srat, simultaneous=True)
    checks["rational_cancelled_pole_actual_gradient"] = zero(
        wrat-sp.Matrix([4*x*(x*x+y*y),4*y*(x*x+y*y)])
    )
    checks["rational_Fy_determinant_is_x"] = zero(kk.det()-x)
    checks["rational_program_pole_is_not_target_pole"] = (
        sp.cancel(lrat[-1]) == 1/x and sp.denom((x*x+y*y)**2) == 1
    )
    lrvars = sp.Matrix(sp.symbols("adj0:5"))
    radj = kk.T*lrvars-sp.Matrix([0,0,0,0,1])
    rjac = ff.col_join(radj).jacobian([*rr,*lrvars])
    checks["rational_graph_adjoint_jacobian_is_x_squared"] = zero(rjac.det()-x*x)

    # A genuine same-degree state gauge and its contragredient adjoint.
    pg = sp.Matrix([x*x+y*y,z*z+w*w])
    sg = sp.Matrix([[1,2],[3,5]])
    yp = sg.inv()*sp.Matrix([u,v])
    qold = u*u+u*v+2*v*v
    qnew = qold.subs({u:yp[0],v:yp[1]}, simultaneous=True)
    _, lamold, _, _, pold, gold = forward_reverse([x,y,z,w],[u,v],list(pg),qold)
    _, lamnew, _, _, pnew, gnew = forward_reverse([x,y,z,w],[u,v],list(sg*pg),qnew)
    lamnew_on_old = lamnew.subs({u:(sg*sp.Matrix([u,v]))[0],v:(sg*sp.Matrix([u,v]))[1]},simultaneous=True)
    checks["actual_state_gauge_gradient_invariant"] = zero(gnew-gold) and zero(pnew-pold)
    checks["actual_state_gauge_adjoint_contragredient"] = zero(lamnew_on_old-sg.inv().T*lamold)

    # Koszul CAR, parity blocks, and an actual compatible exterior chain map.
    q = [x*x, y*y]
    g = [z*z, w*w]
    d = koszul(q,g)
    pp = sum(a*b for a,b in zip(q,g))
    checks["koszul_square_exact"] = zero(d*d-pp*sp.eye(4))
    ev, od = [0,3], [1,2]
    aeven = d.extract(od,ev)
    aodd = d.extract(ev,od)
    checks["koszul_parity_factorizations"] = (
        zero(aeven*aodd-pp*sp.eye(2)) and zero(aodd*aeven-pp*sp.eye(2))
    )
    aa = sp.diag(x,y)
    qlo = sp.Matrix([x*x,y*y])
    qhi = aa*qlo
    ghi = sp.Matrix([x**3,y**3])
    glo = aa.T*ghi
    dlo = koszul(qlo,glo)
    dhi = koszul(qhi,ghi)
    tt = exterior_map(aa.T)
    checks["compatible_band_intertwiner"] = zero(dlo*tt-tt*dhi)
    checks["compatible_band_intertwiner_not_invertible"] = (
        zero(tt.det()-x*x*y*y) and tt.subs(x,0).rank() < 4
    )
    # A legal state band need not be a regular sequence. This syzygy is degree 1,
    # whereas the two-generator Koszul syzygy only begins at coefficient degree2.
    checks["legal_nonregular_band_extra_syzygy"] = zero(y*x*x-x*(x*y))
    mons3 = [x**3,x*x*y,x*y*y,y**3]
    products = [x*x*x,x*x*y,x*y*x,x*y*y]
    mq = sp.Matrix([[sp.Poly(a,x,y).coeff_monomial(b) for a in products] for b in mons3])
    checks["nonregular_band_actual_multiplication_rank"] = mq.rank()==3 and len(mq.nullspace())==1

    # Exact integer capacities, not numerical tolerances.
    capacity = []
    for h in range(1,13):
        left = 2**(h+1)-1
        right = 2**h*comb(h+1,1)
        capacity.append({"h":h,"fiber":left,"capacity":right,"passes":left<=right})
    checks["dyadic_gaussian_power_capacities"] = all(v["passes"] for v in capacity)
    # Two-variable eighth-power Fermat, four shared square states.
    checks["fermat8_certified_capacity"] = 7**2 <= 2**4*comb(6,2)

    # Generic-section radial graph eliminants: w=q_N^(a-1)*x.
    # A=diag(1,...,N), B=I, c=(2,...,N+1) gives exact rational sections.
    radial = []
    ttvar = sp.Symbol("section_scalar")
    for nn in range(1,5):
        detpoly = sp.prod(ttvar+j for j in range(1,nn+1))
        qadj = sum((i+1)**2*sp.prod((ttvar+j)**2 for j in range(1,nn+1) if j!=i)
                   for i in range(1,nn+1))
        for aa in range(2,5):
            eliminant = sp.Poly(ttvar*detpoly**(2*aa-2)-qadj**(aa-1),ttvar)
            radial.append({
                "N":nn,"a":aa,"degree":eliminant.degree(),
                "expected_degree":2*nn*(aa-1)+1,
                "no_pole_roots":sp.gcd(eliminant,sp.Poly(detpoly,ttvar)).degree()==0,
                "squarefree":sp.gcd(eliminant,eliminant.diff()).degree()==0,
            })
    checks["radial_graph_degree_exact_sections"] = all(
        a["degree"]==a["expected_degree"] and a["no_pole_roots"] and a["squarefree"]
        for a in radial
    )

    out = {
        "status":"all_pass" if all(checks.values()) else "FAIL",
        "checks": checks,
        "n_checks": len(checks),
        "dyadic_gaussian_capacities": capacity,
        "radial_graph_eliminants": radial,
        "rational_gradient": [str(sp.cancel(t)) for t in wrat],
        "det3_gradient": [str(t) for t in wd],
        "koszul_chain_map": str(tt),
        "scope":"Exact symbolic finite checks; general proofs in agents/representation5.md; no VP/VNP separation."
    }
    target = Path(__file__).resolve().parents[1]/"results"/"representation5.json"
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps({"status":out["status"],"n_checks":len(checks),"failed":[k for k,v in checks.items() if not v]}))
    if not all(checks.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
