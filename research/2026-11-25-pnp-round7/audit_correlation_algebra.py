"""Independent finite checks for the Round 7 structural audit.

The algebra checks use arbitrary finite output distributions, rather than the
quadratic Gauss backend.  The affine-group checks enumerate whole small groups.
All arithmetic is exact.  These checks supplement the proofs in the audit note.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import json
import random


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def matvec(a, b):
    return [dot(row, b) for row in a]


def multiply(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(col) for col in zip(*a)]


def linear_solve(a, b):
    n = len(a)
    rows = [[F(x) for x in row] + [F(rhs)] for row, rhs in zip(a, b)]
    for col in range(n):
        pivot = next(i for i in range(col, n) if rows[i][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        scale = rows[col][col]
        rows[col] = [x / scale for x in rows[col]]
        for i in range(n):
            if i != col and rows[i][col]:
                factor = rows[i][col]
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[col])]
    return [row[-1] for row in rows]


def rank(matrix):
    if not matrix or not matrix[0]:
        return 0
    rows = [[F(x) for x in row] for row in matrix]
    pivot_row = 0
    for col in range(len(rows[0])):
        chosen = next((i for i in range(pivot_row, len(rows)) if rows[i][col]), None)
        if chosen is None:
            continue
        rows[pivot_row], rows[chosen] = rows[chosen], rows[pivot_row]
        scale = rows[pivot_row][col]
        rows[pivot_row] = [x / scale for x in rows[pivot_row]]
        for i in range(pivot_row + 1, len(rows)):
            factor = rows[i][col]
            if factor:
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def character(mask, point):
    return -1 if (mask & point).bit_count() & 1 else 1


def check_algebra(outputs, m):
    counts = Counter(outputs)
    total = len(outputs)
    moments = {
        mask: F(sum(weight * character(mask, y) for y, weight in counts.items()), total)
        for mask in range(1 << m)
    }
    basis = [0]
    cursor = 0
    while cursor < len(basis):
        for i in range(m):
            candidate = basis[cursor] ^ (1 << i)
            gram = [[moments[a ^ b] for b in basis] for a in basis]
            cross = [moments[a ^ candidate] for a in basis]
            residual = 1 - dot(cross, linear_solve(gram, cross))
            assert residual >= 0
            if residual:
                basis.append(candidate)
        cursor += 1
    assert len(basis) == len(counts)
    r = len(basis)
    gram = [[moments[a ^ b] for b in basis] for a in basis]
    xs = []
    for i in range(m):
        columns = [linear_solve(gram, [moments[a ^ b ^ (1 << i)] for a in basis])
                   for b in basis]
        xs.append(transpose(columns))
    identity = [[F(int(i == j)) for j in range(r)] for i in range(r)]
    for i, xi in enumerate(xs):
        assert multiply(xi, xi) == identity
        assert multiply(transpose(xi), gram) == multiply(gram, xi)
        for xj in xs[:i]:
            assert multiply(xi, xj) == multiply(xj, xi)
    for target in range(1 << m):
        v = [F(int(i == 0)) for i in range(r)]
        for i, xi in enumerate(xs):
            sign = character(1 << i, target)
            v = [(a + sign * b) / 2 for a, b in zip(v, matvec(xi, v))]
        assert dot(v, matvec(gram, v)) == F(counts[target], total)
    cutoff = r.bit_length() - 1
    low_degree_masks = [mask for mask in range(1 << m) if mask.bit_count() <= cutoff]
    evaluation = [[character(mask, y) for mask in low_degree_masks] for y in counts]
    assert rank(evaluation) == r
    return (1 << m), r


def binary_rank(columns):
    pivots = {}
    for value in columns:
        while value:
            pivot = value.bit_length() - 1
            if pivot in pivots:
                value ^= pivots[pivot]
            else:
                pivots[pivot] = value
                break
    return len(pivots)


def linear_image(columns, x):
    value = 0
    for i, column in enumerate(columns):
        if (x >> i) & 1:
            value ^= column
    return value


def check_twirl(n, f, g):
    size = 1 << n
    mean_f, mean_g = F(sum(f), size), F(sum(g), size)
    var_f = F(sum(x * x for x in f), size) - mean_f ** 2
    var_g = F(sum(x * x for x in g), size) - mean_g ** 2
    inner_products = []
    energies = [0] * (n + 1)
    count = 0
    for columns in product(range(size), repeat=n):
        if binary_rank(columns) != n:
            continue
        for shift in range(size):
            transformed = [f[linear_image(columns, x) ^ shift] for x in range(size)]
            inner_products.append(sum(g[x] * transformed[x] for x in range(size)))
            for mask in range(size):
                coefficient_numerator = sum(character(mask, x) * transformed[x]
                                            for x in range(size))
                energies[mask.bit_count()] += coefficient_numerator ** 2
            count += 1
    observed_mean = F(sum(inner_products), count * size)
    observed_variance = F(sum(x * x for x in inner_products), count * size * size) - observed_mean ** 2
    assert observed_mean == mean_f * mean_g
    assert observed_variance == var_f * var_g / (size - 1)
    assert F(energies[0], count * size * size) == mean_f ** 2
    for degree in range(1, n + 1):
        assert F(energies[degree], count * size * size) == F(comb(n, degree), size - 1) * var_f
    return count


def main():
    rng = random.Random(2026112517)
    cases = [([0], 0), ([0] * 16, 4), (list(range(16)), 4),
             ([0, 0, 0, 1, 2, 3, 4, 5], 3), ([0, 3, 5, 6], 3)]
    for _ in range(35):
        n, m = rng.randrange(0, 5), rng.randrange(0, 5)
        cases.append(([rng.randrange(1 << m) for _ in range(1 << n)], m))
    fiber_checks = 0
    max_support = 0
    for outputs, m in cases:
        fibers, support = check_algebra(outputs, m)
        fiber_checks += fibers
        max_support = max(max_support, support)
    group_sizes = {}
    for n in range(1, 4):
        f = [rng.randrange(-3, 4) for _ in range(1 << n)]
        g = [rng.randrange(-3, 4) for _ in range(1 << n)]
        group_sizes[str(n)] = check_twirl(n, f, g)
    report = {
        "status": "PASS",
        "seed": 2026112517,
        "arbitrary_distribution_algebra_cases": len(cases),
        "exact_fiber_probabilities_checked": fiber_checks,
        "largest_support": max_support,
        "log_support_degree_bound_checked_in_every_case": True,
        "exact_full_affine_groups_checked": group_sizes,
        "affine_twirl_mean_variance_and_degree_energy": "PASS",
        "scope": "Finite exact sanity checks; general claims have proofs in INDEPENDENT_AUDIT.md."
    }
    Path(__file__).with_name("audit_correlation_algebra_results.json").write_text(
        json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
