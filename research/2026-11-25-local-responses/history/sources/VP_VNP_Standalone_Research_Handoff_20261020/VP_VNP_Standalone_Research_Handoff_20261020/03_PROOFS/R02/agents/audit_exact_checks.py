"""Independent exact checks for Round 2; no floating-point arithmetic."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import comb, factorial
import json
import random


def add(a, b):
    c = dict(a)
    for k, v in b.items():
        c[k] = c.get(k, 0) + v
        if not c[k]:
            del c[k]
    return c


def scale(a, c):
    return {k: v*c for k, v in a.items() if v*c}


def mul(a, b):
    c = {}
    for p, x in a.items():
        for q, y in b.items():
            k = tuple(i+j for i, j in zip(p, q))
            c[k] = c.get(k, 0) + x*y
    return {k: v for k, v in c.items() if v}


def part(a, degree):
    return {k: v for k, v in a.items() if sum(k) == degree}


def affine(a):
    return {k: v for k, v in a.items() if sum(k) <= 1}


def check_nonlinear_ideal(seed, n=2, m=4):
    rng = random.Random(seed)
    zero = (0,)*n
    inputs = [{zero: 1}]
    for j in range(n):
        ex = [0]*n
        ex[j] = 1
        inputs.append({tuple(ex): 1})
    gates, rems, reps, quads, gate_parameters = [], [], [], [], []
    for gate in range(m):
        operands, operand_reps, pair_parameters = [], [], []
        for _ in range(2):
            coeff = [rng.randrange(-2, 3) for _ in range(len(inputs)+gate)]
            pair_parameters.append(coeff)
            value = {}
            for c, p in zip(coeff, inputs+gates):
                value = add(value, scale(p, c))
            row = [{} for _ in range(gate)]
            for c, rep in zip(coeff[len(inputs):], reps):
                for j, entry in enumerate(rep):
                    row[j] = add(row[j], scale(entry, c))
            operands.append(value)
            operand_reps.append(row)
        u, v = operands
        U, V = operand_reps
        ru = add(u, scale(affine(u), -1))
        rv = add(v, scale(affine(v), -1))
        for rr, row in [(ru, U), (rv, V)]:
            reconstructed = {}
            for q, c in zip(quads, row):
                reconstructed = add(reconstructed, mul(q, c))
            assert rr == reconstructed
        quad = mul(part(u, 1), part(v, 1))
        row = []
        for j in range(gate):
            a = mul(affine(u), V[j])
            a = add(a, mul(affine(v), U[j]))
            a = add(a, mul(U[j], rv))
            row.append(a)
        row.append({zero: 1})
        g = mul(u, v)
        r = add(g, scale(affine(g), -1))
        quads.append(quad)
        reconstructed = {}
        for q, c in zip(quads, row):
            reconstructed = add(reconstructed, mul(q, c))
        assert r == reconstructed
        for d in range(2, max(map(sum, g), default=0)+1):
            homogeneous = {}
            for q, c in zip(quads, row):
                homogeneous = add(homogeneous, mul(q, part(c, d-2)))
            assert homogeneous == part(g, d)
        gates.append(g)
        rems.append(r)
        reps.append(row)
        gate_parameters.append(pair_parameters)
    prefix_count = 0
    for prefix in range(1, m+1):
        quotient_values, ideal_coeffs = [], []
        for i in range(m):
            if i < prefix:
                value = affine(gates[i])
                row = reps[i]+[{} for _ in range(prefix-i-1)]
            else:
                vals, rows = [], []
                for coeff in gate_parameters[i]:
                    val = {}
                    for c, p in zip(coeff, inputs+quotient_values):
                        val = add(val, scale(p, c))
                    rr = [{} for _ in range(prefix)]
                    for c, previous in zip(coeff[len(inputs):], ideal_coeffs):
                        for j in range(prefix):
                            rr[j] = add(rr[j], scale(previous[j], c))
                    vals.append(val)
                    rows.append(rr)
                value = mul(vals[0], vals[1])
                v_actual = {}
                for c, p in zip(gate_parameters[i][1], inputs+gates[:i]):
                    v_actual = add(v_actual, scale(p, c))
                rv = add(v_actual, scale(vals[1], -1))
                row = [add(add(mul(vals[0], rows[1][j]),
                               mul(vals[1], rows[0][j])),
                           mul(rows[0][j], rv)) for j in range(prefix)]
                assert max(map(sum, value), default=0) <= 2**(i-prefix+1)
            reconstructed = dict(value)
            for q, c in zip(quads[:prefix], row):
                reconstructed = add(reconstructed, mul(q, c))
            assert reconstructed == gates[i]
            quotient_values.append(value)
            ideal_coeffs.append(row)
        for d in range(2**(m-prefix)+1,
                       max(map(sum, gates[-1]), default=0)+1):
            homogeneous = {}
            for q, c in zip(quads[:prefix], ideal_coeffs[-1]):
                homogeneous = add(homogeneous, mul(q, part(c, d-2)))
            assert homogeneous == part(gates[-1], d)
            prefix_count += 1
    return {"seed": seed, "gates": m, "variables": n,
            "output_degree": max(map(sum, gates[-1]), default=0),
            "nonlinear_ideal_identity": True,
            "all_homogeneous_components": True,
            "prefix_ideal_component_checks": prefix_count}


def independent_columns(columns, rows):
    pivots = {}
    chosen = []
    for label, col in columns:
        c = list(map(Fraction, col))
        for p in sorted(pivots):
            if c[p]:
                f = c[p]
                c = [x-f*y for x, y in zip(c, pivots[p])]
        p = next((j for j, x in enumerate(c) if x), None)
        if p is not None:
            f = c[p]
            pivots[p] = [x/f for x in c]
            chosen.append(label)
        if len(chosen) == rows:
            break
    return chosen


def bareiss_det(a):
    a = [row[:] for row in a]
    n = len(a)
    prev, sign = 1, 1
    for k in range(n-1):
        if a[k][k] == 0:
            j = next(j for j in range(k+1, n) if a[j][k])
            a[k], a[j] = a[j], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                numerator = a[i][j]*pivot-a[i][k]*a[k][j]
                assert numerator % prev == 0
                a[i][j] = numerator//prev
        for i in range(k+1, n):
            a[i][k] = 0
        prev = pivot
    return sign*a[-1][-1]


def check_secant_polarization(d, k):
    """Gamma=sum_(a=1)^k (u_a x+v_a y)^d; span Gamma^k exactly."""
    coordinates = []
    for j in range(d+1):
        p = {}
        for a in range(k):
            ex = [0]*(2*k)
            ex[2*a], ex[2*a+1] = d-j, j
            p[tuple(ex)] = comb(d, j)
        coordinates.append(p)
    rows = []
    basis = list(combinations_with_replacement(range(d+1), k))
    for inds in basis:
        p = {(0,)*(2*k): 1}
        counts = [inds.count(j) for j in range(d+1)]
        for j in inds:
            p = mul(p, coordinates[j])
        multinomial = factorial(k)
        for count in counts:
            multinomial //= factorial(count)
        rows.append(scale(p, multinomial))
    labels = sorted(set().union(*(set(p) for p in rows)))
    columns = [(label, [p.get(label, 0) for p in rows]) for label in labels]
    chosen = independent_columns(columns, len(basis))
    assert len(chosen) == len(basis)
    minor = [[p.get(label, 0) for label in chosen] for p in rows]
    determinant = bareiss_det(minor)
    assert determinant
    return {"d": d, "k": k, "H_k_dimension": len(basis),
            "parameter_monomials": len(labels), "rank_exact": len(chosen),
            "nonzero_integer_minor": determinant,
            "mixed_outer_coefficient_rank": len(chosen)**2}


def check_prefix_hierarchy_saturation():
    checked = 0
    for n in range(1, 5):
        Q = n*(n+1)//2
        for d in range(2, 129):
            a = (d-1).bit_length()
            m = Q+a-1
            for s in range(1, m+1):
                denominator = 2**s-1
                numerator = d-2**(m-s)
                r = max(0, -(-numerator//denominator))
                if s < Q:
                    assert r == 0
                else:
                    assert 2*r <= d
            checked += 1
    return {"parameter_cases": checked, "N_range": [1, 4],
            "d_range": [2, 128], "all_prefix_inequalities": True,
            "status": "integer audit of saturation theorem, not a circuit construction"}


def check_permanent_walsh_basis(n):
    subsets = [()] + [(i,) for i in range(1, n)]
    subsets += list(combinations(range(1, n), 2))
    pairs = list(combinations(range(n), 2))
    matrix = []
    for S in subsets:
        eps = [-1 if i in S else 1 for i in range(n)]
        matrix.append([1]+[eps[i]*eps[j] for i, j in pairs])
    determinant = bareiss_det(matrix)
    assert abs(determinant) == 2**((n-1)**2)
    a = (n-1).bit_length()
    R = len(subsets)
    threshold = R+a-1
    hessian = (n*n+1)//2
    assert threshold-hessian == a-((n+1)//2)
    for s in range(1, threshold+1):
        denominator = 2**s-1
        numerator = n-2**(threshold-s)
        r = max(0, -(-numerator//denominator))
        assert (s < R and r == 0) or (s >= R and r <= 1)
    return {"n": n, "split_quad_basis_dimension": R,
            "signed_character_basis_determinant": determinant,
            "all_prefix_saturation_budget": threshold,
            "known_hessian_lower_bound": hessian,
            "no_circuit_upper_bound_asserted": True}


if __name__ == "__main__":
    results = {
        "arithmetic": "integer polynomial dictionaries, Fraction elimination, Bareiss determinants",
        "nonlinear_ideal": [check_nonlinear_ideal(i) for i in range(10)],
        "secant_information_completeness": [check_secant_polarization(d, k)
                                            for d, k in [(3, 1), (3, 2), (4, 2)]],
        "prefix_hierarchy_saturation": check_prefix_hierarchy_saturation(),
        "permanent_walsh_basis": [check_permanent_walsh_basis(n)
                                    for n in range(2, 9)],
        "status": "finite checks of stated exact theorems; no asymptotic lower bound"
    }
    print(json.dumps(results, indent=2))
