#!/usr/bin/env python3
"""Exact consistency checks for Round 7 model lemmas. Standard library only."""

from fractions import Fraction as Q
from itertools import product
from math import comb, factorial
from pathlib import Path
import json


def add(a, b):
    c = dict(a)
    for e, v in b.items():
        c[e] = c.get(e, 0) + v
        if not c[e]:
            del c[e]
    return c


def scale(a, t):
    return {e: v * t for e, v in a.items() if v * t}


def mul(a, b):
    c = {}
    for e, u in a.items():
        for f, v in b.items():
            g = tuple(x + y for x, y in zip(e, f))
            c[g] = c.get(g, 0) + u * v
    return {e: v for e, v in c.items() if v}


def derivative(a, i):
    c = {}
    for e, v in a.items():
        if e[i]:
            f = list(e)
            f[i] -= 1
            c[tuple(f)] = v * e[i]
    return c


def affine(coeff, variables, n):
    p = {(0,) * n: coeff[0]} if coeff[0] else {}
    for c, v in zip(coeff[1:], variables):
        p = add(p, scale(v, c))
    return p


def matadd(A, B):
    return [[add(a, b) for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


def matmul(A, B):
    C = []
    for row in A:
        out = []
        for j in range(len(B[0])):
            p = {}
            for k, a in enumerate(row):
                p = add(p, mul(a, B[k][j]))
            out.append(p)
        C.append(out)
    return C


def transpose(A):
    return list(map(list, zip(*A)))


def matneg(A):
    return [[scale(p, -1) for p in row] for row in A]


def identity(m, n):
    one = {(0,) * n: 1}
    return [[one if i == j else {} for j in range(m)] for i in range(m)]


def exact_rank(A):
    A = [[Q(x) for x in row] for row in A]
    rank = 0
    if not A:
        return 0
    for col in range(len(A[0])):
        piv = next((i for i in range(rank, len(A)) if A[i][col]), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        t = A[rank][col]
        A[rank] = [x / t for x in A[rank]]
        for i in range(rank + 1, len(A)):
            t = A[i][col]
            if t:
                A[i] = [x - t * y for x, y in zip(A[i], A[rank])]
        rank += 1
        if rank == len(A):
            break
    return rank


def compositions(d, n):
    if n == 1:
        return [(d,)]
    return [(a,) + b for a in range(d + 1) for b in compositions(d - a, n - 1)]


def fischer_norm(p):
    return sum(v * v * prod(factorial(a) for a in e) for e, v in p.items())


def prod(xs):
    t = 1
    for x in xs:
        t *= x
    return t


def check_circuit():
    n, m = 2, 3
    x = [{(1, 0): 1}, {(0, 1): 1}]
    # u_a/v_a are affine in (x_1,x_2,z_<a); every nonlinear gate is reused.
    alphas = [[1, 1, 1], [-2, 1, 0, 1], [0, 0, 1, -1, 1]]
    betas = [[0, 2, -1], [0, 0, 3, 1], [1, 1, 0, 2, 0]]
    z, u, v = [], [], []
    for a, b in zip(alphas, betas):
        u.append(affine(a, x + z, n))
        v.append(affine(b, x + z, n))
        z.append(mul(u[-1], v[-1]))
    out = [7, 1, -3, 5, -2, 1]
    p = affine(out, x + z, n)
    lamb = [{(0, 0): c} if c else {} for c in out[1+n:]]
    grad = [{(0, 0): c} if c else {} for c in out[1:1+n]]
    for a in range(m - 1, -1, -1):
        A, B = mul(lamb[a], v[a]), mul(lamb[a], u[a])
        for b in range(a):
            lamb[b] = add(lamb[b], add(scale(A, alphas[a][1+n+b]),
                                      scale(B, betas[a][1+n+b])))
        for j in range(n):
            grad[j] = add(grad[j], add(scale(A, alphas[a][1+j]),
                                      scale(B, betas[a][1+j])))
    assert grad == [derivative(p, j) for j in range(n)]

    I = identity(m, n)
    M = [[{} for _ in range(m)] for _ in range(m)]
    C = [[{} for _ in range(n)] for _ in range(m)]
    for a in range(m):
        for b in range(a):
            M[a][b] = add(scale(v[a], alphas[a][1+n+b]),
                          scale(u[a], betas[a][1+n+b]))
        for j in range(n):
            C[a][j] = add(scale(v[a], alphas[a][1+j]),
                          scale(u[a], betas[a][1+j]))
    D = matadd(I, matneg(M))
    G = [[derivative(za, j) for j in range(n)] for za in z]
    assert matmul(D, G) == C
    invD, power = I, I
    for _ in range(1, m):
        power = matmul(power, M)
        invD = matadd(invD, power)
    assert matmul(D, invD) == I == matmul(invD, D)

    H = [[derivative(derivative(p, i), j) for j in range(n)] for i in range(n)]
    gateH = [[{} for _ in range(n)] for _ in range(n)]
    for a in range(m):
        au = [derivative(u[a], i) for i in range(n)]
        av = [derivative(v[a], i) for i in range(n)]
        for i in range(n):
            for j in range(n):
                term = mul(lamb[a], add(mul(au[i], av[j]), mul(av[i], au[j])))
                gateH[i][j] = add(gateH[i][j], term)
    assert gateH == H

    R = [[{} for _ in range(m)] for _ in range(m)]
    for a in range(m):
        aa = [alphas[a][1+n+i] if i < a else 0 for i in range(m)]
        bb = [betas[a][1+n+i] if i < a else 0 for i in range(m)]
        for i in range(m):
            for j in range(m):
                R[i][j] = add(R[i][j], scale(lamb[a], aa[i]*bb[j]+bb[i]*aa[j]))
    zero = [[{} for _ in range(m)] for _ in range(m)]
    K = [R[i] + matneg(transpose(D))[i] for i in range(m)]
    K += [matneg(D)[i] + zero[i] for i in range(m)]
    tail = matneg(matmul(matmul(transpose(invD), R), invD))
    invK = [zero[i] + matneg(invD)[i] for i in range(m)]
    invK += [matneg(transpose(invD))[i] + tail[i] for i in range(m)]
    assert matmul(K, invK) == identity(2*m, n)
    assert matmul(invK, K) == identity(2*m, n)
    return {"variables": n, "product_gates": m, "output_terms": len(p),
            "output_degree": max(map(sum, p)), "reverse_gradient": "passed",
            "triangular_transport": "passed", "hessian_factorization": "passed",
            "critical_block_inverse": "passed"}


def check_fischer():
    p = {(4, 0): 2, (3, 1): -3, (2, 2): 5, (1, 3): 1, (0, 4): -2}
    norm = fischer_norm(p)
    assert norm + sum(fischer_norm(derivative(p, i)) for i in range(2)) == 5*norm
    for q in range(5):
        total = Q(0)
        for r in range(q + 1):
            for alpha in compositions(r, 2):
                pp = p
                for i, a in enumerate(alpha):
                    for _ in range(a):
                        pp = derivative(pp, i)
                total += Q(fischer_norm(pp), prod(factorial(a) for a in alpha))
        assert total == sum(comb(4, r) for r in range(q+1))*norm
    return {"homogeneous_degree": 4, "norm": norm,
            "first_jet_and_normalized_higher_jets": "passed"}


def check_coefficient_ranks():
    # Gradient coefficient map for binary cubic a*x^3+b*x^2*y+c*x*y^2+d*y^3.
    J = [[3, 0, 0, 0], [0, 2, 0, 0], [0, 0, 1, 0],
         [0, 1, 0, 0], [0, 0, 2, 0], [0, 0, 0, 3]]
    assert exact_rank(J) == 4
    mons = compositions(2, 4)
    rows = []
    for i in range(6):
        for j in range(i, 6):
            rows.append([sum(J[i][a]*J[j][b] for a in range(4) for b in range(4)
                              if tuple(int(k == a)+int(k == b) for k in range(4)) == alpha)
                         for alpha in mons])
    assert exact_rank(rows) == 10
    return {"gradient_map_rank": 4, "degree_two_test_rank": 10,
            "original_coefficient_quadrics": 10}


# Truncated univariate series, padded to a fixed working length.
def sadd(a, b):
    return [x + y for x, y in zip(a, b)]


def sscale(a, c):
    return [c*x for x in a]


def smul(a, b):
    n = len(a)
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(n)]


def sc(c, n):
    return [Q(c)] + [Q(0)]*(n-1)


def sx(n):
    return [Q(0), Q(1)] + [Q(0)]*(n-2)


def smatmul(A, B):
    n = len(A[0][0])
    out = []
    for row in A:
        r = []
        for j in range(len(B[0])):
            s = sc(0, n)
            for k, a in enumerate(row):
                s = sadd(s, smul(a, B[k][j]))
            r.append(s)
        out.append(r)
    return out


def check_newton():
    # Cubic A=x^3+lambda*(y^2-1-x). The regular branch y=sqrt(1+x)
    # is not polynomial, but its critical value is exactly x^3.
    z = [[Q(1)], [Q(0)]]
    B = [[[Q(0)], [Q(1, 2)]], [[Q(1, 2)], [Q(0)]]]
    q = 1
    history = []
    while q < 8:
        a = 2*q
        z = [v + [Q(0)]*(a-len(v)) for v in z]
        B = [[v + [Q(0)]*(a-len(v)) for v in row] for row in B]
        y, lam = z
        F = [sscale(smul(lam, y), 2),
             sadd(sadd(smul(y, y), sc(-1, a)), sscale(sx(a), -1))]
        delta = smatmul(B, [[f] for f in F])
        z = [sadd(v, sscale(delta[i][0], -1)) for i, v in enumerate(z)]
        y, lam = z
        J = [[sscale(lam, 2), sscale(y, 2)], [sscale(y, 2), sc(0, a)]]
        JB = smatmul(J, B)
        two_minus_JB = [[sadd(sc(2 if i == j else 0, a), sscale(JB[i][j], -1))
                         for j in range(2)] for i in range(2)]
        B = smatmul(B, two_minus_JB)
        I = [[sc(1 if i == j else 0, a) for j in range(2)] for i in range(2)]
        assert smatmul(J, B) == I == smatmul(B, J)
        assert sscale(smul(lam, y), 2) == sc(0, a)
        assert sadd(sadd(smul(y, y), sc(-1, a)), sscale(sx(a), -1)) == sc(0, a)
        # Compare with exact binomial coefficients for sqrt(1+x).
        expected, c = [], Q(1)
        for r in range(a):
            if r:
                c = c*(Q(1, 2)-(r-1))/r
            expected.append(c)
        assert y == expected
        history.append({"precision": a, "two_sided_inverse": "passed", "critical_residual": "passed"})
        q = a
    # Evaluate the cubic critical value at the computed nonpolynomial branch.
    y, lam = z
    xx = sx(len(y))
    cubic = smul(smul(xx, xx), xx)
    constraint = sadd(sadd(smul(y, y), sc(-1, len(y))), sscale(xx, -1))
    value = sadd(cubic, smul(lam, constraint))
    assert value == cubic
    # Sharpness of quadratic stationary error: A=y^2/2-x*y, Y=x,
    # Z=0 has order-one branch error and order-two critical-value error.
    xx, zz = sx(4), sc(0, 4)
    exact_value = sadd(sscale(smul(xx, xx), Q(1, 2)), sscale(smul(xx, xx), -1))
    approximate_value = sadd(sscale(smul(zz, zz), Q(1, 2)), sscale(smul(xx, zz), -1))
    stationary_error = sadd(approximate_value, sscale(exact_value, -1))
    assert stationary_error == [Q(0), Q(0), Q(1, 2), Q(0)]
    return {"nonpolynomial_regular_branch": "sqrt(1+x)",
            "polynomial_critical_value": "x^3", "doubling_steps": history,
            "quadratic_stationary_error": "order exactly 2 for order-1 branch error"}


def check_gaussian_catalecticants():
    results = []
    for n, m in [(2, 2), (2, 4), (3, 2), (3, 3), (4, 3)]:
        basis = compositions(m, n)
        matrix = []
        for alpha in basis:
            row = []
            for beta in basis:
                gamma = tuple(a+b for a, b in zip(alpha, beta))
                if any(g % 2 for g in gamma):
                    row.append(0)
                else:
                    e = tuple(g//2 for g in gamma)
                    coefficient = factorial(m)//prod(factorial(a) for a in e)
                    row.append(coefficient*prod(factorial(g) for g in gamma))
            matrix.append(row)
        rank = exact_rank(matrix)
        assert rank == comb(n+m-1, m)
        results.append({"N": n, "m": m, "middle_rank": rank})
    return results


def check_critical_map_degree():
    # A=b*x*y+y^2/2+c*y^3/6. Parameter polynomials use variables (b,c).
    b, c = {(1, 0): 1}, {(0, 1): 1}
    Y = [{} for _ in range(9)]
    Y[1] = scale(b, -1)
    rows = []
    for r in range(2, 9):
        convolution = {}
        for u in range(1, r):
            convolution = add(convolution, mul(Y[u], Y[r-u]))
        Y[r] = scale(mul(c, convolution), Q(-1, 2))
    for d in range(2, 9):
        value_coefficient = scale(mul(b, Y[d-1]), Q(1, d))
        catalan = Q(comb(2*(d-2), d-2), d-1)
        expected = {(d, d-2): -catalan / (d*2**(d-2))}
        assert value_coefficient == expected
        assert max(map(sum, value_coefficient)) == 2*d-2
        rows.append({"physical_degree": d, "parameter_degree": 2*d-2,
                     "coefficient": str(next(iter(value_coefficient.values())))})
    return rows


def main():
    results = {"arithmetic": "Python integers and fractions.Fraction; no floating-point ranks",
               "circuit": check_circuit(), "fischer": check_fischer(),
               "canonical_coefficient_ranks": check_coefficient_ranks(),
               "formal_newton": check_newton(),
               "q_power_catalecticants": check_gaussian_catalecticants(),
               "normalized_critical_map_sharp_parameter_degree": check_critical_map_degree(),
               "status": "all exact checks passed"}
    path = Path(__file__).with_name("model_exact_results.json")
    path.write_text(json.dumps(results, indent=2)+"\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
