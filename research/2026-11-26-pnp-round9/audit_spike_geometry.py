"""Exact common-tip paired-plane solver and independent GF(2) audit helpers.

Clauses are (row0, row1, forbidden_label), with integer bit-vector rows.
The solver returns UNSUPPORTED when its structural recognizer fails.
It never turns a missing structural decomposition into an UNSAT claim.
NetworkX supplies the established polynomial general-graph matching routine.
"""

from __future__ import annotations

from dataclasses import dataclass


def parity(x: int) -> int:
    return x.bit_count() & 1


def rank(rows) -> int:
    piv = {}
    for row in rows:
        x = row
        while x:
            p = x.bit_length() - 1
            if p in piv:
                x ^= piv[p]
            else:
                piv[p] = x
                break
    return len(piv)


def rref(rows, n):
    rows = list(rows)
    pivots = []
    j = 0
    for col in range(n):
        p = next((i for i in range(j, len(rows)) if rows[i] >> col & 1), None)
        if p is None:
            continue
        rows[j], rows[p] = rows[p], rows[j]
        for i in range(len(rows)):
            if i != j and rows[i] >> col & 1:
                rows[i] ^= rows[j]
        pivots.append(col)
        j += 1
    return rows, pivots


def nullspace(rows, n):
    rr, pp = rref(rows, n)
    ps = set(pp)
    result = []
    for free in range(n):
        if free in ps:
            continue
        x = 1 << free
        for i, p in enumerate(pp):
            if rr[i] >> free & 1:
                x |= 1 << p
        result.append(x)
    return result


def solve_linear(rows, rhs, n):
    aug = [a | ((b & 1) << n) for a, b in zip(rows, rhs)]
    rr, pp = rref(aug, n)
    if any((a & ((1 << n) - 1)) == 0 and a >> n & 1 for a in rr):
        return None
    return sum(((rr[i] >> n) & 1) << p for i, p in enumerate(pp))


def coordinates(v, basis):
    """Coordinates in an independent supplied row basis; None outside span."""
    piv = {}
    for i, row in enumerate(basis):
        x, c = row, 1 << i
        while x:
            p = x.bit_length() - 1
            if p in piv:
                y, d = piv[p]
                x, c = x ^ y, c ^ d
            else:
                piv[p] = x, c
                break
        if not x:
            raise ValueError("Basis must be independent")
    x, c = v, 0
    while x:
        p = x.bit_length() - 1
        if p not in piv:
            return None
        y, d = piv[p]
        x, c = x ^ y, c ^ d
    return c


def value(rows, x):
    return sum(parity(a & x) << i for i, a in enumerate(rows))


def transform_pair(matrows, y):
    return value(matrows, y)


@dataclass
class CommonTip:
    tip: int
    pairs: list
    joint_rows: list
    relations: list
    local_forbidden: list
    local_tip_matrices: list
    second_forbidden: list
    rank: int


def recognize_common_tip(clauses, n):
    """Find a supplied-plane tip and a compatible perfect pairing, in poly time."""
    import networkx as nx

    t = len(clauses)
    if t < 3 or t % 2 == 0 or any(rank(c[:2]) != 2 for c in clauses):
        return None
    all_rank = rank(a for c in clauses for a in c[:2])
    for tip in range(t):
        T = list(clauses[tip][:2])
        rest = [i for i in range(t) if i != tip]
        if any(rank(T + list(clauses[i][:2])) != 4 for i in rest):
            continue
        graph = nx.Graph()
        graph.add_nodes_from(rest)
        for p, i in enumerate(rest):
            for j in rest[p + 1:]:
                if rank(T + list(clauses[i][:2]) + list(clauses[j][:2])) == 4:
                    graph.add_edge(i, j)
        matching = nx.max_weight_matching(graph, maxcardinality=True)
        if 2 * len(matching) != len(rest):
            continue
        pairs = sorted(tuple(sorted(e)) for e in matching)
        joint, first, qmat, second = [], [], [], []
        for i, j in pairs:
            Bi = list(clauses[i][:2])
            co = [coordinates(a, Bi + T) for a in clauses[j][:2]]
            assert all(a is not None for a in co)
            P = [a & 3 for a in co]
            Q = [a >> 2 for a in co]
            assert rank(P) == 2
            Yi = [
                (Bi[0] if a & 1 else 0) ^ (Bi[1] if a & 2 else 0)
                for a in P
            ]
            joint.extend(Yi)
            first.append(transform_pair(P, clauses[i][2]))
            qmat.append(Q)
            second.append(clauses[j][2])
        joint.extend(T)
        transpose = [sum(((a >> k) & 1) << j for j, a in enumerate(joint)) for k in range(n)]
        rel = nullspace(transpose, len(joint))
        assert rank(joint) == all_rank
        assert len(rel) == t + 1 - all_rank
        return CommonTip(tip, pairs, joint, rel, first, qmat, second, all_rank)
    return None


