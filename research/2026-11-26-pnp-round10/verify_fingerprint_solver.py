"""Exact finite checks of the production target-to-witness pipeline."""

import json
import random
from pathlib import Path
from time import perf_counter

from fingerprint_solver import (BinaryField, evaluate_literals, extract_witness,
                                fingerprint, is_witness, literal_system, solve)


def brute_fingerprint(normals, constants, field):
    r = len(normals)-1
    answer = 0
    for z in range(1 << r):
        product = 1
        for row, constant in zip(normals, constants):
            value = constant
            for j, coefficient in enumerate(row):
                if z >> j & 1:
                    value ^= coefficient
            product = field.mul(product, value)
        answer ^= product
    return answer


def brute_witnesses(rows, target):
    return [x for x in range(1 << len(rows)) if is_witness(rows, target, x)]


def main():
    start = perf_counter()
    rng = random.Random(2611261002)
    counters = {"complete_binary_target_instances": 0, "random_target_instances": 0,
                "numeric_fingerprint_cases": 0, "extraction_cases": 0,
                "exact_SAT": 0, "exact_NO": 0, "seeded_false_misses": 0}
    branches = {}
    # Arbitrary extension-field coefficients, including random low-rank matrices.
    for degree in (1, 2, 3, 4):
        field = BinaryField.create(degree)
        for r in range(9):
            for _ in range(18):
                normals = [[rng.randrange(field.order) for _ in range(r)] for _ in range(r+1)]
                constants = [rng.randrange(field.order) for _ in range(r+1)]
                if r and rng.randrange(3) == 0:
                    direction = [rng.randrange(field.order) for _ in range(r)]
                    normals = [[field.mul(rng.randrange(field.order), v) for v in direction]
                               for _ in range(r+1)]
                value, branch = fingerprint(normals, constants, field, True)
                assert value == brute_fingerprint(normals, constants, field)
                branches[branch] = branches.get(branch, 0)+1
                counters["numeric_fingerprint_cases"] += 1

    def check(rows, target, category):
        witnesses = brute_witnesses(rows, target)
        result = solve(rows, target, trials=28, seed=rng.randrange(1 << 40))
        counters[category] += 1
        if result['status'] == 'SAT':
            assert result['witness'] in witnesses
            assert result['witness_checked']
            counters['extraction_cases'] += 1
        elif witnesses:
            counters['seeded_false_misses'] += 1
        else:
            assert result['status'] in ('UNSAT', 'NOT_FOUND')
        counters['exact_SAT' if witnesses else 'exact_NO'] += 1

    for n in range(1, 4):
        for bits in range(1 << (n*n)):
            rows = [(bits >> (i*n)) & ((1 << n)-1) for i in range(n)]
            for target in range(1 << n):
                check(rows, target, 'complete_binary_target_instances')
    for n in range(4, 9):
        for _ in range(35):
            rows = [rng.randrange(1 << n) for _ in range(n)]
            check(rows, rng.randrange(1 << n), 'random_target_instances')

    # A genuine singular numeric matrix with a nonzero fingerprint.
    field = BinaryField.create(2)
    singular_rows = [[1, 2], [1, 2], [1, 2]]
    value, branch = fingerprint(singular_rows, [0, 0, 0], field, True)
    assert value == 1 and branch == 'rank_r_minus_1'

    # A one-parameter specialization loses every witness on an easy YES case.
    rows, target = (2, 1), 3
    literals, _, _ = literal_system(rows, target)
    field = BinaryField.create(4)
    diagonal_values = [evaluate_literals(literals, [(1, a), (1, a)], field)
                       for a in range(field.order)]
    assert not any(diagonal_values) and brute_witnesses(rows, target)
    point, _, _ = extract_witness(rows, target, literals, [(1, 0), (0, 1)], field)
    assert is_witness(rows, target, point)

    growing_controls = []
    for n in (16, 32, 48):
        rows = [rng.randrange(1 << n) for _ in range(n)]
        target = rng.randrange(1, 1 << n)
        before = perf_counter()
        result = solve(rows, target, trials=28, seed=2611261002+n)
        assert result['status'] == 'SAT' and is_witness(rows, target, result['witness'])
        growing_controls.append({'n': n, 'A_rows': rows, 'target': target,
                                 'result': result, 'seconds': round(perf_counter()-before, 6)})

    # Strong nonsymmetric NO family with a separate analytic suffix proof.
    n = 24
    rows = [(1 << i) | (1 << (i+1)) for i in range(n-1)] + [(1 << n)-1]
    result = solve(rows, (1 << n)-1, trials=28, seed=2611261024)
    assert result['status'] == 'NOT_FOUND' and not result['is_deterministic_unsat_certificate']
    assert counters['seeded_false_misses'] == 0
    output = {'status': 'PASS', 'counts': counters, 'numeric_rank_branches': branches,
              'singular_nonzero_control': {'normals': singular_rows, 'field_order': 4, 'value': value},
              'equal_weight_specialization_counterexample': {'A_rows': [2, 1], 'target': 3,
                  'all_common_weight_values_zero': True, 'checked_field_order': 16, 'witness': point},
              'growing_controls': growing_controls,
              'strong_suffix_NO': {'n': n, 'result': result},
              'seconds': round(perf_counter()-start, 6),
              'limits': ['Seeded finite tests are reproducible checks, not worst-case derandomization.',
                         'No false misses in this finite suite is not a deterministic completeness theorem.',
                         'NOT_FOUND is not a deterministic UNSAT certificate.']}
    Path(__file__).with_name('fingerprint_solver_results.json').write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps({k:v for k,v in output.items() if k != 'growing_controls'}, indent=2))


if __name__ == '__main__':
    main()
