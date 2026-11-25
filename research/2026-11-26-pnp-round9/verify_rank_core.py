"""Independent finite checks for rank_core.py; exponential oracles stay here."""

from __future__ import annotations

import itertools
import json
import random
from pathlib import Path

from rank_core import Clause, all_solutions, parity, preprocess, restrict_affine


def literal_span(rows):
    """Set enumeration, deliberately not Gaussian elimination."""
    span = {0}
    for row in rows:
        span |= {value ^ row for value in tuple(span)}
    return span


def brute_deficiency(clauses):
    t = len(clauses)
    best = -1
    maximizers = []
    for mask in range(1 << t):
        rows = [row for j, clause in enumerate(clauses) if (mask >> j) & 1
                for row in clause.rows]
        rho = len(literal_span(rows)).bit_length() - 1
        delta = mask.bit_count() - rho
        if delta > best:
            best, maximizers = delta, [mask]
        elif delta == best:
            maximizers.append(mask)
    intersection = (1 << t) - 1
    for mask in maximizers:
        intersection &= mask
    return best, tuple(j for j in range(t) if (intersection >> j) & 1)


def fingerprint_support(clauses, dimension):
    """Formal coefficients of sum_z prod_j(sum_i lambda_ji ell_ji(z)).

    Every occurrence gets its own formal variable; a bit mask selects one
    occurrence from each two-form clause. This is an exponential oracle,
    not an implementation of the source paper's FPT evaluation algorithm.
    """
    support = []
    for choice in range(1 << len(clauses)):
        solutions = [point for point in range(1 << dimension)
                     if all(clause.values(point)[(choice >> j) & 1]
                            for j, clause in enumerate(clauses))]
        if len(solutions) & 1:
            assert len(solutions) == 1  # A nonempty affine fiber has power-of-two size.
            support.append((choice, solutions[0]))
    return support


def check_instance(clauses, dimension, check_deficiency=True):
    reduction = preprocess(clauses, dimension)
    if check_deficiency:
        delta, core = brute_deficiency(clauses)
        assert reduction.deficiency == delta
        assert reduction.core_indices == core
    original_solutions = all_solutions(clauses, dimension)
    core_solutions = all_solutions(reduction.core_clauses, reduction.core_dimension)
    formal_support = fingerprint_support(reduction.core_clauses, reduction.core_dimension)
    assert bool(formal_support) == bool(core_solutions)
    assert all(point in core_solutions for _, point in formal_support)
    projected_solutions = {reduction.project(point) for point in original_solutions}
    assert projected_solutions == set(core_solutions)
    origin = reduction.section(0)
    directions = [reduction.section(1 << i) ^ origin
                  for i in range(reduction.core_dimension)]
    outside = set(range(len(clauses))) - set(reduction.core_indices)
    for core_point in range(1 << reduction.core_dimension):
        point = reduction.section(core_point)
        assert reduction.project(point) == core_point
        assert all(clauses[j].satisfied(point) for j in outside)
        assert all(clauses[j].values(point) == reduction.core_clauses[i].values(core_point)
                   for i, j in enumerate(reduction.core_indices))
        expected = origin
        for i, vector in enumerate(directions):
            if (core_point >> i) & 1:
                expected ^= vector
        assert point == expected
        if core_point in core_solutions:
            assert reduction.extend(core_point) in original_solutions
    exponent = dimension - len(clauses) + reduction.deficiency
    assert exponent >= 0
    for core_point in core_solutions:
        fiber = [point for point in original_solutions if reduction.project(point) == core_point]
        assert len(fiber) >= 1 << exponent
    assert len(original_solutions) >= (1 << exponent) * len(core_solutions)
    assert len(original_solutions) <= (1 << (dimension-reduction.core_dimension)) * len(core_solutions)
    return reduction


def chain(n, satisfiable):
    clauses = [Clause((1, 0))]
    clauses += [Clause((1 << i, 1 << (i+1)), (1, 0)) for i in range(n-1)]
    clauses.append(Clause((1 << (n-1), 0), (0 if satisfiable else 1, 0)))
    return tuple(clauses)


def hyperplane(normal, rhs, dimension):
    assert normal
    pivot = normal.bit_length()-1
    offset = rhs << pivot
    columns = [(1 << i) | (((normal >> i) & 1) << pivot)
               for i in range(dimension) if i != pivot]
    return offset, columns


