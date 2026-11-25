"""Exact witness extraction from a supplied small sequential operator model.

All matrices have rational entries (fractions.Fraction).  The model consists of
a PSD trace-one state rho and real symmetric involutions X_i.  Measuring X_i
in variable order creates a classical distribution on bit assignments.  This
module computes its expected CNF violation count without enumerating outcomes.
If that count is strictly less than one, conditional expectations find an
actual satisfying assignment in polynomial time in the supplied model size.

This verifies and uses a supplied certificate.  It does not discover a model
for an arbitrary SAT input.  Failure of the <1 test means UNKNOWN, not UNSAT.
Clause convention: a clause is a tuple of (variable, forbidden_bit) pairs;
the clause fails exactly when all listed variables have their forbidden bits.
"""

from fractions import Fraction as F


def identity(r):
    return tuple(tuple(F(i == j) for j in range(r)) for i in range(r))


def matrix(rows):
    return tuple(tuple(F(x) for x in row) for row in rows)


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(ar, br)) for ar, br in zip(a, b))


def scale(c, a):
    return tuple(tuple(c * x for x in row) for row in a)


def transpose(a):
    return tuple(zip(*a))


def multiply(a, b):
    bt = transpose(b)
    return tuple(tuple(sum((x*y for x, y in zip(ar, bc)), F(0))
                       for bc in bt) for ar in a)


def trace(a):
    return sum((a[i][i] for i in range(len(a))), F(0))


def expectation(effect, state):
    return trace(multiply(effect, state))


def psd(a):
    """Exact rational PSD check by symmetric Schur complements."""
    if a != transpose(a):
        return False
    a = [list(row) for row in a]
    while a:
        if any(a[i][i] < 0 for i in range(len(a))):
            return False
        pivot = next((i for i in range(len(a)) if a[i][i] > 0), None)
        if pivot is None:
            return all(x == 0 for row in a for x in row)
        other = [i for i in range(len(a)) if i != pivot]
        d = a[pivot][pivot]
        a = [[a[i][j] - a[i][pivot] * a[pivot][j] / d
              for j in other] for i in other]
    return True


def validate_model(rho, operators, clauses):
    r = len(rho)
    if r < 1 or any(len(row) != r for row in rho):
        raise ValueError("rho must be a nonempty square matrix")
    if not psd(rho) or trace(rho) != 1:
        raise ValueError("rho must be PSD with trace one")
    ident = identity(r)
    for x in operators:
        if len(x) != r or any(len(row) != r for row in x):
            raise ValueError("incompatible operator dimension")
        if x != transpose(x) or multiply(x, x) != ident:
            raise ValueError("operators must be real symmetric involutions")
    n = len(operators)
    for clause in clauses:
        variables = [i for i, _ in clause]
        if len(set(variables)) != len(variables):
            raise ValueError("clause variable indices must be distinct")
        if any(i < 0 or i >= n or bit not in (0, 1) for i, bit in clause):
            raise ValueError("invalid clause literal")


def projector(x, bit):
    return scale(F(1, 2), add(identity(len(x)), scale(1-2*bit, x)))


def selected(p, a):
    return multiply(multiply(p, a), p)


def dephase(x, a):
    return scale(F(1, 2), add(a, multiply(multiply(x, a), x)))


def clause_failure_effect(operators, clause, dimension, prefix=()):
    """Effect matrix for failure after completing the global measurement."""
    pattern = dict(clause)
    if any(i < len(prefix) and prefix[i] != bit for i, bit in clause):
        return scale(F(0), identity(dimension))
    effect = identity(dimension)
    for i in range(len(operators)-1, len(prefix)-1, -1):
        if i in pattern:
            effect = selected(projector(operators[i], pattern[i]), effect)
        else:
            effect = dephase(operators[i], effect)
    return effect


def clause_failure_weight(state, operators, clause, prefix=()):
    """Unnormalized failure weight after completing the global measurement."""
    return expectation(clause_failure_effect(operators, clause, len(state), prefix), state)


def expected_violations(state, operators, clauses, prefix=()):
    return sum((clause_failure_weight(state, operators, c, prefix)
                for c in clauses), F(0))


def local_failure_probability(rho, operators, clause):
    effect = identity(len(rho))
    for i, bit in sorted(clause, reverse=True):
        effect = selected(projector(operators[i], bit), effect)
    return expectation(effect, rho)


