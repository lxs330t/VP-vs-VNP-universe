"""Exact boundary elimination for affine wiring of explicit local supports.

Each block has labels in F2^k, a binary linear contribution map, and strictly
positive rational local weights (zero weights are removed). The task is to
sum all block contributions to a specified target. The solver keeps only
partial sums compatible with the affine hull of the remaining contributions.

Runtime is polynomial in explicit input length times the number of retained
states and local choices. A supplied order of width kappa has at most 2^kappa
states at each cut. This is the classical trellis/dynamic-programming
mechanism, applied to the quadratic local-support interface of Round 7.
"""

from dataclasses import dataclass
from fractions import Fraction
from typing import Any, Optional


class BoundaryBudgetExceeded(RuntimeError):
    """An explicit state budget was exceeded; no SAT/UNSAT claim is made."""


def xor_all(values):
    result = 0
    for value in values:
        result ^= value
    return result


def binary_basis(vectors):
    """An echelon basis of packed binary vectors, in decreasing pivot order."""
    pivots = {}
    for value in vectors:
        if not isinstance(value, int) or value < 0:
            raise ValueError('binary vectors must be nonnegative integers')
        while value:
            pivot = value.bit_length() - 1
            if pivot in pivots:
                value ^= pivots[pivot]
            else:
                pivots[pivot] = value
                break
    return tuple(pivots[p] for p in sorted(pivots, reverse=True))


def in_span(value, basis):
    for vector in basis:
        if value & (1 << (vector.bit_length() - 1)):
            value ^= vector
    return value == 0


def linear_image(columns, label):
    if not isinstance(label, int) or not 0 <= label < 1 << len(columns):
        raise ValueError('label outside its binary alphabet')
    return xor_all(column for i, column in enumerate(columns) if label >> i & 1)


@dataclass(frozen=True)
class LocalChoice:
    label: int
    weight: Fraction = Fraction(1)
    witness: Any = None


@dataclass(frozen=True)
class WiringBlock:
    columns: tuple
    choices: tuple
    name: str = ''


@dataclass(frozen=True)
class BoundaryResult:
    weight: Fraction
    witness: Optional[tuple]
    local_witnesses: Optional[tuple]
    order: tuple
    widths: tuple
    state_counts: tuple
    transitions_attempted: int
    centered_target: int

    @property
    def satisfiable(self):
        return self.weight > 0

    @property
    def maximum_width(self):
        return max(self.widths, default=0)


@dataclass(frozen=True)
class _CenteredChoice:
    delta: int
    weight: Fraction
    label: int
    witness: Any


@dataclass(frozen=True)
class _PreparedBlock:
    anchor: int
    directions: tuple
    choices: tuple


def prepare_block(block):
    columns = tuple(block.columns)
    if any(not isinstance(c, int) or c < 0 for c in columns):
        raise ValueError('map columns must be nonnegative packed vectors')
    seen = set()
    aggregated = {}
    for choice in block.choices:
        if choice.label in seen:
            raise ValueError('a local support must list each label only once')
        seen.add(choice.label)
        contribution = linear_image(columns, choice.label)
        if not isinstance(choice.weight, (int, Fraction)):
            raise TypeError('weights must be exact integers or fractions')
        weight = Fraction(choice.weight)
        if weight < 0:
            raise ValueError('negative weights do not certify support positivity')
        if not weight:
            continue
        if contribution in aggregated:
            old = aggregated[contribution]
            aggregated[contribution] = (old[0] + weight, old[1], old[2])
        else:
            aggregated[contribution] = (weight, choice.label, choice.witness)
    if not aggregated:
        return None
    anchor = min(aggregated)
    choices = tuple(_CenteredChoice(value ^ anchor, *aggregated[value])
                    for value in sorted(aggregated))
    directions = binary_basis(choice.delta for choice in choices)
    return _PreparedBlock(anchor, directions, choices)


def _cut_spaces(prepared):
    count = len(prepared)
    prefix = [()]
    for block in prepared:
        prefix.append(binary_basis(prefix[-1] + block.directions))
    suffix = [()] * (count + 1)
    for i in range(count - 1, -1, -1):
        suffix[i] = binary_basis(prepared[i].directions + suffix[i + 1])
    total_rank = len(prefix[-1])
    widths = tuple(len(prefix[i]) + len(suffix[i]) - total_rank
                   for i in range(count + 1))
    return prefix, suffix, widths


