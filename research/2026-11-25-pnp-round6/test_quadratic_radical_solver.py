"""Exact tests of radical/output-image elimination, plus a 150-variable case."""

from dataclasses import asdict
import json
from pathlib import Path
import random
import time

from quadratic_fourier_solver import (
    encode_polynomial, evaluate, monomial_masks, restrict, solve,
)
from quadratic_radical_solver import radical_quotient, solve_with_radical


def brute_count(qs, n):
    return sum(all(evaluate(q, x, n) == 0 for q in qs) for x in range(1 << n))


def check(qs, n):
    result = solve_with_radical(qs, n)
    expected = brute_count(qs, n)
    assert result.count == expected == solve(qs, n).count
    assert (result.witness is not None) == bool(expected)
    if result.witness is not None:
        assert all(evaluate(q, result.witness, n) == 0 for q in qs)
    quotient = radical_quotient(tuple(qs), n)
    checked_lifts = 0
    if quotient is not None:
        new_qs, new_n, step = quotient
        new_count = brute_count(new_qs, new_n)
        assert expected == new_count << step.count_exponent
        for w in range(1 << new_n):
            if not any(evaluate(q, w, new_n) for q in new_qs):
                x = step.lift(w)
                assert all(evaluate(q, x, n) == 0 for q in qs)
                checked_lifts += 1
    return result, checked_lifts


def main():
    rng = random.Random(2026112508)
    report = {"seed": 2026112508, "edge_cases": [], "random_systems": 0,
              "quotient_lifts_checked": 0}
    p = encode_polynomial
    cases = [
        ("zero_variables_empty", 0, []),
        ("zero_variables_inconsistent", 0, [1]),
        ("eight_free_variables", 8, []),
        ("affine_inconsistency", 4, [p(4, [(0,)]), p(4, [(0,), ()])]),
        ("one_graph_equation", 3, [p(3, [(2,), (0, 1)])]),
        ("shared_radical_nontrivial_quotient", 5,
         [p(5, [(4,), (0, 1)]), p(5, [(4,), (2, 3)])]),
        ("constants_and_free_variables", 6,
         [p(6, [(), (4,), (0, 1)]), p(6, [(4,), (2, 3)])]),
        ("noncoordinate_radical", 4,
         [p(4, [(0, 2), (0, 3), (1, 2), (1, 3), (0,)])]),
        ("quotient_exposes_new_radical", 5,
         [p(5, [(4,), (0, 1)]), p(5, [(4,), (0, 1), (2, 3)])]),
        ("no_radical_quadratic_contradiction", 3,
         [p(3, [(0, 1), ()]), p(3, [(0, 2), ()]), p(3, [(1, 2)])]),
    ]
    for name, n, qs in cases:
        result, lifts = check(qs, n)
        report["edge_cases"].append({"name": name, "n": n, **asdict(result)})
        report["quotient_lifts_checked"] += lifts
    assert solve_with_radical(cases[5][2], 5).count == 10
    assert solve_with_radical(cases[6][2], 6).count == 12
    assert solve_with_radical(cases[7][2], 4).count == 8
    assert solve_with_radical(cases[8][2], 5).radical_steps == 2
    assert solve_with_radical(cases[8][2], 5).count_multiplier_exponent == 2

    # Fifty unrestricted random systems and fifty systems with planted radical
    # directions, hidden by random invertible affine coordinate changes.
    for trial in range(100):
        if trial < 50:
            n, m = rng.randrange(9), rng.randrange(7)
            qs = [rng.getrandbits(len(monomial_masks(n))) for _ in range(m)]
        else:
            k, m = rng.randrange(1, 6), rng.randrange(1, 4)
            n = k + m
            base_masks = monomial_masks(k)
            all_indices = {mask: i for i, mask in enumerate(monomial_masks(n))}
            qs = []
            for j in range(m):
                source = rng.getrandbits(len(base_masks))
                q = 1 << (1 + k + j)
                for i, mask in enumerate(base_masks):
                    if (source >> i) & 1:
                        q ^= 1 << all_indices[mask]
                qs.append(q)
            basis = [1 << i for i in range(n)]
            for _ in range(4 * n):
                i, j = rng.sample(range(n), 2)
                basis[i] ^= basis[j]
            offset = rng.randrange(1 << n)
            qs = [restrict(q, n, offset, tuple(basis)) for q in qs]
        result, lifts = check(qs, n)
        report["random_systems"] += 1
        report["quotient_lifts_checked"] += lifts

    # This test intentionally does not call the base 2**m solver or enumerate
    # assignments.  An independent direct description gives exactly 2**(2*m)
    # solutions: choose x,y freely, then set z_i=x_i*y_i.
    m, n = 50, 150
    qs = [p(n, [(2 * m + i,), (i, m + i)]) for i in range(m)]
    started = time.perf_counter()
    result = solve_with_radical(qs, n)
    elapsed = time.perf_counter() - started
    assert result.count == 1 << (2 * m)
    assert result.witness is not None
    assert all(evaluate(q, result.witness, n) == 0 for q in qs)
    assert result.quadratic_dimension == result.remaining_variables == 0
    assert result.radical_variables_removed == 3 * m
    assert result.output_dimensions_removed == m
    assert result.count_multiplier_exponent == 2 * m
    assert result.counting_gauss_sums == 1 and result.witness_gauss_sums == 0
    report["large_graph_family"] = {
        "m": m, "n": n, "expected_count": 1 << (2 * m),
        "elapsed_seconds_in_this_run": elapsed, **asdict(result),
    }
    report["status"] = "passed"
    path = Path(__file__).with_name("quadratic_radical_solver_results.json")
    path.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
