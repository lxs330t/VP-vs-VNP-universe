"""Finite-dimensional checks of the two-slot PPT kernel-filling theorem.

These are checks of the displayed construction, not a replacement for its proof.
No optimizer is used.
"""
from pathlib import Path
import json
import numpy as np

SEED = 20261105
rng = np.random.default_rng(SEED)


def pt(mat, ds, dl):
    return mat.reshape(ds, dl, ds, dl).transpose(0, 3, 2, 1).reshape(ds * dl, ds * dl)


def unitary(n):
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, r = np.linalg.qr(z)
    ph = np.diag(r)
    return q @ np.diag(ph / np.abs(ph)).conj()


def physical_order_map(dims, side):
    side = tuple(sorted(side))
    rest = tuple(i for i in range(len(dims)) if i not in side)
    d = int(np.prod([dims[i] for i in side]))
    e = int(np.prod([dims[i] for i in rest]))
    n = int(np.prod(dims))
    u = np.zeros((n, n), dtype=complex)
    for lab in np.ndindex(*dims):
        a = np.ravel_multi_index(tuple(lab[i] for i in side), tuple(dims[i] for i in side)) if side else 0
        b = np.ravel_multi_index(tuple(lab[i] for i in rest), tuple(dims[i] for i in rest)) if rest else 0
        u[np.ravel_multi_index(lab, dims), a * e + b] = 1
    return d, e, u


def check_case(name, d1, e1, d2, e2, u1, u2, psi=None, expected_lambda=None):
    n = d1 * e1
    assert n == d2 * e2
    ds, dl = d1 + d2, e1 + e2
    ids11 = np.array([a * dl + b for a in range(d1) for b in range(e1)])
    ids22 = np.array([(d1 + a) * dl + e1 + b for a in range(d2) for b in range(e2)])
    ids12 = np.array([a * dl + e1 + b for a in range(d1) for b in range(e2)])
    ids21 = np.array([(d1 + a) * dl + b for a in range(d2) for b in range(e1)])
    ee = np.zeros((n, ds * dl), dtype=complex)
    ee[:, ids11] = u1
    ee[:, ids22] = u2
    w = u1.conj().T @ u2
    rw = w.reshape(d1, e1, d2, e2).transpose(0, 3, 2, 1).reshape(d1 * e2, d2 * e1)
    lam = float(np.linalg.svd(rw, compute_uv=False)[0])
    kk = np.zeros((ds * dl, ds * dl), dtype=complex)
    kk[np.ix_(ids11, ids11)] = np.eye(n)
    kk[np.ix_(ids22, ids22)] = np.eye(n)
    kk[np.ix_(ids11, ids22)] = -w
    kk[np.ix_(ids22, ids11)] = -w.conj().T
    kk[np.ix_(ids12, ids12)] = lam * np.eye(d1 * e2)
    kk[np.ix_(ids21, ids21)] = lam * np.eye(d2 * e1)
    if psi is None:
        psi = rng.normal(size=n) + 1j * rng.normal(size=n)
        psi = psi / np.linalg.norm(psi)
    vv = np.zeros(ds * dl, dtype=complex)
    vv[ids11] = u1.conj().T @ psi
    ss = np.linalg.svd((u1.conj().T @ psi).reshape(d1, e1), compute_uv=False)
    tt = float(ss[0] * ss[1]) if len(ss) >= 2 else 0.0
    rho = np.outer(vv, vv.conj())
    sigma = rho + tt * kk
    target = np.outer(psi, psi.conj())
    pred = 1 + tt * (2 * n + lam * (d1 * e2 + d2 * e1))
    tau = 0.7
    lifted = ee.conj().T @ psi
    witness = tau * (ee.conj().T @ ee) - np.outer(lifted, lifted.conj())
    eta = max(float(np.linalg.svd((u1.conj().T @ psi).reshape(d1, e1), compute_uv=False)[0] ** 2),
              float(np.linalg.svd((u2.conj().T @ psi).reshape(d2, e2), compute_uv=False)[0] ** 2))
    res = {
        'name': name,
        'physical_dimension': n,
        'lift_shape': [ds, dl],
        'lambda': lam,
        't': tt,
        'kernel_output_error': float(np.linalg.norm(ee @ kk @ ee.conj().T)),
        'min_eigenvalue_K': float(np.linalg.eigvalsh(kk)[0]),
        'min_eigenvalue_K_PT': float(np.linalg.eigvalsh(pt(kk, ds, dl))[0]),
        'min_eigenvalue_sigma': float(np.linalg.eigvalsh(sigma)[0]),
        'min_eigenvalue_sigma_PT': float(np.linalg.eigvalsh(pt(sigma, ds, dl))[0]),
        'pure_output_error': float(np.linalg.norm(ee @ sigma @ ee.conj().T - target)),
        'trace': float(np.trace(sigma).real),
        'trace_formula_error': abs(float(np.trace(sigma).real) - pred),
        'dual_witness_error': abs(float(np.trace(witness @ sigma).real) - (tau - 1)),
        'trace_fidelity_lower_bound': 1 / eta,
    }
    if expected_lambda is not None:
        res['cut_reshuffle_norm_error'] = abs(lam - expected_lambda)
    tol = 1e-9
    assert res['kernel_output_error'] < tol
    assert res['min_eigenvalue_K'] > -tol
    assert res['min_eigenvalue_K_PT'] > -tol
    assert res['min_eigenvalue_sigma'] > -tol
    assert res['min_eigenvalue_sigma_PT'] > -tol
    assert res['pure_output_error'] < tol
    assert res['trace_formula_error'] < tol
    assert res['dual_witness_error'] < tol
    assert res['trace'] + tol >= res['trace_fidelity_lower_bound']
    if expected_lambda is not None:
        assert res['cut_reshuffle_norm_error'] < tol
    return res


