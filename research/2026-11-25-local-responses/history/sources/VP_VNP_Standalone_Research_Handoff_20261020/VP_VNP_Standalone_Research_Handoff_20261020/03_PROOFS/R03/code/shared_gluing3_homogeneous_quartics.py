#!/usr/bin/env python3
"""Exact all-integer checks of matching homogeneous Fermat quartic circuits.

The last formal variable is i, reduced by i^2=-1 after multiplication.
The all-N lower-bound proof is in the accompanying research report.
"""
from pathlib import Path
import json
from shared_gluing3_mixed_prefix import add, scale, mul, power, variable


def reduce_i(poly):
    result = {}
    for monomial,coefficient in poly.items():
        phase = monomial[-1] % 4
        reduced = list(monomial)
        reduced[-1] = phase % 2
        coefficient *= 1 if phase < 2 else -1
        reduced = tuple(reduced)
        result[reduced] = result.get(reduced,0)+coefficient
    return {mon:coef for mon,coef in result.items() if coef}


def check(N):
    xs = [variable(index,N+1) for index in range(N)]
    imaginary = variable(N,N+1)
    quadratics = [power(x,2) for x in xs]
    outputs = []
    gates = N
    for index in range(0,N-1,2):
        left,right = quadratics[index:index+2]
        i_right = mul(imaginary,right)
        outputs.append(reduce_i(mul(add(left,i_right),add(left,scale(i_right,-1)))))
        gates += 1
    if N % 2:
        outputs.append(power(quadratics[-1],2))
        gates += 1
    result = add(*outputs)
    expected = add(*(power(x,4) for x in xs))
    assert result == expected
    assert gates == N+(N+1)//2
    assert all(monomial[-1] == 0 for monomial in result)
    assert len(result) == N
    return {"variables":N,"degree":4,"quadratic_gates":N,
            "quartic_gates":(N+1)//2,"total_homogeneous_cost":gates,
            "lower_bound":N+(N+1)//2,"exact_polynomial_identity":True}


def main():
    results = {"status":"all exact checks passed",
               "field":"complex numbers",
               "model":"all intermediate registers homogeneous; same-degree free combinations",
               "cases":[check(N) for N in range(1,11)],
               "unrestricted_equality_claimed":False,
               "border_equality_claimed":False}
    destination = Path(__file__).resolve().parents[1]/"results"/"shared_gluing3_homogeneous_quartics.json"
    destination.write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps(results,indent=2))


if __name__ == "__main__":
    main()
