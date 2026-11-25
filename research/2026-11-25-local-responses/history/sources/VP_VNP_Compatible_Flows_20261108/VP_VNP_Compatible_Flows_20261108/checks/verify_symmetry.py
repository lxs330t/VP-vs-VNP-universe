#!/usr/bin/env python3
"""Exact finite checks for symmetry_transfer.md; these do not replace its proofs.

Only n=3,4 are checked. All tensor entries and calculations are rational.
Coordinates are in C^n, with Q projecting onto 1^perp; no orthonormal
basis of that subspace and no floating-point operations are needed.
"""
from __future__ import annotations

import argparse
import json
from itertools import product
from pathlib import Path

import sympy as sp


def check(n: int) -> dict:
    q = sp.eye(n) - sp.ones(n, n) / n
    r = n - 1
    c = sp.Rational(n - 2, n)

    def d(a: int, b: int, c_index: int) -> sp.Rational:
        return (
            sp.Integer(a == b == c_index)
            - sp.Rational(
                int(a == b) + int(a == c_index) + int(b == c_index), n
            )
            + sp.Rational(2, n * n)
        )

    # J_D has row (a,b), column c: the 1|2 flattening of D.
    j_d = sp.Matrix(n * n, n, lambda ab, z: d(ab // n, ab % n, z))
    gram_ok = j_d.T * j_d == c * q
    norm_squared = sum(d(a, b, z) ** 2 for a, b, z in product(range(n), repeat=3))
    norm_ok = norm_squared == r * c

    # Contract the three projected legs ABC of
    # P = Omega_{A,A'} tensor D_{B,C,B'}, with Omega=Q.
    contracted = sp.Matrix(
        n,
        n,
        lambda a_prime, b_prime: sum(
            d(a, b, z) * q[a, a_prime] * d(b, z, b_prime)
            for a, b, z in product(range(n), repeat=3)
        ),
    )
    contraction_ok = contracted == c * q

    # Verify every coefficient of the projector output, not only its rank.
    projection_ok = all(
        d(a, b, z) * contracted[a_prime, b_prime] / norm_squared
        == d(a, b, z) * q[a_prime, b_prime] / r
        for a, a_prime, b, z, b_prime in product(range(n), repeat=5)
    )

    # Rows are (A,A'), columns are (B,C,B').
    def column_indices(j: int) -> tuple[int, int, int]:
        return j // (n * n), (j // n) % n, j % n

    before = sp.Matrix(
        n * n,
        n**3,
        lambda i, j: q[i // n, i % n] * d(*column_indices(j)),
    )

    def after_entry(i: int, j: int) -> sp.Expr:
        b, z, b_prime = column_indices(j)
        return d(i // n, b, z) * contracted[i % n, b_prime] / norm_squared

    after = sp.Matrix(n * n, n**3, after_entry)
    before_rank = before.rank()
    after_rank = after.rank()
    rank_ok = before_rank == 1 and after_rank == r * r

    checks = {
        "J_D_transpose_J_D_equals_c_Q": bool(gram_ok),
        "norm_D_squared_equals_r_c": bool(norm_ok),
        "contracted_spectator_tensor_equals_c_Q": bool(contraction_ok),
        "projected_tensor_equals_D_tensor_Omega_over_r": bool(projection_ok),
        "cut_ranks_equal_1_and_r_squared": bool(rank_ok),
    }
    assert all(checks.values()), {"n": n, "failed_checks": checks}
    return {
        "n": n,
        "r": r,
        "c": str(c),
        "norm_D_squared": str(norm_squared),
        "flat_matrix_shape": [n * n, n**3],
        "rank_before_projection": before_rank,
        "rank_after_projection": after_rank,
        "checks": checks,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Also write the JSON result here.")
    args = parser.parse_args()
    results = [check(n) for n in (3, 4)]
    report = {
        "arithmetic": "exact rational SymPy",
        "parameters_checked": [3, 4],
        "all_checks_passed": True,
        "results": results,
        "scope": "Finite consistency checks only; general proofs are in the accompanying PDF report.",
    }
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output is not None:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
