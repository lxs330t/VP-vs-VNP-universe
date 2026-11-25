"""Independent finite checks of boundary elimination and local moment access."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product
import json
from pathlib import Path
import random
import sys

from boundary_solver import (
    BoundaryBudgetExceeded, LocalChoice, WiringBlock, binary_basis,
    enumerate_correlation_support, linear_image, optimal_order_small,
    solve_wiring, verify_witness, xor_all,
)
from boundary_examples import (
    colour_graph_blocks, dense_triangular_change, path_blocks, phi,
    squared_path_blocks, transform_equations,
)


def brute_distribution(blocks):
    table = defaultdict(Fraction)
    for choices in product(*(block.choices for block in blocks)):
        weight = Fraction(1)
        syndrome = 0
        for block, choice in zip(blocks, choices):
            weight *= choice.weight
            syndrome ^= linear_image(block.columns, choice.label)
        table[syndrome] += weight
    return dict(table)


def main():
    rng = random.Random(2026112601)
    random_cases = counts_checked = witnesses = layout_checks = 0
    for _ in range(120):
        dimension, count = rng.randrange(7), rng.randrange(7)
        blocks = []
        for j in range(count):
            bits = rng.randrange(4)
            alphabet = list(range(1 << bits))
            rng.shuffle(alphabet)
            labels = alphabet[:rng.randint(1, min(4, len(alphabet)))]
            choices = tuple(LocalChoice(label, Fraction(rng.randrange(1, 6), rng.randrange(1, 5)), label)
                            for label in labels)
            columns = tuple(rng.randrange(1 << dimension) for _ in range(bits))
            blocks.append(WiringBlock(columns, choices, str(j)))
        blocks = tuple(blocks)
        truth = brute_distribution(blocks)
        order = list(range(count))
        rng.shuffle(order)
        targets = list(range(1 << dimension)) if dimension <= 3 else [rng.randrange(1 << dimension) for _ in range(4)]
        for target in targets:
            result = solve_wiring(blocks, target, order)
            assert result.weight == truth.get(target, Fraction(0))
            assert all(size <= 1 << width for size, width in zip(result.state_counts, result.widths))
            if result.satisfiable:
                assert verify_witness(blocks, target, result.witness)
                witnesses += 1
            else:
                assert result.witness is None
            counts_checked += 1
        random_cases += 1
        if random_cases <= 12:
            optimal, width = optimal_order_small(blocks)
            actual = solve_wiring(blocks, next(iter(truth)), optimal).maximum_width
            assert actual == width
            brute_width = min((solve_wiring(blocks, next(iter(truth)), order=p).maximum_width
                               for p in permutations(range(count))), default=0)
            assert width == brute_width
            layout_checks += 1

    # Empty support and empty systems, with all boundary cases exact.
    assert solve_wiring((), 0).weight == 1
    assert solve_wiring((), 1).weight == 0
    assert solve_wiring((WiringBlock((1,), ()),), 0).weight == 0
    assert solve_wiring((WiringBlock((1,), (LocalChoice(0, Fraction(0)),)),), 0).weight == 0
    constants = tuple(WiringBlock((1,), (LocalChoice(1),)) for _ in range(25))
    constant_result = solve_wiring(constants, 1)
    assert constant_result.weight == 1 and constant_result.maximum_width == 0

    budget_raised = False
    try:
        solve_wiring((WiringBlock((1, 2), tuple(LocalChoice(i) for i in range(4))),) * 2,
                     0, max_states=1)
    except BoundaryBudgetExceeded:
        budget_raised = True
    assert budget_raised

    # Genuine global period-three consistency and inconsistency on triangle strips.
    strip_checks = 0
    for n in range(3, 25):
        colours = [1, 2]
        for j in range(2, n):
            colours.append(colours[-1] ^ colours[-2])
        for final in (colours[-1], 1 + colours[-1] % 3):
            blocks, order = squared_path_blocks(n, final_colour=final)
            result = solve_wiring(blocks, 0, order)
            assert result.maximum_width <= 4
            assert result.satisfiable == (final == colours[-1])
            if result.satisfiable:
                expected = Fraction(1)
                for j, block in enumerate(blocks):
                    label = result.witness[j]
                    expected *= next(choice.weight for choice in block.choices if choice.label == label)
                    if result.local_witnesses[j] is not None:
                        assert phi(result.local_witnesses[j]) == label
                assert result.weight == expected  # The first two colours determine every other label.
            strip_checks += 1

    # A path has every binary syndrome; output mixing preserves the cut profile.
    path_checks = 0
    for n in range(2, 6):
        blocks, order = path_blocks(n, weighted=False)
        truth = brute_distribution(blocks)
        dimension = 2 * (n - 1)
        assert set(truth) == set(range(1 << dimension))
        assert {x.bit_count() for x in truth} == set(range(dimension + 1))
        change = dense_triangular_change(dimension)
        assert len(binary_basis(change)) == dimension
        for target in (0, (1 << dimension) - 1):
            result = solve_wiring(blocks, target, order)
            changed, moved_target = transform_equations(blocks, target, change)
            moved = solve_wiring(changed, moved_target, order)
            assert result.weight == moved.weight
            assert result.widths == moved.widths
            assert result.maximum_width <= 2
            path_checks += 1

    # Read small local support tables directly from the actual Round 7 moment algebra.
    here = Path(__file__).resolve().parent
    round7 = here.parent / '2026-11-25-pnp-round7'
    if not round7.is_dir():
        round7 = here.parent / 'VP-vs-VNP-universe' / 'research' / '2026-11-25-pnp-round7'
    sys.path.insert(0, str(round7))
    from actual_gram_solver import build_algebra, encode_polynomial, evaluate, solve
    moment_cases = moment_atoms = 0
    for _ in range(30):
        n, m = rng.randrange(4), rng.randrange(5)
        size = 1 + n + n * (n - 1) // 2
        equations = tuple(rng.randrange(1 << size) for _ in range(m))
        algebra = build_algebra(equations, n)
        support = dict(enumerate_correlation_support(algebra))
        truth = Counter(sum(evaluate(q, x, n) << i for i, q in enumerate(equations))
                        for x in range(1 << n))
        assert support == {label: Fraction(value, 1 << n) for label, value in truth.items()}
        for label in support:
            result = solve(equations, n, target=label)
            assert result.witness is not None
            assert sum(evaluate(q, result.witness, n) << i for i, q in enumerate(equations)) == label
            moment_atoms += 1
        moment_cases += 1

    n = 64
    colours = [1, 2]
    for _ in range(2, n):
        colours.append(colours[-1] ^ colours[-2])
    large = {}
    for tag, final in [('consistent', colours[-1]), ('inconsistent', 1 + colours[-1] % 3)]:
        blocks, order = squared_path_blocks(n, final)
        result = solve_wiring(blocks, 0, order)
        large[tag] = {
            'vertices': n, 'edges': 2 * n - 3, 'blocks': len(blocks),
            'source_bits': 3 * (len(blocks) - 3),
            'equations': 4 * n - 6,
            'width': result.maximum_width,
            'maximum_reached_states': max(result.state_counts),
            'transitions_attempted': result.transitions_attempted,
            'satisfiable': result.satisfiable,
            'exact_source_count': int(result.weight),
            'global_syndrome_support_lower_bound': f'3^{2 * n - 3}',
            'attained_energy_count_lower_bound': 2 * n - 2,
        }
    report = {
        'seed': 2026112601, 'status': 'PASS',
        'random_wiring_instances': random_cases,
        'exact_weighted_target_counts': counts_checked,
        'verified_label_witnesses': witnesses,
        'exhaustive_small_layout_comparisons': layout_checks,
        'triangle_strip_yes_no_checks': strip_checks,
        'path_surjectivity_and_dense_equation_change_checks': path_checks,
        'local_actual_moment_support_cases': moment_cases,
        'local_support_atoms_and_input_witnesses': moment_atoms,
        'safe_state_budget_exception': budget_raised,
        'constant_support_affine_centering_width': constant_result.maximum_width,
        'large_coupled_examples': large,
        'scope': 'Exact finite checks; the FPT layout theorem is an external dependency and is not implemented.',
    }
    Path(__file__).with_name('boundary_results.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
