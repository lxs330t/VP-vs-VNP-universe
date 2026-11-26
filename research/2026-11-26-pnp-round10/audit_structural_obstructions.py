#!/usr/bin/env python3
"""Exact controls for orientation information and principal-support exchanges.

Run with Python 3.10+. Row masks and subset masks use bit i for coordinate i.
This script certifies finite controls, not the unbounded propositions by itself.
"""

from __future__ import annotations

import json
from pathlib import Path


def transpose(rows: list[int]) -> list[int]:
    n = len(rows)
    return [sum(((rows[i] >> j) & 1) << i for i in range(n)) for j in range(n)]


def complementary(rows: list[int], x: int) -> bool:
    return all(not (x >> i & 1) or not ((row & x).bit_count() & 1)
               for i, row in enumerate(rows))


def principal_det(rows: list[int], support: int) -> int:
    """The empty determinant is one. No floating-point operations are used."""
    work = [row & support for i, row in enumerate(rows) if support >> i & 1]
    rank = 0
    for j in range(len(rows)):
        if not (support >> j & 1):
            continue
        pivot = next((i for i in range(rank, len(work)) if work[i] >> j & 1), None)
        if pivot is None:
            return 0
        work[rank], work[pivot] = work[pivot], work[rank]
        for i in range(rank + 1, len(work)):
            if work[i] >> j & 1:
                work[i] ^= work[rank]
        rank += 1
    return 1


def strongly_connected(rows: list[int]) -> bool:
    n = len(rows)
    full = (1 << n) - 1
    for start in range(n):
        reached = 1 << start
        while True:
            old = reached
            for i, row in enumerate(rows):
                if reached >> i & 1:
                    reached |= row
            if reached == old:
                break
        if reached != full:
            return False
    return True


def has_directed_cycle(rows: list[int]) -> bool:
    """Kahn elimination on the off-diagonal graph."""
    n = len(rows)
    alive = (1 << n) - 1
    while alive:
        sink = next((i for i, row in enumerate(rows)
                     if alive >> i & 1 and not (row & alive & ~(1 << i))), None)
        if sink is None:
            return True
        alive ^= 1 << sink
    return False


def suffix_matrix(n: int) -> list[int]:
    return [(1 << i) | (1 << (i + 1)) for i in range(n - 1)] + [(1 << n) - 1]


def feasible_supports(rows: list[int]) -> set[int]:
    return {s for s in range(1 << len(rows)) if principal_det(rows, s)}


def verify_delta_violation(rows: list[int], x: int, y: int, u: int) -> dict:
    feasible = feasible_supports(rows)
    difference = x ^ y
    assert x in feasible and y in feasible and difference >> u & 1
    candidates = []
    for v in range(len(rows)):
        if difference >> v & 1:
            candidate = x ^ ((1 << u) | (1 << v))
            assert candidate not in feasible
            candidates.append(candidate)
    return {"rows": rows, "feasible_supports": sorted(feasible),
            "X": x, "Y": y, "u": u, "failed_candidates": candidates}


def main() -> None:
    family_checks = []
    assignment_count = 0
    minor_count = 0
    for n in range(4, 13):
        rows = suffix_matrix(n)
        transposed = transpose(rows)
        assert all(row >> i & 1 for i, row in enumerate(rows))
        assert strongly_connected(rows) and strongly_connected(transposed)
        solutions = {x for x in range(1 << n) if complementary(rows, x)}
        expected = {0} | {((1 << length) - 1) << (n - length)
                          for length in range(2, n + 1, 2)}
        assert solutions == expected
        assert all(x.bit_count() % 2 == 0 for x in solutions)
        witness = (1 << 0) | (1 << (n - 2)) | (1 << (n - 1))
        assert witness.bit_count() == 3 and complementary(transposed, witness)
        if n <= 9:
            for support in range(1 << n):
                assert principal_det(rows, support) == principal_det(transposed, support)
                minor_count += 1
        assignment_count += 1 << n
        family_checks.append({"n": n, "solution_count": len(solutions),
                              "transpose_odd_witness": witness})

    large_witness_checks = []
    for n in [16, 32, 64, 128]:
        rows = suffix_matrix(n)
        witness = 1 | (1 << (n - 2)) | (1 << (n - 1))
        assert complementary(transpose(rows), witness)
        for length in range(2, n + 1, 2):
            assert complementary(rows, ((1 << length) - 1) << (n - length))
        large_witness_checks.append(n)

    delta_strong = verify_delta_violation([7, 7, 5], 6, 1, 0)
    assert strongly_connected([7, 7, 5])
    delta_cycle = verify_delta_violation([2, 4, 1], 0, 7, 0)

    matrix_count = 0
    for n in range(1, 4):
        mask = (1 << n) - 1
        for encoded in range(1 << (n * n)):
            rows = [(encoded >> (i * n)) & mask for i in range(n)]
            predicted = (any(not (row >> i & 1) for i, row in enumerate(rows))
                         or has_directed_cycle(rows))
            actual = any(complementary(rows, x) for x in range(1, 1 << n))
            assert predicted == actual
            matrix_count += 1

    cycle_controls = []
    for n in [3, 4]:
        rows = [(1 << i) | (1 << ((i + 1) % n)) for i in range(n)]
        solutions = [x for x in range(1 << n) if complementary(rows, x)]
        assert solutions == [0, (1 << n) - 1]
        cycle_controls.append({"n": n, "uniform_target_yes": bool(n % 2),
                               "solutions": solutions})

    result = {
        "status": "PASS",
        "field": "GF(2)",
        "indexing": "bit i means coordinate i; index zero first",
        "transpose_family": family_checks,
        "exhaustive_family_assignments": assignment_count,
        "principal_minor_comparisons": minor_count,
        "large_witness_orders": large_witness_checks,
        "delta_counterexample_strong_unit_diagonal": delta_strong,
        "delta_counterexample_directed_cycle": delta_cycle,
        "nonzero_criterion_exhaustive_matrix_count": matrix_count,
        "even_digraph_terminology_controls": cycle_controls,
        "scope": "Finite exact checks supplement the general proofs in the companion note."
    }
    out = Path(__file__).with_name("audit_structural_obstructions_results.json")
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"],
                      "family_assignments": assignment_count,
                      "principal_minors": minor_count,
                      "all_small_matrices": matrix_count,
                      "output": str(out)}, indent=2))


if __name__ == "__main__":
    main()
