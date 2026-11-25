"""Coupled quadratic-label examples for the boundary solver."""

from collections import Counter
from fractions import Fraction

from boundary_solver import LocalChoice, WiringBlock, linear_image


def phi(bits):
    x, y, z = ((bits >> i) & 1 for i in range(3))
    return (1 ^ (x & y)) | ((1 ^ (x & z) ^ (y & z)) << 1)


def phi_choices(weighted=True):
    counts = Counter(phi(bits) for bits in range(8))
    return tuple(LocalChoice(label, Fraction(counts[label] if weighted else 1),
                             next(bits for bits in range(8) if phi(bits) == label))
                 for label in sorted(counts))


def colour_graph_blocks(vertices, edges, pins=None, weighted=True):
    """Nonzero vertex/edge labels with c_u+c_v+d_uv=0.

    Edges are pairs u<v. A pinned vertex is a constant local map, with no
    source variable. Each unpinned vertex/edge is a separate three-bit phi
    gadget. Returned block order handles closing edges before the new vertex.
    """
    edges = tuple(sorted((tuple(edge) for edge in edges), key=lambda e: (e[1], e[0])))
    if len(set(edges)) != len(edges) or any(not 0 <= u < v < vertices for u, v in edges):
        raise ValueError('edges must be distinct ordered vertex pairs')
    pins = {} if pins is None else dict(pins)
    if any(not 0 <= v < vertices or label not in (1, 2, 3) for v, label in pins.items()):
        raise ValueError('invalid pinned colour')
    choices = phi_choices(weighted)
    blocks = []
    for vertex in range(vertices):
        columns = tuple(sum(1 << (2 * i + bit) for i, edge in enumerate(edges)
                            if vertex in edge) for bit in range(2))
        local = (LocalChoice(pins[vertex], Fraction(1), None),) if vertex in pins else choices
        blocks.append(WiringBlock(columns, local, f'vertex_{vertex}'))
    for i, _ in enumerate(edges):
        blocks.append(WiringBlock((1 << (2 * i), 1 << (2 * i + 1)), choices, f'edge_{i}'))
    order = []
    for vertex in range(vertices):
        order.extend(vertices + i for i, edge in enumerate(edges) if edge[1] == vertex)
        order.append(vertex)
    return tuple(blocks), tuple(order)


def path_blocks(vertices, weighted=True):
    return colour_graph_blocks(vertices, [(i, i + 1) for i in range(vertices - 1)],
                               weighted=weighted)


def squared_path_blocks(vertices, final_colour=None, weighted=True):
    if vertices < 3:
        raise ValueError('squared path example needs at least three vertices')
    edges = [(i, j) for j in range(vertices) for i in range(max(0, j - 2), j)]
    pins = {0: 1, 1: 2}
    if final_colour is not None:
        pins[vertices - 1] = final_colour
    return colour_graph_blocks(vertices, edges, pins, weighted)


def transform_equations(blocks, target, change_columns):
    """Apply a supplied binary linear equation change; invertibility is caller's condition."""
    changed = tuple(WiringBlock(tuple(linear_image(change_columns, column)
                                     for column in block.columns),
                               block.choices, block.name) for block in blocks)
    return changed, linear_image(change_columns, target)


def dense_triangular_change(dimension):
    """A deterministic dense invertible lower-triangular binary matrix by columns."""
    return tuple(sum(1 << row for row in range(column, dimension))
                 for column in range(dimension))
