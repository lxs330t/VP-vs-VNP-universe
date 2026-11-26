"""Exact module/parity reductions for binary complementarity.

No third-party dependency. Matrices and vectors are integer bit masks over F2.
Unsupported width limits return UNKNOWN, never UNSAT. The general modular
algorithm counts actual solutions, and its stored witnesses are actual points.
"""
from dataclasses import dataclass


def parity(x):
    return x.bit_count() & 1


def validate(rows):
    n = len(rows)
    if any(not isinstance(r, int) or r < 0 or r >= 1 << n for r in rows):
        raise ValueError("Matrix must be an n by n binary integer-mask matrix")
    return n


def is_solution(rows, x, field=0):
    return all(not ((x >> i) & 1) or parity(r & x) == field
               for i, r in enumerate(rows))


def actual_basis(points):
    """Return an independent sublist, not arbitrary reduced combinations."""
    pivots, selected = {}, []
    for x in points:
        y = x
        while y:
            p = y.bit_length() - 1
            if p not in pivots:
                pivots[p] = y
                selected.append(x)
                break
            y ^= pivots[p]
    return selected


def span(points):
    out = {0}
    for p in points:
        out |= {x ^ p for x in tuple(out)}
    return out


def transpose(rows):
    return [sum(((r >> j) & 1) << i for i, r in enumerate(rows))
            for j in range(len(rows))]


def is_module(rows, mask):
    n = len(rows)
    cols = transpose(rows)
    for v in range(n):
        if not ((mask >> v) & 1):
            if rows[v] & mask not in (0, mask):
                return False
            if cols[v] & mask not in (0, mask):
                return False
    return bool(mask)


def pair_closure(rows, u, v):
    """The smallest directed module containing u and v."""
    n = len(rows)
    cols = transpose(rows)
    mask = (1 << u) | (1 << v)
    while True:
        extra = 0
        for j in range(n):
            if (mask >> j) & 1:
                continue
            if rows[j] & mask not in (0, mask) or cols[j] & mask not in (0, mask):
                extra |= 1 << j
        if not extra:
            return mask
        mask |= extra


@dataclass
class Node:
    vertices: int
    vertex: int = -1
    diagonal: int = 0
    children: tuple = ()
    coupling: tuple = ()

    @property
    def leaf(self):
        return self.vertex >= 0


def _proper_module(rows):
    n = len(rows)
    if n < 3:
        return None
    full = (1 << n) - 1
    cols = transpose(rows)
    # A two-point module is smallest possible; this shortcut helps blowups.
    for u in range(n):
        for v in range(u + 1, n):
            outside = full ^ (1 << u) ^ (1 << v)
            if not ((rows[u] ^ rows[v]) & outside) and not ((cols[u] ^ cols[v]) & outside):
                return (1 << u) | (1 << v)
    best = None
    for u in range(n):
        for v in range(u + 1, n):
            m = pair_closure(rows, u, v)
            if m != full and (best is None or m.bit_count() < best.bit_count()):
                best = m
    return best


def _induced_offdiag(rows, inds):
    return tuple(sum(((rows[i] >> j) & 1) << b
                     for b, j in enumerate(inds) if b != a)
                 for a, i in enumerate(inds))


def discover_modules(rows):
    """Polynomial splitter-closure decomposition; no optimal-width claim."""
    n = validate(rows)
    if not n:
        return None
    nodes = [Node(1 << i, i, (rows[i] >> i) & 1) for i in range(n)]
    current = [r & ~(1 << i) for i, r in enumerate(rows)]
    while len(nodes) > 1:
        m = _proper_module(current)
        if m is None:
            return Node(sum(x.vertices for x in nodes), children=tuple(nodes),
                        coupling=tuple(current))
        inside = [i for i in range(len(nodes)) if (m >> i) & 1]
        outside = [i for i in range(len(nodes)) if not ((m >> i) & 1)]
        block = Node(sum(nodes[i].vertices for i in inside),
                     children=tuple(nodes[i] for i in inside),
                     coupling=_induced_offdiag(current, inside))
        representatives = outside + [inside[0]]
        current = list(_induced_offdiag(current, representatives))
        nodes = [nodes[i] for i in outside] + [block]
    return nodes[0]


