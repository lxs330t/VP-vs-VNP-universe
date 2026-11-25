"""Exact local-support tools for linearly coupled Boolean labels.

An output vector is packed into a nonnegative integer, with bit i its i-th
F2 coordinate. A linear map is given by its output columns. All routines use
exact integers. The support quotient preserves existence and witnesses, not
the original multiplicity-weighted count.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import reduce
from operator import xor


def xor_sum(values):
    return reduce(xor, values, 0)


def parity(x):
    return x.bit_count() & 1


def basis(values):
    pivots = {}
    for value in values:
        value = int(value)
        for p in sorted(pivots, reverse=True):
            if (value >> p) & 1:
                value ^= pivots[p]
        if value:
            pivots[value.bit_length() - 1] = value
    return tuple(pivots[p] for p in sorted(pivots, reverse=True))


def quotient(value, directions):
    """Canonical linear quotient representative for an echelon basis."""
    for vector in directions:
        if value & (1 << (vector.bit_length() - 1)):
            value ^= vector
    return value


def span(directions):
    out = {0}
    for vector in directions:
        out |= {x ^ vector for x in tuple(out)}
    return out


def apply(columns, label):
    return xor_sum(column for i, column in enumerate(columns) if (label >> i) & 1)


def affine_data(support):
    support = tuple(sorted(set(support)))
    if not support:
        raise ValueError('local supports must be nonempty')
    offset = support[0]
    directions = basis(x ^ offset for x in support)
    if len(support) != (1 << len(directions)):
        return None
    return offset, directions


def nonaffine_plane(support):
    """Return x,u,v with S intersect (x+span(u,v)) equal to three corners.

    The excluded corner is x+u+v. Return None precisely for affine support.
    """
    support = tuple(sorted(set(support)))
    if not support:
        raise ValueError('support must be nonempty')
    available = set(support)
    x = support[0]
    for y in support:
        for z in support:
            if (x ^ y ^ z) not in available:
                return x, y ^ x, z ^ x
    return None


def local_periods(support):
    """Exact translation stabilizer, from an explicit finite support list."""
    support = frozenset(support)
    if not support:
        raise ValueError('support must be nonempty')
    anchor = min(support)
    periods = [s ^ anchor for s in support
               if all((x ^ s ^ anchor) in support for x in support)]
    return basis(periods)


@dataclass
class PeriodReduction:
    original: dict
    original_target: int
    residual: dict
    target: int
    stages: list

    def lift(self, residual_assignment):
        assignment = dict(residual_assignment)
        if set(assignment) != set(self.residual):
            raise ValueError('residual block indices do not match')
        if any(assignment[j] not in c for j, c in self.residual.items()):
            raise ValueError('residual label outside support')
        if xor_sum(assignment.values()) != self.target:
            raise ValueError('residual assignment misses target')
        for stage in reversed(self.stages):
            if stage['kind'] == 'singleton':
                assignment[stage['owner']] = stage['point']
                continue
            directions = stage['directions']
            old = {}
            for j, support in stage['before'].items():
                old[j] = next(x for x in support
                              if quotient(x, directions) == assignment[j])
            discrepancy = stage['target_before'] ^ xor_sum(old.values())
            if quotient(discrepancy, directions):
                raise ArithmeticError('invalid quotient lift discrepancy')
            old[stage['owner']] ^= discrepancy
            if old[stage['owner']] not in stage['before'][stage['owner']]:
                raise ArithmeticError('period correction left the local support')
            assignment = old
        if xor_sum(assignment.values()) != self.original_target:
            raise ArithmeticError('lifted labels miss original target')
        if any(assignment[j] not in c for j, c in self.original.items()):
            raise ArithmeticError('lifted label outside original support')
        return assignment

    def solved_assignment(self):
        """If no nonlinear core remains, return a witness or False for NO.

        None means an unresolved residual instance, never a NO conclusion.
        """
        if self.residual:
            return None
        if self.target:
            return False
        return self.lift({})


def reduce_periods(supports, target):
    """Eliminate all discoverable local translation periods and singletons.

    Input supports are the actual contribution sets C_j=A_j S_j in one output
    space. The explicit tables are charged. The residual problem is equivalent
    for feasibility and any residual witness lifts exactly. No counting
    preservation or universal polynomial residual-size claim is made.
    """
    original = {j: tuple(sorted(set(c))) for j, c in enumerate(supports)}
    if any(not c for c in original.values()):
        raise ValueError('supports must be nonempty')
    if target < 0 or any(x < 0 for c in original.values() for x in c):
        raise ValueError('packed vectors must be nonnegative')
    current = dict(original)
    original_target = target
    stages = []
    while current:
        singleton = next((j for j in current if len(current[j]) == 1), None)
        if singleton is not None:
            point = current.pop(singleton)[0]
            stages.append({'kind': 'singleton', 'owner': singleton, 'point': point})
            target ^= point
            continue
        owner, directions = None, ()
        for j, c in current.items():
            trial = local_periods(c)
            if trial:
                owner, directions = j, trial
                break
        if owner is None:
            break
        stages.append({'kind': 'period', 'owner': owner, 'directions': directions,
                       'before': dict(current), 'target_before': target})
        current = {j: tuple(sorted({quotient(x, directions) for x in c}))
                   for j, c in current.items()}
        target = quotient(target, directions)
    return PeriodReduction(original, original_target, current, target, stages)


def contribution_supports(local_supports, maps):
    if len(local_supports) != len(maps):
        raise ValueError('number of supports and maps differs')
    supports, sections = [], []
    for labels, columns in zip(local_supports, maps):
        section = {}
        for label in sorted(set(labels)):
            section.setdefault(apply(columns, label), label)
        supports.append(tuple(sorted(section)))
        sections.append(section)
    return supports, sections


def phi(input_word):
    x, y, z = ((input_word >> j) & 1 for j in range(3))
    return (1 ^ (x & y)) | ((1 ^ (x & z) ^ (y & z)) << 1)


PHI_FIBERS = {s: tuple(x for x in range(8) if phi(x) == s) for s in (1, 2, 3)}
PHI_WEIGHTS = {s: len(xs) for s, xs in PHI_FIBERS.items()}
PHI_CHARACTERS = {
    u: Fraction(sum((-1) ** parity(u & phi(x)) for x in range(8)), 8)
    for u in range(4)
}


def graph_coupling(n, edges):
    """Vertex and edge nonzero two-bit labels encode graph 3-coloring."""
    edges = tuple(tuple(e) for e in edges)
    if any(len(e) != 2 or e[0] == e[1] or min(e) < 0 or max(e) >= n for e in edges):
        raise ValueError('expected loopless graph with valid vertices')
    maps = [[0, 0] for _ in range(n + len(edges))]
    for ei, (u, v) in enumerate(edges):
        for bit in range(2):
            vector = 1 << (2 * ei + bit)
            for block in (u, v, n + ei):
                maps[block][bit] ^= vector
    return tuple(tuple(c) for c in maps)


def three_color_core(n, edges):
    """Peel vertices of degree at most two, retaining a coloring lift.

    Return original core vertices, core edges with consecutive new indices,
    and a removal stack recording the neighbors which were still present.
    The input graph must be finite, simple, and loopless.  An empty core is a
    YES instance; for a many-one minimum-degree-three restriction it may be
    replaced by any fixed YES graph such as K_{3,3}.
    """
    from collections import deque
    if n < 0:
        raise ValueError('negative vertex count')
    adjacency = [set() for _ in range(n)]
    for u, v in edges:
        if not (0 <= u < n and 0 <= v < n) or u == v or v in adjacency[u]:
            raise ValueError('expected a simple loopless graph')
        adjacency[u].add(v)
        adjacency[v].add(u)
    live = set(range(n))
    queue = deque(v for v in range(n) if len(adjacency[v]) <= 2)
    removed = []
    while queue:
        v = queue.popleft()
        if v not in live or len(adjacency[v]) > 2:
            continue
        neighbors = tuple(sorted(adjacency[v]))
        removed.append((v, neighbors))
        live.remove(v)
        for u in neighbors:
            adjacency[u].remove(v)
            if len(adjacency[u]) <= 2:
                queue.append(u)
        adjacency[v].clear()
    vertices = tuple(sorted(live))
    renumber = {v: i for i, v in enumerate(vertices)}
    core_edges = tuple((renumber[u], renumber[v])
                       for u in vertices for v in sorted(adjacency[u]) if u < v)
    return vertices, core_edges, tuple(removed)


def extend_core_coloring(core_vertices, core_colors, removed):
    """Lift a proper coloring of a three_color_core result to all vertices."""
    core_vertices, core_colors = tuple(core_vertices), tuple(core_colors)
    if len(core_vertices) != len(core_colors) or any(c not in (1, 2, 3) for c in core_colors):
        raise ValueError('invalid core colors')
    colors = dict(zip(core_vertices, core_colors))
    for v, neighbors in reversed(removed):
        unavailable = {colors[u] for u in neighbors}
        colors[v] = next(c for c in (1, 2, 3) if c not in unavailable)
    return tuple(colors[v] for v in range(len(colors)))


def clone_graph(n, edges, copies):
    """Replace each vertex by independent clones and each edge by K_{k,k}."""
    if n < 0 or copies < 1:
        raise ValueError('invalid vertex or clone count')
    edges = tuple(tuple(sorted(e)) for e in edges)
    if (len(set(edges)) != len(edges)
            or any(len(e) != 2 or e[0] == e[1] or min(e) < 0 or max(e) >= n for e in edges)):
        raise ValueError('expected a simple loopless graph')
    return n * copies, tuple((copies * u + i, copies * v + j)
                             for u, v in edges
                             for i in range(copies) for j in range(copies))


def coupled_output(maps, labels):
    return xor_sum(apply(columns, label) for columns, label in zip(maps, labels))


def coupled_correlation(maps, dual):
    result = Fraction(1)
    for columns in maps:
        local_dual = sum(parity(dual & column) << i for i, column in enumerate(columns))
        result *= PHI_CHARACTERS[local_dual]
    return result


def graph_weighted_count(n, edges):
    """Exact formula for small examples, enumerating vertex colors only."""
    from itertools import product
    total = 0
    for colors in product((1, 2, 3), repeat=n):
        if any(colors[u] == colors[v] for u, v in edges):
            continue
        labels = tuple(colors) + tuple(colors[u] ^ colors[v] for u, v in edges)
        weight = 1
        for label in labels:
            weight *= PHI_WEIGHTS[label]
        total += weight
    return total
