"""Exact finite control for the dense-direction theorem in core_preprocessing."""

import json
import random
from pathlib import Path

from rank_core import Clause, parity, preprocess, rank


def main():
    r = 15
    m = r + 1
    rng = random.Random(2611261501)
    for attempt in range(1, 101):
        clauses = tuple(Clause((rng.randrange(1 << r), rng.randrange(1 << r)), (1, 0))
                        for _ in range(m))
        if any(rank(clause.rows) != 2 for clause in clauses):
            continue
        reduction = preprocess(clauses, r)
        if reduction.deficiency != 1 or reduction.core_indices != tuple(range(m)):
            continue
        activities = [sum(any(parity(row & v) for row in clause.rows) for clause in clauses)
                      for v in range(1, 1 << r)]
        if min(activities) > m/8:
            break
    else:
        raise AssertionError("no finite control found in the predetermined search budget")

    # Verify the Hall inequalities directly, not just through the core output.
    hall_checks = 0
    for mask in range((1 << m)-1):
        rows = [row for j, clause in enumerate(clauses) if (mask >> j) & 1
                for row in clause.rows]
        assert rank(rows) >= mask.bit_count()
        hall_checks += 1
    assert rank(row for clause in clauses for row in clause.rows) == r
    assert all(clause.satisfied(0) for clause in clauses)
    worst_direction = activities.index(min(activities)) + 1
    result = {
        "status": "PASS", "dimension": r, "clause_count": m,
        "max_rank_deficiency": 1, "minimum_core": list(range(m)),
        "nonzero_directions_checked": len(activities),
        "minimum_active_clauses": min(activities), "example_minimizer": worst_direction,
        "proper_subfamilies_checked": hall_checks,
        "known_satisfying_assignment": 0,
        "rows": [list(clause.rows) for clause in clauses],
        "constants": [[1, 0] for _ in clauses], "seed": 2611261501,
        "attempt": attempt,
        "interpretation": "No low-occurrence direction is forced by deficiency one; this example is easy because zero is a known witness."
    }
    Path(__file__).with_name("dense_direction_results.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