def common_tip_solve(clauses, n, max_states=None):
    """Exact count plus one witness; time O(2^q poly(L)), q=t+1-rank."""
    dec = recognize_common_tip(clauses, n)
    if dec is None:
        return {"status": "UNSUPPORTED"}
    k = len(dec.relations)
    if max_states is not None and 2 ** k > max_states:
        return {"status": "UNKNOWN", "reason": "state limit", "q": k}
    p = len(dec.pairs)

    def contribution(pos, y):
        return sum(parity(((a >> (2 * pos)) & 3) & y) << h for h, a in enumerate(dec.relations))

    total, first_witness = 0, None
    for tip_value in range(4):
        if tip_value == clauses[dec.tip][2]:
            continue
        states = {0: 1}
        history = []
        for i in range(p):
            forbidden = {dec.local_forbidden[i], dec.second_forbidden[i] ^ transform_pair(dec.local_tip_matrices[i], tip_value)}
            choices = [y for y in range(4) if y not in forbidden]
            new, pred = {}, {}
            for state, count in states.items():
                for y in choices:
                    nxt = state ^ contribution(i, y)
                    new[nxt] = new.get(nxt, 0) + count
                    pred.setdefault(nxt, (state, y))
            states = new
            history.append(pred)
        target = contribution(p, tip_value)
        count = states.get(target, 0)
        total += count
        if count and first_witness is None:
            labels, state = [0] * p, target
            for i in reversed(range(p)):
                state, labels[i] = history[i][state]
            rhs = [bit for y in labels + [tip_value] for bit in (y & 1, (y >> 1) & 1)]
            first_witness = solve_linear(dec.joint_rows, rhs, n)
            assert first_witness is not None
            assert all(value(c[:2], first_witness) != c[2] for c in clauses)
    return {"status": "SAT" if total else "UNSAT", "witness": first_witness,
            "count": total * (1 << (n - dec.rank)), "q": k, "tip": dec.tip,
            "pairs": dec.pairs, "rank": dec.rank}


def binary_spike(rank_r, forbidden=None):
    """Doubled-normal affine clauses from the standard binary r-spike."""
    if rank_r < 3:
        raise ValueError("r >= 3 required")
    v = (1 << rank_r) - 1
    points = [a for i in range(rank_r) for a in (1 << i, (1 << i) ^ v)] + [v]
    forbidden = [0] * len(points) if forbidden is None else forbidden
    return [(a, a << rank_r, c) for a, c in zip(points, forbidden)]


def unique_solution_core(n):
    """All rank-two clauses, unique full deficiency-one core, one solution."""
    if n < 2:
        raise ValueError("n >= 2 required")
    u = (1 << (n + 1)) - 2
    return [(1, u, 1), (1, u, 3)] + [(1, 1 << (i + 1), 2) for i in range(n)]


def max_rank_deficiency(clauses):
    """Exponential audit oracle only; the production solver does not call it."""
    best, maximizers = 0, []
    for mask in range(1 << len(clauses)):
        rows = [a for i, c in enumerate(clauses) if mask >> i & 1 for a in c[:2]]
        deficiency = mask.bit_count() - rank(rows)
        if deficiency > best:
            best, maximizers = deficiency, [mask]
        elif deficiency == best:
            maximizers.append(mask)
    return best, maximizers


def brute_count(clauses, n):
    return sum(all(value(c[:2], x) != c[2] for c in clauses) for x in range(1 << n))


def canonical_basis(rows, n):
    rr, piv = rref(rows, n)
    return tuple(rr[:len(piv)])


def quotient_remainder(row, U):
    for a in U:
        pivot = (a & -a).bit_length() - 1
        if row >> pivot & 1:
            row ^= a
    return row


@dataclass
class QuotientCenter:
    center: tuple
    groups: list
    joint_rows: list
    relations: list
    rank: int
    local_dimension: int


