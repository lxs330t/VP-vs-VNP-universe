"""Exact support-only elimination for affine and punctured affine F2 sets.

Vectors are nonnegative Python integers, with XOR as addition. Each source
block has phi(x,y,z)=(1+xy,1+(x+y)z), whose image is the three nonzero 2-bit
labels. A block supplies the two columns of its linear output wiring.

The symbolic solver never lists the exponentially large support. It returns
actual source witnesses. Unsupported merges raise UnsupportedCoupling, which
means UNKNOWN, not UNSAT. Exact counts are deliberately not propagated.
"""
from dataclasses import dataclass
from itertools import combinations
from typing import Optional


class UnsupportedCoupling(RuntimeError):
    pass


def basis(vectors):
    pivots = {}
    for value in vectors:
        if not isinstance(value, int) or value < 0:
            raise ValueError('vectors must be nonnegative integers')
        v = value
        for p in sorted(pivots, reverse=True):
            if (v >> p) & 1:
                v ^= pivots[p]
        if v:
            p = v.bit_length() - 1
            for q in list(pivots):
                if (pivots[q] >> p) & 1:
                    pivots[q] ^= v
            pivots[p] = v
    return tuple(pivots[p] for p in sorted(pivots, reverse=True))


def combine(vectors, coefficients):
    result = 0
    for i, v in enumerate(vectors):
        if (coefficients >> i) & 1:
            result ^= v
    return result


def solve_columns(columns, target):
    pivots = {}
    for i, original in enumerate(columns):
        v, c = original, 1 << i
        while v:
            p = v.bit_length() - 1
            if p not in pivots:
                pivots[p] = (v, c)
                break
            w, d = pivots[p]
            v, c = v ^ w, c ^ d
    v, c = target, 0
    while v:
        p = v.bit_length() - 1
        if p not in pivots:
            return None
        w, d = pivots[p]
        v, c = v ^ w, c ^ d
    return c


def intersection(left, right):
    left, right = basis(left), basis(right)
    columns = left + right
    pivots, answers = {}, []
    for i, original in enumerate(columns):
        v, c = original, 1 << i
        while v:
            p = v.bit_length() - 1
            if p not in pivots:
                pivots[p] = (v, c)
                break
            w, d = pivots[p]
            v, c = v ^ w, c ^ d
        if not v:
            answers.append(combine(left, c & ((1 << len(left)) - 1)))
    return basis(answers)


@dataclass(frozen=True)
class Support:
    offset: int
    directions: tuple
    hole: Optional[int] = None

    def contains(self, point):
        return (point != self.hole and
                solve_columns(self.directions, point ^ self.offset) is not None)

    @property
    def dimension(self):
        return len(self.directions)


def affine_support(offset, directions, hole=None):
    directions = basis(directions)
    if hole is not None:
        if solve_columns(directions, hole ^ offset) is None:
            raise ValueError('the deleted point must belong to the carrier')
        if not directions:
            raise ValueError('empty supports are not accepted')
        if len(directions) == 1:
            return Support(hole ^ directions[0], (), None)
    return Support(offset, directions, hole)


@dataclass
class Node:
    support: Support
    leaf: Optional[int] = None
    columns: Optional[tuple] = None
    left: Optional['Node'] = None
    right: Optional['Node'] = None
    third: Optional['Node'] = None
    overlap: tuple = ()
    rule: str = 'leaf'


def block_node(columns, index):
    if len(columns) != 2:
        raise ValueError('each phi block has two wiring columns')
    directions = basis(columns)
    support = affine_support(0, directions, 0 if len(directions) == 2 else None)
    return Node(support, leaf=index, columns=tuple(columns))


def merge(left, right):
    a, b = left.support, right.support
    overlap = intersection(a.directions, b.directions)
    directions = basis(a.directions + b.directions)
    offset = a.offset ^ b.offset
    hole = None
    if a.hole is None and b.hole is None:
        rule = 'affine-plus-affine'
    elif a.hole is None or b.hole is None:
        free, punctured = (a, b) if a.hole is None else (b, a)
        if not free.directions:
            hole = free.offset ^ punctured.hole
            rule = 'singleton-translation'
        elif overlap:
            rule = 'affine-overlap-fills-hole'
        else:
            return None
    elif len(overlap) >= 2:
        rule = 'two-holes-filled'
    elif len(overlap) == 1:
        hole = a.hole ^ b.hole ^ overlap[0]
        rule = 'one-dimensional-hole-transfer'
    else:
        return None
    support = affine_support(offset, directions, hole)
    return Node(support, left=left, right=right, overlap=overlap, rule=rule)


def merge_three(left, right, third):
    """Three transverse punctured planes in a four-space fill the carrier."""
    items = (left, right, third)
    if any(n.support.dimension != 2 or n.support.hole is None for n in items):
        return None
    if any(intersection(a.support.directions, b.support.directions)
           for a, b in combinations(items, 2)):
        return None
    directions = basis(v for n in items for v in n.support.directions)
    if len(directions) != 4:
        return None
    offset = left.support.offset ^ right.support.offset ^ third.support.offset
    return Node(affine_support(offset, directions), left=left, right=right,
                third=third, rule='three-transverse-planes-fill')


