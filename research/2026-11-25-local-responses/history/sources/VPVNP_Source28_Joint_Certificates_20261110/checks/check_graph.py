#!/usr/bin/env python3
"""Exact finite checks for source28 graph lemmas; not a universal lower bound.

Uses SymPy rational/symbolic arithmetic.  The local GHZ checks retain the real
edge dimension n^2: the non-v endpoints are fixed to label 0 by the prefix,
while terminal multipliers range over all n^2 edge coordinates. All identically
zero matrix rows are omitted, with their number and the full ambient dimension
recorded. The graph projection checks enumerate every complete edge-coordinate
configuration of C4 and K3,3 at n=2.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

import sympy as sp


def ghz_block(n: int) -> list[dict]:
    t = sp.symbols('t')
    N = n*n
    at = lambda a: a*n  # neighbor label fixed to 0
    legal = [(at(a), at(a), at(a)) for a in range(n)]
    columns = []
    col_tags = []
    # The special U_xy vector and n-2 canonical U_xy vectors.
    for kind in [0] + list(range(2, n)):
        for z in range(N):
            if kind == 0:
                col = {(at(0), at(1), z): sp.Integer(1),
                       (at(0), at(0), z): t}
            else:
                col = {(at(kind), at(kind), z): sp.Integer(1)}
            columns.append(col)
            col_tags.append(('xy', kind, z))
    # U_xz vector.
    for y in range(N):
        columns.append({(at(0), y, at(0)): -sp.Integer(1),
                        (at(1), y, at(1)): t})
        col_tags.append(('xz', y))
    rows = sorted(set(legal).union(*(set(c) for c in columns)))
    row_index = {r:i for i, r in enumerate(rows)}
    M = sp.zeros(len(rows), len(columns))
    for j, col in enumerate(columns):
        for row, value in col.items():
            M[row_index[row], j] = value
    leg_idx = [row_index[a] for a in legal]
    bad_idx = [i for i in range(len(rows)) if i not in set(leg_idx)]
    target = sp.zeros(len(rows), 1)
    for i in leg_idx:
        target[i] = 1
    # Verify the displayed rational terminal solution symbolically.
    coeff = sp.zeros(len(columns), 1)
    for j, tag in enumerate(col_tags):
        if tag == ('xy', 0, at(0)) or tag == ('xz', at(1)):
            coeff[j] = 1/t
        elif tag[0] == 'xy' and tag[1] >= 2 and tag[2] == at(tag[1]):
            coeff[j] = 1
    assert (M*coeff-target).applyfunc(sp.simplify) == sp.zeros(len(rows), 1)
    out = []
    for value in [0, 1, 2]:
        Mt = M.subs(t, sp.Integer(value))
        A = Mt[leg_idx, :]
        B = Mt[bad_idx, :]
        null = B.nullspace()
        K = sp.Matrix.hstack(*null) if null else sp.zeros(M.cols, 0)
        legal_image = A*K
        first = sp.zeros(n, 1)
        first[0] = 1
        if value != 0:
            first[1] = 1
        expected_cols = [first]
        for a in range(2, n):
            e = sp.zeros(n, 1); e[a] = 1; expected_cols.append(e)
        expected = sp.Matrix.hstack(*expected_cols)
        rank_mu = Mt.rank()
        rank_bad = B.rank()
        legal_rank = legal_image.rank()
        expected_mu = n*N - (1 if value == 0 else 0)
        expected_bad = n*N - (n if value == 0 else n-1)
        assert rank_mu == expected_mu
        assert rank_bad == expected_bad
        assert legal_rank == n-1
        assert legal_image.row_join(expected).rank() == n-1
        augmented_rank = Mt.row_join(target).rank()
        generated = augmented_rank == rank_mu
        assert generated == (value != 0)
        out.append({
            'n': n, 'edge_dimension': N, 'parameter_t': value,
            'full_ambient_rows': N**3, 'nonzero_or_target_rows_retained': len(rows),
            'columns': M.cols, 'rank_mu': rank_mu, 'rank_B': rank_bad,
            'dim_ker_mu': M.cols-rank_mu, 'dim_ker_B': K.cols,
            'legal_image_dimension': legal_rank,
            'legal_image_equals_claimed_span': True,
            'claimed_legal_basis': [[str(x) for x in c] for c in expected_cols],
            'augmented_rank': augmented_rank, 'target_generated': generated,
            'symbolic_terminal_solution_verified_for_nonzero_t': True,
        })
    return out


def local_labels(edges, edge_indices, coordinates, n):
    labels = {}
    for i in edge_indices:
        u, v = edges[i]
        a, b = divmod(coordinates[i], n)
        for vertex, label in [(u, a), (v, b)]:
            if vertex in labels and labels[vertex] != label:
                return None
            labels[vertex] = label
    return labels


def projection_check(name, edges, side, n=2):
    S = tuple(side)
    C = tuple(i for i in range(len(edges)) if i not in S)
    vs = {v for i in S for v in edges[i]}
    vc = {v for i in C for v in edges[i]}
    boundary = sorted(vs & vc)
    assignments = list(itertools.product(range(n), repeat=len(boundary)))
    r = len(assignments)
    num_legal = 0
    for coordinates in itertools.product(range(n*n), repeat=len(edges)):
        all_labels = local_labels(edges, range(len(edges)), coordinates, n)
        expected = int(all_labels is not None)
        ls = local_labels(edges, S, coordinates, n)
        lc = local_labels(edges, C, coordinates, n)
        # Sum_alpha A_alpha(coord_S)B_alpha(coord_C) has at most one nonzero term.
        obtained = int(ls is not None and lc is not None and
                       all(ls[v] == lc[v] for v in boundary))
        assert obtained == expected
        num_legal += expected
    vertices = sorted(vs | vc)
    assert num_legal == n**len(vertices)

    def diagonal_witness_matrix(edge_side):
        matrix = sp.zeros(r, r)
        for col, beta in enumerate(assignments):
            vertex_labels = dict.fromkeys(vertices, 0)
            vertex_labels.update(dict(zip(boundary, beta)))
            coords = [n*vertex_labels[u]+vertex_labels[v] for u,v in edges]
            ls = local_labels(edges, edge_side, coords, n)
            assert ls is not None
            for row, alpha in enumerate(assignments):
                matrix[row, col] = int(all(ls[v] == a for v,a in zip(boundary, alpha)))
        assert matrix == sp.eye(r)
        return matrix.rank()
    rank_a = diagonal_witness_matrix(S)
    rank_b = diagonal_witness_matrix(C)

    def is_matching(indices):
        deg = {}
        for i in indices:
            for v in edges[i]: deg[v] = deg.get(v, 0) + 1
        return max(deg.values(), default=0) <= 1
    ia = is_matching(S)
    ib = is_matching(C)
    z = sp.symbols('z')
    if not ia and not ib:
        coeff = sp.diag(*([1-z]*r+[z]))
        case = 'neither_identity_in_projector_span'
        generic_rank = r+1
    elif ia and ib:
        coeff = (1-z)*sp.eye(r)+z*sp.ones(r, r)
        case = 'both_identities_in_projector_spans'
        generic_rank = r
    elif not ia:
        coeff = ((1-z)*sp.eye(r)).col_join(z*sp.ones(1,r))
        case = 'only_complement_identity_in_projector_span'
        generic_rank = r
    else:
        coeff = ((1-z)*sp.eye(r)).row_join(z*sp.ones(r,1))
        case = 'only_side_identity_in_projector_span'
        generic_rank = r
    points = [sp.Integer(0), sp.Integer(1), sp.Integer(2)]
    if ia and ib and r > 1:
        points.append(-sp.Rational(1,r-1))
    ranks = []
    for value in points:
        actual = coeff.subs(z,value).rank()
        expected = (1 if value == 1 else r if value == 0 else generic_rank)
        if ia and ib and r>1 and value == -sp.Rational(1,r-1):
            expected = r-1
        assert actual == expected
        ranks.append({'z':str(value),'coefficient_matrix_rank':actual})
    return {
        'graph':name,'n':n,'edges':[list(e) for e in edges],'side_edge_indices':list(S),
        'boundary_vertices':boundary,'b':len(boundary),'r':r,
        'complete_coordinates_enumerated':(n*n)**len(edges),
        'legal_coordinates':num_legal,'full_projector_identity_verified':True,
        'left_witness_submatrix_rank':rank_a,'right_witness_submatrix_rank':rank_b,
        'operator_schmidt_rank_P':r,'D_coefficient_case':case,
        'D_generic_operator_schmidt_rank':generic_rank,'D_exact_ranks':ranks,
        'all_ones_projection_is_graph_tensor':True,
        'scope':'Full diagonal action enumerated; OSR lower bound certified by identity witness submatrices.',
    }


def main():
    c4=[(0,2),(0,3),(1,2),(1,3)]
    k33=[(u,v) for u in range(3) for v in range(3,6)]
    result={
        'scope':'Finite exact checks only. No universal source lower bound is established.',
        'arithmetic':'SymPy exact integers, rationals, and symbolic expressions; no floating-point rank tests.',
        'ghz_block_scope':'One fixed-prefix assignment. Full edge dimension n^2 is retained, including illegal neighbor labels. Zero rows omitted exactly.',
        'ghz_blocks':[item for n in [2,3,4] for item in ghz_block(n)],
        'projection_checks':[
            projection_check('C4',c4,[0,1]),
            projection_check('C4',c4,[0,3]),
            projection_check('C4',c4,[0]),
            projection_check('K3,3',k33,[0,1,4,5]),
        ],
        'passed':True,
    }
    out=Path(__file__).resolve().parents[1]/'results'/'graph_check.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'passed':True,'output':str(out),'ghz_cases':len(result['ghz_blocks']),
                      'projection_cases':len(result['projection_checks']),
                      'coordinates_enumerated':sum(x['complete_coordinates_enumerated'] for x in result['projection_checks'])}))


if __name__ == '__main__':
    main()