def build_quotient_center(clauses, n, U):
    """Normalize equal projected normal spaces after quotient by U."""
    U = canonical_basis(U, n)
    groups_by_key = {}
    for index, clause in enumerate(clauses):
        normals = clause[:2]
        projected = [quotient_remainder(a, U) for a in normals]
        key = canonical_basis(projected, n)
        if key not in groups_by_key:
            lifts = []
            for v in key:
                found = None
                for choice in range(1, 4):
                    a = (normals[0] if choice & 1 else 0) ^ (normals[1] if choice & 2 else 0)
                    if quotient_remainder(a, U) == v:
                        found = a
                        break
                assert found is not None
                lifts.append(found)
            groups_by_key[key] = {"lifts":lifts,"clauses":[]}
        group = groups_by_key[key]
        basis = list(U) + group["lifts"]
        coefficients = [coordinates(a, basis) for a in normals]
        assert all(a is not None for a in coefficients)
        h = len(U)
        group["clauses"].append({"index":index,"center":[a & ((1<<h)-1) for a in coefficients],
            "local":[a >> h for a in coefficients],"forbidden":clause[2]})
    groups = list(groups_by_key.values())
    joint = list(U)
    for group in groups:
        group["offset"] = len(joint)
        joint.extend(group["lifts"])
    R = rank(a for c in clauses for a in c[:2])
    assert rank(joint) == R
    transpose = [sum(((a >> k) & 1) << j for j,a in enumerate(joint)) for k in range(n)]
    rel = nullspace(transpose, len(joint))
    return QuotientCenter(U, groups, joint, rel, R, len(joint)-len(U))


def discover_quotient_center(clauses, n):
    """Search zero plus every line/plane inside one input normal plane."""
    candidates = {()}
    for c in clauses:
        if c[0]:
            candidates.add((c[0],))
        if c[1]:
            candidates.add((c[1],))
        if c[0] ^ c[1]:
            candidates.add((c[0] ^ c[1],))
        candidates.add(canonical_basis(c[:2], n))
    best, best_score = None, None
    for U in sorted(candidates, key=lambda u:(len(u),u)):
        dec = build_quotient_center(clauses, n, U)
        score = (len(U)+len(dec.relations), len(dec.relations), len(U), U)
        if best_score is None or score < best_score:
            best, best_score = dec, score
    return best


def quotient_center_solve(clauses, n, max_states=None):
    """Deterministic exact count/witness, exponential only in h+q.

    Discovery checks <=1+4t candidate centers; h<=2. No NetworkX dependency.
    A state cap gives UNKNOWN, never UNSAT, if it is insufficient.
    """
    dec = discover_quotient_center(clauses, n)
    h, q = len(dec.center), len(dec.relations)
    if max_states is not None and (1 << q) > max_states:
        return {"status":"UNKNOWN","reason":"state limit","h":h,"q":q}

    def contribution(offset, width, y):
        return sum(parity(((a >> offset) & ((1<<width)-1)) & y) << j for j,a in enumerate(dec.relations))

    total, witness = 0, None
    for center_value in range(1 << h):
        states, history = {0:1}, []
        for group in dec.groups:
            width = len(group["lifts"])
            choices = [y for y in range(1<<width) if all(
                value(c["local"],y) ^ value(c["center"],center_value) != c["forbidden"]
                for c in group["clauses"])]
            new, pred = {}, {}
            for state,count in states.items():
                for y in choices:
                    nxt = state ^ contribution(group["offset"],width,y)
                    new[nxt] = new.get(nxt,0) + count
                    pred.setdefault(nxt,(state,y))
            states = new
            history.append(pred)
        target = contribution(0,h,center_value)
        count = states.get(target,0)
        total += count
        if count and witness is None:
            ys, state = [0]*len(dec.groups), target
            for i in reversed(range(len(dec.groups))):
                state, ys[i] = history[i][state]
            rhs = [(center_value>>i)&1 for i in range(h)]
            for y,group in zip(ys,dec.groups):
                rhs.extend((y>>i)&1 for i in range(len(group["lifts"])))
            witness = solve_linear(dec.joint_rows,rhs,n)
            assert witness is not None
            assert all(value(c[:2],witness) != c[2] for c in clauses)
    return {"status":"SAT" if total else "UNSAT","count":total*(1<<(n-dec.rank)),
        "witness":witness,"h":h,"q":q,"rank":dec.rank,"center":list(dec.center),
        "local_dimension":dec.local_dimension,"savings":len(clauses)-dec.local_dimension,
        "groups":len(dec.groups)}
