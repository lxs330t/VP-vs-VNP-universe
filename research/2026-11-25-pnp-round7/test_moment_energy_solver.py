"""Finite exact checks for the actual-energy Gram transfer. No asymptotic claim."""
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
import json
import random
from moment_energy_solver import (
    EnergyMoments, encode, evaluate, find_witness, gauss_sum,
    monomial_masks, polynomial_value, solve_energy,
)


def brute(qs, n):
    return Counter(sum(evaluate(q, x, n) for q in qs) for x in range(1 << n))


def kraw(m, j, h):
    return sum((-1) ** r * comb(h, r) * comb(m - h, j - r)
               for r in range(max(0, j - (m - h)), min(j, h) + 1))


def cheb(k, x):
    if k == 0:
        return Fraction(1)
    previous, current = Fraction(1), x
    for _ in range(1, k):
        previous, current = current, 2 * x * current - previous
    return current


def main():
    rng = random.Random(2026112509)
    random_cases = level_checks = moment_checks = christoffel_checks = witnesses = 0
    for case in range(100):
        n = rng.randrange(0, 6)
        m = rng.randrange(0, 8)
        size = len(monomial_masks(n))
        qs = tuple(rng.getrandbits(size) for _ in range(m))
        distribution = brute(qs, n)
        expected = {e: Fraction(c, 1 << n) for e, c in distribution.items()}
        oracle = EnergyMoments(qs, n)
        mu = oracle.moments(2 * (m + 1))
        for j, value in enumerate(mu):
            assert value == sum(p * e ** j for e, p in expected.items())
            moment_checks += 1
        for j, value in enumerate(oracle.levels):
            assert value == sum(p * kraw(m, j, e) for e, p in expected.items())
            level_checks += 1
        answer = solve_energy(qs, n)
        assert answer.support == tuple(sorted(distribution))
        assert dict(zip(answer.support, answer.probabilities)) == expected
        assert answer.support_size == len(distribution)
        assert answer.count == distribution.get(0, 0)
        assert bool(answer.annihilator[0] == 0) == bool(answer.count)
        assert answer.gauss_calls == sum(comb(m, j) for j in range(min(2 * len(distribution), m) + 1))
        assert all(polynomial_value(answer.annihilator, e) == 0 for e in distribution)
        previous = Fraction(1)
        for k in range(m + 2):
            value, coeff = oracle.christoffel(k)
            direct = sum(p * polynomial_value(coeff, e) ** 2 for e, p in expected.items())
            assert value == direct and coeff[0] == 1
            assert expected.get(0, 0) <= value <= previous
            previous = value
            if k >= len(distribution):
                assert value == expected.get(0, 0)
            christoffel_checks += 1
        if case < 25:
            witness = find_witness(qs, n)
            assert (witness is not None) == bool(distribution.get(0, 0))
            if witness is not None:
                assert all(evaluate(q, witness, n) == 0 for q in qs)
            witnesses += 1
        random_cases += 1

    binomial_checks = 0
    for m in range(1, 10):
        qs = tuple(encode(m, [(i,)]) for i in range(m))
        oracle = EnergyMoments(qs, m)
        for k in range(m + 1):
            value, _ = oracle.christoffel(k)
            assert value == Fraction(1, sum(comb(m, j) for j in range(k + 1)))
            binomial_checks += 1

    parity_checks = 0
    for m in range(3, 9):
        even = tuple(encode(m, [(i,), ((i + 1) % m,)]) for i in range(m))
        odd = (even[0] ^ 1,) + even[1:]
        ep, op = EnergyMoments(even, m), EnergyMoments(odd, m)
        assert ep.moments(m - 1) == op.moments(m - 1)
        ep.ensure_levels(m); op.ensure_levels(m)
        assert ep.levels[:-1] == op.levels[:-1] == [Fraction(1)] + [Fraction(0)] * (m - 1)
        assert ep.levels[-1] == 1 and op.levels[-1] == -1
        for k in range((m - 1) // 2 + 1):
            assert ep.christoffel(k)[0] == op.christoffel(k)[0]
            parity_checks += 1
        assert solve_energy(even, m).count == 2
        assert solve_energy(odd, m).count == 0

    chebyshev_checks = 0
    for m, gap, alpha in [(6, 1, Fraction(1, 8)), (10, 5, Fraction(1, 4)),
                          (12, 4, Fraction(1, 32)), (20, 19, Fraction(1, 2))]:
        c = Fraction(m + gap, m - gap)
        k = 0
        while cheb(k, c) ** 2 < 4 / alpha:
            k += 1
        denominator = cheb(k, c)
        for h in range(gap, m + 1):
            p = cheb(k, Fraction(m + gap - 2 * h, m - gap)) / denominator
            assert p ** 2 <= 1 / denominator ** 2 <= alpha / 4
            chebyshev_checks += 1
        assert cheb(k, c) / denominator == 1

    base = [encode(6, [(0, 1)]), encode(6, [(2, 3)]), encode(6, [(4, 5)])]
    qs = []
    for mask in range(1, 8):
        q = 0
        for i in range(3):
            if mask & (1 << i):
                q ^= base[i]
        qs.append(q)
    example = solve_energy(qs, 6)
    assert example.support == (0, 4) and example.count == 27
    assert example.max_constraint_order == 4 and example.gauss_calls == 99

    # A family left at nonlinear dimension 2*r by Round 6's affine/radical
    # preprocessing, but refuted by a constant actual energy and order-2 Gram.
    blocks = 8
    n_const = 3 * blocks
    constant_qs = []
    for b in range(blocks):
        x, y, z = 3*b, 3*b+1, 3*b+2
        q1 = encode(n_const, [(), (x, y)])
        q2 = encode(n_const, [(), (x, z), (y, z)])
        constant_qs.extend([q1, q2, q1 ^ q2])
    constant_result = solve_energy(constant_qs, n_const)
    assert constant_result.support == (2 * blocks,) and constant_result.count == 0
    assert constant_result.support_size == 1 and constant_result.max_constraint_order == 2
    assert constant_result.gauss_calls == 1 + 3*blocks + comb(3*blocks, 2)

    report = {
        'seed': 2026112509,
        'random_quadratic_systems': random_cases,
        'exact_power_moments': moment_checks,
        'krawtchouk_level_identities': level_checks,
        'christoffel_minimum_and_atom_bounds': christoffel_checks,
        'witness_self_reductions': witnesses,
        'binomial_christoffel_checks': binomial_checks,
        'parity_gram_indistinguishability_checks': parity_checks,
        'chebyshev_grid_checks': chebyshev_checks,
        'two_energy_example': {'n': 6, 'm': 7, 'support': list(example.support),
                               'count': example.count, 'gauss_calls': example.gauss_calls,
                               'max_constraint_order': example.max_constraint_order},
        'constant_energy_contradiction_family': {'blocks': blocks, 'n': n_const, 'm': 3*blocks,
            'support': list(constant_result.support), 'count': constant_result.count,
            'max_constraint_order': constant_result.max_constraint_order,
            'gauss_calls': constant_result.gauss_calls,
            'round6_residual_quadratic_dimension_by_proof': 2*blocks},
        'status': 'PASS',
        'scope': 'Finite exact checks of actual energy moments; not a general complexity separation.'
    }
    Path(__file__).with_name('moment_energy_results.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
