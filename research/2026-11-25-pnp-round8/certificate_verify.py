"""Finite exact controls for the Round 8 certificate note."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from random import Random
import json

from certificate_solver import (
    ActualCorrelation, character, coupled_chain_map, dictionary_christoffel,
    encode_polynomial, evaluate, minimal_support_polynomial,
    punctured_quadratic_map, squared_norm, target_value, verify_unsat_certificate,
)
from moment_energy_solver import polynomial_value, rref


def output_counts(qs, n):
    return Counter(sum(evaluate(q, x, n) << i for i, q in enumerate(qs))
                   for x in range(1 << n))


def check_dictionary(qs, n, counts, masks):
    value, p, gram = dictionary_christoffel(qs, n, masks)
    direct = sum(F(count, 1 << n) * target_value(p, y) ** 2
                 for y, count in counts.items())
    assert target_value(p) == 1 and direct == value
    assert value >= F(counts[0], 1 << n)
    assert verify_unsat_certificate(qs, n, p) == (value == 0)
    if verify_unsat_certificate(qs, n, p, approximate=True):
        assert counts[0] == 0
    return value, p, gram


def main():
    rng = Random(2026112517)
    counts = {'random_systems': 0, 'dictionary_minima': 0,
              'punctured_correlations': 0, 'punctured_exact_formula_checks': 0,
              'punctured_source_identities': 0, 'chain_image_and_minmass_checks': 0,
              'chain_dictionary_bounds': 0, 'support_polynomial_checks': 0}
    for _ in range(70):
        n, m = rng.randrange(6), rng.randrange(6)
        bits = 1 + n + n * (n - 1) // 2
        qs = tuple(rng.getrandbits(bits) for _ in range(m))
        actual = output_counts(qs, n)
        masks = rng.sample(range(1 << m), rng.randrange(1, (1 << m) + 1))
        check_dictionary(qs, n, actual, masks)
        counts['random_systems'] += 1
        counts['dictionary_minima'] += 1
        support = {y.bit_count() for y in actual}
        g = minimal_support_polynomial(support)
        assert len(g) == len(support) + 1 and g[-1] == 1
        assert {e for e in range(m + 1) if polynomial_value(g, e) == 0} == support
        assert (g[0] == 0) == (actual[0] > 0)
        counts['support_polynomial_checks'] += 1

    for m in range(2, 7):
        qs, n = punctured_quadratic_map(m)
        actual = output_counts(qs, n)
        D, a = 1 << m, 1 << (m - 1)
        assert set(actual) == set(range(1, D))
        assert actual[a] == 1 << (m - 1)
        assert all(actual[y] == 1 << (m - 2) for y in range(1, D) if y != a)
        oracle = ActualCorrelation(qs, n)
        for s in range(D):
            expected = F(1) if s == 0 else F(-2 if s & a else 0, D)
            assert oracle(s) == expected
            counts['punctured_correlations'] += 1
        # The F2 identity 1=Q_m+sum y_i Q_i holds coefficientwise.
        identity = qs[-1]
        for i in range(m - 1):
            identity ^= encode_polynomial(n, [(i, m - 1 + i)])
        assert identity == 1
        counts['punctured_source_identities'] += 1
        for size in sorted(set([1, 2, D // 2, D - 2, D - 1, D])):
            masks = rng.sample(range(D), size)
            value, p, gram = check_dictionary(qs, n, actual, masks)
            k0 = sum(not (s & a) for s in masks)
            k1 = size - k0
            expected = F(D * D - 4 * k0 * k1, D * (size * D + 4 * k0 * k1))
            assert value == expected
            assert value >= F(1, size) - F(1, D)
            assert len(rref(gram)[1]) == min(size, D - 1)
            if value == 0:
                assert size == D and len(p) == D
            counts['dictionary_minima'] += 1
            counts['punctured_exact_formula_checks'] += 1

    for t in range(1, 5):
        qs, n, hole = coupled_chain_map(t, shift_hole=False)
        actual = output_counts(qs, n)
        D = 1 << (t + 1)
        assert set(actual) == set(range(D)) - {hole}
        assert min(actual.values()) == 1 << t
        shifted, _, _ = coupled_chain_map(t)
        shifted_counts = output_counts(shifted, n)
        assert set(shifted_counts) == set(range(1, D))
        assert min(shifted_counts.values()) == 1 << t
        counts['chain_image_and_minmass_checks'] += 1
        for size in sorted(set([1, 2, D // 2, D - 2, D - 1, D])):
            masks = rng.sample(range(D), size)
            value, p, gram = check_dictionary(shifted, n, shifted_counts, masks)
            lower = F(1, 1 << (2*t)) * (F(D, size) - 1)
            assert value >= lower
            if size < D:
                assert len(rref(gram)[1]) == size and value > 0
            else:
                assert value == 0 and len(p) == D
            if size <= D - 2:
                assert value >= F(1, 1 << n)
            counts['dictionary_minima'] += 1
            counts['chain_dictionary_bounds'] += 1

    report = {
        'seed': 2026112517,
        **counts,
        'status': 'PASS',
        'scope': 'Finite exact controls of proved restricted-certificate bounds; no unrestricted complexity lower bound.',
    }
    Path(__file__).with_name('certificate_results.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
