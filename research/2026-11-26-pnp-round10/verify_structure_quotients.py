"""Independent exhaustive controls for structure_quotients.py."""
import json
import random
import time
from pathlib import Path

from structure_quotients import (actual_basis, cyclic7_blowup, cyclic7_counts,
    cyclic_band_matrix, cyclic_band_witness, cyclic_band_counts,
    discover_modules, is_module, is_solution, modular_table, pair_closure,
    parity, reconstruct, span, tree_stats, twin_data, twin_span)


def brute_table(rows, e):
    n = len(rows)
    counts, solutions = [0] * 8, [[] for _ in range(8)]
    for h in (0, 1):
        for x in range(1 << n):
            # Independent coordinate calculation rather than the solver helper.
            good = True
            for i in range(n):
                if not ((x >> i) & 1):
                    continue
                ax = sum(((rows[i] >> j) & 1) * ((x >> j) & 1)
                         for j in range(n)) % 2
                if ax != h:
                    good = False
                    break
            if good:
                index = 4 * h + 2 * (x.bit_count() % 2) + ((e & x).bit_count() % 2)
                counts[index] += 1
                solutions[index].append(x)
    return counts, solutions


def check_case(rows, targets, counters, closure_check=False):
    n = len(rows)
    root = discover_modules(rows)
    assert reconstruct(root, n) == rows
    if closure_check:
        modules = [m for m in range(1, 1 << n) if is_module(rows, m)]
        for u in range(n):
            for v in range(u + 1, n):
                minimal = (1 << n) - 1
                for m in modules:
                    if (m >> u) & 1 and (m >> v) & 1:
                        minimal &= m
                assert pair_closure(rows, u, v) == minimal
                counters['pair_closure_checks'] += 1
    complement = [x for x in range(1 << n) if is_solution(rows, x)]
    ts = twin_span(rows, 0, max_quotient=None)
    assert span(ts['basis']) == span(complement)
    assert all(x in complement for x in ts['basis'])
    counters['twin_span_checks'] += 1
    for e in targets:
        result = modular_table(rows, e, root, max_width=None)
        count, solutions = brute_table(rows, e)
        assert result['table'] == count, (rows, e, result, count)
        for i, w in enumerate(result['table_witnesses']):
            if count[i]:
                assert w in solutions[i]
            else:
                assert w is None
        assert result['odd_count'] == count[1] + count[3]
        assert (result['status'] == 'SAT') == bool(count[1] + count[3])
        counters['matrix_target_table_checks'] += 1
    counters['matrix_checks'] += 1