def commutator_bound(x, y):
    """Rational operator-norm upper bound from the max absolute row sum.

    [x,y] is skew symmetric, so its 1- and infinity-norms agree and its
    spectral norm is bounded by this common value.
    """
    c = add(multiply(x, y), scale(-1, multiply(y, x)))
    return max((sum((abs(v) for v in row), F(0)) for row in c), default=F(0))


def local_to_global_bound(rho, operators, clauses):
    local = F(0)
    disturbance = F(0)
    bounds = {}
    for clause in clauses:
        local += local_failure_probability(rho, operators, clause)
        support = {i for i, _ in clause}
        for i in support:
            for j in range(i):
                if j not in support:
                    key = (i, j)
                    if key not in bounds:
                        bounds[key] = commutator_bound(operators[i], operators[j])
                    disturbance += bounds[key] / 2
    return local, disturbance, local + disturbance


def extract_if_cost_below_one(rho, operators, clauses):
    """Return a certified satisfying assignment, or None meaning UNKNOWN."""
    operators, clauses = tuple(operators), tuple(tuple(c) for c in clauses)
    validate_model(rho, operators, clauses)
    initial = expected_violations(rho, operators, clauses)
    if initial >= 1:
        return None
    state, prefix, conditional = rho, (), initial
    for i, x in enumerate(operators):
        choices = []
        for bit in (0, 1):
            child = selected(projector(x, bit), state)
            mass = trace(child)
            if mass:
                value = expected_violations(child, operators, clauses, prefix+(bit,)) / mass
                choices.append((value, bit, child))
        if not choices:
            raise ArithmeticError("all continuations have zero mass")
        conditional, bit, state = min(choices, key=lambda item: (item[0], item[1]))
        prefix += (bit,)
        if conditional >= 1:
            raise ArithmeticError("conditional expectation failed to decrease")
    violated = sum(all(prefix[i] == bit for i, bit in clause) for clause in clauses)
    if violated:
        raise ArithmeticError("extracted assignment violates the input")
    return prefix


def negative_direction(a):
    """Return rational u with u^T a u<0, or None when symmetric a is PSD."""
    if a != transpose(a):
        raise ValueError("negative-direction test needs a symmetric matrix")
    n = len(a)
    if not n:
        return None
    negative = next((i for i in range(n) if a[i][i] < 0), None)
    if negative is not None:
        return tuple(F(i == negative) for i in range(n))
    pivot = next((i for i in range(n) if a[i][i] > 0), None)
    if pivot is None:
        pair = next(((i,j) for i in range(n) for j in range(i) if a[i][j]), None)
        if pair is None:
            return None
        i, j = pair
        out = [F(0)]*n
        out[i] = F(1)
        out[j] = F(-1 if a[i][j] > 0 else 1)
        return tuple(out)
    other = [i for i in range(n) if i != pivot]
    d = a[pivot][pivot]
    schur = matrix(tuple(a[i][j]-a[i][pivot]*a[pivot][j]/d for j in other) for i in other)
    w = negative_direction(schur)
    if w is None:
        return None
    out = [F(0)]*n
    for i, value in zip(other, w):
        out[i] = value
    out[pivot] = -sum((a[pivot][i]*out[i] for i in other),F(0))/d
    return tuple(out)


def extract_from_operators(operators, clauses):
    """Find a state below cost one inside supplied operators, then extract.

    Returns (witness, rho, exact_global_cost), or None meaning UNKNOWN.
    The strict eigenvalue test is performed by rational Schur complements;
    no numerical eigensolver or state-discovery oracle is used.
    """
    operators, clauses = tuple(operators), tuple(tuple(c) for c in clauses)
    r = len(operators[0]) if operators else 1
    ident = identity(r)
    validate_model(scale(F(1,r),ident),operators,clauses)
    cost = scale(F(0),ident)
    for clause in clauses:
        cost = add(cost,clause_failure_effect(operators,clause,r))
    u = negative_direction(add(cost,scale(-1,ident)))
    if u is None:
        return None
    norm = sum((v*v for v in u),F(0))
    rho = matrix(tuple(x*y/norm for y in u) for x in u)
    actual = expectation(cost,rho)
    if actual >= 1:
        raise ArithmeticError("negative-direction state failed its cost bound")
    witness = extract_if_cost_below_one(rho,operators,clauses)
    if witness is None:
        raise ArithmeticError("certified state did not produce a witness")
    return witness,rho,actual
