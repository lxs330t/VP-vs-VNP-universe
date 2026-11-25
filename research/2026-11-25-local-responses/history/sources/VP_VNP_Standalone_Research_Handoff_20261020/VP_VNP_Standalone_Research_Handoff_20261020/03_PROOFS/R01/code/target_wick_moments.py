"""Exact integer checks of permanent/determinant Gaussian Wick moments.

No stochastic sampling and no external packages.  Complex Gaussian convention:
E[z**a conjugate(z)**b] = delta(a,b) a!.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import permutations
from math import factorial, prod
import json
from pathlib import Path


def parity(sigma):
    return (-1) ** sum(sigma[i] > sigma[j]
                       for i in range(len(sigma)) for j in range(i + 1, len(sigma)))


def polynomial(n, signed=False):
    result = {}
    for sigma in permutations(range(n)):
        alpha = [0] * (n * n)
        for i, j in enumerate(sigma):
            alpha[i * n + j] = 1
        result[tuple(alpha)] = parity(sigma) if signed else 1
    return result


def multiply(p, q):
    result = defaultdict(int)
    for a, c in p.items():
        for b, e in q.items():
            result[tuple(x + y for x, y in zip(a, b))] += c * e
    return {a: c for a, c in result.items() if c}


def power(p, k):
    q = {(0,) * len(next(iter(p))): 1}
    for _ in range(k):
        q = multiply(q, p)
    return q


def fischer_norm_sq(p):
    return sum(c * c * prod(factorial(i) for i in a) for a, c in p.items())


def moment_record(n, k):
    p = power(polynomial(n), k)
    q = power(polynomial(n, signed=True), k)
    per_value = fischer_norm_sq(p)
    det_value = fischer_norm_sq(q)
    det_formula = prod(i + j - 1 for i in range(1, n + 1)
                       for j in range(1, k + 1))
    assert det_value == det_formula
    gap_terms = {}
    for a in p.keys() | q.keys():
        c, e = p.get(a, 0), q.get(a, 0)
        assert c >= abs(e)
        # N_+ = (c+e)/2, N_- = (c-e)/2 are nonnegative integers.
        assert (c + e) % 2 == 0 and (c - e) % 2 == 0
        delta = (c * c - e * e) * prod(factorial(i) for i in a)
        if delta:
            gap_terms[','.join(map(str, a))] = delta
    assert sum(gap_terms.values()) == per_value - det_value
    return dict(n=n, D=k, permanent_moment=per_value,
                determinant_moment=det_value, gap=per_value - det_value,
                permanent_top_weight=str(Fraction(per_value, factorial(n * k))),
                determinant_top_weight=str(Fraction(det_value, factorial(n * k))),
                number_of_gap_monomials=len(gap_terms), gap_terms=gap_terms)


def main():
    records = [moment_record(n, k) for n, k in
               [(2, 1), (2, 2), (2, 3), (2, 4),
                (3, 1), (3, 2), (3, 3), (3, 4), (4, 3)]]
    cubed_per3 = power(polynomial(3), 3)
    cubed_det3 = power(polynomial(3, signed=True), 3)
    assert cubed_per3[(1,) * 9] == 12
    assert cubed_det3.get((1,) * 9, 0) == 0
    assert records[6]['gap_terms'] == {','.join(['1'] * 9): 144}
    # Invertible GL_9 substitution: replace each diagonal entry by its row sum.
    # Each row-variable block has determinant one.
    linear_forms = []
    for i in range(3):
        row = []
        for j in range(3):
            form = {}
            for k in (range(3) if i == j else [j]):
                alpha = [0] * 9
                alpha[3 * i + k] = 1
                form[tuple(alpha)] = 1
            row.append(form)
        linear_forms.append(row)
    substituted_det = defaultdict(int)
    for sigma in permutations(range(3)):
        term = {(0,) * 9: parity(sigma)}
        for i in range(3):
            term = multiply(term, linear_forms[i][sigma[i]])
        for alpha, coeff in term.items():
            substituted_det[alpha] += coeff
    substituted_det = {a: c for a, c in substituted_det.items() if c}
    substituted_coefficient = power(substituted_det, 3).get((1,) * 9, 0)
    assert substituted_coefficient == 120
    output = dict(convention='independent standard complex Gaussians, E|z|^2=1',
                  exact_integer_checks=True, records=records,
                  per3_cube_all_ones_coefficient=12,
                  det3_cube_all_ones_coefficient=0,
                  invertible_row_sum_substitution_det3_cube_coefficient=120)
    path = Path(__file__).with_name('target_wick_moments.json')
    path.write_text(json.dumps(output, indent=2))
    for r in records:
        print({key: value for key, value in r.items() if key != 'gap_terms'})
    print('Exact checks passed; output:', path)


if __name__ == '__main__':
    main()