def main():
    counts = {}
    for dimension, length in ((0, 3), (1, 3), (2, 2)):
        one_clause = [Clause((a, b), (c0, c1))
                      for a in range(1 << dimension) for b in range(1 << dimension)
                      for c0 in (0, 1) for c1 in (0, 1)]
        count = 0
        for clauses in itertools.product(one_clause, repeat=length):
            check_instance(clauses, dimension)
            count += 1
        counts[f"exhaustive_d{dimension}_t{length}"] = count

    rng = random.Random(2601126)
    random_count = 1200
    affine_count = 0
    restriction_count = 0
    core_branch_count = 0
    for trial in range(random_count):
        dimension = rng.randrange(7)
        length = rng.randrange(8)
        clauses = tuple(Clause((rng.randrange(1 << dimension), rng.randrange(1 << dimension)),
                               (rng.randrange(2), rng.randrange(2)))
                        for _ in range(length))
        reduction = check_instance(clauses, dimension)
        if trial < 240:
            columns = [1 << i for i in range(dimension)]
            for _ in range(4*dimension):
                if dimension > 1:
                    i, j = rng.sample(range(dimension), 2)
                    columns[i] ^= columns[j]
            offset = rng.randrange(1 << dimension)
            transformed = restrict_affine(clauses, offset, columns)
            other = check_instance(transformed, dimension)
            assert other.deficiency == reduction.deficiency
            assert other.core_indices == reduction.core_indices
            for point in range(1 << dimension):
                image = offset
                for i, col in enumerate(columns):
                    if (point >> i) & 1:
                        image ^= col
                assert [clause.values(point) for clause in transformed] == [clause.values(image) for clause in clauses]
            affine_count += 1

            keep = rng.randrange(dimension+1)
            restricted = restrict_affine(clauses, offset, columns[:keep])
            check_instance(restricted, keep)
            for point in range(1 << keep):
                image = offset
                for i, col in enumerate(columns[:keep]):
                    if (point >> i) & 1:
                        image ^= col
                assert all(c.satisfied(point) for c in restricted) == all(c.satisfied(image) for c in clauses)
            restriction_count += 1
        if trial < 200 and reduction.deficiency:
            for j in reduction.core_indices:
                for alpha in (1, 2, 3):
                    normal = constant = 0
                    for a in (0, 1):
                        if (alpha >> a) & 1:
                            normal ^= clauses[j].rows[a]
                            constant ^= clauses[j].constants[a]
                    if not normal:
                        continue
                    offset, columns = hyperplane(normal, 1 ^ constant, dimension)
                    remaining = tuple(c for i, c in enumerate(clauses) if i != j)
                    child = restrict_affine(remaining, offset, columns)
                    assert preprocess(child, dimension-1).deficiency == reduction.deficiency
                    core_branch_count += 1
    counts["random_full_semantics"] = random_count
    counts["invertible_affine_covariance"] = affine_count
    counts["conditional_affine_restrictions"] = restriction_count
    counts["single_core_clause_branch_preserves_deficiency"] = core_branch_count

    # The source fingerprint criterion needs the matched full-rank core.
    # Applying it directly to x OR y would produce the zero polynomial,
    # although the clause has three satisfying assignments.
    raw_clause = (Clause((1, 2)),)
    assert len(all_solutions(raw_clause, 2)) == 3
    assert fingerprint_support(raw_clause, 2) == []
    counts["raw_fingerprint_counterexample"] = 1
    counts["core_fingerprint_equivalence"] = 64 + 4096 + 4096 + random_count + affine_count + restriction_count

    # Arbitrarily long minimum maximum-deficiency cores can have delta*=1.
    chain_records = []
    for n in (1, 2, 3, 5, 10, 24):
        for satisfiable in (False, True):
            clauses = chain(n, satisfiable)
            reduction = preprocess(clauses, n)
            assert reduction.deficiency == 1
            assert reduction.core_indices == tuple(range(n+1))
            assert reduction.core_dimension == n
            if n <= 10:
                solutions = all_solutions(clauses, n)
                assert solutions == ([2**n-1] if satisfiable else [])
            else:
                assert all(c.satisfied(2**n-1) for c in clauses) == satisfiable
            chain_records.append({"dimension": n, "core_size": n+1,
                                  "deficiency": 1, "satisfiable": satisfiable})

    report = {
        "status": "PASS", "arithmetic": "exact F2 integer masks",
        "checks": counts, "large_core_controls": chain_records,
        "limits": ["Finite checks do not replace the proofs.",
                   "No general core SAT solver is implemented.",
                   "Core preprocessing preserves existence and an affine witness section, not exact counts."]
    }
    output = Path(__file__).with_name("rank_core_results.json")
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
