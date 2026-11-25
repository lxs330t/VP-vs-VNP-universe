#!/usr/bin/env python3
"""Deterministic finite checks for the mixed-cut report.

Run from the report directory:
    python checks/verify_identities.py

Requires Python 3.10+, NumPy, and SymPy. All arrays and identities in this
script are checked with exact integer or symbolic arithmetic. These finite
checks do not prove a rank lower bound,
the general graph packing theorem, or the rank of the Baily--Danelon limit.
"""

from __future__ import annotations

from itertools import combinations, product
from pathlib import Path
import sys

import numpy as np
import sympy as sp


REPORT: list[str] = []


def say(line: str) -> None:
    print(line, flush=True)
    REPORT.append(line)


def require(condition: bool, description: str) -> None:
    if not condition:
        raise AssertionError(description)


def complement(parties: tuple[int, ...], count: int) -> tuple[int, ...]:
    return tuple(i for i in range(count) if i not in parties)


def flatten(tensor: np.ndarray, left: tuple[int, ...]) -> np.ndarray:
    right = complement(left, tensor.ndim)
    return tensor.transpose(left + right).reshape(
        int(np.prod([tensor.shape[i] for i in left], dtype=np.int64)), -1
    )


def check_graph_flattenings() -> tuple[np.ndarray, list[tuple[tuple[int, ...], int]]]:
    """All balanced cuts of K_{2,2}, with exact rational matrix ranks."""
    edges = ((0, 2), (0, 3), (1, 2), (1, 3))
    n, count = 2, len(edges)
    tensor = np.zeros((n * n,) * count, dtype=np.int64)
    for labels in product(range(n), repeat=4):
        coordinate = tuple(n * labels[u] + labels[v] for u, v in edges)
        tensor[coordinate] += 1
    require(np.count_nonzero(tensor) == 16, "K2,2 must have 16 support entries")
    require(set(tensor.flat) == {0, 1}, "K2,2 coefficients must be indicators")
    cases = []
    descriptions = []
    for left in combinations(range(count), 2):
        boundary = sum(
            any(v in edges[e] for e in left)
            and any(v in edges[e] for e in complement(left, count))
            for v in range(4)
        )
        actual = int(sp.Matrix(flatten(tensor, left).tolist()).rank())
        require(actual == n**boundary, f"wrong exact rank at cut {left}")
        cases.append((left, boundary))
        descriptions.append(f"{left}: boundary={boundary}, rank={actual}")
    say("PASS 1: K2,2, n=2: all 6 oriented balanced cuts have exact rank 2^boundary.")
    for description in descriptions:
        say("  " + description)
    return tensor, cases


def check_graphification_and_fusion() -> None:
    """Apply the displayed linear maps to GHZ_16; compare full arrays."""
    digits = list(product(range(2), repeat=4))
    left_map = np.zeros((4, 16), dtype=np.int64)
    middle_map = np.eye(16, dtype=np.int64)
    right_map = np.zeros((4, 16), dtype=np.int64)
    for label, (a, b, c, d) in enumerate(digits):
        left_map[2 * a + b, label] = 1
        right_map[2 * c + d, label] = 1
    graphified = np.zeros((4, 16, 4), dtype=np.int64)
    for label in range(16):
        graphified += np.einsum(
            "i,j,k->ijk", left_map[:, label], middle_map[:, label], right_map[:, label]
        )

    # Independently generate four EPR_2 resources on the doubled path:
    # edge labels a,b connect cells 0--1; c,d connect cells 1--2.
    epr_product = np.zeros_like(graphified)
    for a, b, c, d in digits:
        epr_product[2 * a + b, 8 * a + 4 * b + 2 * c + d, 2 * c + d] += 1
    require(np.array_equal(graphified, epr_product), "GHZ graphification mismatch")
    require(np.count_nonzero(graphified) == 16, "graphification support count mismatch")
    require(int(graphified.sum()) == 16, "graphification coefficient sum mismatch")

    # The two disjoint paths use (a,c) and (b,d). At the middle terminal,
    # enforce a=c and b=d and output the pair (a,b).
    fuse_middle = np.zeros((4, 16), dtype=np.int64)
    for label, (a, b, c, d) in enumerate(digits):
        if a == c and b == d:
            fuse_middle[2 * a + b, label] = 1
    fused = np.einsum("ij,ajb->aib", fuse_middle, graphified)
    expected = np.zeros((4, 4, 4), dtype=np.int64)
    for label in range(4):
        expected[label, label, label] = 1
    require(np.array_equal(fused, expected), "two-path GHZ_4 fusion mismatch")
    say("PASS 2: GHZ_16 on 3 cells maps exactly to 4 independent EPR_2 states (16 support terms).")
    say("  Two edge-disjoint paths fuse exactly to GHZ_4 on all 3 terminal cells (4 support terms).")


