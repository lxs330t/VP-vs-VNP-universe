#!/usr/bin/env python3
"""Exact integer checks for the color-locality obstruction. No external packages."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import factorial, prod
import json
import random
from pathlib import Path


def compositions(total, n):
    if n == 1:
        yield (total,)
    else:
        for k in range(total + 1):
            for tail in compositions(total - k, n - 1):
                yield (k,) + tail


def add(a, b):
    out = defaultdict(int, a)
    for key, value in b.items():
        out[key] += value
    return {key: value for key, value in out.items() if value}


def scale(a, scalar):
    return {key: scalar * value for key, value in a.items() if scalar * value}


def mul(a, b):
    out = defaultdict(int)
    for ka, va in a.items():
        for kb, vb in b.items():
            out[tuple(x + y for x, y in zip(ka, kb))] += va * vb
    return {key: value for key, value in out.items() if value}


def power(a, k, nvars):
    out = {(0,) * nvars: 1}
    for _ in range(k):
        out = mul(out, a)
    return out


def rank(rows):
    rows = [[Fraction(x) for x in row] for row in rows]
    pivot_row = 0
    if not rows:
        return 0
    for j in range(len(rows[0])):
        pivot = next((i for i in range(pivot_row, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        v = rows[pivot_row][j]
        rows[pivot_row] = [x / v for x in rows[pivot_row]]
        for i in range(len(rows)):
            if i != pivot_row and rows[i][j]:
                v = rows[i][j]
                rows[i] = [x - v * y for x, y in zip(rows[i], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def coherent_kernel_check():
    # Normal-ordered operators sum c_ab y^a partial_y^b, |a|=|b|<=r.
    # All polynomials below use variable order (z_1,...,z_M,q_1,...,q_M).
    M, D, r = 3, 5, 2
    rng = random.Random(260916)
    terms = []
    for k in range(r + 1):
        for a in compositions(k, M):
            for b in compositions(k, M):
                c = rng.randrange(-3, 4)
                if c:
                    terms.append((k, a, b, c))
    left = defaultdict(int)
    for s in compositions(D, M):
        input_coefficient = factorial(D) // prod(factorial(x) for x in s)
        for k, a, b, c in terms:
            if any(x < y for x, y in zip(s, b)):
                continue
            falling = prod(factorial(x) // factorial(x - y) for x, y in zip(s, b))
            zpow = tuple(x - y + t for x, y, t in zip(s, b, a))
            left[zpow + s] += input_coefficient * c * falling
    left = {key: value for key, value in left.items() if value}
    L = {}
    for i in range(M):
        exponent = [0] * (2 * M)
        exponent[i] = exponent[M + i] = 1
        L[tuple(exponent)] = 1
    bpoly = {}
    for k, a, b, c in terms:
        falling_D = factorial(D) // factorial(D - k)
        monomial = {a + b: c * falling_D}
        bpoly = add(bpoly, mul(power(L, r - k, 2 * M), monomial))
    right = mul(power(L, D - r, 2 * M), bpoly)
    assert left == right
    return {"M": M, "D": D, "r": r, "operator_terms": len(terms),
            "coherent_kernel_coefficients": len(left), "factorization_exact": True}


def secant_polarization_check():
    # Binary quadratics have coefficient space dimension3.
    # Secant2 coefficients: (a²+c²,2ab+2cd,b²+d²).
    q2 = [
        {(2, 0, 0, 0): 1, (0, 0, 2, 0): 1},
        {(1, 1, 0, 0): 2, (0, 0, 1, 1): 2},
        {(0, 2, 0, 0): 1, (0, 0, 0, 2): 1},
    ]
    q1 = [
        {(2, 0, 0, 0): 1},
        {(1, 1, 0, 0): 2},
        {(0, 2, 0, 0): 1},
    ]
    def coefficient_span(q):
        coordinate_polynomials = []
        for occupancy in compositions(2, 3):
            item = {(0, 0, 0, 0): 1}
            for poly, exponent in zip(q, occupancy):
                item = mul(item, power(poly, exponent, 4))
            coordinate_polynomials.append(item)
        monomials = set().union(*(set(item) for item in coordinate_polynomials))
        return rank([[item.get(a, 0) for item in coordinate_polynomials] for a in monomials])
    rank1, rank2 = coefficient_span(q1), coefficient_span(q2)
    assert (rank1, rank2) == (5, 6)
    return {"W_dimension": 3, "Sym2W_dimension": 6,
            "one_power_span_rank": rank1, "two_power_span_rank": rank2}


def maximal_degree_check():
    rng = random.Random(261016)
    cases = []
    one, x, y = {(0, 0): 1}, {(1, 0): 1}, {(0, 1): 1}
    def affine_combination(gates):
        coeffs = [rng.choice([-2, -1, 1, 2]) for _ in range(3 + len(gates))]
        out = {}
        for scalar, poly in zip(coeffs, [one, x, y] + gates):
            out = add(out, scale(poly, scalar))
        return out, coeffs
    for m in range(1, 5):
        gates = []
        top = None
        for i in range(m):
            a, ac = affine_combination(gates)
            b, bc = affine_combination(gates)
            gates.append(mul(a, b))
            if i == 0:
                top = mul(add(scale(x, ac[1]), scale(y, ac[2])),
                          add(scale(x, bc[1]), scale(y, bc[2])))
            else:
                top = scale(mul(top, top), ac[-1] * bc[-1])
            actual = {key: value for key, value in gates[-1].items() if sum(key) == 2 ** (i + 1)}
            assert actual == top
        cases.append({"m": m, "degree": 2 ** m,
                      "all_gate_top_components_exact": True})
    return cases


def early_ideal_degree_check():
    # Independent input linear forms make the first-j splitquadratic ideals
    # monomial ideals. Membership is then checked exactly coefficient by coefficient.
    rng = random.Random(16843)
    cases = []
    for m in range(1, 5):
        nvars = 2 * m
        linear = []
        for i in range(nvars):
            exponent = [0] * nvars
            exponent[i] = 1
            linear.append({tuple(exponent): 1})
        gates = []
        for i in range(m):
            a, b = linear[2 * i], linear[2 * i + 1]
            for previous in gates:
                a = add(a, scale(previous, rng.choice([-2, -1, 1, 2])))
                b = add(b, scale(previous, rng.choice([-2, -1, 1, 2])))
            gates.append(mul(a, b))
        output = {}
        for gate in gates:
            output = add(output, scale(gate, rng.choice([-2, -1, 1, 2])))
        checked = 0
        for d in range(2, 2 ** m + 1):
            ceil_log_degree = (d - 1).bit_length()
            j = m - ceil_log_degree + 1
            assert 1 <= j <= m
            component = {key: value for key, value in output.items() if sum(key) == d}
            for monomial in component:
                assert any(monomial[2 * i] and monomial[2 * i + 1] for i in range(j))
            checked += 1
        cases.append({"m": m, "independent_linear_forms": nvars,
                      "degrees_checked": checked, "early_ideal_membership_exact": True})
    return cases


def main():
    result = {"coherent_kernel": coherent_kernel_check(),
              "polarization": secant_polarization_check(),
              "maximal_degree": maximal_degree_check(),
              "early_splitideal": early_ideal_degree_check(),
              "arithmetic": "exact Python integers and Fractions"}
    destination = Path(__file__).resolve().parents[1] / "results" / "constraint_locality.json"
    destination.parent.mkdir(exist_ok=True)
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
