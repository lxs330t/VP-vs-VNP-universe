"""Finite counterexample search; all asymptotic conclusions require separate proof."""
import json
import random
from pathlib import Path
from rank_core import coordinates, parity, rank


def critical(rows, r):
    t = len(rows)
    if rank(x for pair in rows for x in pair) != r:
        return False
    for mask in range(1, (1 << t)-1):
        if rank(x for i,p in enumerate(rows) if (mask >> i)&1 for x in p) < mask.bit_count():
            return False
    return True


def quotient_support(rows, r):
    t = len(rows)
    flat = [a for pair in rows for a in pair]
    cols = [sum(((a >> j)&1)<<i for i,a in enumerate(flat)) for j in range(r)]
    complement = []
    for i in range(2*t):
        if rank(cols + complement + [1<<i]) > len(cols)+len(complement):
            complement.append(1<<i)
    basis = cols+complement
    images = [coordinates(1<<i,basis)>>r for i in range(2*t)]
    support = {0}
    for i in range(t):
        u,v=images[2*i:2*i+2]
        support={s^a for s in support for a in (u,v,u^v)}
    missing=set(range(1<<(2*t-r)))-support
    assert len(missing)<=1
    if not missing:
        return None
    target=missing.pop()
    constant=0
    for i,c in enumerate(complement):
        if (target>>i)&1:
            constant^=c
    return constant


def alternating_pair_matrix(rows, r):
    matrix=[0]*r
    for a,b in rows:
        for i in range(r):
            if (a>>i)&1:
                matrix[i]^=b
            if (b>>i)&1:
                matrix[i]^=a
    return matrix


def main():
    rng=random.Random(476821)
    records=[]
    counterexample=None
    for r, attempts in [(3,4000),(4,3000),(5,1500),(6,500)]:
        count=holes=anisotropic=0
        for _ in range(attempts):
            rows=[]
            for i in range(r+1):
                a,b=rng.sample(range(1,1<<r),2)
                rows.append((a,b))
            if not critical(rows,r):
                continue
            count+=1
            constants=quotient_support(rows,r)
            if constants is None:
                continue
            holes+=1
            omega=alternating_pair_matrix(rows,r)
            if not any(omega):
                continue
            anisotropic+=1
            touched=[sum(bool(parity(a&v) or parity(b&v)) for a,b in rows)
                     for v in range(1,1<<r)]
            if min(touched)>2:
                counterexample={"rank":r,"rows":rows,"constants":constants,
                                "minimum_affected_clauses":min(touched),"omega":omega}
                break
        records.append({"rank":r,"attempts_budget":attempts,
                        "critical_checked":count,"punctured":holes,
                        "anisotropic_punctured":anisotropic})
        if counterexample:
            break
    result={"status":"FINITE_SEARCH_ONLY","records":records,
            "counterexample_to_low_direction_or_isotropy":counterexample}
    Path(__file__).with_name("critical_geometry_search.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
