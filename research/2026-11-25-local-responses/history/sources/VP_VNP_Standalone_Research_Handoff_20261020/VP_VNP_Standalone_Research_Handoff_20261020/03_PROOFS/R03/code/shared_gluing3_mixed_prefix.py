#!/usr/bin/env python3
"""Exact support and symbolic checks for the Round 3 mixed-prefix lemma.

All integers and symbolic identities are exact. The support check permits
independent unary/binary gate coefficients, hence safely overapproximates the
compatible centered multiplication grammar. It does not stand in for the proof.
"""
from pathlib import Path
import json


def add(*polys):
    result = {}
    for poly in polys:
        for monomial, coefficient in poly.items():
            result[monomial] = result.get(monomial, 0) + coefficient
    return {monomial:coefficient for monomial,coefficient in result.items() if coefficient}


def scale(poly, scalar):
    return {monomial:scalar*coefficient for monomial,coefficient in poly.items() if scalar*coefficient}


def mul(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            c = tuple(x+y for x,y in zip(a,b))
            result[c] = result.get(c, 0) + ca*cb
    return {monomial:coefficient for monomial,coefficient in result.items() if coefficient}


def power(poly, exponent):
    result = {(0,)*len(next(iter(poly))):1}
    for _ in range(exponent):
        result = mul(result,poly)
    return result


def variable(number, count):
    monomial = [0]*count
    monomial[number] = 1
    return {tuple(monomial):1}


def derivative(poly, index):
    result = {}
    for monomial,coefficient in poly.items():
        if monomial[index]:
            reduced = list(monomial)
            reduced[index] -= 1
            result[tuple(reduced)] = coefficient*monomial[index]
    return result


def generic_tail_support(a, t):
    """degree -> minimum number of q_1,...,q_t in a generic tail expression."""
    gates = []
    for i in range(1, a + 1):
        support = {2: int(i <= t)}
        for previous in gates:
            for degree, count in previous.items():
                support[degree + 1] = min(support.get(degree + 1, 10**9), count)
        for left in gates:
            for right in gates:
                for degree_l, count_l in left.items():
                    for degree_r, count_r in right.items():
                        degree = degree_l + degree_r
                        support[degree] = min(
                            support.get(degree, 10**9), count_l + count_r
                        )
        gates.append(support)
    result = {}
    for support in gates:
        for degree, count in support.items():
            result[degree] = min(result.get(degree, 10**9), count)
    return result


def max_g(m, d):
    admissible = [(2*u+t, u, t) for u in range(m+1)
                  for t in range(m-u+1) if 2**u + 2**t <= d]
    return max(admissible)


def main():
    checks = []
    degree_points = 0
    full_power_points = 0
    for a in range(1, 8):
        for t in range(a+1):
            u = a-t
            threshold = 2**u + 2**t
            support = generic_tail_support(a, t)
            tested = [(d, c) for d, c in support.items() if d >= threshold]
            assert all(c >= 2 for d, c in tested), (a, t, tested)
            if t:
                for d,count in support.items():
                    denominator = 2**t-1
                    r = max(0,(d-2**u+denominator-1)//denominator)
                    assert count >= r,(a,t,d,count,r)
                    full_power_points += 1
            degree_points += len(tested)
            checks.append({"a": a, "t": t, "u": u,
                           "threshold": threshold,
                           "nonzero_degrees_checked": len(tested)})

    names = "q1 q2 q3 a21 a31 a32 s21 s311 s312 s322 k1 k2 k3".split()
    q1,q2,q3,a21,a31,a32,s21,s311,s312,s322,k1,k2,k3 = [
        variable(index,len(names)) for index in range(len(names))]
    h1 = q1
    h2 = add(q2,mul(a21,h1),mul(s21,power(h1,2)))
    h3 = add(q3,mul(a31,h1),mul(a32,h2),mul(s311,power(h1,2)),
             scale(mul(s312,mul(h1,h2)),2),mul(s322,power(h2,2)))
    output = add(mul(k1,h1),mul(k2,h2),mul(k3,h3))
    weights = [2,2,2,1,1,1,0,0,0,0,0,0,0]
    p4 = {mon:coef for mon,coef in output.items()
          if sum(a*b for a,b in zip(mon,weights)) == 4}
    R = add(mul(mul(k2,s21),q1),
            mul(k3,add(mul(a32,a21),mul(s311,q1),scale(mul(s312,q2),2))))
    assert not add(p4,scale(mul(q1,R),-1),scale(mul(mul(k3,s322),power(q2,2)),-1))

    xs = [variable(index,15) for index in range(4)]
    x1,x2,x3,x4 = xs
    rs = [variable(index+4,15) for index in range(10)]
    c = variable(14,15)
    monomials = [mul(xs[i],xs[j]) for i in range(4) for j in range(i,4)]
    R2 = add(*(mul(coef,mon) for coef,mon in zip(rs,monomials)))
    mixed_quartic = add(mul(mul(x1,x2),R2),mul(c,power(mul(x3,x4),2)))
    assert all(not {mon:coef for mon,coef in derivative(mixed_quartic,i).items()
                    if mon[0] == mon[1] == mon[2] == 0} for i in range(4))

    witness = add(power(x1,4),scale(power(x2,4),-1),power(x3,4),scale(power(x4,4),-1))
    old_q1 = mul(add(x1,scale(x2,-1)),add(x1,x2))
    old_q2 = mul(add(x3,scale(x4,-1)),add(x3,x4))
    assert not add(witness,scale(mul(old_q1,add(power(x1,2),power(x2,2))),-1),
                   scale(mul(old_q2,add(power(x3,2),power(x4,2))),-1))
    assert [derivative(witness,i) for i in range(4)] == [
        scale(power(x1,3),4),scale(power(x2,3),-4),
        scale(power(x3,3),4),scale(power(x4,3),-4)]

    powers = []
    for exponent in range(2, 11):
        d = 2**exponent
        g,u,t = max_g(2*exponent,d)
        assert g == 3*exponent-3
        powers.append({"d":d,"a":exponent,"g_infinity":g,
                       "maximizer_u":u,"maximizer_t":t})

    sample_bounds = []
    for d in [4,8,16,32]:
        for kappa in [2,3,4,8,16]:
            minimum = next(m for m in range(1,100)
                           if 2**m >= d and kappa <= 2*m-max_g(m,d)[0])
            sample_bounds.append({"degree":d,"critical_codimension":kappa,
                                  "minimum_budget_allowed_by_mixed_bound":minimum})

    saturation_checks = 0
    for d in range(2,65):
        candidates = [(u+t,u,t) for u in range(d.bit_length()+1)
                      for t in range(d.bit_length()+1) if 2**u+2**t<=d]
        B = max(candidates)[0]
        for R_generators in range(1,6):
            m = R_generators+B
            for u in range(m+1):
                for t in range(m-u+1):
                    s = m-u-t
                    if t == 0:
                        if d > 2**u:
                            assert s >= R_generators
                    else:
                        denominator = 2**t-1
                        r = max(0,(d-2**u+denominator-1)//denominator)
                        if r == 1:
                            assert m-u >= R_generators
                        elif r >= 2:
                            assert s >= R_generators
                    saturation_checks += 1

    result = {
        "status":"all exact checks passed",
        "support_cases":len(checks),"support_degree_points":degree_points,
        "full_power_degree_points":full_power_points,
        "all_mixed_power_saturation_cut_checks":saturation_checks,
        "support_checks":checks,
        "quartic_identity":"p4=q1*(k2*s21*q1+k3*(a32*a21+s311*q1+2*s312*q2))+k3*s322*q2^2",
        "strict_old_flag_witness":"x1^4-x2^4+x3^4-x4^4",
        "critical_subspace":"x1=x2=x3=0 for q1=x1*x2, q2=x3*x4",
        "power_degree_formula_checks":powers,"sample_lower_bounds":sample_bounds,
        "limitations":"Support checks overapproximate compatible local coefficients; proofs are in the report. These are not VP versus VNP lower bounds."
    }
    destination = Path(__file__).resolve().parents[1]/"results"/"shared_gluing3_mixed_prefix.json"
    destination.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({key:result[key] for key in
                      ["status","support_cases","support_degree_points","quartic_identity"]},indent=2))


if __name__ == "__main__":
    main()
