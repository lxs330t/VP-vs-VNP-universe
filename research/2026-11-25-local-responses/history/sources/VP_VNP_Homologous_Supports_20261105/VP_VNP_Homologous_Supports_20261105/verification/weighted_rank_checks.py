#!/usr/bin/env python3
"""Small exact checks for the weighted-rank proofs.

1. ONE positive-integer tensor on the four-party cycle is tested against the
   COMPLETE family of 16 paired power-of-two restrictions x 16 orientations.
   Its modular full ranks certify full ranks over Q and C as well.
2. Exact enumeration of all L=8 edge weights on small oriented multigraphs
   checks the forest-rank moment bound, with an exact Q(sqrt(2)) comparison.

These finite checks test indexing and simultaneous compatibility. They are
not substitutes for the general proofs. Uses only the Python standard library.
"""
from __future__ import annotations

import argparse
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
import random

PRIME = 2_147_483_647  # Mersenne prime 2^31 - 1.
CYCLE_EDGES = ((0, 1), (1, 2), (2, 3), (3, 0))
PARTY_HALF_LEGS = ((0, 7), (1, 2), (3, 4), (5, 6))


def rank_mod(matrix: list[list[int]], prime: int = PRIME) -> int:
    a = [[entry % prime for entry in row] for row in matrix]
    nrows, ncols = len(a), len(a[0]) if a else 0
    pivot_row = 0
    for col in range(ncols):
        pivot = next((i for i in range(pivot_row, nrows) if a[i][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        inverse = pow(a[pivot_row][col], prime - 2, prime)
        a[pivot_row] = [(entry * inverse) % prime for entry in a[pivot_row]]
        for i in range(pivot_row + 1, nrows):
            multiplier = a[i][col]
            if multiplier:
                a[i] = [(x - multiplier * y) % prime
                        for x, y in zip(a[i], a[pivot_row])]
        pivot_row += 1
        if pivot_row == nrows:
            break
    return pivot_row


def rank_rational(matrix: list[list[int]]) -> int:
    a = [[Fraction(entry) for entry in row] for row in matrix]
    nrows, ncols = len(a), len(a[0]) if a else 0
    pivot_row = 0
    for col in range(ncols):
        pivot = next((i for i in range(pivot_row, nrows) if a[i][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        lead = a[pivot_row][col]
        a[pivot_row] = [entry / lead for entry in a[pivot_row]]
        for i in range(pivot_row + 1, nrows):
            multiplier = a[i][col]
            if multiplier:
                a[i] = [x - multiplier * y for x, y in zip(a[i], a[pivot_row])]
        pivot_row += 1
        if pivot_row == nrows:
            break
    return pivot_row


def tensor_index(party_coordinates: tuple[int, ...] | list[int]) -> int:
    index = 0
    for coordinate in party_coordinates:
        index = 4 * index + coordinate
    return index


def make_candidate(seed: int) -> tuple[list[int], list[dict]]:
    rng = random.Random(seed)
    terms = []
    for side in combinations(range(4), 2):
        complement = tuple(i for i in range(4) if i not in side)
        for _ in range(4):
            terms.append({"side": side, "complement": complement,
                          "A": [rng.randint(1, 31) for _ in range(16)],
                          "B": [rng.randint(1, 31) for _ in range(16)]})
    tensor = []
    for coordinates in product(range(4), repeat=4):
        value = 0
        for term in terms:
            s, c = term["side"], term["complement"]
            value += term["A"][4 * coordinates[s[0]] + coordinates[s[1]]] * \
                     term["B"][4 * coordinates[c[0]] + coordinates[c[1]]]
        tensor.append(value)
    return tensor, terms


def make_cycle_target() -> list[int]:
    target = []
    for coordinates in product(range(4), repeat=4):
        half_bits = [0] * 8
        for party, legs in enumerate(PARTY_HALF_LEGS):
            half_bits[legs[0]] = coordinates[party] // 2
            half_bits[legs[1]] = coordinates[party] % 2
        target.append(int(all(half_bits[2 * e] == half_bits[2 * e + 1]
                              for e in range(4))))
    return target


def endpoint_matrix(tensor: list[int], widths: tuple[int, ...],
                    orientations: tuple[int, ...]) -> list[list[int]]:
    retained = [e for e in range(4) if widths[e] == 1]
    bit_words = list(product((0, 1), repeat=len(retained)))
    matrix = []
    for row_bits in bit_words:
        row = []
        for column_bits in bit_words:
            half_bits = [0] * 8  # Width zero retains the first coordinate, 0.
            for bit_index, edge in enumerate(retained):
                row_leg = 2 * edge + orientations[edge]
                column_leg = 2 * edge + (1 - orientations[edge])
                half_bits[row_leg] = row_bits[bit_index]
                half_bits[column_leg] = column_bits[bit_index]
            party_coordinates = [2 * half_bits[a] + half_bits[b]
                                 for a, b in PARTY_HALF_LEGS]
            row.append(tensor[tensor_index(party_coordinates)])
        matrix.append(row)
    return matrix


def check_complete_profile() -> dict:
    target = make_cycle_target()
    attempts = []
    for seed in (20261105, 20261106, 20261107):
        candidate, terms = make_candidate(seed)
        rows = []
        failures = []
        for widths in product((0, 1), repeat=4):
            for orientations in product((0, 1), repeat=4):
                expected = 2 ** sum(widths)
                target_matrix = endpoint_matrix(target, widths, orientations)
                identity = [[int(i == j) for j in range(expected)]
                            for i in range(expected)]
                assert target_matrix == identity, "Target/indexing mismatch"
                observed = rank_mod(endpoint_matrix(candidate, widths, orientations))
                rows.append({"widths": list(widths),
                             "row_endpoint_sides": list(orientations),
                             "matrix_size": expected,
                             "candidate_rank_mod_prime": observed,
                             "target_is_identity_over_integers": True})
                if observed != expected:
                    failures.append(rows[-1])
        attempts.append({"seed": seed, "failed_tests": len(failures)})
        if not failures:
            encoded = json.dumps(candidate, separators=(",", ":")).encode("ascii")
            return {
                "status": "passed", "prime": PRIME, "q": 2,
                "coarse_parties": 4, "coarse_local_dimension": 4,
                "edges": CYCLE_EDGES, "party_half_leg_indices": PARTY_HALF_LEGS,
                "number_of_cuts_used": 6, "terms_per_cut": 4,
                "number_of_common_product_terms": len(terms),
                "positive_factor_entry_range": [1, 31],
                "candidate_coefficient_range": [min(candidate), max(candidate)],
                "candidate_coefficients_sha256": hashlib.sha256(encoded).hexdigest(),
                "successful_seed": seed, "attempts": attempts,
                "tests_in_complete_family": len(rows),
                "matrix_size_histogram": dict(sorted(Counter(
                    row["matrix_size"] for row in rows).items())),
                "all_modular_ranks_full": True,
                "interpretation": "Nonzero integer determinants modulo a prime certify full rank over Q and C.",
                "test_results": rows,
            }
    raise AssertionError(f"No common full-rank candidate in the three seeds: {attempts}")


def component_count(nvertices: int, edges: tuple[tuple[int, int], ...]) -> int:
    parent = list(range(nvertices))
    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
    return len({find(i) for i in range(nvertices)})


def c0_power(exponent: int) -> tuple[int, int]:
    # (3 + 2 sqrt(2))^exponent = a + b sqrt(2), exactly.
    a, b = 1, 0
    for _ in range(exponent):
        a, b = 3 * a + 4 * b, 2 * a + 3 * b
    return a, b


def check_moments() -> list[dict]:
    length = 8
    examples = (
        ("single_edge", 2, ((0, 1),)),
        ("four_parallel_edges_balanced_orientation", 2,
         ((0, 1), (0, 1), (1, 0), (1, 0))),
        ("triangle_cyclic_orientation", 3, ((0, 1), (1, 2), (2, 0))),
        ("triangle_with_parallel_edge", 3,
         ((0, 1), (1, 2), (2, 0), (1, 0))),
        ("path_three_edges", 4, ((0, 1), (2, 1), (2, 3))),
        ("two_disjoint_edges", 4, ((0, 1), (2, 3))),
        ("four_cycle", 4, ((0, 1), (1, 2), (2, 3), (3, 0))),
    )
    results = []
    for name, nvertices, edges in examples:
        incidence = [[int(vertex == a) - int(vertex == b) for a, b in edges]
                     for vertex in range(nvertices)]
        forest_rank = nvertices - component_count(nvertices, edges)
        exact_rank = rank_rational(incidence)
        assert exact_rank == forest_rank
        exponents = Counter()
        for weights in product(range(1, length + 1), repeat=len(edges)):
            divergence = [0] * nvertices
            for (a, b), weight in zip(edges, weights):
                divergence[a] += weight
                divergence[b] -= weight
            l1 = sum(abs(value) for value in divergence)
            assert sum(divergence) == 0 and l1 % 2 == 0
            exponents[l1 // 2] += 1
        samples = length ** len(edges)
        moment = sum((Fraction(count, 2 ** exponent)
                      for exponent, count in exponents.items()), Fraction()) / samples
        ca, cb = c0_power(forest_rank)
        difference = moment * length ** forest_rank - ca
        # Exact comparison with (ca + cb sqrt(2)) / length^forest_rank.
        bound_holds = (difference <= 0 or difference * difference <= 2 * cb * cb)
        assert bound_holds
        with localcontext() as context:
            context.prec = 40
            moment_decimal = Decimal(moment.numerator) / Decimal(moment.denominator)
            bound_decimal = (Decimal(ca) + Decimal(cb) * Decimal(2).sqrt()) / \
                            Decimal(length ** forest_rank)
        results.append({
            "name": name, "vertices": nvertices, "oriented_edges": edges,
            "number_of_edges": len(edges), "forest_rank": forest_rank,
            "incidence_rank_over_Q": exact_rank, "L": length,
            "enumerated_weight_assignments": samples,
            "moment_exact_numerator": str(moment.numerator),
            "moment_exact_denominator": str(moment.denominator),
            "moment_decimal": str(moment_decimal),
            "bound_exact": {"rational_part": ca, "sqrt2_coefficient": cb,
                            "denominator": length ** forest_rank},
            "bound_decimal": str(bound_decimal),
            "inequality_checked_exactly_in_Q_sqrt2": bound_holds,
            "exponent_histogram": dict(sorted(exponents.items())),
        })
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_suffix(".json"))
    arguments = parser.parse_args()
    report = {
        "description": "Two small exact consistency checks; not proofs of the general theorems.",
        "complete_common_rank_profile": check_complete_profile(),
        "forest_rank_moment_checks": check_moments(),
    }
    arguments.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    profile = report["complete_common_rank_profile"]
    print(f"Common positive tensor: {profile['tests_in_complete_family']}/256 full-rank tests; seed {profile['successful_seed']}.")
    print(f"Forest moments: {len(report['forest_rank_moment_checks'])} exact inequalities passed.")
    print(f"Saved {arguments.output}")


if __name__ == "__main__":
    main()