def tree_stats(node):
    if node is None:
        return {"width": 0, "nodes": 0, "leaves": 0}
    if node.leaf:
        return {"width": 1, "nodes": 1, "leaves": 1}
    sub = [tree_stats(c) for c in node.children]
    return {"width": max([len(node.children)] + [s["width"] for s in sub]),
            "nodes": 1 + sum(s["nodes"] for s in sub),
            "leaves": sum(s["leaves"] for s in sub)}


def reconstruct(node, n):
    rows = [0] * n
    def rec(v):
        if v.leaf:
            rows[v.vertex] |= v.diagonal << v.vertex
            return
        for child in v.children:
            rec(child)
        for a, child in enumerate(v.children):
            incoming = 0
            for b, other in enumerate(v.children):
                if (v.coupling[a] >> b) & 1:
                    incoming |= other.vertices
            mask = child.vertices
            while mask:
                bit = mask & -mask
                rows[bit.bit_length() - 1] |= incoming
                mask ^= bit
    if node is not None:
        rec(node)
    return rows


def _tables(node, e):
    # index = 4*external_field + 2*support_parity + target_parity.
    counts, witnesses = [0] * 8, [None] * 8
    if node is None:
        counts[0] = counts[4] = 1
        witnesses[0] = witnesses[4] = 0
        return counts, witnesses
    if node.leaf:
        for h in (0, 1):
            counts[4 * h] = 1
            witnesses[4 * h] = 0
            if h == node.diagonal:
                i = 4 * h + 2 + ((e >> node.vertex) & 1)
                counts[i] = 1
                witnesses[i] = 1 << node.vertex
        return counts, witnesses
    tables = [_tables(c, e) for c in node.children]
    k = len(tables)
    for h in (0, 1):
        for z in range(1 << k):
            ways, witness = [1, 0], [0, None]
            for a, (child_count, child_witness) in enumerate(tables):
                field = h ^ parity(node.coupling[a] & z)
                offset = 4 * field + 2 * ((z >> a) & 1)
                nw, nx = [0, 0], [None, None]
                for t0 in (0, 1):
                    for t1 in (0, 1):
                        q = ways[t0] * child_count[offset + t1]
                        t = t0 ^ t1
                        nw[t] += q
                        if q and nx[t] is None:
                            nx[t] = witness[t0] ^ child_witness[offset + t1]
                ways, witness = nw, nx
            offset = 4 * h + 2 * parity(z)
            for t in (0, 1):
                counts[offset + t] += ways[t]
                if ways[t] and witnesses[offset + t] is None:
                    witnesses[offset + t] = witness[t]
    return counts, witnesses


def modular_table(rows, e, root=None, max_width=20):
    n = validate(rows)
    if e < 0 or e >= 1 << n:
        raise ValueError("Target has coordinates outside the matrix")
    if root is None:
        root = discover_modules(rows)
    if reconstruct(root, n) != list(rows):
        raise ValueError("Supplied module tree does not reconstruct the input matrix")
    stats = tree_stats(root)
    if max_width is not None and stats["width"] > max_width:
        return {"status": "UNKNOWN", "reason": "module width cap", **stats}
    counts, witnesses = _tables(root, e)
    odd = counts[1] + counts[3]
    witness = witnesses[1] if counts[1] else witnesses[3]
    if witness is not None:
        assert is_solution(rows, witness) and parity(e & witness) == 1
    return {"status": "SAT" if odd else "UNSAT", "odd_count": odd,
            "total_count": sum(counts[:4]), "witness": witness,
            "table": counts, "table_witnesses": witnesses, **stats}


def twin_partition(rows):
    n = validate(rows)
    cols = transpose(rows)
    parent = list(range(n))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    full = (1 << n) - 1
    for i in range(n):
        for j in range(i + 1, n):
            outside = full ^ (1 << i) ^ (1 << j)
            if ((rows[i] >> i) & 1) != ((rows[j] >> j) & 1):
                continue
            if ((rows[i] >> j) & 1) != ((rows[j] >> i) & 1):
                continue
            if (rows[i] ^ rows[j]) & outside or (cols[i] ^ cols[j]) & outside:
                continue
            parent[find(j)] = find(i)
    cells = {}
    for i in range(n):
        cells.setdefault(find(i), []).append(i)
    return list(cells.values())