results = []
for j, dims in enumerate([(2, 3, 3, 2), (2, 4, 4, 2), (3, 3, 3, 3)]):
    d1, e1, d2, e2 = dims
    n = d1 * e1
    results.append(check_case(f'generic_unitaries_{j}', d1, e1, d2, e2, unitary(n), unitary(n)))

for j, (dims, s1, s2) in enumerate([
    ((2, 2, 2, 2), (0, 1), (0, 2)),
    ((2, 3, 2), (0,), (1,)),
    ((2, 2, 3), (0, 1), (1, 2)),
    ((3, 2, 2), (0,), (0, 1)),
]):
    d1, e1, u1 = physical_order_map(dims, s1)
    d2, e2, u2 = physical_order_map(dims, s2)
    diff = set(s1).symmetric_difference(s2)
    expected = float(np.sqrt(np.prod([dims[i] for i in diff])))
    results.append(check_case(f'canonical_cuts_{j}', d1, e1, d2, e2, u1, u2, expected_lambda=expected))

# Two copies of the same cut and an exactly maximally entangled target.
for d in (2, 3, 4):
    psi = np.eye(d).reshape(-1) / np.sqrt(d)
    results.append(check_case(f'flat_same_cut_D{d}', d, d, d, d, np.eye(d*d), np.eye(d*d), psi, 1.0))

out = {
    'description': 'Independent dense-matrix verification of the explicit two-slot PSD/PPT kernel filling, trace cost, and dual witness.',
    'seed': SEED,
    'case_count': len(results),
    'all_checks_passed': True,
    'cases': results,
}
dest = Path(__file__).with_name('ppt_lift_checks.json')
dest.write_text(json.dumps(out, indent=2))
print(json.dumps({
    'case_count': len(results),
    'all_checks_passed': True,
    'max_output_error': max(x['pure_output_error'] for x in results),
    'most_negative_PT_eigenvalue': min(x['min_eigenvalue_sigma_PT'] for x in results),
    'max_dual_error': max(x['dual_witness_error'] for x in results),
    'results_path': str(dest),
}, indent=2))
