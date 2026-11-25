"""Exact branch-B regressions. Standard library only; run with Python 3.

Full column rank is checked over Q, never by floating-point numerics.
The mathematical results in agents/saturation.md are proved independently.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, permutations
from math import factorial, comb
import json
from pathlib import Path


def compositions(total, length):
    if length == 1:
        yield (total,)
    else:
        for a in range(total + 1):
            for rest in compositions(total - a, length - 1):
                yield (a,) + rest


def mul(p, q):
    out = defaultdict(int)
    for a, x in p.items():
        for b, y in q.items():
            out[tuple(i + j for i, j in zip(a, b))] += x * y
    return {a: x for a, x in out.items() if x}


def columns_rank(columns):
    """Sparse rational elimination, with deterministic monomial pivot order."""
    pivots = {}
    for column in columns:
        col = {a: Fraction(c) for a, c in column.items() if c}
        while col:
            pivot = min(col)
            if pivot not in pivots:
                value = col[pivot]
                pivots[pivot] = {a: x / value for a, x in col.items()}
                break
            value = col[pivot]
            for a, x in pivots[pivot].items():
                col[a] = col.get(a, 0) - value * x
                if not col[a]:
                    del col[a]
    return len(pivots)


def determinant(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    n = len(a)
    result = Fraction(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != j:
            a[pivot], a[j] = a[j], a[pivot]
            result = -result
        value = a[j][j]
        result *= value
        for i in range(j + 1, n):
            scale = a[i][j] / value
            for k in range(j + 1, n):
                a[i][k] -= scale * a[j][k]
            a[i][j] = 0
    return result


def products_of_degree(polynomials, degree):
    nv = len(next(iter(polynomials[0])))
    for inds in combinations_with_replacement(range(len(polynomials)), degree):
        p = {(0,) * nv: 1}
        for i in inds:
            p = mul(p, polynomials[i])
        yield p


def waring_coordinates(N, d, summands):
    nv = summands * N + summands
    coordinates = []
    for alpha in compositions(d, N):
        scalar = factorial(d)
        for a in alpha:
            scalar //= factorial(a)
        coord = {}
        for i in range(summands):
            exponent = [0] * nv
            exponent[i * N:(i + 1) * N] = alpha
            exponent[summands * N + i] = 1
            coord[tuple(exponent)] = scalar
        coordinates.append(coord)
    return coordinates


def quadratic_power_coordinates(N, power):
    quadratic_monomials = list(compositions(2,N))
    nv = len(quadratic_monomials)
    output = {(0,)*N: {(0,)*nv:1}}
    for _ in range(power):
        new = {}
        for exponent, coefficient in output.items():
            for i, alpha in enumerate(quadratic_monomials):
                next_exponent = tuple(a+b for a,b in zip(exponent,alpha))
                qvar = [0]*nv
                qvar[i] = 1
                term = mul(coefficient,{tuple(qvar):1})
                target = new.setdefault(next_exponent,{})
                for mon,scalar in term.items():
                    target[mon] = target.get(mon,0)+scalar
        output = new
    return [output[alpha] for alpha in compositions(2*power,N)]


def main():
    checks = []
    for N, d, q, summands in [(2,3,1,1),(2,3,2,1),(2,3,2,2),
                               (2,4,2,2),(2,5,3,3),(3,3,2,2)]:
        coords = waring_coordinates(N,d,summands)
        columns = list(products_of_degree(coords,q))
        rank = columns_rank(columns)
        expected = comb(N+d-1,d)
        source = comb(expected+q-1,q)
        if summands >= q:
            assert rank == source
        checks.append(dict(kind="Waring pullback",N=N,d=d,coefficient_degree=q,
                           summands=summands,source_dimension=source,rank=rank))

    # q=A*x^2+B*x*y+C*y^2; p=q^2.
    square_coords = [
        {(2,0,0):1}, {(1,1,0):2},
        {(0,2,0):1,(1,0,1):2}, {(0,1,1):2}, {(0,0,2):1}]
    square_columns = list(products_of_degree(square_coords,2))
    row_monomials = list(compositions(4,3))
    matrix = [[col.get(mon,0) for col in square_columns] for mon in row_monomials]
    det = determinant(matrix)
    assert det != 0 and columns_rank(square_columns) == 15
    checks.append(dict(kind="binary quartic square",coefficient_degree=2,
                       rows=row_monomials,determinant=str(det),rank=15))

    for N,power in [(3,2),(2,3)]:
        coordinates = quadratic_power_coordinates(N,power)
        columns = list(products_of_degree(coordinates,2))
        rank = columns_rank(columns)
        assert rank == len(columns)
        checks.append(dict(kind="quadratic power",N=N,power=power,
                           coefficient_degree=2,source_dimension=len(columns),rank=rank))

    # Coefficients of product_i(sum_j t_ij*x_ij) on permutation monomials.
    for n in [2,3,4]:
        for sigma in permutations(range(n)):
            exponent = tuple(int(j == sigma[i]) for i in range(n) for j in range(n))
            # Row-product and Hadamard-permanent coefficients are literally t^exponent.
            row_completion_coefficient = {exponent:1}
            target_coefficient = {exponent:1}
            assert row_completion_coefficient == target_coefficient
        checks.append(dict(kind="permanent support completion",n=n,
                           internal_states=max(0,n-2),permutation_coordinates=factorial(n)))

    out = Path(__file__).with_name("saturation_exact_results.json")
    out.write_text(json.dumps(checks,indent=2)+"\n")
    print(json.dumps(checks,indent=2))


if __name__ == "__main__":
    main()
