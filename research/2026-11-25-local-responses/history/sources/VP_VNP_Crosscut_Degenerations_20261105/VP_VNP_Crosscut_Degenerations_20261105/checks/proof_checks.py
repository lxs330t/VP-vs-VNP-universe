"""Exact arithmetic checks of displayed identities; not a lower-bound proof."""
from itertools import product
import json
from pathlib import Path
import sympy as sp

D = 5
dims = [1 + 2 * D] * 4
pairs = [(0, 1), (2, 3), (0, 2), (1, 3)]
slots = {i: {} for i in range(4)}
for i in range(4):
    for slot, pair in enumerate(p for p in pairs if i in p):
        slots[i][pair] = range(1 + slot * D, 1 + (slot + 1) * D)

def pair_tensor(pair):
    out = {}
    i, j = pair
    for a, b in zip(slots[i][pair], slots[j][pair]):
        key = [0] * 4
        key[i], key[j] = a, b
        out[tuple(key)] = 1
    return out

P = {pair: pair_tensor(pair) for pair in pairs}
T = {key: val for p in pairs for key, val in P[p].items()}

def tensor_on_disjoint(a, b):
    out = {}
    for ia, ca in a.items():
        for ib, cb in b.items():
            assert all(x == 0 or y == 0 for x, y in zip(ia, ib))
            key = tuple(x + y for x, y in zip(ia, ib))
            out[key] = out.get(key, 0) + ca * cb
    return out

Q = tensor_on_disjoint(P[(0, 1)], P[(2, 3)])
for key, val in tensor_on_disjoint(P[(0, 2)], P[(1, 3)]).items():
    Q[key] = Q.get(key, 0) - val

def flatten(cut):
    complement = tuple(i for i in range(4) if i not in cut)
    rows = list(product(*(range(dims[i]) for i in cut)))
    cols = list(product(*(range(dims[i]) for i in complement)))
    rid, cid = {x: i for i, x in enumerate(rows)}, {x: i for i, x in enumerate(cols)}
    entries = {}
    for key, val in T.items():
        entries[rid[tuple(key[i] for i in cut)], cid[tuple(key[i] for i in complement)]] = val
    return sp.SparseMatrix(len(rows), len(cols), entries)

t = sp.symbols('t', positive=True)
delta = D * t**2
G = sp.Matrix([[1, -(1 + delta)**-2], [-(1 + delta)**-2, 1]])
z = sp.Matrix([t * sp.sqrt(D) / (1 + delta)] * 2)
chi = sp.simplify((z.T * G.inv() * z)[0])
assert sp.simplify(chi - 2 / (2 + delta)) == 0
assert sum(c*c for c in T.values()) == 4 * D
assert sum(c*c for c in Q.values()) == 2 * D**2
assert sum(c * Q.get(key, 0) for key, c in T.items()) == 0

h = sp.symbols('h', integer=True, positive=True)
q = sp.symbols('q', nonzero=True)  # q = t**h
D1 = sp.Matrix([[1, -1/q], [0, 0]])
D2 = sp.Matrix([[0, 1/q], [0, 1]])
alpha = q * D2
assert D1 * D1 == D1 and D2 * D2 == D2
assert D1 * D2 == sp.zeros(2) and D1 + D2 == sp.eye(2)
assert alpha * alpha == q * alpha

output = {
    'D': D,
    'party_dimensions': dims,
    'target_support': len(T),
    'error_support': len(Q),
    'target_norm_squared': 4 * D,
    'error_norm_squared': 2 * D**2,
    'target_error_inner_product': 0,
    'flattening_ranks': {'12|34': int(flatten((0, 1)).rank()),
                         '13|24': int(flatten((0, 2)).rank()),
                         '14|23': int(flatten((0, 3)).rank())},
    'gram_projection_formula': str(chi),
    'smith_idempotent_checks': True,
    'warning': 'These checks verify identities, not the arbitrary-decomposition rank >= 4 proof.'
}
Path(__file__).with_name('proof_checks.json').write_text(json.dumps(output, indent=2))
print(json.dumps(output, indent=2))
