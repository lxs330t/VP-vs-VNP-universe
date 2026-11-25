"""Compact exact checks of the reusable solver, including affine invariance."""

from dataclasses import asdict
import json
from pathlib import Path
import random

from quadratic_fourier_solver import (
    elimlin, encode_polynomial, evaluate, gauss_sum, monomial_masks, restrict, solve,
)


def xor_selected(vectors, mask):
    value = 0
    for i, v in enumerate(vectors):
        if (mask >> i) & 1:
            value ^= v
    return value


def brute_count(qs, n):
    return sum(all(evaluate(q, x, n) == 0 for q in qs) for x in range(1 << n))


def check(qs, n):
    result = solve(qs, n)
    assert result.count == brute_count(qs, n), (qs, n, result)
    assert (result.witness is not None) == bool(result.count)
    if result.witness is not None:
        assert 0 <= result.witness < 1 << n
        assert all(evaluate(q, result.witness, n) == 0 for q in qs)
    return result


def main():
    rng = random.Random(2026112507)
    report = {"seed": 2026112507, "edge_cases": [], "random_systems": 0,
              "affine_fixed_point_checks": 0, "equation_mixing_checks": 0,
              "scalar_gauss_checks": 0}
    p = encode_polynomial
    cases = [
        ("zero_variables_empty", 0, []),
        ("zero_variables_false", 0, [1]),
        ("free_variables", 5, []),
        ("zero_equations", 4, [0, 0]),
        ("affine_inconsistency", 3, [p(3, [(0,)]), p(3, [(), (0,)])]),
        ("one_quadratic_free_variables", 5, [p(5, [(0, 1)])]),
        ("one_complemented_quadratic", 5, [p(5, [(), (0, 1)])]),
        ("duplicate_rows", 4, [p(4, [(0, 1), (2,)])] * 3),
        ("successive_affine_elimination", 3,
         [p(3, [(0, 1), (2,)]), p(3, [(0, 1), (2,), (0,), ()])]),
        ("hidden_affine_contradiction", 3,
         [p(3, [(0, 1), (2,)]), p(3, [(0, 1), (2,), (0,)]), p(3, [(2,), ()])]),
        ("independent_quadratic_contradiction", 3,
         [p(3, [(0, 1), ()]), p(3, [(0, 2), ()]), p(3, [(1, 2)])]),
    ]
    for name, n, qs in cases:
        result = check(qs, n)
        report["edge_cases"].append({"name": name, "n": n, **asdict(result)})
    assert solve([], 5).count == 32
    assert solve([], 0).witness == 0
    assert solve([p(5, [(0, 1)])], 5).count == 24
    assert solve([p(5, [(), (0, 1)])], 5).count == 8
    assert solve(cases[-1][2], 3).quadratic_dimension == 3
    assert p(2, [(0, 0), (0,), (1, 1)]) == p(2, [(1,)])

    for _ in range(100):
        n, m = rng.randrange(8), rng.randrange(9)
        qs = [rng.getrandbits(len(monomial_masks(n))) for _ in range(m)]
        result = check(qs, n)
        report["random_systems"] += 1
        q = rng.getrandbits(len(monomial_masks(n)))
        assert gauss_sum(q, n) == sum((-1) ** evaluate(q, x, n)
                                      for x in range(1 << n))
        report["scalar_gauss_checks"] += 1

        # A random invertible affine substitution from elementary column moves.
        basis = [1 << i for i in range(n)]
        if n >= 2:
            for _ in range(3 * n):
                i, j = rng.sample(range(n), 2)
                basis[i] ^= basis[j]
        offset = rng.randrange(1 << n)
        transformed = [restrict(q, n, offset, tuple(basis)) for q in qs]
        original_reduction, transformed_reduction = elimlin(qs, n), elimlin(transformed, n)
        assert original_reduction.inconsistent == transformed_reduction.inconsistent
        if not original_reduction.inconsistent:
            assert original_reduction.n == transformed_reduction.n
            assert original_reduction.d == transformed_reduction.d
            original_space = {original_reduction.lift(z)
                              for z in range(1 << original_reduction.n)}
            transformed_space = {
                offset ^ xor_selected(basis, transformed_reduction.lift(z))
                for z in range(1 << transformed_reduction.n)
            }
            assert original_space == transformed_space
        assert brute_count(transformed, n) == result.count
        report["affine_fixed_point_checks"] += 1

        mixed = list(qs)
        if m >= 2:
            for _ in range(3 * m):
                i, j = rng.sample(range(m), 2)
                mixed[i] ^= mixed[j]
        mixed_reduction = elimlin(mixed, n)
        assert original_reduction.inconsistent == mixed_reduction.inconsistent
        if not original_reduction.inconsistent:
            assert (original_reduction.n, original_reduction.d) == (
                mixed_reduction.n, mixed_reduction.d)
            assert {original_reduction.lift(z) for z in range(1 << original_reduction.n)} == {
                mixed_reduction.lift(z) for z in range(1 << mixed_reduction.n)}
        report["equation_mixing_checks"] += 1

    report["status"] = "passed"
    destination = Path(__file__).with_name("quadratic_fourier_solver_results.json")
    destination.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
