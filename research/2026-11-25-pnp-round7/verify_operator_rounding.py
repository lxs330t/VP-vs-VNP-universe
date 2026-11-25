"""Finite exact checks of sequential rounding and correlation leakage identities."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import random

from certified_operator_rounding import (
    add, commutator_bound, dephase, expected_violations,
    extract_if_cost_below_one, extract_from_operators, identity, local_failure_probability,
    local_to_global_bound, matrix, multiply, projector, scale, selected,
    trace, transpose, validate_model,
)


def inverse(a):
    n = len(a)
    rows = [list(a[i]) + list(identity(n)[i]) for i in range(n)]
    for col in range(n):
        pivot = next((j for j in range(col, n) if rows[j][col]), None)
        if pivot is None:
            return None
        rows[col], rows[pivot] = rows[pivot], rows[col]
        d = rows[col][col]
        rows[col] = [v/d for v in rows[col]]
        for j in range(n):
            if j != col:
                d = rows[j][col]
                rows[j] = [v-d*w for v, w in zip(rows[j], rows[col])]
    return matrix(row[n:] for row in rows)


def reflection(t):
    a, b = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    return matrix(((a, b), (b, -a)))


def enumerate_distribution(rho, operators):
    outcomes = [((), rho)]
    for x in operators:
        outcomes = [(bits+(b,), selected(projector(x, b), state))
                    for bits, state in outcomes for b in (0, 1)]
    return {bits: trace(state) for bits, state in outcomes if trace(state)}


def violation(bits, clause):
    return int(all(bits[i] == b for i, b in clause))


def main():
    rng = random.Random(2026112509)
    random_models = 0
    local_global_checks = 0
    witness_checks = 0
    optimized_state_witnesses = 0
    for _ in range(80):
        n = rng.randrange(1, 6)
        operators = tuple(reflection(F(rng.randrange(-4, 5), rng.randrange(1, 7)))
                          for _ in range(n))
        p = F(rng.randrange(0, 11), 10)
        rho = matrix(((p, 0), (0, 1-p)))
        clauses = []
        for _ in range(rng.randrange(0, 7)):
            scope = rng.sample(range(n), rng.randrange(1, min(3, n)+1))
            clauses.append(tuple(sorted((i, rng.randrange(2)) for i in scope)))
        clauses = tuple(clauses)
        validate_model(rho, operators, clauses)
        dist = enumerate_distribution(rho, operators)
        assert sum(dist.values(), F(0)) == 1
        exact = sum(prob*sum(violation(bits, c) for c in clauses)
                    for bits, prob in dist.items())
        actual = expected_violations(rho, operators, clauses)
        assert exact == actual
        local, disturbance, upper = local_to_global_bound(rho, operators, clauses)
        assert actual <= upper
        for clause in clauses:
            global_failure = sum(prob*violation(bits, clause) for bits, prob in dist.items())
            e = local_failure_probability(rho, operators, clause)
            support = {i for i, _ in clause}
            delta = sum((commutator_bound(operators[i], operators[j])/2
                         for i in support for j in range(i) if j not in support), F(0))
            assert abs(global_failure-e) <= delta
            local_global_checks += 1
        found = extract_if_cost_below_one(rho, operators, clauses)
        if actual < 1:
            assert found is not None
            assert sum(violation(found, c) for c in clauses) == 0
            witness_checks += 1
        else:
            assert found is None
        optimized = extract_from_operators(operators,clauses)
        if optimized is not None:
            bits, optimal_state, cost = optimized
            assert cost < 1
            validate_model(optimal_state,operators,clauses)
            assert expected_violations(optimal_state,operators,clauses) == cost
            assert sum(violation(bits,c) for c in clauses) == 0
            optimized_state_witnesses += 1
        elif actual < 1:
            raise AssertionError("state optimization missed an already certified state")
        random_models += 1

    z = matrix(((1, 0), (0, -1)))
    rho = matrix(((1, 0), (0, 0)))
    toy_records = []
    for t in (F(1, 20), F(3, 5)):
        operators = (z, reflection(t), z)
        clauses = (((0, 1),), ((1, 1),), ((2, 1),))
        local, disturbance, upper = local_to_global_bound(rho, operators, clauses)
        actual = expected_violations(rho, operators, clauses)
        found = extract_if_cost_below_one(rho, operators, clauses)
        assert found == (0, 0, 0)
        toy_records.append({'t':str(t),'local_cost':str(local),
                            'commutator_budget':str(disturbance),
                            'sufficient_bound':str(upper),'actual_global_cost':str(actual),
                            'witness':found})
    assert F(toy_records[0]['sufficient_bound']) < 1
    assert F(toy_records[1]['sufficient_bound']) >= 1

    contradictory = (((0, 0),), ((0, 1),))
    assert expected_violations(rho, (z,), contradictory) == 1
    assert extract_if_cost_below_one(rho, (z,), contradictory) is None
    assert extract_from_operators((z,),contradictory) is None

    leakage_identities = 0
    for _ in range(35):
        n = rng.randrange(2, 5)
        support = rng.sample(range(1 << n), rng.randrange(2, min(8, 1 << n)+1))
        columns = [tuple(F(1) for _ in support)]
        candidates = list(range(1, 1 << n))
        rng.shuffle(candidates)
        for mask in candidates[:rng.randrange(0, n+1)]:
            vector = tuple(F((-1)**((s & mask).bit_count() % 2)) for s in support)
            candidate = tuple(columns + [vector])
            gram = multiply(candidate, transpose(candidate))
            if inverse(gram) is not None:
                columns.append(vector)
        c = matrix(columns)
        p = multiply(multiply(transpose(c), inverse(multiply(c, transpose(c)))), c)
        complement = add(identity(len(support)), scale(-1, p))
        zs = [matrix(((1-2*((s>>i)&1)) if a==b else 0
                      for b, _ in enumerate(support)) for a, s in enumerate(support))
              for i in range(n)]
        xs = [multiply(multiply(p,z),p) for z in zs]
        ls = [multiply(multiply(complement,z),p) for z in zs]
        for x,l in zip(xs,ls):
            assert add(p,scale(-1,multiply(x,x))) == multiply(transpose(l),l)
            leakage_identities += 1
        for i in range(n):
            for j in range(i):
                comm = add(multiply(xs[i],xs[j]),scale(-1,multiply(xs[j],xs[i])))
                leak = add(multiply(transpose(ls[j]),ls[i]),
                           scale(-1,multiply(transpose(ls[i]),ls[j])))
                assert comm == leak
                leakage_identities += 1

    report = {'seed':2026112509,'random_rational_models':random_models,
              'individual_local_to_global_bounds':local_global_checks,
              'certified_random_witness_extractions':witness_checks,
              'certified_operator_families_after_exact_state_threshold_search':optimized_state_witnesses,
              'explicit_noncommuting_toys':toy_records,
              'contradictory_unit_clause_control':True,
              'exact_compression_leakage_identities':leakage_identities,
              'status':'PASS',
              'scope':'Finite exact rational checks; no model-discovery or general SAT claim.'}
    Path(__file__).with_name('operator_rounding_results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
