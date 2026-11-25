#!/usr/bin/env python3
"""Exact finite checks for the root partial-trace calculation in Section 5.

This checks the two actual root vectors, not independently chosen marginal
supports.  There are 2 * (binom(6,0)+binom(6,1)+binom(6,2)) = 44 cases.
For each case the column space of the contraction matrix is the support of the
partial trace of the root's rank-one projector.  The vacuum overlap of its
orthogonal support projector is computed over the rational numbers and checked
independently by a numerical singular-value decomposition.

Run:
    python verification/false_positive_checks.py

The JSON file is written next to this script.  These checks are finite
illustrations of the exact proof, not a substitute for its all-parameter
arguments or a verification of the expander lower-bound target.
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import numpy as np
import sympy as sp


SIDE_SIZE = 6
LOCAL_DIMENSION = 3
ANCHORS = frozenset({0, 1})
ROTATOR = 2
HIGH_LABEL = 2
EPSILON = sp.Rational(1, 32)
MAX_DELETION_SIZE = len(ANCHORS)


def basis_index(labels: tuple[int, ...]) -> int:
    """Index a computational basis string in lexicographic tensor order."""
    value = 0
    for label in labels:
        value = LOCAL_DIMENSION * value + label
    return value


def roots() -> dict[str, dict[tuple[int, ...], sp.Expr]]:
    """Return the sparse actual alpha and beta roots, including the high sector."""
    alpha: dict[tuple[int, ...], sp.Expr] = {}
    string = [0] * SIDE_SIZE
    for position in ANCHORS:
        string[position] = 1
    string[ROTATOR] = 1
    alpha[tuple(string)] = sp.Integer(1)
    string[ROTATOR] = 0
    alpha[tuple(string)] = EPSILON
    alpha[(HIGH_LABEL,) * SIDE_SIZE] = sp.Integer(1)

    beta: dict[tuple[int, ...], sp.Expr] = {}
    for occupied in itertools.combinations(range(SIDE_SIZE), len(ANCHORS) + 1):
        string = [0] * SIDE_SIZE
        for position in occupied:
            string[position] = 1
        beta[tuple(string)] = sp.Integer(1)
    beta[(HIGH_LABEL,) * SIDE_SIZE] = sp.Integer(1)
    return {"alpha": alpha, "beta": beta}


def contraction_matrix(
    root: dict[tuple[int, ...], sp.Expr], deleted: tuple[int, ...]
) -> sp.Matrix:
    """Rows are retained labels and columns are deleted labels.

    The unnormalized partial trace is M M*, so its support is column_space(M).
    Entries here are real, but the construction uses the usual conjugate
    transpose in the projector formula below.
    """
    deleted_set = set(deleted)
    retained = tuple(j for j in range(SIDE_SIZE) if j not in deleted_set)
    matrix = sp.zeros(
        LOCAL_DIMENSION ** len(retained), LOCAL_DIMENSION ** len(deleted)
    )
    for string, coefficient in root.items():
        row = basis_index(tuple(string[j] for j in retained))
        col = basis_index(tuple(string[j] for j in deleted))
        matrix[row, col] += coefficient
    return matrix


def check_case(
    name: str,
    root: dict[tuple[int, ...], sp.Expr],
    deleted: tuple[int, ...],
) -> dict[str, object]:
    matrix = contraction_matrix(root, deleted)
    independent_columns = matrix.columnspace()
    support_basis = sp.Matrix.hstack(*independent_columns)
    gram = support_basis.conjugate().T * support_basis
    vacuum_row = support_basis[0, :]
    exact_overlap = sp.factor(
        (vacuum_row * gram.inv() * vacuum_row.conjugate().T)[0]
    )
    expected = (
        sp.factor(EPSILON**2 / (1 + EPSILON**2))
        if name == "alpha" and frozenset(deleted) == ANCHORS
        else sp.Integer(0)
    )

    root_norm_squared = sum(abs(value) ** 2 for value in root.values())
    partial_trace_trace = sp.trace(matrix.conjugate().T * matrix)
    trace_preserved = sp.simplify(partial_trace_trace - root_norm_squared) == 0

    numeric_matrix = np.array(matrix.tolist(), dtype=np.float64)
    left, singular_values, _ = np.linalg.svd(
        numeric_matrix, full_matrices=False
    )
    tolerance = (
        np.finfo(np.float64).eps
        * max(numeric_matrix.shape)
        * float(singular_values[0])
    )
    nonzero = singular_values > tolerance
    numerical_overlap = float(np.sum(np.abs(left[0, nonzero]) ** 2))
    numerical_rank = int(np.count_nonzero(nonzero))
    absolute_error = abs(numerical_overlap - float(exact_overlap))

    exact_pass = sp.simplify(exact_overlap - expected) == 0
    numerical_pass = (
        absolute_error <= 1e-12 and numerical_rank == len(independent_columns)
    )
    passed = bool(exact_pass and numerical_pass and trace_preserved)
    assert passed, (name, deleted, exact_overlap, expected, numerical_overlap)
    return {
        "root": name,
        "deleted_positions_zero_based": list(deleted),
        "retained_dimension": matrix.rows,
        "deleted_dimension": matrix.cols,
        "support_rank_exact": len(independent_columns),
        "support_rank_numerical": numerical_rank,
        "vacuum_overlap_exact": str(exact_overlap),
        "expected_overlap_exact": str(expected),
        "vacuum_overlap_numerical": numerical_overlap,
        "numerical_absolute_error": absolute_error,
        "unnormalized_partial_trace_trace": str(partial_trace_trace),
        "root_norm_squared": str(root_norm_squared),
        "trace_preserved_exactly": bool(trace_preserved),
        "passed": passed,
    }


def symbolic_two_vector_check() -> dict[str, object]:
    """The designated plus/minus pair in the vacuum/excitation plane."""
    epsilon = sp.symbols("epsilon", real=True, positive=True)
    plus = sp.Matrix([epsilon, 1])
    minus = sp.Matrix([-epsilon, 1])
    p_plus = plus * plus.T / (plus.T * plus)[0]
    p_minus = minus * minus.T / (minus.T * minus)[0]
    projection_sum = sp.simplify(p_plus + p_minus)
    expected_sum = sp.diag(
        2 * epsilon**2 / (1 + epsilon**2),
        2 / (1 + epsilon**2),
    )
    assert sp.simplify(projection_sum - expected_sum) == sp.zeros(2)
    recovered_vacuum = sp.simplify((plus - minus) / (2 * epsilon))
    assert recovered_vacuum == sp.Matrix([1, 0])
    return {
        "basis_order": ["vacuum", "one_excitation"],
        "parameter_assumption": "epsilon > 0, real",
        "plus_minus_span_determinant": str(
            sp.factor(sp.Matrix.hstack(plus, minus).det())
        ),
        "projection_sum": [
            [str(projection_sum[i, j]) for j in range(2)] for i in range(2)
        ],
        "vacuum_eigenvalue": str(projection_sum[0, 0]),
        "recovered_vacuum": [str(entry) for entry in recovered_vacuum],
        "passed": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("false_positive_checks.json"),
    )
    arguments = parser.parse_args()

    cases: list[dict[str, object]] = []
    actual_roots = roots()
    for deletion_size in range(MAX_DELETION_SIZE + 1):
        for deleted in itertools.combinations(range(SIDE_SIZE), deletion_size):
            for name, root in actual_roots.items():
                cases.append(check_case(name, root, deleted))
    assert len(cases) == 44
    symbolic_check = symbolic_two_vector_check()
    report = {
        "description": (
            "Exact rational partial-trace support checks for both actual roots; "
            "independent floating-point SVD checks; symbolic plus/minus recovery."
        ),
        "scope": (
            "Finite verification of the local root lemma. "
            "The all-U cut assignment and asymptotic statements are proved in TeX. "
            "This is not a test or proof of the expander lower-bound target."
        ),
        "parameters": {
            "side_size": SIDE_SIZE,
            "local_dimension": LOCAL_DIMENSION,
            "anchors_zero_based": sorted(ANCHORS),
            "rotator_zero_based": ROTATOR,
            "high_label": HIGH_LABEL,
            "epsilon_exact": str(EPSILON),
            "maximum_deleted_positions": MAX_DELETION_SIZE,
        },
        "case_count": len(cases),
        "passed_count": sum(bool(case["passed"]) for case in cases),
        "max_numerical_absolute_error": max(
            float(case["numerical_absolute_error"]) for case in cases
        ),
        "nonzero_expected_overlap_exact": str(
            sp.factor(EPSILON**2 / (1 + EPSILON**2))
        ),
        "symbolic_plus_minus_check": symbolic_check,
        "cases": cases,
        "all_passed": all(bool(case["passed"]) for case in cases)
        and symbolic_check["passed"],
    }
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "output": str(arguments.output),
                "case_count": report["case_count"],
                "passed_count": report["passed_count"],
                "max_numerical_absolute_error": report[
                    "max_numerical_absolute_error"
                ],
                "nonzero_expected_overlap_exact": report[
                    "nonzero_expected_overlap_exact"
                ],
                "symbolic_plus_minus_passed": symbolic_check["passed"],
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
