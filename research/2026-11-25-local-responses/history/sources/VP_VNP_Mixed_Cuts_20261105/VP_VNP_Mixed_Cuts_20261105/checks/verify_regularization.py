#!/usr/bin/env python3
"""Deterministic numerical checks of the two-cut regularization proof.

Cuts are P=12|34 and Q=13|24. All tensors and projectors are complex.
This verifies selected finite instances and floating-point identities; it is
not a substitute for the mathematical proof in sections/08_regularization.tex.
Only regularization_results.txt beside this script is written.
"""

from pathlib import Path

import numpy as np


SEED = 20261105
TOL = 2e-11
RANK_TOL = 1e-10
P_CUT = (0, 1)
Q_CUT = (0, 2)


def matricize(tensor, axes):
    order = tuple(axes) + tuple(i for i in range(tensor.ndim) if i not in axes)
    rows = int(np.prod([tensor.shape[i] for i in axes]))
    return tensor.transpose(order).reshape(rows, -1)


def apply_operator(tensor, operator, axes):
    """Apply an operator to the stated tensor factors, in the stated order."""
    axes = tuple(axes)
    order = axes + tuple(i for i in range(tensor.ndim) if i not in axes)
    shape = tuple(tensor.shape[i] for i in order)
    result = operator @ matricize(tensor, axes)
    return result.reshape(shape).transpose(np.argsort(order))


def support_projector(tensor, axes, rank):
    # Use LEFT singular vectors with the selected factors as matrix rows.
    # This avoids a conjugation error when constructing right-ket supports.
    u, _, _ = np.linalg.svd(matricize(tensor, axes), full_matrices=False)
    basis = u[:, : min(rank, u.shape[1])]
    return basis @ basis.conj().T


def embed_operator(operator, pair, rest, dims):
    """Embed a two-factor operator in the three complementary factors."""
    shape = tuple(dims[i] for i in rest)
    size = int(np.prod(shape))
    identity = np.eye(size, dtype=complex).reshape(shape + shape)
    axes = tuple(rest.index(i) for i in pair)
    return apply_operator(identity, operator, axes).reshape(size, size)


def trace_to_shared(operator, pair, shared, dims):
    shape = tuple(dims[i] for i in pair)
    tensor = operator.reshape(shape + shape)
    drop = 0 if pair[1] == shared else 1
    return np.trace(tensor, axis1=drop, axis2=drop + 2)


def norm(tensor):
    return float(np.linalg.norm(tensor))


def nuclear(tensor, cut):
    return float(np.linalg.svd(matricize(tensor, cut), compute_uv=False).sum())


def rank(tensor, cut, scale=1.0):
    values = np.linalg.svd(matricize(tensor, cut), compute_uv=False)
    return int(np.count_nonzero(values > RANK_TOL * scale))


def random_unit(rng, shape):
    x = rng.standard_normal(shape) + 1j * rng.standard_normal(shape)
    return x / norm(x)


def orthogonal_unit(rng, base):
    x = random_unit(rng, base.shape)
    x -= np.vdot(base, x) * base
    return x / norm(x)


def p_product(a12, b34):
    return np.einsum("ab,cd->abcd", a12, b34)


def q_product(a13, b24):
    return np.einsum("ac,bd->abcd", a13, b24)


def generic_case(rng, dimension, p, s):
    shape = (dimension, dimension)
    x = sum(p_product(random_unit(rng, shape), random_unit(rng, shape))
            for _ in range(p)) / np.sqrt(p)
    y = sum(q_product(random_unit(rng, shape), random_unit(rng, shape))
            for _ in range(s)) / np.sqrt(s)
    return x, y


def cancelling_case(rng, dimension, p, delta=1e-4):
    """X and Y share exactly opposite, unit fully-product components."""
    a, b, c, d = [random_unit(rng, (dimension,)) for _ in range(4)]
    ab, cd = np.outer(a, b), np.outer(c, d)
    ac, bd = np.outer(a, c), np.outer(b, d)
    x = p_product(ab + delta * orthogonal_unit(rng, ab),
                  cd + delta * orthogonal_unit(rng, cd))
    y = -q_product(ac + delta * orthogonal_unit(rng, ac),
                   bd + delta * orthogonal_unit(rng, bd))
    if p == 2:
        x += delta * p_product(orthogonal_unit(rng, ab),
                               orthogonal_unit(rng, cd))
    return x, y


