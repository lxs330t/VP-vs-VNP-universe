"""Check the exact two-variable PPT trace program independently with scipy.

The closed form is proved in the report. These finite checks verify the signs
and the two active constraint branches; they are not the general proof.
"""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog

results = []
for r in range(2, 9):
    for D in range(2, 9):
        a = 1.0 / r
        c = [(r*r-1), (r*r-1)*(D*D-1)]
        A = [[r-1, -(D+1)*(r-1)],
             [-(r+1), -(D-1)*(r+1)]]
        b = [-a, -a]
        result = linprog(c, A_ub=A, b_ub=b, bounds=[(0,None),(0,None)], method='highs')
        assert result.success, result.message
        value = float(result.fun+a)
        formula = D + max(D/r-1,0)
        error = abs(value-formula)
        assert error < 1e-10
        alpha,beta = result.x
        eigenvalues = [
            (a*x*y+alpha*(r-x)*y+beta*(r-x)*(D-y))/(r*D)
            for x in (1,-1) for y in (1,-1)
        ]
        assert min(eigenvalues) > -1e-10
        results.append(dict(r=r,D=D,min_trace=value,formula=formula,error=error))
output = Path(__file__).with_name('ppt_same_cut_trace_checks.json')
output.write_text(json.dumps(results,indent=2))
print(json.dumps(dict(case_count=len(results),all_checks_passed=True,
                      max_error=max(x['error'] for x in results))))
