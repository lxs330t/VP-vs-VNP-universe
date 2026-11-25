"""Finite exact checks of adaptive actual-correlation algebra and witness lifts."""

from collections import Counter
from dataclasses import asdict
from fractions import Fraction
import json
from pathlib import Path
import random

from actual_gram_solver import (
    BasisBudgetExceeded, build_algebra, encode_polynomial, evaluate, solve,
)


def matrix_product(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), Fraction(0))
                       for j in range(len(b[0]))) for i in range(len(a)))


def transpose(a):
    return tuple(zip(*a))


def check_case(qs, n):
    m = len(qs)
    counts = Counter(sum(evaluate(q, x, n) << i for i, q in enumerate(qs))
                     for x in range(1 << n))
    algebra = build_algebra(qs, n)
    assert algebra.support_size == len(counts)
    r = algebra.support_size
    identity = tuple(tuple(Fraction(int(i == j)) for j in range(r))
                     for i in range(r))
    for i, xi in enumerate(algebra.multiplication):
        assert matrix_product(xi, xi) == identity
        assert matrix_product(transpose(xi), algebra.gram) == matrix_product(algebra.gram, xi)
        for xj in algebra.multiplication[:i]:
            assert matrix_product(xi, xj) == matrix_product(xj, xi)
    for target in range(1 << m):
        assert algebra.count(target) == counts[target]
    return algebra, counts


def main():
    rng = random.Random(2026112509)
    cases = [([], 0), ([0], 0), ([1], 0), ([], 4), ([0, 0], 3),
             ([encode_polynomial(2, [(0, 1)])], 2),
             ([encode_polynomial(2, [(0,)]), encode_polynomial(2, [(0,)])], 2)]
    for n in range(1, 6):
        monomials = [()] + [(i,) for i in range(n)] + [(i, j) for i in range(n) for j in range(i+1, n)]
        for _ in range(8):
            m = rng.randrange(1, 5)
            qs = [encode_polynomial(n, [mon for mon in monomials if rng.randrange(2)])
                  for _ in range(m)]
            cases.append((qs, n))
    targets = witness_checks = algebra_checks = 0
    for case_id, (qs, n) in enumerate(cases):
        algebra, counts = check_case(qs, n)
        algebra_checks += 1
        targets += 1 << len(qs)
        if case_id % 2 == 0:
            target = rng.randrange(1 << len(qs))
            result = solve(qs, n, target=target)
            assert result.count == counts[target]
            assert (result.witness is not None) == bool(result.count)
            if result.witness is not None:
                assert sum(evaluate(q, result.witness, n) << i for i, q in enumerate(qs)) == target
            witness_checks += 1

    # Long raw correlation collapses to an existing character: Y_1*Y_2=1.
    q = encode_polynomial(4, [(0, 1), (2, 3)])
    duplicate = build_algebra([q] * 12, 4)
    assert duplicate.support_size == 2
    assert duplicate.count(0) == 10
    assert duplicate.count((1 << 12) - 1) == 6

    # Many essential input variables, with only two reachable syndromes.
    n = 40
    q = encode_polynomial(n, [(i, i+1) for i in range(0, n, 2)])
    dense = build_algebra([q] * 20, n, max_basis=2)
    assert dense.support_size == 2
    assert dense.count(0) == (1 << 39) + (1 << 19)

    # A cutoff must report an unfinished computation, never a false NO answer.
    cutoff_rejected = False
    try:
        build_algebra([encode_polynomial(3, [(i,)]) for i in range(3)], 3, max_basis=2)
    except BasisBudgetExceeded:
        cutoff_rejected = True
    assert cutoff_rejected

    report = {
        'seed': 2026112509,
        'exact_algebra_cases': algebra_checks,
        'target_fiber_counts_compared': targets,
        'witness_self_reductions': witness_checks,
        'involutions_metric_selfadjointness_and_commutation': 'checked in every finite algebra',
        'duplicate_constraint_support_size': duplicate.support_size,
        'forty_input_variable_two_syndrome_count': dense.count(0),
        'basis_budget_raises_without_unsat_claim': cutoff_rejected,
        'status': 'PASS',
        'scope': 'Finite exact checks; asymptotic claims are proved in the research note.',
    }
    Path(__file__).with_name('actual_gram_results.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
