#!/usr/bin/env python3
"""Exact finite checks for BOOLEAN_GLOBAL_INTERFACE.md; no external packages.

The general statements are proved in the note. These checks compare independent
representations: double permutations, branch permanents, SAT assignments,
squarefree-state DP, occupation-number contraction, and support-type feasibility.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations, product
from math import factorial, prod
from pathlib import Path
from random import Random
import json


def permanent(a):
    n = len(a)
    return sum(prod(a[i][p[i]] for i in range(n))
               for p in permutations(range(n)))


def lambda_permutations(matrices):
    q = len(matrices)
    pp = list(permutations(range(q)))
    return sum(prod(matrices[i][p[i]][t[i]] for i in range(q))
               for p in pp for t in pp)


def matrices_from_local_decompositions(parts):
    q = len(parts)
    return [[[sum(u[j] * v[k] for u, v in parts[i])
              for k in range(q)] for j in range(q)] for i in range(q)]


def lambda_branch_permanents(parts):
    total = 0
    for choices in product(*(range(len(p)) for p in parts)):
        u = [parts[i][a][0] for i, a in enumerate(choices)]
        v = [parts[i][a][1] for i, a in enumerate(choices)]
        total += permanent(u) * permanent(v)
    return total


def squarefree_dp(factors, q):
    states = {(0, 0): 1}
    max_states = 1
    for terms in factors:
        nxt = defaultdict(int)
        for (ym, zm), value in states.items():
            for y, z, weight in terms:
                if not ((ym >> y) & 1) and not ((zm >> z) & 1):
                    nxt[ym | (1 << y), zm | (1 << z)] += value * weight
        states = nxt
        max_states = max(max_states, len(states))
    full = (1 << q) - 1
    return states.get((full, full), 0), max_states


def two_term_feasible(factors):
    """Conflict 2-SAT; node 2*i+a means factor i selects option a."""
    q = len(factors)
    if any(not f for f in factors):
        return False
    options = [f if len(f) == 2 else [f[0], f[0]] for f in factors]
    assert all(len(f) <= 2 for f in factors)
    reach = [[i == j for j in range(2 * q)] for i in range(2 * q)]
    for i in range(q):
        for j in range(i):
            for a, (yi, zi, _) in enumerate(options[i]):
                for b, (yj, zj, _) in enumerate(options[j]):
                    if yi == yj or zi == zj:
                        reach[2 * i + a][2 * j + 1 - b] = True
                        reach[2 * j + b][2 * i + 1 - a] = True
    for k in range(2 * q):
        for i in range(2 * q):
            if reach[i][k]:
                for j in range(2 * q):
                    reach[i][j] |= reach[k][j]
    return not any(reach[2*i][2*i+1] and reach[2*i+1][2*i] for i in range(q))


def sat_gadget(clauses):
    occurrences = defaultdict(list)
    for c, clause in enumerate(clauses):
        assert len(clause) == 3
        for pos, lit in enumerate(clause):
            occurrences[abs(lit)].append((c, pos, lit))
    occ = [o for var in sorted(occurrences) for o in occurrences[var]]
    index = {(c, p): j for j, (c, p, _) in enumerate(occ)}
    length, m = len(occ), len(clauses)
    q = 2 * length
    factors = []
    for var in sorted(occurrences):
        rows = [index[c, p] for c, p, _ in occurrences[var]]
        for j, row in enumerate(rows):
            # z_T = 2*row, z_F = 2*row+1.
            factors.append([(row, 2 * row + 1, 1),
                            (rows[(j + 1) % len(rows)], 2 * row, 1)])
    for c, clause in enumerate(clauses):
        factors.append([(length + c, 2 * index[c, p] + (lit < 0), 1)
                        for p, lit in enumerate(clause)])
    for h in range(length - m):
        factors.append([(length + m + h, z, 1) for z in range(q)])
    assert len(factors) == q
    return factors, q, length


def assignment_formula(clauses):
    variables = sorted({abs(x) for c in clauses for x in c})
    weighted_sum = 0
    sat_assignments = 0
    for values in product((False, True), repeat=len(variables)):
        assignment = dict(zip(variables, values))
        counts = [sum(assignment[abs(lit)] == (lit > 0) for lit in c)
                  for c in clauses]
        weighted_sum += prod(counts)
        sat_assignments += all(counts)
    return factorial(2 * len(clauses)) * weighted_sum, sat_assignments


def incr(t, j):
    return t[:j] + (t[j] + 1,) + t[j + 1:]


def occupation_f(c_matrices, r, s):
    result = {((0,) * r, (0,) * s): 1}
    for c in c_matrices:
        nxt = defaultdict(int)
        for (alpha, beta), value in result.items():
            for a in range(r):
                for b in range(s):
                    if c[a][b]:
                        nxt[incr(alpha, a), incr(beta, b)] += value * c[a][b]
        result = {key: value for key, value in nxt.items() if value}
    return result


def occupation_h(rows):
    rank = len(rows[0])
    result = {(0,) * rank: 1}
    for row in rows:
        nxt = defaultdict(int)
        for alpha, value in result.items():
            for a, weight in enumerate(row):
                if weight:
                    nxt[incr(alpha, a)] += value * weight
        result = {key: value for key, value in nxt.items() if value}
    return result


def lambda_dictionary(u, v, c_matrices):
    r, s = len(u[0]), len(v[0])
    f, hu, hv = occupation_f(c_matrices, r, s), occupation_h(u), occupation_h(v)
    return sum(value * prod(factorial(x) for x in alpha)
               * prod(factorial(x) for x in beta)
               * hu.get(alpha, 0) * hv.get(beta, 0)
               for (alpha, beta), value in f.items())


def expand_dictionary(u, v, c_matrices):
    q, r, s = len(u), len(u[0]), len(v[0])
    return [[[sum(u[j][a] * c[a][b] * v[k][b]
                  for a in range(r) for b in range(s))
              for k in range(q)] for j in range(q)] for c in c_matrices]


def convolve(f, g):
    out = defaultdict(int)
    for (a, b), x in f.items():
        for (c, d), y in g.items():
            aa = tuple(p + q for p, q in zip(a, c))
            bb = tuple(p + q for p, q in zip(b, d))
            out[aa, bb] += x * y
    return {key: value for key, value in out.items() if value}


def support_type_feasible(u, v, c_matrices):
    """Small-instance exact enumeration of the integer type margins, not Lenstra."""
    r, s = len(u[0]), len(v[0])
    yy = Counter(tuple(a for a, x in enumerate(row) if x > 0) for row in u)
    zz = Counter(tuple(b for b, x in enumerate(row) if x > 0) for row in v)
    ee = Counter(tuple((a, b) for a in range(r) for b in range(s) if c[a][b] > 0)
                 for c in c_matrices)
    es, ys, zs = list(ee), list(yy), list(zz)
    allowed = [[(j, k) for j, y in enumerate(ys) for k, z in enumerate(zs)
                if any(a in y and b in z for a, b in e)] for e in es]

    @lru_cache(None)
    def rec(ec, yc, zc):
        if not any(ec):
            return not any(yc) and not any(zc)
        i = next(i for i, count in enumerate(ec) if count)
        en = list(ec)
        en[i] -= 1
        for j, k in allowed[i]:
            if yc[j] and zc[k]:
                yn, zn = list(yc), list(zc)
                yn[j] -= 1
                zn[k] -= 1
                if rec(tuple(en), tuple(yn), tuple(zn)):
                    return True
        return False

    return rec(tuple(ee[e] for e in es), tuple(yy[y] for y in ys),
               tuple(zz[z] for z in zs))


def main():
    rng = Random(20261125)
    result = {"seed": 20261125, "status": "passed", "checks": {}}
    counter = [[[1, 0], [0, 1]], [[0, 1], [1, 0]]]
    assert lambda_permutations(counter) == 0
    triples = [(i, j, k) for i in range(2) for j in range(2) for k in range(2)
               if counter[i][j][k]]
    for x, y in ((0, 1), (0, 2), (1, 2)):
        projection = [[int(any(t[x] == a and t[y] == b for t in triples))
                       for b in range(2)] for a in range(2)]
        assert permanent(projection) > 0
    for axis in range(3):
        assert all(sum(t[axis] == j for t in triples) == 2 for j in range(2))
    result["checks"]["minimal_synchronization_counterexample"] = {
        "coefficient": 0, "all_pair_projections_match": True,
        "fractional_matching_each_edge": "1/2"}

    branch_cases = 0
    for q in range(1, 5):
        for rep in range(10):
            parts = [[([rng.randrange(3) for _ in range(q)],
                       [rng.randrange(3) for _ in range(q)])
                      for _ in range(1 + (rep + i) % 2)] for i in range(q)]
            assert lambda_permutations(matrices_from_local_decompositions(parts)) \
                == lambda_branch_permanents(parts)
            branch_cases += 1
    result["checks"]["branch_identity_cases"] = branch_cases

    two_term_cases = 0
    for q in range(1, 5):
        for rep in range(10):
            factors = [[(rng.randrange(q), rng.randrange(q), 1)
                        for _ in range(1 + (rep + i) % 2)] for i in range(q)]
            direct, _ = squarefree_dp(factors, q)
            assert (direct > 0) == two_term_feasible(factors)
            two_term_cases += 1
    result["checks"]["two_term_conflict_2sat_cases"] = two_term_cases

    formulas = [
        [(1, 1, 1)], [(1, -1, 2)], [(1, 2, 3)],
        [(1, 1, 1), (-1, -1, -1)],
        [(1, 2, -1), (-2, 3, 3)],
        [(1, 2, 3), (-1, -2, -3)],
        [(1, 2, 3), (-1, 2, -3), (-2, -3, 1)],
    ]
    for _ in range(20):
        m = rng.choice((1, 2, 3))
        formulas.append([tuple(rng.choice((-1, 1)) * rng.randint(1, 3)
                               for _ in range(3)) for _ in range(m)])
    sat_results = []
    for clauses in formulas:
        factors, q, length = sat_gadget(clauses)
        observed, state_peak = squarefree_dp(factors, q)
        expected, sat_count = assignment_formula(clauses)
        assert observed == expected
        assert (observed > 0) == (sat_count > 0)
        # Explicit local rank-one or two-term decomposition is built in.
        assert all(len(factors[i]) == 2 for i in range(length))
        assert all(len({y for y, z, w in f}) == 1 for f in factors[length:])
        sat_results.append({"clauses": clauses, "q": q, "coefficient": observed,
                            "sat_assignments": sat_count, "peak_dp_states": state_peak})
    result["checks"]["sat_gadget_cases"] = sat_results

    dictionary_cases, type_cases, merge_cases = 0, 0, 0
    for q in range(1, 5):
        for r, s in ((1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (3, 2)):
            for signed in (False, True):
                low = -1 if signed else 0
                u = [[rng.randrange(low, 3) for _ in range(r)] for _ in range(q)]
                v = [[rng.randrange(low, 3) for _ in range(s)] for _ in range(q)]
                cs = [[[rng.randrange(low, 3) for _ in range(s)] for _ in range(r)]
                      for _ in range(q)]
                brute = lambda_permutations(expand_dictionary(u, v, cs))
                assert brute == lambda_dictionary(u, v, cs)
                dictionary_cases += 1
                cut = q // 2
                assert occupation_f(cs, r, s) == convolve(
                    occupation_f(cs[:cut], r, s), occupation_f(cs[cut:], r, s))
                merge_cases += 1
                if not signed:
                    assert (brute > 0) == support_type_feasible(u, v, cs)
                    type_cases += 1
    identity = [[1, 0], [0, 1]]
    assert not support_type_feasible(identity, identity, counter)
    result["checks"]["shared_dictionary_cases"] = dictionary_cases
    result["checks"]["merge_closure_cases"] = merge_cases
    result["checks"]["nonnegative_support_type_cases"] = type_cases + 1
    output = Path(__file__).with_name("BOOLEAN_INTERFACE_VERIFICATION.json")
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "passed", "branch_cases": branch_cases,
                      "two_term_2sat_cases": two_term_cases,
                      "sat_cases": len(formulas), "dictionary_cases": dictionary_cases,
                      "merge_cases": merge_cases, "type_cases": type_cases + 1,
                      "report": str(output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