def twin_data(rows, cells=None):
    n = validate(rows)
    if cells is None:
        cells = twin_partition(rows)
    if any(not c for c in cells) or sorted(i for cell in cells for i in cell) != list(range(n)):
        raise ValueError("Cells must be a partition of all matrix coordinates")
    representatives = [c[0] for c in cells]
    q = len(cells)
    B = [sum(((rows[i] >> j) & 1) << b for b, j in enumerate(representatives))
         for i in representatives]
    C, d = [], []
    for a, cell in enumerate(cells):
        c = ((rows[cell[0]] >> cell[1]) & 1) if len(cell) > 1 else 0
        C.append((B[a] & ~(1 << a)) | (c << a))
        d.append(((B[a] >> a) & 1) ^ c)
    # The claimed factorization is a fully checked certificate.
    for a, cell in enumerate(cells):
        for i in cell:
            expected = d[a] << i
            for b, other in enumerate(cells):
                if (C[a] >> b) & 1:
                    expected ^= sum(1 << j for j in other)
            if expected != rows[i]:
                raise ValueError("Not a valid uniform-diagonal twin partition")
    return cells, B, C, d


def lift_twin_basis(rows, quotient_actual_basis, cells=None):
    """Lift a supplied COMPLETE actual-solution basis of the quotient span.

    Completeness is an explicit input premise; twin_span below establishes it
    by exhaustive quotient enumeration under a charged width cap.
    """
    cells, B, C, d = twin_data(rows, cells)
    if any(not is_solution(B, z) for z in quotient_actual_basis):
        raise ValueError("Quotient generator is not a complementary point")
    def lift(z):
        return sum(((z >> a) & 1) << cell[0] for a, cell in enumerate(cells))
    generators = [lift(z) for z in quotient_actual_basis]
    active = []
    for a, cell in enumerate(cells):
        activating = next((z for z in quotient_actual_basis if parity(C[a] & z)), None)
        enabled = d[a] == 0 or activating is not None
        active.append(enabled)
        if not enabled:
            continue
        for i in cell[1:]:
            pair = (1 << cell[0]) | (1 << i)
            generators.append(pair if d[a] == 0 else lift(activating) ^ pair)
    basis = actual_basis(generators)
    assert all(is_solution(rows, x) for x in basis)
    assert len(basis) == len(actual_basis(quotient_actual_basis)) + sum(
        len(cell) - 1 for cell, enabled in zip(cells, active) if enabled)
    return basis, active


def twin_span(rows, e=0, max_quotient=20):
    n = validate(rows)
    if e < 0 or e >= 1 << n:
        raise ValueError("Target outside matrix")
    cells, B, C, d = twin_data(rows)
    q = len(B)
    if max_quotient is not None and q > max_quotient:
        return {"status": "UNKNOWN", "reason": "twin quotient cap", "quotient_size": q}
    qb = actual_basis(z for z in range(1 << q) if is_solution(B, z))
    basis, active = lift_twin_basis(rows, qb, cells)
    witness = next((x for x in basis if parity(e & x)), None)
    return {"status": "SAT" if witness is not None else "UNSAT", "witness": witness,
            "basis": basis, "span_dimension": len(basis), "cells": cells,
            "quotient": B, "quotient_size": q, "active_cells": active}


def cyclic7_blowup(sizes):
    if len(sizes) != 7 or any(s < 1 for s in sizes):
        raise ValueError("Need seven positive cell sizes")
    cells, offset = [], 0
    for size in sizes:
        cells.append(list(range(offset, offset + size)))
        offset += size
    masks = [sum(1 << i for i in cell) for cell in cells]
    rows = [0] * offset
    for a, cell in enumerate(cells):
        for i in cell:
            rows[i] = (1 << i) | masks[(a + 1) % 7] | masks[(a + 2) % 7]
    return rows, cells