def solve_wiring(blocks, target=0, order=None, max_states=None):
    """Return exact positive weighted sum and one lifted local-label witness.

    The returned witness and local_witnesses are in original block order.
    Empty local support is a sound NO. A resource cutoff raises explicitly.
    """
    blocks = tuple(blocks)
    if not isinstance(target, int) or target < 0:
        raise ValueError('target must be a nonnegative packed vector')
    if max_states is not None and (not isinstance(max_states, int) or max_states < 1):
        raise ValueError('max_states must be positive or None')
    count = len(blocks)
    order = tuple(range(count)) if order is None else tuple(order)
    if sorted(order) != list(range(count)):
        raise ValueError('order must be a permutation of block indices')
    prepared_all = tuple(prepare_block(block) for block in blocks)
    if any(block is None for block in prepared_all):
        return BoundaryResult(Fraction(0), None, None, order, (),
                              (0,) * (count + 1), 0, target)
    prepared = tuple(prepared_all[i] for i in order)
    centered_target = target ^ xor_all(block.anchor for block in prepared)
    prefix, suffix, widths = _cut_spaces(prepared)
    if not in_span(centered_target, prefix[-1]):
        return BoundaryResult(Fraction(0), None, None, order, widths,
                              (0,) * (count + 1), 0, centered_target)
    values = {0: Fraction(1)}
    sizes = [1]
    histories = []
    attempts = 0
    for i, block in enumerate(prepared):
        following, history = {}, {}
        for state, value in values.items():
            for choice in block.choices:
                attempts += 1
                next_state = state ^ choice.delta
                if not in_span(next_state ^ centered_target, suffix[i + 1]):
                    continue
                following[next_state] = following.get(next_state, Fraction(0)) + value * choice.weight
                if next_state not in history:
                    history[next_state] = (state, choice.label, choice.witness)
                if max_states is not None and len(following) > max_states:
                    raise BoundaryBudgetExceeded('retained-state budget exceeded')
        if len(following) > 1 << widths[i + 1]:
            raise ArithmeticError('retained states exceeded the affine cut bound')
        values = following
        histories.append(history)
        sizes.append(len(values))
    weight = values.get(centered_target, Fraction(0))
    if not weight:
        return BoundaryResult(weight, None, None, order, widths, tuple(sizes), attempts, centered_target)
    state = centered_target
    labels, lifted = [None] * count, [None] * count
    for i in range(count - 1, -1, -1):
        state, label, local_witness = histories[i][state]
        labels[order[i]] = label
        lifted[order[i]] = local_witness
    if state or not verify_witness(blocks, target, labels):
        raise ArithmeticError('boundary backtracking failed')
    return BoundaryResult(weight, tuple(labels), tuple(lifted), order, widths,
                          tuple(sizes), attempts, centered_target)


def verify_witness(blocks, target, labels):
    if len(blocks) != len(labels):
        return False
    for block, label in zip(blocks, labels):
        if not any(choice.label == label and choice.weight > 0 for choice in block.choices):
            return False
    return xor_all(linear_image(block.columns, label)
                   for block, label in zip(blocks, labels)) == target


def optimal_order_small(blocks, max_blocks=18):
    """Exact 2^t subset DP for layout verification on small instances only.

    This is NOT the external FPT layout-construction theorem. No FPT runtime
    is claimed for this convenient executable reference routine.
    """
    blocks = tuple(blocks)
    if len(blocks) > max_blocks:
        raise ValueError('small exhaustive layout routine exceeded its block limit')
    prepared = tuple(prepare_block(block) for block in blocks)
    if any(block is None for block in prepared):
        raise ValueError('layout requires nonempty supports')
    count = len(blocks)
    full = (1 << count) - 1
    spans = [()] * (1 << count)
    for mask in range(1, full + 1):
        bit = mask & -mask
        i = bit.bit_length() - 1
        spans[mask] = binary_basis(spans[mask ^ bit] + prepared[i].directions)
    total_rank = len(spans[full])
    cut = [len(spans[mask]) + len(spans[full ^ mask]) - total_rank
           for mask in range(full + 1)]
    cost, last = [0] * (full + 1), [None] * (full + 1)
    for mask in range(1, full + 1):
        choices = [(max(cost[mask ^ (1 << i)], cut[mask]), i)
                   for i in range(count) if mask >> i & 1]
        cost[mask], last[mask] = min(choices)
    mask, backwards = full, []
    while mask:
        i = last[mask]
        backwards.append(i)
        mask ^= 1 << i
    return tuple(reversed(backwards)), cost[full]


def enumerate_correlation_support(algebra):
    """List all labels/masses from a closed Round 7 correlation algebra.

    At each coordinate split only nonzero joint-projector vectors. There
    are at most r nonzero prefixes at any depth, so no full output cube is
    enumerated. The supplied Gram basis must be an exact actual algebra.
    """
    size = algebra.support_size
    vector = tuple(Fraction(i == 0) for i in range(size))
    frontier = [(0, vector)]

    def matvec(matrix, value):
        return tuple(sum((a * b for a, b in zip(row, value)), Fraction(0))
                     for row in matrix)

    for i, operator in enumerate(algebra.multiplication):
        following = []
        for label, value in frontier:
            transformed = matvec(operator, value)
            for bit in (0, 1):
                child = tuple((a + (1 - 2 * bit) * b) / 2
                              for a, b in zip(value, transformed))
                if any(child):
                    following.append((label | (bit << i), child))
        if len(following) > size:
            raise ArithmeticError('joint-projector frontier exceeded algebra rank')
        frontier = following
    answer = []
    for label, value in frontier:
        gram_value = matvec(algebra.gram, value)
        mass = sum((a * b for a, b in zip(value, gram_value)), Fraction(0))
        if mass <= 0:
            raise ArithmeticError('nonzero support projector has nonpositive mass')
        answer.append((label, mass))
    if len(answer) != size or sum((p for _, p in answer), Fraction(0)) != 1:
        raise ArithmeticError('support extraction failed normalization or completeness')
    return tuple(sorted(answer))
