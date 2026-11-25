"""Independent exhaustive/randomized exact tests for common-tip geometry.

Run: python verify_audit_spike_geometry.py
Finite tests support but do not replace the proofs in spike_geometry.md.
"""

import json
import random
import time
from pathlib import Path

from audit_spike_geometry import (
    binary_spike, brute_count, common_tip_solve, max_rank_deficiency,
    nullspace, parity, quotient_center_solve, rank, unique_solution_core, value,
)


def check_duality(rng):
    cases = 0
    for t in range(1, 8):
        for _ in range(12):
            ncols = 2 * t
            Arows = [rng.randrange(1 << ncols) for _ in range(rng.randrange(0, ncols + 2))]
            R = rank(Arows)
            K = nullspace(Arows, ncols)
            Acols = [sum(((a >> i) & 1) << j for j, a in enumerate(Arows)) for i in range(ncols)]
            max_kernel, max_original = 0, 0
            for mask in range(1 << t):
                Jcols = sum(3 << (2 * j) for j in range(t) if mask >> j & 1)
                rho = rank(k & Jcols for k in K)
                complement_rank = rank(a for j, a in enumerate(Acols) if not (mask >> (j // 2) & 1))
                assert rho == 2 * mask.bit_count() - R + complement_rank
                max_kernel = max(max_kernel, mask.bit_count() - rho)
                original_rank = rank(a for j, a in enumerate(Acols) if mask >> (j // 2) & 1)
                max_original = max(max_original, mask.bit_count() - original_rank)
                cases += 1
            assert max_kernel == R - t + max_original
    return cases


def change_coordinates(clauses, n, rng):
    rows = [[c[0], c[1], c[2]] for c in clauses]
    # Invertible ambient changes, applied simultaneously to every normal.
    for _ in range(3 * n):
        i, j = rng.sample(range(n), 2)
        for c in rows:
            for k in range(2):
                if c[k] >> i & 1:
                    c[k] ^= 1 << j
    # Independently change the two-coordinate basis in every clause.
    for c in rows:
        if rng.randrange(2):
            c[0], c[1] = c[1], c[0]
            c[2] = ((c[2] & 1) << 1) | (c[2] >> 1)
        if rng.randrange(2):
            c[1] ^= c[0]
            c[2] ^= (c[2] & 1) << 1
    rng.shuffle(rows)
    return [tuple(c) for c in rows]


def run():
    start = time.monotonic()
    rng = random.Random(20261126)
    records = {"duality_subsets": check_duality(rng)}
    spikes = []
    for r in range(3, 8):
        clauses = binary_spike(r)
        deficiency, maximizers = max_rank_deficiency(clauses)
        assert deficiency == 1
        assert maximizers == [(1 << len(clauses)) - 1]
        solution = common_tip_solve(clauses, 2 * r)
        expected = 0 if r % 2 else 3 * 2 ** (r - 1)
        assert solution["count"] == brute_count(clauses, 2 * r) == expected
        center_solution = quotient_center_solve(clauses, 2*r)
        assert center_solution["count"] == expected and center_solution["q"] <= 2
        if r % 2:
            for i in range(len(clauses)):
                assert brute_count(clauses[:i] + clauses[i+1:], 2 * r) > 0
        spikes.append({"r": r, "clauses": len(clauses), "rank": 2*r,
                       "maximum_deficiency": deficiency, "unique_core": True,
                       "count": solution["count"], "dp_syndrome_dimension": solution["q"]})
    records["spikes"] = spikes
    affine_cases = 0
    for r in range(3, 6):
        for _ in range(24):
            clauses = binary_spike(r, [rng.randrange(4) for _ in range(2*r+1)])
            clauses = change_coordinates(clauses, 2*r, rng)
            result = common_tip_solve(clauses, 2*r)
            assert result["status"] in {"SAT", "UNSAT"}
            assert result["count"] == brute_count(clauses, 2*r)
            center_result = quotient_center_solve(clauses, 2*r)
            assert center_result["count"] == result["count"]
            if result["status"] == "SAT":
                assert all(value(c[:2], result["witness"]) != c[2] for c in clauses)
            affine_cases += 1
    records["affine_scrambled_cases"] = affine_cases
    records["unique_solution_controls"] = []
    for n in range(2, 9):
        clauses = unique_solution_core(n)
        deficiency, maximizers = max_rank_deficiency(clauses)
        assert deficiency == 1 and maximizers == [(1 << len(clauses)) - 1]
        assert brute_count(clauses, n+1) == 1
        # Outside this recognizer's scope, never a false UNSAT conclusion.
        assert common_tip_solve(clauses, n+1)["status"] == "UNSUPPORTED"
        center_result = quotient_center_solve(clauses, n+1)
        assert center_result["count"] == 1 and center_result["h"] + center_result["q"] <= 2
        records["unique_solution_controls"].append({"n":n,"variables":n+1,"clauses":n+2,
            "rank":n+1,"maximum_deficiency":1,"unique_full_core":True,"count":1})
    # A growing exact case: enumeration of 2^200 assignments is not used.
    big = common_tip_solve(binary_spike(100), 200)
    assert big["count"] == 3 * 2 ** 99 and big["q"] == 2
    records["large_supplied_then_discovered_geometry"] = {"r":100,"variables":200,
        "clauses":201,"q":big["q"],"count":str(big["count"]),"status":big["status"]}
    arbitrary_cases = 0
    for n in range(1,8):
        for _ in range(24):
            clauses = [(rng.randrange(1<<n),rng.randrange(1<<n),rng.randrange(4))
                       for _ in range(rng.randrange(0,9))]
            result = quotient_center_solve(clauses,n)
            assert result["count"] == brute_count(clauses,n)
            if result["status"] == "SAT":
                assert all(value(c[:2],result["witness"]) != c[2] for c in clauses)
            arbitrary_cases += 1
    records["quotient_center_arbitrary_cases"] = arbitrary_cases
    large_sparse = quotient_center_solve(unique_solution_core(100),101)
    assert large_sparse["count"] == 1 and large_sparse["h"] + large_sparse["q"] <= 2
    records["large_sparse_unique_solution"] = {"variables":101,"clauses":102,
        "h":large_sparse["h"],"q":large_sparse["q"],"count":1,"status":large_sparse["status"]}
    records["status"] = "PASS"
    records["seconds"] = round(time.monotonic() - start, 6)
    out = Path(__file__).with_name("audit_spike_verification.json")
    out.write_text(json.dumps(records, indent=2) + "\n")
    print(json.dumps(records, indent=2))


if __name__ == "__main__":
    run()