def main():
    start = time.monotonic()
    rng = random.Random(2611261002)
    counters = dict(matrix_checks=0, matrix_target_table_checks=0,
                    pair_closure_checks=0, twin_span_checks=0)
    check_case([], [0], counters, True)
    for n in range(1, 4):
        for encoding in range(1 << (n * n)):
            rows = [(encoding >> (n * i)) & ((1 << n) - 1) for i in range(n)]
            check_case(rows, range(1 << n), counters, True)
    for n, trials in ((4, 80), (5, 40), (6, 20), (7, 10), (8, 5)):
        for _ in range(trials):
            rows = [rng.randrange(1 << n) for _ in range(n)]
            targets = list(range(1 << n)) if n <= 5 else [rng.randrange(1 << n) for _ in range(12)]
            check_case(rows, targets, counters, n <= 5)
    # Mixed local diagonal bits and asymmetric two-vertex modules are allowed
    # by the general module recurrence; they need not satisfy the twin theorem.
    nested = [0] * 12
    cells = [list(range(0, 3)), list(range(3, 7)), list(range(7, 12))]
    for a, cell in enumerate(cells):
        for i in cell:
            inside = sum(rng.randrange(2) << j for j in cell)
            outside = sum(1 << j for j in cells[(a + 1) % 3])
            nested[i] = inside | outside
    check_case(nested, [rng.randrange(1 << 12) for _ in range(12)], counters)
    nested_width = tree_stats(discover_modules(nested))['width']
    # The former seven-cycle obstacle and unequal blowups, with arbitrary e.
    blowups = []
    for sizes in ([1] * 7, [2, 1, 1, 1, 1, 1, 1], [2] * 7,
                  [1, 2, 1, 2, 1, 2, 1]):
        rows, groups = cyclic7_blowup(sizes)
        n = len(rows)
        root = discover_modules(rows)
        assert reconstruct(root, n) == rows
        K = [x for x in range(1 << n) if is_solution(rows, x)]
        ts = twin_span(rows, (1 << n) - 1)
        assert ts['span_dimension'] == n - 1
        assert ts['status'] == 'UNSAT'
        targets = list(range(1 << n)) if n <= 8 else [rng.randrange(1 << n) for _ in range(80)]
        targets += [0, (1 << n) - 1, 1]
        for e in targets:
            result = modular_table(rows, e, root, max_width=7)
            expected = sum(parity(e & x) for x in K)
            closed_total, closed_odd = cyclic7_counts(sizes, e)
            assert result['total_count'] == len(K) == closed_total
            assert result['odd_count'] == expected == closed_odd
            assert (expected == 0) == (e in (0, (1 << n) - 1))
            counters['matrix_target_table_checks'] += 1
        blowups.append({'sizes': sizes, 'variables': n, 'solutions': len(K),
                        'span_dimension': ts['span_dimension'],
                        'width': tree_stats(root)['width'], 'targets': len(targets)})
    # Relabeling must not require the original group labels.
    relabels = 0
    for _ in range(20):
        rows, _ = cyclic7_blowup([2] * 7)
        p = list(range(14)); rng.shuffle(p)
        relabeled = [sum(((rows[p[i]] >> p[j]) & 1) << j for j in range(14)) for i in range(14)]
        root = discover_modules(relabeled)
        assert reconstruct(root, 14) == relabeled
        assert tree_stats(root)['width'] == 7
        e = rng.randrange(1 << 14)
        original_e = sum(((e >> i) & 1) << p[i] for i in range(14))
        result = modular_table(relabeled, e, root, max_width=7)
        assert result['odd_count'] == cyclic7_counts([2] * 7, original_e)[1]
        relabels += 1
    sizes = [20, 21, 22, 23, 24, 25, 26]
    rows, groups = cyclic7_blowup(sizes)
    n = len(rows)
    root = discover_modules(rows)
    assert reconstruct(root, n) == rows
    e = sum(1 << i for i in range(0, n, 3))
    large = modular_table(rows, e, root, max_width=7)
    total, odd = cyclic7_counts(sizes, e)
    assert large['total_count'] == total and large['odd_count'] == odd
    assert is_solution(rows, large['witness']) and parity(e & large['witness'])
    assert modular_table(rows, (1 << n) - 1, root, max_width=7)['status'] == 'UNSAT'
    # Exact resource refusal: the base seven-cycle is modular-prime.
    small, _ = cyclic7_blowup([1] * 7)
    assert modular_table(small, 1, max_width=6)['status'] == 'UNKNOWN'
    try:
        modular_table([1, 2], 1, root=discover_modules([0, 0]))
    except ValueError:
        pass
    else:
        raise AssertionError('Incorrect supplied decomposition was accepted')
    cycle_checks, cycle_spans = 0, []
    for length in range(1, 19):
        band = cyclic_band_matrix(length)
        K = [x for x in range(1 << length) if is_solution(band, x)]
        dim = len(actual_basis(K))
        if length >= 8 or length == 5:
            assert dim == length
        if length == 7:
            assert dim == 6
        if length >= 4:
            assert tree_stats(discover_modules(band))['width'] == length
        targets = list(range(1 << length)) if length <= 10 else [rng.randrange(1 << length) for _ in range(40)]
        targets += [0, (1 << length) - 1, 1]
        for target in targets:
            total, odd = cyclic_band_counts(length, target)
            exact = sum(parity(target & x) for x in K)
            assert total == len(K) and odd == exact
            witness = cyclic_band_witness(length, target)
            assert (witness is not None) == bool(odd)
            if witness is not None:
                assert witness in K and parity(target & witness)
            cycle_checks += 1
        cycle_spans.append({'n': length, 'solutions': len(K), 'span_dimension': dim})
    large_band = 1001
    band_target = sum(1 << i for i in range(0, large_band, 3))
    big_total, big_odd = cyclic_band_counts(large_band, band_target)
    big_witness = cyclic_band_witness(large_band, band_target)
    assert is_solution(cyclic_band_matrix(large_band), big_witness)
    assert parity(band_target & big_witness) and big_odd > 0
    assert cyclic_band_witness(large_band, (1 << large_band) - 1) is not None
    result = {'status': 'PASS', 'arithmetic': 'exact F2 masks and nonnegative integer counts',
              'seed': 2611261002, 'checks': counters, 'nested_module_width': nested_width,
              'cyclic_blowups': blowups, 'random_relabelings': relabels,
              'large_unequal_blowup': {'sizes': sizes, 'variables': n,
                 'width': large['width'], 'total_count': str(large['total_count']),
                 'odd_target_count': str(large['odd_count']),
                 'all_ones_target': 'UNSAT', 'nonuniform_target': 'SAT'},
              'width_cap_returns': 'UNKNOWN', 'seconds': round(time.monotonic() - start, 6),
              'invalid_supplied_tree': 'REJECTED',
              'cyclic_band_target_checks': cycle_checks, 'cyclic_band_spans': cycle_spans,
              'large_prime_cycle': {'n': large_band, 'total_count_bits': big_total.bit_length(),
                  'odd_count_bits': big_odd.bit_length(), 'nonuniform_target': 'SAT',
                  'all_ones_target': 'SAT', 'method': '3-state exact transfer and explicit local-move witness'},
              'limits': ['The modular-width parameter is not uniformly bounded.',
                         'Finite checks supplement the written proofs.',
                         'No general polynomial-time algorithm is established.']}
    out = Path(__file__).with_name('structure_quotients_results.json')
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