def cyclic7_counts(sizes, e):
    rows, cells = cyclic7_blowup(sizes)
    n = sum(sizes)
    if e < 0 or e >= 1 << n:
        raise ValueError("Target outside matrix")
    C = [(1 << ((a + 1) % 7)) | (1 << ((a + 2) % 7)) for a in range(7)]
    B = [r | (1 << a) for a, r in enumerate(C)]
    total = 1 + sum(1 << (n - sizes[a] - 6) for a in range(7))
    odd = 0
    for z in range(1, 128):
        if not is_solution(B, z):
            continue
        active = [a for a in range(7) if parity(C[a] & z)]
        exponent = sum(sizes[a] - 1 for a in active)
        mixed = any(len({(e >> i) & 1 for i in cells[a]}) > 1 for a in active)
        if mixed:
            odd += 1 << (exponent - 1)
        else:
            t = 0
            for a in active:
                t ^= ((e >> cells[a][0]) & 1) & ((z >> a) & 1)
            odd += t << exponent
    return total, odd


def cyclic_band_matrix(n):
    if n < 1:
        raise ValueError("Positive cycle length required")
    return [(1 << i) ^ (1 << ((i + 1) % n)) ^ (1 << ((i + 2) % n))
            for i in range(n)]


def _tile_word(length):
    if length < 0 or length == 1:
        raise ValueError("Length is not a nonnegative combination of 2 and 3")
    return ([1, 1, 0] + [1, 0] * ((length - 3) // 2)) if length & 1 else [1, 0] * (length // 2)


def cyclic_band_witness(n, e):
    """Exact polynomial witness/NO algorithm for I+P+P^2 on any cycle."""
    rows = cyclic_band_matrix(n)
    if e < 0 or e >= 1 << n:
        raise ValueError("Target outside cycle")
    if n < 5 or n == 6:
        return next((x for x in range(1 << n) if is_solution(rows, x) and parity(e & x)), None)
    if not e:
        return None
    if e == (1 << n) - 1:
        if n == 7:
            return None
        b = {0: 2, 1: 1, 2: 0, 3: 3}[n % 4]
        a = (n - 3 * b) // 2
        assert a >= 1 and a & 1
        bits = [1, 0] * a + [1, 1, 0] * b
        x = sum(bit << i for i, bit in enumerate(bits))
    else:
        i = next(i for i in range(n) if ((e >> i) & 1) != ((e >> ((i + 1) % n)) & 1))
        rest = _tile_word(n - 5)
        first = [1, 1, 0, 1, 0] + rest
        second = [1, 0, 1, 1, 0] + rest
        rotate = (i - 1) % n
        x = sum(bit << ((j + rotate) % n) for j, bit in enumerate(first))
        if not parity(e & x):
            x = sum(bit << ((j + rotate) % n) for j, bit in enumerate(second))
    assert is_solution(rows, x) and parity(e & x)
    return x


def _matrix3_product(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def cyclic_band_counts(n, e):
    """Exact counts via a 3-state transfer matrix, arbitrary nonuniform e."""
    if n < 1 or e < 0 or e >= 1 << n:
        raise ValueError("Invalid cycle/target")
    if n < 3:
        rows = cyclic_band_matrix(n)
        points = [x for x in range(1 << n) if is_solution(rows, x)]
        return len(points), sum(parity(x & e) for x in points)
    # States label a zero, the first one, and the second consecutive one.
    T = [[0, 1, 0], [1, 0, 1], [1, 0, 0]]
    product = [[int(i == j) for j in range(3)] for i in range(3)]
    for i in range(n):
        sign = -1 if ((e >> i) & 1) else 1
        weighted = [T[0], [sign * x for x in T[1]], [sign * x for x in T[2]]]
        product = _matrix3_product(product, weighted)
    signed = sum(product[i][i] for i in range(3))
    p = [3, 0, 2]
    for i in range(3, n + 1):
        p.append(p[i - 2] + p[i - 3])
    nonzero_count = p[n]
    assert (nonzero_count - signed) % 2 == 0
    return 1 + nonzero_count, (nonzero_count - signed) // 2