def moved_mode_expansion(
    dimension: int, count: int, source: tuple[int, ...], target: tuple[int, ...],
    a_factor: np.ndarray, b_factor: np.ndarray,
) -> tuple[np.ndarray, int]:
    """Construct each target-cut atom separately using the moved-mode bases."""
    source_c = complement(source, count)
    target_c = complement(target, count)
    moved_right = tuple(i for i in source if i not in target)
    moved_left = tuple(i for i in target if i not in source)
    result = np.zeros((dimension,) * count, dtype=np.int64)
    term_count = 0
    for alpha in product(range(dimension), repeat=len(moved_right)):
        alpha_map = dict(zip(moved_right, alpha))
        for beta in product(range(dimension), repeat=len(moved_left)):
            beta_map = dict(zip(moved_left, beta))
            left = np.zeros((dimension,) * len(target), dtype=np.int64)
            right = np.zeros((dimension,) * len(target_c), dtype=np.int64)
            for coordinates in product(range(dimension), repeat=len(target)):
                values = dict(zip(target, coordinates))
                if any(values[i] != beta_map[i] for i in moved_left):
                    continue
                values.update(alpha_map)
                left[coordinates] = a_factor[tuple(values[i] for i in source)]
            for coordinates in product(range(dimension), repeat=len(target_c)):
                values = dict(zip(target_c, coordinates))
                if any(values[i] != alpha_map[i] for i in moved_right):
                    continue
                values.update(beta_map)
                right[coordinates] = b_factor[tuple(values[i] for i in source_c)]
            in_target_order = np.multiply.outer(left, right)
            inverse_order = tuple((target + target_c).index(i) for i in range(count))
            atom = in_target_order.transpose(inverse_order)
            result += atom
            term_count += 1
    return result, term_count


def check_moved_modes() -> None:
    rng = np.random.default_rng(20261105)
    cases = (
        (4, (0, 1), (0, 2)),
        (5, (0, 1), (0, 1, 2)),
        (5, (0, 1, 2), (0, 3, 4)),
    )
    dimension = 4  # n=2 gives one edge-party dimension n^2=4.
    total_terms = 0
    for count, source, target in cases:
        source_c = complement(source, count)
        a_factor = rng.integers(-3, 4, size=(dimension,) * len(source), dtype=np.int64)
        b_factor = rng.integers(-3, 4, size=(dimension,) * len(source_c), dtype=np.int64)
        expected = np.empty((dimension,) * count, dtype=np.int64)
        for coordinates in product(range(dimension), repeat=count):
            expected[coordinates] = (
                a_factor[tuple(coordinates[i] for i in source)]
                * b_factor[tuple(coordinates[i] for i in source_c)]
            )
        actual, term_count = moved_mode_expansion(
            dimension, count, source, target, a_factor, b_factor
        )
        distance = len(set(source).symmetric_difference(target))
        require(term_count == dimension**distance, "wrong Hamming expansion count")
        require(np.array_equal(actual, expected), "integer Hamming expansion mismatch")
        total_terms += term_count
        say(f"  Hamming case k={count}, S={source}, T={target}: distance={distance}, terms={term_count}, exact reconstruction.")
    say(f"PASS 3: all 3 signed-integer moved-mode cases reconstruct exactly; {total_terms} target-cut atoms checked.")


def check_laurent_cancellation() -> None:
    t = sp.Symbol("t")
    x1, x2, x3, x4 = sp.symbols("x1 x2 x3 x4")
    y1, y2, y3, y4 = sp.symbols("y1 y2 y3 y4")
    p12, p13, p23, p14, p24, p34 = sp.symbols("p12 p13 p23 p14 p24 p34")
    a12 = x1 * y2 - x2 * y1
    a13 = x3 * y1 - x1 * y3
    a23 = x2 * y3 - x3 * y2
    require(sp.expand(x3 * a12 + x2 * a13 + x1 * a23) == 0, "x syzygy failed")
    require(sp.expand(y3 * a12 + y2 * a13 + y1 * a23) == 0, "y syzygy failed")
    numerators = (x3 * y4 + y3 * x4, x2 * y4 + y2 * x4, x1 * y4 + y1 * x4)
    leading = (a12, a13, a23)
    perturbations = (p12, p13, p23)
    complements = (p34, p24, p14)
    terms = [(a + t * p) * (c + b / t) for a, p, c, b in zip(leading, perturbations, complements, numerators)]
    require(all(sp.expand(a * b) != 0 for a, b in zip(leading, numerators)), "an individual pole unexpectedly vanished")
    xi = (
        a12 * p34 + a13 * p24 + a23 * p14
        + y4 * (x3 * p12 + x2 * p13 + x1 * p23)
        + x4 * (y3 * p12 + y2 * p13 + y1 * p23)
    )
    correction = p12 * p34 + p13 * p24 + p23 * p14
    summed = sp.expand(sum(terms))
    require(sp.expand(summed - xi - t * correction) == 0, "Laurent identity failed")
    polynomial = sp.Poly(summed, t)
    require(polynomial.degree() == 1, "Laurent sum is not regular of degree one")
    require(sp.expand(polynomial.nth(0) - xi) == 0, "wrong constant coefficient")
    require(sp.expand(polynomial.nth(1) - correction) == 0, "wrong linear coefficient")
    say("PASS 4: both Baily syzygies vanish symbolically; all 3 individual pole coefficients are nonzero but cancel exactly.")
    say("  The sum is exactly Xi + t*(p12*p34+p13*p24+p23*p14); no rank claim for Xi was numerically inferred.")


