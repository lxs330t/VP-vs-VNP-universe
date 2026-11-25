"""Exact checks for cubic/quartic Macaulay readout examples.

Report: report/VP_VNP_R08.pdf, Sections 4.3 and 4.4 and the appendix
on two degenerate elimination-matrix calibrations. Only Python's standard
library is used; sparse polynomial keys are exponents of (x, t, epsilon),
and all coefficients are rational. These two finite examples audit the
perturbation coefficient and do not prove the general theorem.
Run code/reproduce_all.py to save the JSON result under validation.
"""

if not __debug__:
    raise RuntimeError("Run without -O/-OO; these exact checks require assert.")


from collections import defaultdict
from fractions import Fraction
from itertools import permutations
import json


def monomial(exponents=(0, 0, 0), coefficient=1):
    return {exponents: Fraction(coefficient)} if coefficient else {}


def add(a, b):
    out = defaultdict(Fraction, a)
    for exponent, coefficient in b.items():
        out[exponent] += coefficient
    return {k: v for k, v in out.items() if v}


def multiply(a, b):
    out = defaultdict(Fraction)
    for i, u in a.items():
        for j, v in b.items():
            out[tuple(k + ell for k, ell in zip(i, j))] += u * v
    return {k: v for k, v in out.items() if v}


def determinant(matrix):
    n = len(matrix)
    answer = {}
    for permutation in permutations(range(n)):
        term = monomial()
        for row, column in enumerate(permutation):
            term = multiply(term, matrix[row][column])
            if not term:
                break
        inversions = sum(
            permutation[i] > permutation[j]
            for i in range(n)
            for j in range(i + 1, n)
        )
        sign = -1 if inversions % 2 else 1
        answer = add(answer, {k: sign * v for k, v in term.items()})
    return answer


def macaulay_pencil(readout, readout_degree):
    """Readout is a dictionary: w-degree -> polynomial in x and t.

    F=-w-x^2 has specified degree 2.  Rows/columns are ordered by the
    w-exponent of z^(ell-j) w^j.  Choose the readout row whenever the
    z-exponent permits it, otherwise choose F.
    """
    f = {0: monomial((2, 0, 0), -1), 1: monomial(coefficient=-1)}
    ell = readout_degree + 1
    b = ell + 1
    matrix = [[{} for _ in range(b)] for _ in range(b)]
    for j in range(b):
        if ell - j >= readout_degree:
            polynomial, w_shift = readout, j
        else:
            polynomial, w_shift = f, j - 2
        for w_degree, coefficient in polynomial.items():
            matrix[j][w_shift + w_degree] = coefficient
        matrix[j][j] = add(matrix[j][j], monomial((0, 0, 1)))
    return matrix


def lowest_epsilon_coefficient(polynomial):
    k = min(exponent[2] for exponent in polynomial)
    coefficient = {
        (i, j): value
        for (i, j, eps_degree), value in polynomial.items()
        if eps_degree == k
    }
    return k, coefficient


def vanishes_at_t_equals_x6(coefficient):
    image = defaultdict(Fraction)
    for (x_degree, t_degree), value in coefficient.items():
        image[x_degree + 6 * t_degree] += value
    return all(value == 0 for value in image.values())


def main():
    neg_t = monomial((0, 1, 0), -1)
    cubic = {
        0: neg_t,
        2: monomial((2, 0, 0), Fraction(3, 2)),
        3: monomial(coefficient=Fraction(1, 2)),
    }
    quartic = {0: neg_t, 3: monomial(coefficient=-1)}
    expected_cubic = {
        (0, 0, 5): Fraction(1),
        (0, 1, 4): Fraction(-2),
        (0, 2, 3): Fraction(1),
        (4, 0, 3): Fraction(3),
        (2, 0, 2): Fraction(3),
        (4, 1, 2): Fraction(-3),
        (0, 0, 1): Fraction(1, 2),
        (2, 1, 1): Fraction(-3),
        (8, 0, 1): Fraction(9, 4),
        (6, 0, 0): Fraction(1, 2),
        (0, 1, 0): Fraction(-1, 2),
    }
    expected_quartic = {
        (0, 0, 6): Fraction(1),
        (0, 1, 5): Fraction(-2),
        (0, 2, 4): Fraction(1),
        (2, 0, 3): Fraction(-3),
        (2, 1, 2): Fraction(3),
        (0, 0, 2): Fraction(-1),
        (0, 1, 1): Fraction(1),
        (6, 0, 1): Fraction(-1),
    }
    checks = []
    for degree, readout, expected in [
        (3, cubic, expected_cubic),
        (4, quartic, expected_quartic),
    ]:
        matrix = macaulay_pencil(readout, degree)
        polynomial = determinant(matrix)
        assert polynomial == expected, (degree, polynomial)
        b = len(matrix)
        assert polynomial.get((0, 0, b)) == 1
        k, coefficient = lowest_epsilon_coefficient(polynomial)
        assert vanishes_at_t_equals_x6(coefficient)
        if degree == 3:
            assert k == 0
            assert coefficient == {(6, 0): Fraction(1, 2), (0, 1): Fraction(-1, 2)}
        else:
            assert k == 1
            assert coefficient == {(0, 1): Fraction(1), (6, 0): Fraction(-1)}
        checks.append({
            "specified_readout_degree": degree,
            "matrix_dimension": b,
            "epsilon_leading_coefficient": 1,
            "lowest_nonzero_epsilon_degree": k,
            "lowest_coefficient": [
                {"x_degree": i, "t_degree": j, "coefficient": str(value)}
                for (i, j), value in sorted(coefficient.items())
            ],
            "vanishes_at_t_equals_x6": True,
        })
    print(json.dumps({"status": "passed", "checks": checks}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
