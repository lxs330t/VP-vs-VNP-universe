"""Exact finite checks for the Round 6 Boolean projection note.

No floating arithmetic; deterministic seed. This is a sanity check, not the
proof of the general degree/auxiliary/branch tradeoff.
"""
from itertools import combinations
from random import Random
import json


def add(a, b):
    return a ^ b


def mul(a, b):
    out = set()
    for x in a:
        for y in b:
            z = x | y
            if z in out:
                out.remove(z)
            else:
                out.add(z)
    return frozenset(out)


def evaluate(p, x):
    return sum((x & m) == m for m in p) & 1


def degree(p):
    return max((m.bit_count() for m in p), default=-1)


def cofactor_parts(p, bit):
    a = frozenset(m ^ bit for m in p if m & bit)
    b = frozenset(m for m in p if not m & bit)
    return a, b


def eliminate(polys, bit):
    parts = [cofactor_parts(p, bit) for p in polys]
    one = frozenset({0})
    out = {mul(b, add(one, a)) for a, b in parts}
    for (a, b), (c, d) in combinations(parts, 2):
        out.add(add(mul(a, d), mul(c, b)))
    out.discard(frozenset())
    return sorted(out, key=lambda p: tuple(sorted(p)))


def monomials(n, d):
    return [m for m in range(1 << n) if m.bit_count() <= d]


def main():
    rng = Random(20261125)
    cases = evaluations = certificates = 0
    for n in range(2, 7):
        for d in range(1, min(n, 4) + 1):
            mons = monomials(n, d)
            for _ in range(30):
                polys = [frozenset(m for m in mons if rng.randrange(4) == 0)
                         for _ in range(rng.randrange(1, 7))]
                bit = 1 << (n - 1)
                out = eliminate(polys, bit)
                assert all(degree(p) <= 2 * d - 1 for p in out)
                for z in range(bit):
                    lhs = any(all(evaluate(p, z | (t * bit)) == 0 for p in polys)
                              for t in (0, 1))
                    rhs = all(evaluate(p, z) == 0 for p in out)
                    assert lhs == rhs
                    evaluations += 1
                parts = [cofactor_parts(p, bit) for p in polys]
                for p, (a, b) in zip(polys, parts):
                    assert mul(add(frozenset({0}), a), p) == mul(add(frozenset({0}), a), b)
                    certificates += 1
                for i, j in combinations(range(len(polys)), 2):
                    a, b = parts[i]
                    c, d0 = parts[j]
                    assert add(mul(a, polys[j]), mul(c, polys[i])) == add(mul(a, d0), mul(c, b))
                    certificates += 1
                cases += 1

    sharp_cases = 0
    for d in range(1, 7):
        k = 2 * d - 1
        t = 1 << k
        left = (1 << d) - 1
        right = ((1 << k) - 1) ^ left
        polys = [frozenset({t, left}), frozenset({t | right})]
        out = eliminate(polys, t)
        # Every nonzero projected equation must be the forbidden-point indicator.
        assert out == [frozenset({(1 << k) - 1})]
        sharp_cases += 1

    report = {
        "seed": 20261125,
        "random_systems": cases,
        "projected_assignments": evaluations,
        "checked_forward_certificate_identities": certificates,
        "sharp_degree_examples": sharp_cases,
        "status": "all exact checks passed"
    }
    from pathlib import Path
    Path(__file__).with_name("semantic_elimination_results.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