def check_case(name, x, y, p, s):
    t = x + y
    dims = x.shape
    length = norm(t)
    scale = max(1.0, norm(x), norm(y), length)
    energy_scale = scale**2
    maxima = {}

    def error(label, value):
        maxima[label] = max(maxima.get(label, 0.0), float(value))
        assert value <= TOL, (name, label, value)

    def upper(label, lhs, rhs, divisor=1.0):
        error(label, max(0.0, float(lhs - rhs)) / divisor)

    assert rank(x, P_CUT, scale) <= p
    assert rank(y, Q_CUT, scale) <= s

    # For omitted factor i, use supports on the other three factors.
    pairs = [((2, 3), (1, 3)), ((2, 3), (0, 2)),
             ((0, 1), (1, 3)), ((0, 1), (0, 2))]
    projectors = []
    local_errors = []
    trace_values = []
    spectral_ranks = []
    eigenvalue_ranges = []

    for i, (x_pair, y_pair) in enumerate(pairs):
        px = support_projector(x, x_pair, p)
        qy = support_projector(y, y_pair, s)
        error("support_error_scaled", norm(x - apply_operator(x, px, x_pair)) / scale)
        error("support_error_scaled", norm(y - apply_operator(y, qy, y_pair)) / scale)
        rest = tuple(j for j in range(4) if j != i)
        ph = embed_operator(px, x_pair, rest, dims)
        qh = embed_operator(qy, y_pair, rest, dims)
        k = ph @ qh @ ph
        error("K_hermiticity", norm(k - k.conj().T))

        shared = (set(x_pair) & set(y_pair)).pop()
        reduced_p = trace_to_shared(px, x_pair, shared, dims)
        reduced_q = trace_to_shared(qy, y_pair, shared, dims)
        trace_rhs = np.trace(reduced_p @ reduced_q)
        trace_k = np.trace(k)
        error("trace_identity_abs", abs(trace_k - trace_rhs))
        upper("trace_bound_excess", trace_k.real, p * s)
        trace_values.append(float(trace_k.real))

        values, vectors = np.linalg.eigh((k + k.conj().T) / 2)
        upper("K_PSD_violation", -values[0], 0.0)
        upper("K_upper_violation", values[-1], 1.0)
        eigenvalue_ranges.append((float(values[0]), float(values[-1])))

        kx = apply_operator(x, k, rest)
        energy = np.vdot(x, x - kx)
        qx_residual = x - apply_operator(x, qy, y_pair)
        error("residual_identity_abs_scaled",
              abs(energy - norm(qx_residual)**2) / energy_scale)
        upper("residual_inequality_excess_scaled", energy.real, length**2, energy_scale)

        selected = vectors[:, values >= 0.5]
        spectral = selected @ selected.conj().T
        assert selected.shape[1] <= 2 * p * s
        spectral_ranks.append(selected.shape[1])
        spectral_error = norm(x - apply_operator(x, spectral, rest))**2
        upper("spectral_compression_excess_scaled", spectral_error,
              2 * length**2, energy_scale)

        # These four projectors are independently chosen from the four
        # mode unfoldings of X. They act on DIFFERENT tensor factors.
        pi = support_projector(x, (i,), 2 * p * s)
        projectors.append(pi)
        local_error = norm(x - apply_operator(x, pi, (i,)))
        local_errors.append(local_error)
        upper("local_compression_excess_scaled", local_error**2,
              2 * length**2, energy_scale)

    # Check commuting operators on every pair of factors. This property
    # is structural and does not depend on either P or Q.
    for i in range(4):
        for j in range(i + 1, 4):
            left = np.kron(projectors[i], np.eye(dims[j]))
            right = np.kron(np.eye(dims[i]), projectors[j])
            error("local_commutator_Frobenius", norm(left @ right - right @ left))

    def project_all(z):
        for i, pi in enumerate(projectors):
            z = apply_operator(z, pi, (i,))
        return z

    x_tail = x - project_all(x)
    y_tail = y - project_all(y)
    core = project_all(t)
    error("reconstruction_error_scaled", norm(t - x_tail - y_tail - core) / scale)
    upper("joint_projection_excess_scaled", norm(x_tail)**2,
          sum(e**2 for e in local_errors), energy_scale)
    upper("X_tail_bound_excess_scaled", norm(x_tail), 2 * np.sqrt(2) * length, scale)
    upper("Y_tail_bound_excess_scaled", norm(y_tail), (1 + 2 * np.sqrt(2)) * length, scale)
    upper("core_norm_excess_scaled", norm(core), length, scale)
    assert rank(x_tail, P_CUT, scale) <= 2 * p
    assert rank(y_tail, Q_CUT, scale) <= 2 * s
    assert rank(core, P_CUT, scale) <= (2 * p * s)**2

    tail_p_nuclear = nuclear(x_tail, P_CUT)
    tail_q_nuclear = nuclear(y_tail, Q_CUT)
    core_nuclear = nuclear(core, P_CUT)
    upper("X_tail_nuclear_excess_scaled", tail_p_nuclear, 4 * np.sqrt(p) * length, scale)
    upper("Y_tail_nuclear_excess_scaled", tail_q_nuclear,
          (4 + np.sqrt(2)) * np.sqrt(s) * length, scale)
    upper("core_nuclear_excess_scaled", core_nuclear, 2 * p * s * length, scale)
    coefficient_sum = tail_p_nuclear + tail_q_nuclear + core_nuclear
    bound = 2 * p * s + 4 * np.sqrt(p) + (4 + np.sqrt(2)) * np.sqrt(s)
    upper("total_nuclear_excess_scaled", coefficient_sum, bound * length, scale)

    return {
        "name": name, "dims": dims, "p": p, "s": s,
        "norm_T": length, "cancellation_ratio": (norm(x) + norm(y)) / length,
        "input_ranks": (rank(x, P_CUT, scale), rank(y, Q_CUT, scale)),
        "local_ranks": [min(d, 2 * p * s) for d in dims],
        "trace_K": trace_values, "spectral_ranks": spectral_ranks,
        "eigenvalue_ranges": eigenvalue_ranges,
        "local_error_over_norm_T": [e / length for e in local_errors],
        "X_tail_over_norm_T": norm(x_tail) / length,
        "Y_tail_over_norm_T": norm(y_tail) / length,
        "core_nuclear_over_norm_T": core_nuclear / length,
        "coefficient_sum_over_norm_T": coefficient_sum / length,
        "coefficient_sum_bound": float(bound), "maxima": maxima,
    }


