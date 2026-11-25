"""Reproducible exact tests of the explicitly supplied orbit quotient.

The test enumerates small inputs; the solver itself performs polynomial-time
linear algebra and optional coefficient-identity checking, not enumeration.
"""
from collections import Counter
from pathlib import Path
from random import Random
import json

from quadratic_fourier_solver import evaluate, restrict
from orbit_quotient import canonical_equations, solve_orbit_system


def matrix_value(rows, x):
    return sum(((row & x).bit_count() & 1) << j for j, row in enumerate(rows))


def assert_raises(call):
    try:
        call()
    except ValueError:
        return
    raise AssertionError("expected ValueError")


def main():
    rng = Random(20261125)
    orbit_cases = affine_cases = rejected_certificates = 0
    named = [
        ([], 0, 0, True),
        ([0], 0, 1, False),
        ([], 3, 0, True),
        ([0, 0], 2, 0, True),
        ([0, 0], 2, 2, False),
        ([1, 1], 1, 1, False),
        ([3, 6], 3, 3, True),
    ]
    for rows, n, b, expected in named:
        result = solve_orbit_system(rows, n, b)
        assert result.feasible == expected
        if expected:
            assert result.witness is not None
            assert matrix_value(rows, result.syndrome) == b

    for n in range(1, 5):
        for _ in range(20):
            m = rng.randrange(1, 5)
            rows = [rng.randrange(1 << n) for _ in range(m)]
            target = rng.randrange(1 << m)
            hist = Counter()
            for x in range(1 << n):
                for y in range(1 << n):
                    s = x & y
                    hist[s] += 1
                    for i in range(n):
                        xi, yi = (x >> i) & 1, (y >> i) & 1
                        xs = x ^ ((xi ^ yi) << i)
                        ys = y ^ ((xi ^ yi) << i)
                        xt = x ^ ((yi ^ 1) << i)
                        assert (xs & ys) == s and (xt & y) == s
                    assert matrix_value(rows, s) == matrix_value(rows, ((1 << n) - 1) & s)
            assert all(hist[s] == 3 ** (n - s.bit_count()) for s in range(1 << n))
            weighted_count = sum(hist[s] for s in hist if matrix_value(rows, s) == target)
            actual_count = sum(matrix_value(rows, x & y) == target
                               for x in range(1 << n) for y in range(1 << n))
            assert actual_count == weighted_count

            qs = canonical_equations(rows, n, target)
            result = solve_orbit_system(rows, n, target, input_polynomials=qs)
            assert result.feasible == bool(actual_count)
            assert result.input_identity_verified
            if result.feasible:
                assert all(not evaluate(q, result.witness, 2 * n) for q in qs)
            orbit_cases += 1

            # Supply an affine bijection and an exact coefficient certificate.
            width = 2 * n
            basis = [1 << i for i in range(width)]
            for _ in range(5 * width):
                i, j = rng.sample(range(width), 2)
                basis[i] ^= basis[j]
            basis = tuple(basis)
            offset = rng.randrange(1 << width)
            scrambled = tuple(restrict(q, width, offset, basis) for q in qs)
            result = solve_orbit_system(rows, n, target, input_polynomials=scrambled,
                                        affine_offset=offset, affine_basis=basis)
            assert result.feasible == bool(actual_count)
            assert result.input_identity_verified
            if result.feasible:
                assert all(not evaluate(q, result.witness, width) for q in scrambled)
            else:
                assert not any(all(not evaluate(q, z, width) for q in scrambled)
                               for z in range(1 << width))
            affine_cases += 1

            corrupted = (scrambled[0] ^ 1,) + scrambled[1:]
            assert_raises(lambda: solve_orbit_system(
                rows, n, target, input_polynomials=corrupted,
                affine_offset=offset, affine_basis=basis))
            rejected_certificates += 1

    assert_raises(lambda: solve_orbit_system([1], 1, 0, affine_basis=(1, 1)))
    assert_raises(lambda: solve_orbit_system([2], 1, 0))
    assert_raises(lambda: solve_orbit_system([1], 1, 2))
    assert_raises(lambda: solve_orbit_system([1], 1, 0, input_polynomials=[]))
    report = {
        "seed": 20261125,
        "named_boundary_cases": len(named),
        "exact_orbit_and_weighted_count_instances": orbit_cases,
        "supplied_affine_scrambling_identity_and_lift_checks": affine_cases,
        "corrupted_identity_certificates_rejected": rejected_certificates,
        "additional_invalid_input_cases": 4,
        "status": "PASS",
        "scope": "Decision/witness for supplied A(x*y)=b; optional supplied affine certificate. No general recognition and no general counting algorithm."
    }
    path = Path(__file__).with_name("orbit_quotient_results.json")
    path.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
