"""Exact finite audit of the AGJ seven-coordinate cyclic-cover control.

The source example is classical; see spike_geometry.md section 8.
Enumeration of all small centers here is an audit, not a polynomial
discovery claim for general input dimension.
"""

import json
import time
from pathlib import Path

from audit_spike_geometry import (
    brute_count, build_quotient_center, canonical_basis,
    discover_quotient_center, max_rank_deficiency, parity, rank,
)


CLAUSES = [(1,7,3),(2,14,3),(4,28,3),(8,56,3),
           (16,15,1),(32,30,1),(63,60,0)]


def cyclic_matrix(group_size=1):
    rows = []
    for g in range(7):
        neighbors = sum(((1 << group_size)-1) << (((g+d)%7)*group_size)
                        for d in (1,2))
        rows.extend((1 << (g*group_size+a)) ^ neighbors
                    for a in range(group_size))
    return rows


def belongs_to_K(rows, w):
    return all(not (w >> i & 1) or parity(a & w) == 0
               for i, a in enumerate(rows))


def run():
    start = time.monotonic()
    A = cyclic_matrix()
    K = [w for w in range(128) if belongs_to_K(A,w)]
    assert len(K) == 8 and all(w == 0 or w.bit_count() == 4 for w in K)
    assert rank(K) == 6
    assert max_rank_deficiency(CLAUSES) == (1,[127])
    assert brute_count(CLAUSES,6) == 0
    assert rank(a for c in CLAUSES for a in c[:2]) == 6
    min_occurrence = min(sum(bool(parity(a&v) or parity(b&v))
                             for a,b,c in CLAUSES) for v in range(1,64))
    assert min_occurrence == 3
    omega = []
    for i in range(6):
        row = 0
        for a,b,c in CLAUSES:
            if a >> i & 1:
                row ^= b
            if b >> i & 1:
                row ^= a
        omega.append(row)
    assert omega == [42,1,40,5,32,21]

    discovered = discover_quotient_center(CLAUSES,6)
    assert len(discovered.center) + len(discovered.relations) == 8
    centers = {()}
    centers.update((a,) for a in range(1,64))
    centers.update(canonical_basis([a,b],6)
                   for a in range(1,64) for b in range(a+1,64))
    assert len(centers) == 715
    best = None
    qualifying = 0
    for U in centers:
        dec = build_quotient_center(CLAUSES,6,U)
        h,q = len(dec.center),len(dec.relations)
        savings = len(CLAUSES)-dec.local_dimension
        qualifying += savings >= h-1
        score = (h+q,q,h,U)
        if best is None or score < best:
            best = score
    assert qualifying == 0 and best == (6,4,2,(1,28))

    A2 = cyclic_matrix(2)
    valid = 0
    projected = set()
    for w in range(1 << 14):
        if not belongs_to_K(A2,w):
            continue
        valid += 1
        p = sum(parity((w >> (2*g)) & 3) << g for g in range(7))
        assert belongs_to_K(A,p) and parity(w) == parity(p) == 0
        projected.add(p)
    assert projected == set(K)

    record = {
        "clauses":CLAUSES,"rank":6,"maximum_deficiency":1,
        "unique_full_core":True,"count":0,
        "K_size":len(K),"K_span_dimension":rank(K),
        "minimum_direction_occurrence":min_occurrence,
        "paired_alternating_form_normal_rows":omega,
        "input_center_min_cost":8,
        "ambient_centers_dim_at_most_two":715,
        "qualifying_high_savings_centers":qualifying,
        "best_ambient_center":{"basis":list(best[3]),"h":2,"q":4,"cost":6},
        "blowup_m2":{"assignments_checked":1 << 14,"K_size":valid,
                     "projected_K_size":len(projected),"odd_parity_count":0},
        "status":"PASS","seconds":round(time.monotonic()-start,6),
    }
    Path(__file__).with_name("cyclic_cover_control_verification.json").write_text(
        json.dumps(record,indent=2)+"\n")
    print(json.dumps(record,indent=2))


if __name__ == "__main__":
    run()
