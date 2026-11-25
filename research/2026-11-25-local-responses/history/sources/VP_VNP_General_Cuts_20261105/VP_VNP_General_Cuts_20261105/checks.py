#!/usr/bin/env python3
"""Finite-case numerical consistency audit; not a replacement for proofs.

Requires only Python and NumPy. Run:
    OPENBLAS_NUM_THREADS=1 python checks.py

All structural ranks follow from the constructed factorizations in the proof.
Numerical ranks below are diagnostic only, with a declared tolerance. None is
used as evidence about an asymptotic lower bound or an exactly singular limit.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


SEED = 20261105
RANK_RTOL = 1e-10
CHECK_ATOL = 2e-8
RNG = np.random.default_rng(SEED)


def cnormal(shape):
    return (RNG.normal(size=shape) + 1j * RNG.normal(size=shape)) / math.sqrt(2)


def hermitian(a):
    return (a + a.conj().T) / 2


def orthonormal(d, r):
    q, _ = np.linalg.qr(cnormal((d, r)))
    return q[:, :r]


def prod(xs):
    return math.prod(int(x) for x in xs)


def subset_dim(dims, subset):
    return prod(dims[a] for a in subset)


def matricize(v, dims, side):
    side = tuple(sorted(side))
    rest = tuple(a for a in range(len(dims)) if a not in side)
    return np.asarray(v).reshape(dims).transpose(side + rest).reshape(
        subset_dim(dims, side), subset_dim(dims, rest)
    )


def unmatricize(matrix, dims, side):
    side = tuple(sorted(side))
    rest = tuple(a for a in range(len(dims)) if a not in side)
    order = side + rest
    shaped = matrix.reshape(tuple(dims[a] for a in order))
    return shaped.transpose(tuple(np.argsort(order))).reshape(-1)


def numerical_rank(matrix):
    s = np.linalg.svd(matrix, compute_uv=False)
    if len(s) == 0 or s[0] == 0:
        return 0
    return int(np.sum(s > RANK_RTOL * s[0]))


def support_projector(matrix, known_rank=None):
    u, s, _ = np.linalg.svd(matrix, full_matrices=False)
    rank = numerical_rank(matrix) if known_rank is None else int(known_rank)
    return u[:, :rank] @ u[:, :rank].conj().T, rank


def range_projector_psd(matrix):
    vals, vecs = np.linalg.eigh(hermitian(matrix))
    scale = max(1.0, float(np.max(np.abs(vals))))
    keep = vals > RANK_RTOL * scale
    q = vecs[:, keep] @ vecs[:, keep].conj().T
    return q, vals, int(np.sum(keep))


def embed_operator(op, side, dims):
    side = tuple(sorted(side))
    rest = tuple(a for a in range(len(dims)) if a not in side)
    order = side + rest
    size = prod(dims)
    ordered = np.kron(op, np.eye(subset_dim(dims, rest)))
    ordered_to_original = np.arange(size).reshape(dims).transpose(order).reshape(-1)
    result = np.zeros((size, size), dtype=complex)
    result[np.ix_(ordered_to_original, ordered_to_original)] = ordered
    return result


def partial_trace(op, dims, trace_out):
    dims_current = list(dims)
    tensor = op.reshape(tuple(dims_current + dims_current))
    for a in sorted(trace_out, reverse=True):
        n = len(dims_current)
        tensor = np.trace(tensor, axis1=a, axis2=a + n)
        dims_current.pop(a)
    size = prod(dims_current)
    return tensor.reshape(size, size)


def real_trace(a):
    z = np.trace(a)
    assert abs(float(z.imag)) < CHECK_ATOL * max(1.0, abs(float(z.real)))
    return float(z.real)


def nuclear_norm(matrix):
    return float(np.sum(np.linalg.svd(matrix, compute_uv=False)))


def random_low_cut_tensor(dims, cut, rank):
    left = subset_dim(dims, cut)
    right = prod(dims) // left
    a = orthonormal(left, rank)
    b = orthonormal(right, rank)
    weights = RNG.uniform(0.7, 1.3, size=rank) * np.exp(
        1j * RNG.uniform(-math.pi, math.pi, size=rank)
    )
    matrix = (a * weights) @ b.T
    return unmatricize(matrix, dims, cut)


def check_projection_span(qs):
    size = qs[0].shape[0]
    total = hermitian(sum(qs))
    joint, vals, joint_rank = range_projector_psd(total)
    evs, evectors = np.linalg.eigh(total)
    positive = evs > RANK_RTOL * max(1.0, float(np.max(np.abs(evs))))
    bad = positive & (evs < 0.5)
    bad_projector = evectors[:, bad] @ evectors[:, bad].conj().T
    omega = sum(real_trace(qs[i] @ qs[j]) for i in range(len(qs)) for j in range(i + 1, len(qs)))
    rhs_minus_lhs = hermitian(2 * total + bad_projector - joint)
    psd_margin = float(np.min(np.linalg.eigvalsh(rhs_minus_lhs)))
    assert psd_margin >= -CHECK_ATOL
    assert int(np.sum(bad)) <= 8 * omega + CHECK_ATOL

    test_rank = max(1, size // 3)
    basis = orthonormal(size, test_rank)
    test = basis @ basis.conj().T
    trace_lhs = real_trace(test @ joint)
    trace_rhs = 2 * sum(real_trace(test @ q) for q in qs) + 8 * omega
    assert trace_lhs <= trace_rhs + CHECK_ATOL

    n_support = sum(real_trace(q) for q in qs)
    defect_lhs = 2 * omega - (n_support - joint_rank)
    defect_rhs = float(np.linalg.norm(joint - total, "fro") ** 2)
    defect_error = abs(defect_lhs - defect_rhs)
    assert defect_error <= CHECK_ATOL * max(1.0, defect_rhs)
    return {
        "ambient_dimension": size,
        "projectors": len(qs),
        "joint_rank": joint_rank,
        "sum_support_ranks": n_support,
        "omega": omega,
        "bad_eigenvalue_count": int(np.sum(bad)),
        "operator_inequality_min_eigenvalue": psd_margin,
        "trace_inequality_slack": trace_rhs - trace_lhs,
        "defect_identity_absolute_error": defect_error,
        "smallest_positive_eigenvalue": float(vals[vals > RANK_RTOL].min()),
    }


def check_local_compression(dims, cuts, ranks, tensors, label):
    k = len(dims)
    m = len(cuts)
    f = sum(tensors)
    f_norm = float(np.linalg.norm(f))
    assert f_norm > 1e-9
    local_projections = [[None] * k for _ in range(m)]
    support_data = []
    rank_overlaps = []
    max_local_tail_ratio = 0.0
    max_trace_formula_error = 0.0
    max_trace_bound_violation = -math.inf
    nontrivial_individual_compressions = 0
    max_auxiliary_tail_ratio = 0.0

    for a in range(k):
        rest = tuple(v for v in range(k) if v != a)
        rest_dims = tuple(dims[v] for v in rest)
        full_set = set(range(k))
        oriented = [tuple(sorted(set(cut) if a not in cut else full_set - set(cut))) for cut in cuts]
        ps = []
        qs = []
        actual_ranks = []
        for i in range(m):
            matrix = matricize(tensors[i], dims, oriented[i])
            p, actual = support_projector(matrix, known_rank=ranks[i])
            assert numerical_rank(matrix) == ranks[i]
            side_on_rest = tuple(rest.index(v) for v in oriented[i])
            q = embed_operator(p, side_on_rest, rest_dims)
            global_q = embed_operator(q, rest, dims)
            assert np.linalg.norm(global_q @ tensors[i] - tensors[i]) <= CHECK_ATOL * max(1.0, np.linalg.norm(tensors[i]))
            ps.append(p)
            qs.append(q)
            actual_ranks.append(actual)

        overlaps = np.zeros((m, m))
        for i in range(m):
            for j in range(i + 1, m):
                actual = real_trace(qs[i] @ qs[j])
                overlaps[i, j] = overlaps[j, i] = actual
                common = tuple(sorted(set(oriented[i]) & set(oriented[j])))
                free = tuple(v for v in rest if v not in set(oriented[i]) | set(oriented[j]))
                trace_i = tuple(t for t, v in enumerate(oriented[i]) if v not in common)
                trace_j = tuple(t for t, v in enumerate(oriented[j]) if v not in common)
                marginal_i = partial_trace(ps[i], tuple(dims[v] for v in oriented[i]), trace_i)
                marginal_j = partial_trace(ps[j], tuple(dims[v] for v in oriented[j]), trace_j)
                predicted = subset_dim(dims, free) * real_trace(marginal_i @ marginal_j)
                max_trace_formula_error = max(max_trace_formula_error, abs(actual - predicted))
                assert abs(actual - predicted) <= CHECK_ATOL * max(1.0, abs(actual))
                upper = subset_dim(dims, free) * ranks[i] * ranks[j]
                max_trace_bound_violation = max(max_trace_bound_violation, actual - upper)
                assert actual <= upper + CHECK_ATOL

        omega_a = float(np.sum(overlaps) / 2)
        support_data.append({"party": a, "omega": omega_a})
        bounds_a = []
        for i in range(m):
            other_sum = sum(qs[j] for j in range(m) if j != i)
            other_support, _, _ = range_projector_psd(other_sum)
            kernel = hermitian(qs[i] @ other_support @ qs[i])
            ki, vi = np.linalg.eigh(kernel)
            t_bound = 2 * sum(overlaps[i, j] for j in range(m) if j != i)
            t_bound += 8 * sum(overlaps[j, ell] for j in range(m) for ell in range(j + 1, m) if j != i and ell != i)
            assert real_trace(kernel) <= t_bound + CHECK_ATOL
            high = ki >= 0.5
            high_rank = int(np.sum(high))
            assert high_rank <= 2 * t_bound + CHECK_ATOL
            high_projection = vi[:, high] @ vi[:, high].conj().T
            global_high = embed_operator(high_projection, rest, dims)
            auxiliary_tail = float(np.linalg.norm(tensors[i] - global_high @ tensors[i]))
            max_auxiliary_tail_ratio = max(max_auxiliary_tail_ratio, auxiliary_tail / f_norm)
            assert auxiliary_tail <= math.sqrt(2) * f_norm + CHECK_ATOL

            # The best rank-q Schmidt truncation on party a is used only after
            # proving a rank-q approximation on its complementary side.
            matrix_a = matricize(tensors[i], dims, (a,))
            ua, _, _ = np.linalg.svd(matrix_a, full_matrices=False)
            local_rank = min(high_rank, dims[a])
            local = ua[:, :local_rank] @ ua[:, :local_rank].conj().T
            local_projections[i][a] = local
            bounds_a.append(local_rank)
            if local_rank < dims[a]:
                nontrivial_individual_compressions += 1
            local_global = embed_operator(local, (a,), dims)
            local_tail = float(np.linalg.norm(tensors[i] - local_global @ tensors[i]))
            max_local_tail_ratio = max(max_local_tail_ratio, local_tail / f_norm)
            assert local_tail <= math.sqrt(2) * f_norm + CHECK_ATOL
        rank_overlaps.append(bounds_a)

    joint_local = []
    local_ranks = []
    for a in range(k):
        local_sum = sum(local_projections[i][a] for i in range(m))
        projection, _, rank = range_projector_psd(local_sum)
        joint_local.append(projection)
        local_ranks.append(rank)
        theoretical = (16 * m - 24) * support_data[a]["omega"]
        assert rank <= theoretical + CHECK_ATOL
    joint = np.array([[1.0 + 0j]])
    for p in joint_local:
        joint = np.kron(joint, p)

    core = joint @ f
    residuals = [x - joint @ x for x in tensors]
    assert np.linalg.norm(core + sum(residuals) - f) <= CHECK_ATOL
    assert np.linalg.norm(core) <= f_norm + CHECK_ATOL

    residual_nuclear = []
    residual_ranks = []
    residual_tail_ratios = []
    for i, residual in enumerate(residuals):
        residual_norm = float(np.linalg.norm(residual))
        residual_tail_ratios.append(residual_norm / f_norm)
        assert residual_norm <= math.sqrt(2 * k) * f_norm + CHECK_ATOL
        mat = matricize(residual, dims, cuts[i])
        # Exactly-zero residuals get absolute thresholding here, since the
        # relative numerical rank of roundoff alone has no mathematical meaning.
        residual_rank = 0 if residual_norm <= 1e-10 * max(1.0, np.linalg.norm(tensors[i])) else numerical_rank(mat)
        residual_ranks.append(residual_rank)
        assert residual_rank <= 2 * ranks[i]
        residual_nuclear.append(nuclear_norm(mat))

    core_choices = []
    dimension_choices = []
    for cut in cuts:
        other = tuple(a for a in range(k) if a not in cut)
        cut_dimension = min(prod(local_ranks[a] for a in cut), prod(local_ranks[a] for a in other))
        mat = matricize(core, dims, cut)
        nuc = nuclear_norm(mat)
        rank = 0 if np.linalg.norm(core) <= 1e-10 * max(1.0, f_norm) else numerical_rank(mat)
        assert rank <= cut_dimension
        assert nuc <= math.sqrt(cut_dimension) * f_norm + CHECK_ATOL
        core_choices.append((nuc, rank, cut))
        dimension_choices.append(cut_dimension)
    core_nuclear, core_rank, chosen_cut = min(core_choices, key=lambda item: item[0])
    dimension_term = math.sqrt(min(dimension_choices))
    certificate = core_nuclear + sum(residual_nuclear)
    theorem_bound = (dimension_term + 2 * math.sqrt(k) * sum(math.sqrt(r) for r in ranks)) * f_norm
    assert certificate <= theorem_bound + CHECK_ATOL
    record = {
        "label": label,
        "dimensions": list(dims),
        "cuts": [list(cut) for cut in cuts],
        "cut_ranks": list(ranks),
        "output_norm": f_norm,
        "sum_input_norms_over_output_norm": float(sum(np.linalg.norm(x) for x in tensors) / f_norm),
        "maximum_local_tail_over_output_norm": max_local_tail_ratio,
        "maximum_auxiliary_tail_over_output_norm": max_auxiliary_tail_ratio,
        "maximum_joint_tail_over_output_norm": max(residual_tail_ratios),
        "local_core_dimensions": local_ranks,
        "nontrivial_individual_compressions": nontrivial_individual_compressions,
        "trace_formula_maximum_absolute_error": max_trace_formula_error,
        "trace_bound_maximum_violation": max_trace_bound_violation,
        "constructed_nuclear_sum_over_output_norm": certificate / f_norm,
        "general_theorem_bound_over_output_norm": theorem_bound / f_norm,
        "constructed_atom_count": core_rank + sum(residual_ranks),
        "core_cut": list(chosen_cut),
        "core_rank": core_rank,
        "residual_cut_ranks": residual_ranks,
        "support_budgets": support_data,
    }
    canonical = [tuple(cut) for cut in cuts] == [(0, 1), (0, 2), (0, 3)] and k == 4
    if canonical:
        total_r = sum(ranks)
        p, s, t = ranks
        explicit_constant = 24 * (p * s + p * t + s * t) + 4 * sum(math.sqrt(r) for r in ranks)
        assert explicit_constant <= 10 * total_r ** 2 + CHECK_ATOL
        assert certificate <= 10 * total_r ** 2 * f_norm + CHECK_ATOL
        assert record["constructed_atom_count"] <= 64 * total_r ** 4 + 2 * total_r
        record["canonical_explicit_constant"] = explicit_constant
        record["canonical_10r_squared"] = 10 * total_r ** 2
        record["canonical_atom_count_bound"] = 64 * total_r ** 4 + 2 * total_r
    return record


def chain_counterexample(delta=0.1, epsilon=0.03):
    e = np.eye(3)
    us = [e[:, 0], (e[:, 0] + delta * e[:, 1]) / math.sqrt(1 + delta ** 2), (e[:, 1] + epsilon * e[:, 2]) / math.sqrt(1 + epsilon ** 2)]
    qs = [np.outer(u, u) for u in us]
    total = sum(qs)
    vals, vecs = np.linalg.eigh(total)
    pair_overlaps = [float(abs(np.vdot(us[i], us[j]))) for i, j in [(0, 1), (0, 2), (1, 2)]]
    assert pair_overlaps[0] > 0.5 and max(pair_overlaps[1:]) < 0.5
    assert 0 < vals[0] < 0.5
    outside_k = float(abs(vecs[2, 0]))
    assert outside_k > 0.1
    return {
        "delta": delta,
        "epsilon": epsilon,
        "pair_nonzero_singular_values": pair_overlaps,
        "sum_projection_eigenvalues": vals.tolist(),
        "smallest_eigenvector_norm_outside_pairwise_exceptional_space": outside_k,
        "span_inequality_check": check_projection_span(qs),
    }


def simplex_checks():
    records = []
    for m in (3, 5, 8):
        vectors = math.sqrt((m + 1) / m) * (np.eye(m + 1) - np.ones((m + 1, m + 1)) / (m + 1))
        qs = [np.outer(vectors[:, j], vectors[:, j]) for j in range(m + 1)]
        record = check_projection_span(qs)
        record["simplex_span_dimension"] = m
        record["expected_omega"] = (m + 1) / (2 * m)
        record["expected_defect_squared_norm"] = 1 / m
        assert abs(record["omega"] - record["expected_omega"]) < CHECK_ATOL
        records.append(record)
    return records


def projector_nuclear_amplification():
    records = []
    for n in (2, 5, 12):
        d = n + 1
        mat = np.diag([1 / math.sqrt(2)] + [1 / math.sqrt(2 * n)] * n)
        e = mat.reshape(-1)
        v = np.zeros(d * d)
        v[0] = 1
        projected = e * np.vdot(e, v)
        actual = nuclear_norm(projected.reshape(d, d))
        predicted = (1 + math.sqrt(n)) / 2
        assert abs(actual - predicted) < CHECK_ATOL
        records.append({"n": n, "actual_nuclear_norm": actual, "predicted_nuclear_norm": predicted})
    return records


def audit_constant_10():
    maximum_ratio = 0.0
    maximizing_tuple = None
    for p, s, t in itertools.product(range(1, 41), repeat=3):
        r = p + s + t
        explicit = 24 * (p * s + p * t + s * t) + 4 * (math.sqrt(p) + math.sqrt(s) + math.sqrt(t))
        ratio = explicit / (10 * r * r)
        if ratio > maximum_ratio:
            maximum_ratio = ratio
            maximizing_tuple = [p, s, t]
        assert explicit <= 10 * r * r + CHECK_ATOL
    return {
        "tested_positive_rank_range": [1, 40],
        "maximum_ratio_to_10r_squared": maximum_ratio,
        "maximizing_tuple": maximizing_tuple,
        "analytic_proof": "ps+pt+st <= r^2/3 and sqrt(p)+sqrt(s)+sqrt(t) <= sqrt(3r). For r>=3, 4sqrt(3r)<=2r^2 since r^3>=12. Hence 24(ps+pt+st)+4sum sqrt <=10r^2. Zero ranks use the prior one/two-cut bounds.",
    }


def main():
    random_projection_checks = []
    for ambient, count in [(7, 3), (11, 4), (17, 5)]:
        for _ in range(5):
            qs = []
            for _ in range(count):
                rank = int(RNG.integers(1, max(2, ambient // 2)))
                basis = orthonormal(ambient, rank)
                qs.append(basis @ basis.conj().T)
            random_projection_checks.append(check_projection_span(qs))

    compression_checks = []
    canonical_cuts = [(0, 1), (0, 2), (0, 3)]
    for dims in [(2, 2, 2, 2), (3, 3, 3, 3), (3, 2, 3, 2)]:
        for iteration in range(4):
            ranks = tuple(int(RNG.integers(1, 3)) for _ in canonical_cuts)
            tensors = [random_low_cut_tensor(dims, cut, rank) for cut, rank in zip(canonical_cuts, ranks)]
            compression_checks.append(check_local_compression(dims, canonical_cuts, ranks, tensors, f"canonical_random_{dims}_{iteration}"))

    # General cut families include three cuts whose common refinement has more
    # than four groups, plus four/five cut types, all balanced in k=5.
    for dims in [(2, 2, 2, 2, 2), (3, 2, 2, 2, 2)]:
        all_cuts = list(itertools.combinations(range(5), 2))
        for iteration in range(6):
            m = 3 + iteration % 3
            indices = RNG.choice(len(all_cuts), size=m, replace=False)
            cuts = [all_cuts[int(i)] for i in indices]
            ranks = tuple(int(RNG.integers(1, 3)) for _ in cuts)
            tensors = [random_low_cut_tensor(dims, cut, rank) for cut, rank in zip(cuts, ranks)]
            compression_checks.append(check_local_compression(dims, cuts, ranks, tensors, f"general_random_{dims}_{iteration}"))

    # Genuine cancellation in the leading common product vector. Keep t well
    # above sqrt(rank tolerance) so support ranks are not roundoff artifacts.
    for dims in [(2, 2, 2, 2), (3, 3, 3, 3)]:
        local = [orthonormal(d, 1)[:, 0] for d in dims]
        for t in (0.03, 0.003):
            tensors = []
            for cut, coefficient in zip(canonical_cuts, [1, 1, -2]):
                other = tuple(a for a in range(4) if a not in cut)
                left0 = np.kron(local[cut[0]], local[cut[1]])
                right0 = np.kron(local[other[0]], local[other[1]])
                left = left0 + t * cnormal(left0.shape)
                right = right0 + t * cnormal(right0.shape)
                tensors.append(coefficient * unmatricize(np.outer(left, right), dims, cut))
            compression_checks.append(check_local_compression(dims, canonical_cuts, (1, 1, 1), tensors, f"canonical_near_cancellation_{dims}_{t}"))

    result = {
        "purpose": "Finite-dimensional numerical consistency checks only; proofs and asymptotic claims do not rely on these experiments.",
        "seed": SEED,
        "numpy_version": np.__version__,
        "rank_relative_tolerance": RANK_RTOL,
        "assertion_absolute_tolerance": CHECK_ATOL,
        "zero_residual_handling": "Residuals with norm <=1e-10 times max(1,input norm) are treated as zero for diagnostic ranks; this avoids assigning a full rank to floating-point roundoff.",
        "random_projection_span": random_projection_checks,
        "local_compression": compression_checks,
        "three_line_counterexample": chain_counterexample(),
        "simplex": simplex_checks(),
        "rank_one_projector_nuclear_amplification": projector_nuclear_amplification(),
        "canonical_constant_10": audit_constant_10(),
        "all_assertions_passed": True,
    }
    result["summary"] = {
        "random_projection_trials": len(random_projection_checks),
        "local_compression_trials": len(compression_checks),
        "canonical_compression_trials": sum("canonical_10r_squared" in x for x in compression_checks),
        "arbitrary_family_compression_trials": sum("canonical_10r_squared" not in x for x in compression_checks),
        "maximum_defect_identity_error": max(x["defect_identity_absolute_error"] for x in random_projection_checks),
        "maximum_overlap_trace_formula_error": max(x["trace_formula_maximum_absolute_error"] for x in compression_checks),
        "maximum_input_norm_sum_to_output_norm": max(x["sum_input_norms_over_output_norm"] for x in compression_checks),
        "nontrivial_individual_compressions": sum(x["nontrivial_individual_compressions"] for x in compression_checks),
    }
    output = Path(__file__).with_name("checks_results.json")
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"all_assertions_passed": True, "output": str(output), **result["summary"]}, indent=2))


if __name__ == "__main__":
    main()
