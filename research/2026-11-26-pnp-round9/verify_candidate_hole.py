"""Independent exhaustive support oracle for deterministic candidate-hole charts."""
import itertools
import json
import random
from pathlib import Path

from candidate_hole import construct_cover
from rank_core import Clause, parity, rank


def critical(rows, r):
    t = len(rows)
    if t != r + 1 or rank(x for pair in rows for x in pair) != r:
        return False
    # Deliberately exponential independent precondition oracle, used only here.
    for mask in range(1 << t):
        if mask == (1 << t) - 1:
            continue
        if rank(x for i, pair in enumerate(rows) if (mask >> i) & 1 for x in pair) < mask.bit_count():
            return False
    return True


def audit(rows, all_constants=False):
    t = len(rows)
    r = t - 1
    cover = construct_cover([Clause(tuple(pair)) for pair in rows], r)
    missing = []
    for target in range(1 << cover.quotient_dimension):
        brute = []
        for point in range(1 << r):
            values = cover.canonical_values(point, target)
            if all(values[2*i] or values[2*i+1] for i in range(t)):
                brute.append(point)
        result = cover.witness(target)
        if not brute:
            missing.append(target)
        if target == cover.candidate:
            assert result is None  # UNKNOWN on both YES and NO candidates.
        else:
            assert result in brute
        for chart in cover.charts:
            selected_solutions = [point for point in range(1 << r)
                                  if all(parity(a & point) ^ parity(b & target)
                                         for a, b in zip(chart.selected_rows,
                                                         chart.selected_target_rows))]
            assert len(selected_solutions) == int(chart.covers(target))
    assert missing in ([], [cover.candidate])
    if all_constants:
        for constants in range(1 << (2*t)):
            result = cover.witness_for_constants(constants)
            if result is not None:
                for i, pair in enumerate(rows):
                    assert any(parity(row & result) ^ ((constants >> (2*i+j)) & 1)
                               for j, row in enumerate(pair))
    return "punctured" if missing else "full"


def main():
    counts = {"full": 0, "punctured": 0}
    exact_by_rank = {}
    for r in range(3):
        count = 0
        t = r + 1
        for flat in itertools.product(range(1 << r), repeat=2*t):
            rows = tuple(zip(flat[::2], flat[1::2]))
            if critical(rows, r):
                counts[audit(rows, all_constants=(r <= 1))] += 1
                count += 1
        exact_by_rank[str(r)] = count
    rng = random.Random(20261126)
    random_counts = {}
    for r, goal in [(3, 35), (4, 25), (5, 15), (6, 8)]:
        accepted = 0
        while accepted < goal:
            rows = tuple((rng.randrange(1 << r), rng.randrange(1 << r))
                         for _ in range(r+1))
            if critical(rows, r):
                counts[audit(rows)] += 1
                accepted += 1
        random_counts[str(r)] = accepted
    # A full image for which the algorithm must not label its candidate NO.
    full_control = audit(((1, 2), (1, 3), (2, 3)), all_constants=True)
    assert full_control == "full"
    # Fano normal-plane core: r=6,t=7, no nonzero common-kernel escape.
    fano_rows = tuple((v, v << 3) for v in range(1, 8))
    assert critical(fano_rows, 6)
    fano = audit(fano_rows)
    assert fano == "punctured"
    result = {"status": "PASS", "exhaustive_normal_arrangements_by_rank": exact_by_rank,
              "random_critical_arrangements_by_rank": random_counts,
              "all_targets_checked": True, "chart_singleton_identities_checked": True,
              "support_types": counts, "full_candidate_must_remain_unknown": full_control,
              "fano_control": fano}
    Path(__file__).with_name("candidate_hole_results.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
