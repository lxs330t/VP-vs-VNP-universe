"""Exact finite checks of the elementary balanced-chain construction.

The all-k proof is in the report. These tests check actual common type families,
not a separately chosen chain family for each coloring. Standard library only.
"""
from functools import lru_cache
from itertools import combinations
from math import comb
import json


@lru_cache(None)
def family(ordered):
    m = len(ordered)
    if m == 0:
        return frozenset({frozenset()})
    if m == 2:
        return frozenset({frozenset(), frozenset(ordered[:1]), frozenset(ordered)})
    assert m >= 4 and m % 2 == 0
    ell = 2 * (m // 4)
    result = set()
    for start in range(m):
        chosen = frozenset(ordered[(start + j) % m] for j in range(ell))
        left = tuple(x for x in ordered if x in chosen)
        right = tuple(x for x in ordered if x not in chosen)
        result.update(family(left))
        result.update(chosen | s for s in family(right))
    return frozenset(result)


def check(k):
    e = frozenset(range(k))
    f = family(tuple(range(k)))
    by_size = [sorted((s for s in f if len(s) == j), key=lambda s: tuple(sorted(s)))
               for j in range(k + 1)]
    all_reachable = {frozenset()}
    for layer in by_size[1:]:
        for s in layer:
            assert any(s - {x} in all_reachable for x in s)
            all_reachable.add(s)
    all_coreachable = {e}
    for layer in reversed(by_size[:-1]):
        for s in layer:
            assert any(s | {x} in all_coreachable for x in e - s)
            all_coreachable.add(s)
    checked = 0
    for half in combinations(range(k), k // 2):
        a = frozenset(half)
        reached = {frozenset()}
        for layer in by_size[1:]:
            for s in layer:
                if abs(2 * len(s & a) - len(s)) <= 1:
                    if any(s - {x} in reached for x in s):
                        reached.add(s)
        assert e in reached, (k, half)
        checked += 1
    assert checked == comb(k, k // 2)
    return {
        "k": k, "common_type_count": len(f),
        "types_by_layer": [len(layer) for layer in by_size],
        "balanced_colorings_checked": checked,
        "all_colorings_have_one_balanced_chain": True,
        "all_types_reachable_and_coreachable": True,
    }


if __name__ == "__main__":
    print(json.dumps({
        "checks": [check(k) for k in (2, 4, 6, 8, 10, 12)],
        "scope": "Finite exact verification; the report supplies the general proof."
    }, indent=2))