def build_overlap_tree(blocks):
    """Construct any available sound merge sequence, or report UNKNOWN."""
    pending = [block_node(pair, i) for i, pair in enumerate(blocks)]
    if not pending:
        return Node(affine_support(0, ()), leaf=-1)
    while len(pending) > 1:
        found = None
        for i in range(len(pending)):
            for j in range(i + 1, len(pending)):
                node = merge(pending[i], pending[j])
                if node is not None:
                    found = (i, j, node)
                    break
            if found is not None:
                break
        if found is not None:
            i, j, node = found
            removed = (i, j)
        else:
            triple = None
            for indices in combinations(range(len(pending)), 3):
                node = merge_three(*(pending[i] for i in indices))
                if node is not None:
                    triple = (indices, node)
                    break
            if triple is None:
                raise UnsupportedCoupling('no supported merge remains; decision is UNKNOWN')
            removed, node = triple
        pending = [v for k, v in enumerate(pending) if k not in removed] + [node]
    return pending[0]


def lift_values(root, target):
    if not root.support.contains(target):
        return None
    result, stack = {}, [(root, target)]
    while stack:
        node, point = stack.pop()
        if node.leaf is not None:
            if node.leaf >= 0:
                result[node.leaf] = point
            continue
        if node.third is not None:
            a, b, c = node.left.support, node.right.support, node.third.support
            good = None
            for choice in range(4):
                w = c.offset ^ combine(c.directions, choice)
                if w == c.hole:
                    continue
                coeff = solve_columns(a.directions + b.directions,
                                      point ^ w ^ a.offset ^ b.offset)
                if coeff is None:
                    continue
                u = a.offset ^ combine(a.directions, coeff & 3)
                v = point ^ w ^ u
                if a.contains(u) and b.contains(v):
                    good = (u, v, w)
                    break
            if good is None:
                raise ArithmeticError('three-plane support lift failed')
            stack.extend(((node.left, good[0]), (node.right, good[1]),
                          (node.third, good[2])))
            continue
        left, right = node.left, node.right
        a, b = left.support, right.support
        coeff = solve_columns(a.directions + b.directions, point ^ a.offset ^ b.offset)
        if coeff is None:
            raise ArithmeticError('carrier decomposition failed')
        u = a.offset ^ combine(a.directions, coeff & ((1 << len(a.directions)) - 1))
        v = point ^ u
        # At most two decompositions can be excluded by the two holes.
        shifts = [0]
        if node.overlap:
            shifts.append(node.overlap[0])
        if len(node.overlap) >= 2:
            shifts += [node.overlap[1], node.overlap[0] ^ node.overlap[1]]
        good = next(((u ^ z, v ^ z) for z in shifts
                     if a.contains(u ^ z) and b.contains(v ^ z)), None)
        if good is None:
            raise ArithmeticError('certified support has no lifted decomposition')
        stack.append((right, good[1]))
        stack.append((left, good[0]))
    return result


def phi(triple):
    x, y, z = triple
    return (1 ^ (x & y)) | ((1 ^ ((x ^ y) & z)) << 1)


PHI_SECTION = {1: (1, 0, 1), 2: (1, 1, 0), 3: (0, 0, 0)}


def lift_sources(root, target, blocks):
    values = lift_values(root, target)
    if values is None:
        return None
    answer = []
    for j, columns in enumerate(blocks):
        label = next((s for s in (1, 2, 3) if combine(columns, s) == values[j]), None)
        if label is None:
            raise ArithmeticError('source label lift failed')
        answer.append(PHI_SECTION[label])
    check = 0
    for columns, triple in zip(blocks, answer):
        check ^= combine(columns, phi(triple))
    if check != target:
        raise ArithmeticError('source assignment does not satisfy the target')
    return tuple(answer)


def graph_nodes(n, edges):
    edges = tuple(tuple(e) for e in edges)
    if n < 0 or len({tuple(sorted(e)) for e in edges}) != len(edges):
        raise ValueError('expected a simple loopless graph')
    adjacent = [[] for _ in range(n)]
    for j, (u, v) in enumerate(edges):
        if u == v or not (0 <= u < n and 0 <= v < n):
            raise ValueError('invalid graph edge')
        adjacent[u].append((v, j))
        adjacent[v].append((u, j))
    blocks = [(1 << u, 1 << v) for u, v in edges]
    visited, components = set(), []
    for start in range(n):
        if start in visited:
            continue
        vertices, tree_edges, queue = [start], [], [start]
        visited.add(start)
        for u in queue:
            for v, j in adjacent[u]:
                if v not in visited:
                    visited.add(v)
                    vertices.append(v)
                    queue.append(v)
                    tree_edges.append(j)
        mask = sum(1 << v for v in vertices)
        extra = [j for j, (u, _) in enumerate(edges) if u in vertices and j not in tree_edges]
        order = tree_edges + extra
        if not order:
            root = Node(affine_support(0, ()), leaf=-1)
        else:
            root = block_node(blocks[order[0]], order[0])
            for j in order[1:]:
                root = merge(root, block_node(blocks[j], j))
                if root is None:
                    raise ArithmeticError('connected graph merge should always be supported')
        components.append((mask, root, tuple(vertices), tuple(order)))
    return tuple(blocks), tuple(components)


def solve_graph(n, edges, target):
    if target < 0 or target >= (1 << n):
        raise ValueError('target outside the output cube')
    blocks, components = graph_nodes(n, edges)
    values = {}
    for mask, root, _, _ in components:
        local = lift_values(root, target & mask)
        if local is None:
            return None
        values.update(local)
    answer = []
    for j, pair in enumerate(blocks):
        s = next(s for s in (1, 2, 3) if combine(pair, s) == values[j])
        answer.append(PHI_SECTION[s])
    check = 0
    for pair, triple in zip(blocks, answer):
        check ^= combine(pair, phi(triple))
    if check != target:
        raise ArithmeticError('graph witness failed direct verification')
    return tuple(answer)