def check_support_and_leakage(
    tensor: np.ndarray, cases: list[tuple[tuple[int, ...], int]],
) -> None:
    """Exhaust small rectangles; also test dense signed integer outer products."""
    n_support = int(np.count_nonzero(tensor))
    small_cases = 0
    dense_cases = 0
    rng = np.random.default_rng(20261106)
    largest_legal = []
    for left, boundary in cases:
        matrix = flatten(tensor, left)
        capacity = n_support // (2**boundary)
        row_masks = [sum(int(matrix[i, j] != 0) << j for j in range(matrix.shape[1])) for i in range(matrix.shape[0])]
        active_rows = [i for i, mask in enumerate(row_masks) if mask]
        maximum = 0
        # For any chosen rows, all legal rectangle columns lie in their common
        # neighborhood. This exhausts the maximum over all legal rectangles.
        for chosen in range(1, 1 << len(active_rows)):
            common = (1 << matrix.shape[1]) - 1
            row_count = 0
            for offset, row in enumerate(active_rows):
                if (chosen >> offset) & 1:
                    common &= row_masks[row]
                    row_count += 1
            maximum = max(maximum, row_count * common.bit_count())
        require(maximum == capacity, "legal rectangle capacity is not exact")
        largest_legal.append(maximum)

        row_sets = [rows for size in (1, 2) for rows in combinations(range(matrix.shape[0]), size)]
        col_sets = [cols for size in (1, 2) for cols in combinations(range(matrix.shape[1]), size)]
        for rows in row_sets:
            for cols in col_sets:
                legal = sum(int(matrix[i, j]) for i in rows for j in cols)
                outside = len(rows) * len(cols) - legal
                require(outside * capacity >= legal * legal - legal * capacity, "small-support leakage inequality failed")
                small_cases += 1
        for _ in range(32):
            a = rng.integers(-2, 3, size=matrix.shape[0], dtype=np.int64)
            b = rng.integers(-2, 3, size=matrix.shape[1], dtype=np.int64)
            atom = np.outer(a, b)
            legal = int(np.count_nonzero((atom != 0) & (matrix != 0)))
            outside = int(np.count_nonzero((atom != 0) & (matrix == 0)))
            require(outside * capacity >= legal * legal - legal * capacity, "signed-factor leakage inequality failed")
            projected = atom * matrix
            # Nonzero boundary blocks must be rank one; the generic bound is
            # also checked by an exact symbolic flattening rank here.
            projected_rank = int(sp.Matrix(projected.tolist()).rank())
            require(projected_rank <= 2**boundary, "projected atom rank too large")
            dense_cases += 1
    say(f"PASS 5: exhaustive legal-rectangle maxima over all 6 cuts are {largest_legal}, exactly N/2^boundary.")
    say(f"  Exact leakage inequality checked on {small_cases} row/column supports of sizes 1 or 2 and {dense_cases} dense signed-integer atoms.")
    say("  All 192 projected-atom flattenings also passed exact rational-rank bounds.")


def main() -> None:
    say("FINITE VERIFICATION FOR THE MIXED BALANCED-CUT REPORT")
    say(f"Python {sys.version.split()[0]}; NumPy {np.__version__}; SymPy {sp.__version__}")
    say("All checks use exact integer arrays or symbolic algebra; RNG seeds only select fixed integer examples.")
    tensor, graph_cases = check_graph_flattenings()
    check_graphification_and_fusion()
    check_moved_modes()
    check_laurent_cancellation()
    check_support_and_leakage(tensor, graph_cases)
    say("ALL FINITE CHECKS PASSED.")
    say("These checks validate finite identities and instances, not the general rank lower bounds or VP versus VNP.")


if __name__ == "__main__":
    results_path = Path(__file__).with_name("results.txt")
    try:
        main()
    except Exception as error:
        say(f"FAIL: {type(error).__name__}: {error}")
        results_path.write_text("\n".join(REPORT) + "\n", encoding="utf-8")
        raise
    results_path.write_text("\n".join(REPORT) + "\n", encoding="utf-8")
