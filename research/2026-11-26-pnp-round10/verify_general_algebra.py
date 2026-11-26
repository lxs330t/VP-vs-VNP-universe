"""Independent exact checks of the singular-safe parity evaluator."""

from itertools import product
from collections import Counter
from pathlib import Path
import json
import random
import time

from general_algebra import (GF2m, explicit_fingerprint, collision_expansion,
                             singular_safe_fingerprint, complementary_points,
                             odd_rainbow_circuit, elimination_pivots)
from fingerprint_solver import (BinaryField, fingerprint, literal_system,
                                evaluate_literals, extract_witness, is_witness)


def rank_gap_controls():
    field = GF2m(1, 3)
    checks = 0
    for n in range(2, 11):
        A = [(1 << i) ^ (1 << ((i + 1) % n)) for i in range(n)]
        assert complementary_points(A) == [0, (1 << n) - 1]
        for S in range(1 << n):
            top = [[((A[i] >> j) & 1) if (S >> j) & 1 else int(i == j)
                    for j in range(n)] for i in range(n)]
            lift = top + [[int(j == 0 and (S >> j) & 1) for j in range(n)]]
            with_u = [row + [int(i == n)] for i, row in enumerate(lift)]
            full = S == (1 << n) - 1
            assert len(elimination_pivots(top, field)[0]) == n - int(full)
            assert len(elimination_pivots(lift, field)[0]) == n
            assert len(elimination_pivots(with_u, field)[0]) == n + 1 - int(full)
            checks += 1
        identity = [1 << i for i in range(n)]
        assert complementary_points(identity) == [0]
        # The unit transversal and the same transversal augmented by u certify
        # both maximum-intersection ranks and the fresh-color maximum directly.
        unit_lift = [[int(i == j) for j in range(n)] for i in range(n)] + [[0] * n]
        assert len(elimination_pivots(unit_lift, field)[0]) == n
        unit_lift_u = [row + [int(i == n)] for i, row in enumerate(unit_lift)]
        assert len(elimination_pivots(unit_lift_u, field)[0]) == n + 1
    return checks


def main():
    start = time.monotonic()
    counts = Counter()
    branches = Counter()
    rng = random.Random(2611261003)
    for degree, modulus, max_r in [(1, 3, 3), (2, 7, 2)]:
        field = GF2m(degree, modulus)
        production_field = BinaryField(degree, modulus)
        for r in range(max_r + 1):
            for data in product(range(field.q), repeat=(r + 1) * r):
                B = [list(data[i * r:(i + 1) * r]) for i in range(r + 1)]
                constants_to_check = product(range(field.q), repeat=r + 1)
                for constants in constants_to_check:
                    expected = explicit_fingerprint(B, constants, field)
                    actual, info = singular_safe_fingerprint(B, constants, field, True)
                    assert actual == expected, (degree, B, constants, actual, expected, info)
                    assert fingerprint(B, constants, production_field) == expected
                    counts["production_evaluator_comparisons"] += 1
                    counts[f"exhaustive_GF{field.q}"] += 1
                    branches[info["branch"]] += 1
                constants = [rng.randrange(field.q) for _ in range(r + 1)]
                assert collision_expansion(B, constants, field) == explicit_fingerprint(B, constants, field)
                counts["minor_expansion_checks"] += 1
    for degree, modulus in [(2, 7), (3, 11), (4, 19)]:
        field = GF2m(degree, modulus)
        production_field = BinaryField(degree, modulus)
        for r in range(1, 9):
            for desired_rank in range(r + 1):
                for _ in range(12):
                    # Start with a diagonal rectangular rank-h matrix, then
                    # apply invertible elementary operations to both sides.
                    B = [[int(i == j and i < desired_rank) for j in range(r)] for i in range(r + 1)]
                    for __ in range(3 * (r + 1)):
                        a, b = rng.sample(range(r + 1), 2)
                        scale = rng.randrange(field.q)
                        B[a] = [x ^ field.mul(scale, y) for x, y in zip(B[a], B[b])]
                        if r > 1:
                            a, b = rng.sample(range(r), 2)
                            scale = rng.randrange(field.q)
                            for row in B:
                                row[a] ^= field.mul(scale, row[b])
                    constants = [rng.randrange(field.q) for _ in range(r + 1)]
                    actual, info = singular_safe_fingerprint(B, constants, field, True)
                    assert info["rank"] == desired_rank
                    assert actual == explicit_fingerprint(B, constants, field), (degree, B, constants, info)
                    assert fingerprint(B, constants, production_field) == actual
                    counts["production_evaluator_comparisons"] += 1
                    counts["rank_stratified_extension_field_checks"] += 1
                    branches[info["branch"]] += 1
    for n in range(1, 4):
        for A in product(range(1 << n), repeat=n):
            points = complementary_points(A)
            for target in range(1, 1 << n):
                expected = any((x & target).bit_count() & 1 for x in points)
                result = odd_rainbow_circuit(A, target)
                assert (result is not None) == expected
                if result:
                    assert result["witness"] in points
                    assert (result["witness"] & target).bit_count() & 1
                counts["odd_rainbow_circuit_checks"] += 1
                field = GF2m(3, 11)
                production_field = BinaryField(3, 11)
                literals, _, _ = literal_system(A, target)
                extracted = False
                for _ in range(3):
                    weights = [(rng.randrange(field.q), rng.randrange(field.q)) for __ in range(n)]
                    direct = 0
                    for x in range(1 << n):
                        if not ((x & target).bit_count() & 1):
                            continue
                        term = 1
                        for i, row in enumerate(A):
                            u, v = weights[i]
                            local = (u if not ((x >> i) & 1) else 0) ^ (v if not ((row & x).bit_count() & 1) else 0)
                            term = field.mul(term, local)
                        direct ^= term
                    assert evaluate_literals(literals, weights, production_field) == direct
                    counts["original_domain_fingerprint_checks"] += 1
                    if direct and not extracted:
                        witness, _, _ = extract_witness(A, target, literals, weights, production_field)
                        assert witness in points and is_witness(A, target, witness)
                        extracted = True
                        counts["production_witness_extractions"] += 1
    record = {"status": "PASS", "arithmetic": "exact GF(2), GF(4), GF(8), GF(16)",
              "counts": dict(counts), "evaluator_branches": dict(branches),
              "seconds": round(time.monotonic() - start, 6),
              "limits": ["The odd rainbow-circuit routine is an exponential verifier, not a new polynomial algorithm.",
                         "Finite field checks validate the singular-safe identities, not a general deterministic PIT claim."]}
    record["counts"]["lifted_rank_gap_cycle_controls"] = rank_gap_controls()
    record["seconds"] = round(time.monotonic() - start, 6)
    path = Path(__file__).with_name("general_algebra_results.json")
    path.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