def main():
    rng = np.random.default_rng(SEED)
    cases = []
    x, y = generic_case(rng, 4, 1, 1)
    cases.append(check_case("generic_dim4_p1_s1", x, y, 1, 1))
    x, y = cancelling_case(rng, 4, 1)
    cases.append(check_case("near_cancel_dim4_p1_s1_delta1e-4", x, y, 1, 1))
    x, y = generic_case(rng, 3, 2, 1)
    cases.append(check_case("generic_dim3_p2_s1", x, y, 2, 1))
    x, y = cancelling_case(rng, 4, 2)
    cases.append(check_case("near_cancel_dim4_p2_s1_delta1e-4", x, y, 2, 1))

    lines = ["Two-cut regularization: deterministic numerical verification",
             "These finite floating-point checks are NOT a mathematical proof.",
             f"Seed: {SEED}; NumPy: {np.__version__}; assertion tolerance: {TOL:g}",
             "Scaled errors divide by max(1, ||X||, ||Y||, ||T||), or its square.",
             "Rank threshold uses 1e-10 times that same norm scale.",
             "All four cases use complex-valued tensors.", ""]
    global_maxima = {}
    for result in cases:
        lines.append("CASE " + result["name"])
        for key, value in result.items():
            if key not in {"name", "maxima"}:
                lines.append(f"  {key}: {value}")
        for key, value in result["maxima"].items():
            global_maxima[key] = max(global_maxima.get(key, 0.0), value)
        lines.append("  status: PASS\n")
    lines.append("MAXIMUM ERRORS / POSITIVE INEQUALITY EXCESSES ACROSS ALL CASES")
    for key in sorted(global_maxima):
        lines.append(f"  {key}: {global_maxima[key]:.6e}")
    lines.extend(["", "Overall: PASS (4 deterministic cases).",
                  "The dim4 p=s=1 cases perform nontrivial local compression: 2ps=2<4.",
                  "Local mode projectors commute because they act on distinct tensor factors."])
    output = "\n".join(lines) + "\n"
    Path(__file__).with_name("regularization_results.txt").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
