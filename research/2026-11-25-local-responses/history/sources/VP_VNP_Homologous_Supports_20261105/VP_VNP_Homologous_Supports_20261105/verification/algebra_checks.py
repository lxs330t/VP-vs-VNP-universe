#!/usr/bin/env python3
"""Small, reproducible finite-dimensional checks of the algebraic lemmas.

These checks are independent numerical sanity checks, not substitutes for the
proofs.  They use only NumPy, a fixed seed, and small dense matrices.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np


SEED = 20261105
TOL = 1e-8
RNG = np.random.default_rng(SEED)


def randc(shape):
    return (RNG.normal(size=shape) + 1j * RNG.normal(size=shape)) / np.sqrt(2.0)


def herm(a):
    return (a + a.conj().T) / 2


def norm(a):
    return float(np.linalg.norm(a))


def matrix_rank(a):
    return int(np.count_nonzero(np.linalg.svd(a, compute_uv=False) > TOL))


def range_basis(a):
    if a.shape[1] == 0:
        return np.zeros((a.shape[0], 0), dtype=complex)
    u, s, _ = np.linalg.svd(a, full_matrices=False)
    return u[:, s > TOL]


def null_basis(a):
    _, s, vh = np.linalg.svd(a, full_matrices=True)
    rank = int(np.count_nonzero(s > TOL))
    return vh[rank:].conj().T


def projector(a):
    b = range_basis(a)
    return b @ b.conj().T


def spectral_support(a):
    ev, u = np.linalg.eigh(herm(a))
    b = u[:, ev > TOL]
    return b @ b.conj().T


def flatten(v, dims, subset):
    subset = tuple(sorted(subset))
    other = tuple(i for i in range(len(dims)) if i not in subset)
    order = subset + other
    rows = int(np.prod([dims[i] for i in subset], dtype=int))
    cols = int(np.prod([dims[i] for i in other], dtype=int))
    return np.transpose(v.reshape(dims), order).reshape(rows, cols)


def lift_operator(p, dims, subset):
    subset = tuple(sorted(subset))
    other = tuple(i for i in range(len(dims)) if i not in subset)
    order = subset + other
    inverse = tuple(np.argsort(order))
    ordered_dims = tuple(dims[i] for i in order)
    rest_dim = int(np.prod([dims[i] for i in other], dtype=int))
    ordered = np.kron(p, np.eye(rest_dim))
    axes = inverse + tuple(len(dims) + i for i in inverse)
    total = int(np.prod(dims, dtype=int))
    return np.transpose(ordered.reshape(ordered_dims + ordered_dims), axes).reshape(total, total)


def shorted_case(name, a, target_dim, expect_inclusion):
    ambient, coeff_dim = a.shape
    at, bp = a[:target_dim], a[target_dim:]
    s = a @ a.conj().T
    nk = null_basis(bp)
    pk = nk @ nk.conj().T
    z_kernel = herm(at @ pk @ at.conj().T)
    c = s[target_dim:, target_dim:]
    z_schur = herm(
        s[:target_dim, :target_dim]
        - s[:target_dim, target_dim:] @ np.linalg.pinv(c, rcond=1e-12) @ s[target_dim:, :target_dim]
    )

    # Compute T intersect range(A) independently via the orthogonal complement
    # of range(A), rather than by reusing ker(A_perp).
    target_basis = np.eye(ambient, dtype=complex)[:, :target_dim]
    pa = projector(a)
    inter_coeff = null_basis((np.eye(ambient) - pa) @ target_basis)
    p_inter = target_basis @ inter_coeff @ inter_coeff.conj().T @ target_basis.conj().T
    p_z = np.zeros((ambient, ambient), dtype=complex)
    p_z[:target_dim, :target_dim] = spectral_support(z_kernel)

    inclusion_error = norm((np.eye(ambient) - pa) @ target_basis)
    rank_z = matrix_rank(z_kernel)
    rank_rhs = (coeff_dim - matrix_rank(bp)) - (coeff_dim - matrix_rank(a))
    result = {
        "name": name,
        "ambient_dimension": ambient,
        "coefficient_dimension": coeff_dim,
        "target_dimension": target_dim,
        "rank_A": matrix_rank(a),
        "rank_A_perp": matrix_rank(bp),
        "rank_C": matrix_rank(c),
        "C_dimension": int(c.shape[0]),
        "rank_Z": rank_z,
        "kernel_dimension_difference": rank_rhs,
        "independent_intersection_dimension": int(inter_coeff.shape[1]),
        "schur_vs_kernel_error": norm(z_schur - z_kernel),
        "range_intersection_projector_error": norm(p_z - p_inter),
        "target_range_inclusion_error": inclusion_error,
        "minimum_Z_eigenvalue": float(np.linalg.eigvalsh(z_kernel).min()),
    }
    assert result["schur_vs_kernel_error"] < TOL
    assert result["range_intersection_projector_error"] < TOL
    assert rank_z == rank_rhs == inter_coeff.shape[1]
    if expect_inclusion:
        assert inclusion_error < TOL
        inverse_error = norm(np.linalg.pinv(s, rcond=1e-12)[:target_dim, :target_dim] - np.linalg.inv(z_kernel))
        result["compressed_pseudoinverse_error"] = inverse_error
        assert inverse_error < TOL
    else:
        assert inclusion_error > 0.1
        result["compressed_pseudoinverse_identity_asserted"] = False
    return result


def check_shorted():
    cases = []
    cases.append(shorted_case("full_row_rank", randc((7, 11)), 3, True))

    top_and_independent_bottom = randc((5, 9))
    bottom_embedding = randc((5, 2))
    singular_c_a = np.vstack((top_and_independent_bottom[:3], bottom_embedding @ top_and_independent_bottom[3:]))
    cases.append(shorted_case("singular_C_but_target_contained", singular_c_a, 3, True))

    generators = np.zeros((6, 3), dtype=complex)
    generators[0, 0] = 1
    generators[1, 1] = generators[3, 1] = 1
    generators[4, 2] = 1
    cases.append(shorted_case("proper_nonzero_target_intersection", generators @ randc((3, 5)), 3, False))

    bad_s = np.ones((2, 2))
    schur = float(bad_s[0, 0] - bad_s[0, 1] * np.linalg.pinv(bad_s[1:, 1:])[0, 0] * bad_s[1, 0])
    compressed = float(np.linalg.pinv(bad_s)[0, 0])
    assert abs(schur) < TOL and abs(compressed - 0.25) < TOL
    return {
        "cases": cases,
        "necessity_of_range_inclusion": {
            "S": [[1, 1], [1, 1]],
            "target": "span(e_1)",
            "shorted_Z": schur,
            "compressed_S_pseudoinverse": compressed,
            "would_fail_if_inclusion_assumption_were_omitted": True,
        },
    }


def check_graph_compression():
    edges = ((0, 1), (1, 2), (2, 3), (3, 0))
    dims = (4, 4, 4, 4)
    psi = np.zeros(np.prod(dims), dtype=complex)
    for labels in itertools.product(range(2), repeat=4):
        local = tuple(2 * labels[u] + labels[v] for u, v in edges)
        psi[np.ravel_multi_index(local, dims)] = 0.25
    erased = (0,)
    remaining = (1, 2, 3)
    rem_dims = (4, 4, 4)
    # This matrix has the remaining coordinates as rows.
    rem_flat = flatten(psi, dims, remaining)
    rho = rem_flat @ rem_flat.conj().T
    r = spectral_support(rho)
    r_basis = range_basis(r)
    assert matrix_rank(r) == 4
    assert norm(rho - r / 4) < TOL

    # Fix the two deleted-edge endpoint labels to zero.  This is an explicit
    # vector in the reduced support with precisely the fixed GHZ entanglement.
    sharp_t = np.zeros(64, dtype=complex)
    for a2, a3 in itertools.product(range(2), repeat=2):
        local = (a2, 2 * a2 + a3, 2 * a3)
        sharp_t[np.ravel_multi_index(local, rem_dims)] = 0.5
    assert norm(r @ sharp_t - sharp_t) < TOL

    cases = []
    for original_v, ranks in [((1,), (1, 2, 3)), ((1, 3), (1, 2, 4, 6))]:
        positions = tuple(remaining.index(e) for e in original_v)
        untouched = {2, 3}
        c = sum(
            any(e in original_v and v in edges[e] for e in remaining)
            and any(e not in original_v and v in edges[e] for e in remaining)
            for v in untouched
        )
        vdim = 4 ** len(original_v)
        target_matrix = flatten(sharp_t, rem_dims, positions)
        left, sv, _ = np.linalg.svd(target_matrix, full_matrices=True)
        assert np.count_nonzero(sv > TOL) == 2 ** c
        assert np.max(np.abs(sv[sv > TOL] ** 2 - 2.0 ** (-c))) < TOL

        random_direction_max = 0.0
        for _ in range(3):
            tv = r_basis @ randc((r_basis.shape[1],))
            tv /= np.linalg.norm(tv)
            largest_schmidt_sq = float(np.linalg.svd(flatten(tv, rem_dims, positions), compute_uv=False)[0] ** 2)
            random_direction_max = max(random_direction_max, largest_schmidt_sq)
        assert random_direction_max <= 2.0 ** (-c) + TOL

        for qrank in ranks:
            random_q, _ = np.linalg.qr(randc((vdim, qrank)))
            random_p = random_q @ random_q.conj().T
            random_lift = lift_operator(random_p, rem_dims, positions)
            random_value = float(np.linalg.eigvalsh(herm(r @ random_lift @ r)).max())
            sharp_p = left[:, :qrank] @ left[:, :qrank].conj().T
            sharp_lift = lift_operator(sharp_p, rem_dims, positions)
            sharp_value = float(np.linalg.eigvalsh(herm(r @ sharp_lift @ r)).max())
            bound = min(1.0, qrank * 2.0 ** (-c))
            assert random_value <= bound + TOL
            assert abs(sharp_value - bound) < TOL
            cases.append({
                "V_edges": list(original_v),
                "local_V_dimension": vdim,
                "untouched_crossing_vertex_count": int(c),
                "projector_rank": qrank,
                "sharp_theoretical_bound": bound,
                "random_projector_compression_norm": random_value,
                "sharp_projector_compression_norm": sharp_value,
                "sharpness_error": abs(sharp_value - bound),
                "max_schmidt_square_in_three_random_target_directions": random_direction_max,
            })
    return {
        "original_graph": "cycle C4",
        "edge_party_dimension": 4,
        "incidence_dimension_n": 2,
        "erased_edges": list(erased),
        "remaining_ambient_dimension": 64,
        "target_support_rank": matrix_rank(r),
        "flat_marginal_error": norm(rho - r / 4),
        "cases": cases,
    }


def check_laminar():
    dims = (3, 3, 3, 3)
    sets = ((0,), (0, 1), (2,), (2, 3))
    original_bases = [range_basis(randc((3 ** len(s), 1))) for s in sets]
    p_ranks = [int(a.shape[1]) for a in original_bases]
    original_projectors = [lift_operator(a @ a.conj().T, dims, s) for a, s in zip(original_bases, sets)]
    w_projector = spectral_support(sum(original_projectors))
    new_bases = []
    new_projectors = []
    for s, a in zip(sets, original_bases):
        local_dims = tuple(dims[i] for i in s)
        ds = np.zeros((3 ** len(s), 3 ** len(s)), dtype=complex)
        for t, at in zip(sets, original_bases):
            if set(t) < set(s):
                local_positions = tuple(s.index(i) for i in t)
                ds += lift_operator(at @ at.conj().T, local_dims, local_positions)
        desc_projector = spectral_support(ds)
        new_a = range_basis((np.eye(a.shape[0]) - desc_projector) @ a)
        new_bases.append(new_a)
        new_projectors.append(lift_operator(new_a @ new_a.conj().T, dims, s))
    new_w = spectral_support(sum(new_projectors))
    commutator_max = max(norm(p @ q - q @ p) for p in new_projectors for q in new_projectors)
    q_projectors = []
    residual = np.eye(81, dtype=complex)
    for p in new_projectors:
        q_projectors.append(p @ residual)
        residual = residual @ (np.eye(81) - p)
    decomposition_error = norm(sum(q_projectors) - w_projector)
    orthogonality_max = max(norm(q_projectors[i] @ q_projectors[j]) for i in range(4) for j in range(i))

    f = w_projector @ randc((81,))
    f /= np.linalg.norm(f)
    pieces = [q @ f for q in q_projectors]
    schmidt_ranks = [matrix_rank(flatten(piece, dims, s)) for piece, s in zip(pieces, sets)]
    nuclear_certificate = sum(float(np.linalg.svd(flatten(piece, dims, s), compute_uv=False).sum()) for piece, s in zip(pieces, sets))
    sqrt_rank_bound = float(np.sqrt(sum(p_ranks)) * np.linalg.norm(f))

    # An exact AME(4,3) vector provides a nontrivial union-bound target.
    psi = np.zeros(81, dtype=complex)
    for a, b in itertools.product(range(3), repeat=2):
        psi[np.ravel_multi_index((a, b, (a + b) % 3, (a + 2 * b) % 3), dims)] = 1 / 3
    marginal_opnorms = []
    for s in sets:
        mat = flatten(psi, dims, s)
        marginal_opnorms.append(float(np.linalg.eigvalsh(herm(mat @ mat.conj().T)).max()))
    actual_mass = float(np.vdot(psi, w_projector @ psi).real)
    union_bound = float(sum(p * v for p, v in zip(p_ranks, marginal_opnorms)))

    assert norm(w_projector - new_w) < TOL
    assert commutator_max < TOL
    assert decomposition_error < TOL
    assert orthogonality_max < TOL
    assert all(a <= b for a, b in zip(schmidt_ranks, p_ranks))
    assert nuclear_certificate <= sqrt_rank_bound + TOL
    assert actual_mass <= union_bound + TOL
    return {
        "party_dimensions": list(dims),
        "laminar_sets": [list(s) for s in sets],
        "original_support_ranks": p_ranks,
        "normalized_support_ranks": [int(a.shape[1]) for a in new_bases],
        "sum_module_rank": matrix_rank(w_projector),
        "sum_module_preservation_error": norm(w_projector - new_w),
        "max_projector_commutator_error": commutator_max,
        "boolean_projection_sum_error": decomposition_error,
        "max_boolean_projection_overlap": orthogonality_max,
        "piece_cut_ranks": schmidt_ranks,
        "sum_piece_squared_norms": float(sum(np.linalg.norm(piece) ** 2 for piece in pieces)),
        "sum_piece_nuclear_norms": nuclear_certificate,
        "sqrt_total_rank_times_F_norm": sqrt_rank_bound,
        "target": "AME(4,3): (a,b,a+b,a+2b) over F3",
        "target_support_overlap": actual_mass,
        "spectral_union_bound": union_bound,
        "target_marginal_operator_norms": marginal_opnorms,
    }


def main():
    result = {
        "seed": SEED,
        "numpy_version": np.__version__,
        "absolute_tolerance": TOL,
        "purpose": "Independent small finite-dimensional sanity checks; not a proof or a lower-bound experiment.",
        "shorted_operator": check_shorted(),
        "uniform_graph_compression": check_graph_compression(),
        "laminar_normalization": check_laminar(),
        "all_checks_passed": True,
    }
    output = Path(__file__).with_name("algebra_checks_results.json")
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"all_checks_passed": True, "result_file": str(output), "seed": SEED}, ensure_ascii=False))


if __name__ == "__main__":
    main()
