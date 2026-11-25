"""Exact regressions for the Round-5 cost/gradient-fiber bridge.

These checks do not prove the general Bezout theorem.  They check the
adjoint identities, physical-before-slice differentiation, bidegrees,
intersection coefficient, exact integer inversion, and cheap controls.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import sympy as s


ROOT = Path(__file__).resolve().parents[1]


def capacity(M: int, D: int) -> int:
    return (1 << M) * math.comb(M + D, D)


def inversion(D: int, e: int) -> int:
    target = e**D
    lo, hi = -1, 1
    while capacity(hi, D) < target:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if capacity(mid, D) >= target:
            hi = mid
        else:
            lo = mid
    assert capacity(hi, D) >= target
    assert hi == 0 or capacity(hi - 1, D) < target
    return hi


def bidegree(poly, group_x, group_l):
    pp = s.Poly(s.expand(poly), *(tuple(group_x) + tuple(group_l)))
    if pp.is_zero:
        return (0, 0)
    nx = len(group_x)
    return (
        max(sum(mon[:nx]) for mon, _ in pp.terms()),
        max(sum(mon[nx:]) for mon, _ in pp.terms()),
    )


def coherent_chain(N: int, h: int):
    """p=(sum z_i^2)^(2^h), h internal states (q through penultimate)."""
    z = s.symbols(f"z0:{N}")
    y = s.symbols(f"y0:{h}")
    Q = [sum(t*t for t in z)]
    Q += [y[j-1] ** 2 for j in range(1, h)]
    F = y[-1] ** 2
    return z, y, Q, F


def adjoint_check(N: int, h: int):
    z, y, Q, F = coherent_chain(N, h)
    lam = s.symbols(f"l0:{h}")
    reverse = []
    lam_values = {}
    for j in reversed(range(h)):
        rhs = s.diff(F, y[j])
        rhs += sum(lam[k] * s.diff(Q[k], y[j]) for k in range(j+1, h))
        reverse.append(lam[j] - rhs)
        lam_values[lam[j]] = s.expand(rhs.subs(lam_values, simultaneous=True))
    y_values = {}
    for j in range(h):
        y_values[y[j]] = s.expand(Q[j].subs(y_values, simultaneous=True))
    p = s.expand(F.subs(y_values, simultaneous=True))
    grad = [s.diff(F, zz) + sum(lam[j]*s.diff(Q[j], zz) for j in range(h)) for zz in z]
    for i in range(N):
        rhs = grad[i].subs(lam_values, simultaneous=True).subs(y_values, simultaneous=True)
        assert s.expand(rhs - s.diff(p, z[i])) == 0

    # Deliberately R != V^T.  B is nonzero and V is a nonsquare integer map.
    D = min(2, N)
    x = s.symbols(f"x0:{D}")
    V = s.Matrix(N, D, lambda i, j: (i+1)*(j+1) + int(i == j))
    R = s.Matrix(D, N, lambda i, j: 2*(i+1) - (j+1))
    assert R != V.T
    sub = {z[i]: (i+1) + sum(V[i, j]*x[j] for j in range(D)) for i in range(N)}
    sliced_Q = [s.expand(q.subs(sub, simultaneous=True)) for q in Q]
    sliced_reverse = [s.expand(q.subs(sub, simultaneous=True)) for q in reverse]
    output = [s.expand(sum(R[i, j]*grad[j] for j in range(N)).subs(sub, simultaneous=True)) for i in range(D)]
    for j in range(h):
        assert bidegree(y[j] - sliced_Q[j], x+y, lam)[0] <= 2
        assert bidegree(y[j] - sliced_Q[j], x+y, lam)[1] == 0
    for q in sliced_reverse + output:
        bx, bl = bidegree(q, x+y, lam)
        assert bx <= 1 and bl <= 1

    for i in range(D):
        rhs = output[i].subs(lam_values, simultaneous=True).subs(y_values, simultaneous=True)
        # lam_values/y_values still use physical z; after substitution re-slice.
        rhs = rhs.subs(sub, simultaneous=True)
        expected = sum(R[i, j] * s.diff(p, z[j]) for j in range(N)).subs(sub, simultaneous=True)
        assert s.expand(rhs-expected) == 0
    return {"N":N, "h":h, "mu":h, "degree":2**(h+1), "R_not_Vt":True,
            "physical_gradient_verified":True, "bidegrees_verified":True}


def general_quadratic_check():
    """Nonhomogeneous states and a non-product quadratic state.

    This tests the bridge on the larger quadratic-register model, rather
    than relying on homogeneous gate syntax.
    """
    z = s.symbols("z0:3")
    y = s.symbols("y0:3")
    lam = s.symbols("l0:3")
    Q = [z[0]**2 + z[1]*z[2] + z[0] + 2,
         y[0]*z[1] + z[2]**2 + 3,
         y[0]**2 + y[1]*z[0] + z[1]]
    F = y[2]*y[1] + z[0]*y[0] + z[2] + 5
    lv = {}
    for j in reversed(range(3)):
        rhs = s.diff(F,y[j]) + sum(lam[k]*s.diff(Q[k],y[j]) for k in range(j+1,3))
        lv[lam[j]] = s.expand(rhs.subs(lv, simultaneous=True))
    yv = {}
    for j in range(3):
        yv[y[j]] = s.expand(Q[j].subs(yv, simultaneous=True))
    p = s.expand(F.subs(yv, simultaneous=True))
    for zz in z:
        g = s.diff(F,zz) + sum(lam[j]*s.diff(Q[j],zz) for j in range(3))
        assert s.expand(g.subs(lv, simultaneous=True).subs(yv, simultaneous=True)-s.diff(p,zz)) == 0
    return {"internal_states":3,"output_degree":int(s.total_degree(p)),"passed":True}


def coefficient_checks():
    a,b=s.symbols("a b")
    checks=0
    for M in range(8):
        for D in range(1,7):
            coeff=s.Poly(s.expand((2*a)**M*(a+b)**(M+D)),a,b).coeff_monomial(a**(M+D)*b**M)
            assert coeff == capacity(M,D)
            checks+=1
    return checks


def cost_sum_checks():
    n=0
    for E in range(1,20):
        for mu in range(15):
            brute=sum((E+j+1)//2 for j in range(mu+1))
            closed=((E+mu+1)**2)//4 - (E*E)//4
            assert brute==closed
            n+=1
    return n


def determinant_checks():
    out=[]
    for n in (2,3):
        yy=s.symbols(f"a0:{n*n}")
        A=s.Matrix(n,n,yy)
        # adjugate inversion identity is the algebraic basis of generic
        # gradient fiber degree n-1 (transpose does not change the count).
        difference=A.adjugate().adjugate()-A.det()**(n-2)*A
        assert all(s.expand(v)==0 for v in difference)
        out.append({"n":n,"affine_gradient_generic_degree":n-1,"identity_checked":True})
    return out


def rational_graph_check():
    """A valid-division computation with a removable pole on a special slice.

    y0=z0*z1, y1=y0/z1 produces p=z0, but is undefined on z1=0.
    The implicit physical-gradient construction is checked on the valid
    domain, and the example records why arbitrary slice specialization
    of the rational computation is not legitimate.
    """
    z=s.symbols("z0:2")
    y=s.symbols("y0:2")
    lam=s.symbols("l0:2")
    C=s.Matrix([y[0]-z[0]*z[1], y[1]*z[1]-y[0]])
    o=y[1]
    Jy=C.jacobian(y)
    Oz=s.Matrix([s.diff(o,zz) for zz in z])
    Oy=s.Matrix([s.diff(o,yy) for yy in y])
    lv=Jy.T.inv()*Oy
    w=Oz-C.jacobian(z).T*lv
    yv={y[0]:z[0]*z[1],y[1]:z[0]}
    assert all(s.cancel(w[i].subs(yv)-int(i==0))==0 for i in range(2))
    reverse=Jy.T*s.Matrix(lam)-Oy
    formal_w=Oz-C.jacobian(z).T*s.Matrix(lam)
    # A generic affine graph hyperplane is affine in z and w.
    hypers=[z[0]+2*z[1]+3*formal_w[0]+5*formal_w[1]-7,
            2*z[0]-z[1]+formal_w[0]-3*formal_w[1]+11]
    for q in list(reverse)+hypers:
        bx,bl=bidegree(q,z+y,lam)
        assert bx<=1 and bl<=1
    assert s.factor(Jy.det())==z[1]
    return {"m":2,"N":2,"final_polynomial":"z0",
            "pole_slice":"z1=0","physical_gradient_verified":True,
            "bidegrees_verified":True,"full_graph_degree":1,
            "degree_capacity":capacity(2,2)}


def main():
    chains=[adjoint_check(N,h) for N,h in [(2,1),(2,2),(2,3),(3,1),(3,2)]]
    inv=[]
    for D in (1,2,3,5,10,100):
        for e in (1,2,3,7,15,31,127):
            M=inversion(D,e)
            inv.append({"D":D,"e":e,"minimum_M":M})
    # Smooth Fermat controls: generic gradient degree (d-1)^N and a
    # known coherent-state upper construction using per-variable chains.
    fermat=[]
    for N in range(1,11):
        for h in range(1,8):
            d=2**h
            mu=N*(h-1)
            assert (d-1)**N <= capacity(mu,N)
            fermat.append({"N":N,"d":d,"mu_upper":mu,"nu_lower":inversion(N,d-1)})
    report={"status":"all_passed","scope":"finite exact regression; not a proof of general Bezout theorem",
            "chain_cases":chains,"nonhomogeneous_quadratic_case":general_quadratic_check(),
            "intersection_coefficients_checked":coefficient_checks(),
            "cost_sum_identities_checked":cost_sum_checks(),
            "exact_integer_inverse_table":inv,"fermat_capacity_cases":fermat,
            "determinant_generic_fiber_checks":determinant_checks(),
            "valid_division_graph_example":rational_graph_check()}
    out=ROOT/"results"/"cost5.json"
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"status":report["status"],"output":str(out),
                      "adjoint_cases":len(chains)+1,"Fermat_cases":len(fermat),
                      "capacity_inverse_cases":len(inv)},ensure_ascii=False))


if __name__=="__main__":
    main()
