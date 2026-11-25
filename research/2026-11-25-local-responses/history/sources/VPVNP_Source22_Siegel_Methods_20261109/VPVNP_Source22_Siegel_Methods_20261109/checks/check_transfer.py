"""Exact finite checks for the transfer lemmas; not a proof of Source (22)."""
from itertools import combinations
from pathlib import Path
import json
import sympy as s


def sparse_certificate():
    basis = s.Matrix([[1,0,1],[0,1,1],[1,1,0],[2,-1,3],[0,2,1],[1,0,0]])
    M = basis.row_join(basis[:,0]+2*basis[:,1])
    p = s.Matrix([0,0,0,0,0,1])
    rank = M.rank()
    assert rank == 3 and M.row_join(p).rank() == 4
    J = M.rref()[1]
    A = M[:, list(J)].row_join(p)
    I = next(I for I in combinations(range(M.rows), rank+1)
             if A.extract(I, range(rank+1)).det() != 0)
    base = M.extract(I, J)
    weights = [(-1)**(i+rank)*base.extract(
                   [j for j in range(rank+1) if j != i], range(rank)).det()
               for i in range(rank+1)]
    ell = s.zeros(1, M.rows)
    for i,w in zip(I,weights): ell[0,i] = w
    assert ell*M == s.zeros(1,M.cols)
    value = (ell*p)[0]
    assert value != 0
    return {"matrix_rank":rank,"support_size":len(I),
            "support_indices_zero_based":list(I),"weights":list(map(str,weights)),
            "target_value":str(value),"all_columns_annihilated":True}


def polynomial_multiplicity():
    z = s.symbols('z')
    # A unitriangular polynomial row transformation preserves the same determinant.
    D = s.diag(z**2, (z-1)**3, (z+2)**2)
    L = s.Matrix([[1,0,0],[z+1,1,0],[z*z,z-1,1]])
    M = L*D
    det = s.expand(M.det())
    assert s.expand(det-D.det()) == 0
    row_degrees = [max(s.degree(v,z) if v != 0 else -1 for v in M.row(i))
                   for i in range(M.rows)]
    points=[]
    for a in [0,1,-2,3]:
        h = M.rows-M.subs(z,a).rank()
        order = 0
        f = det
        while f.subs(z,a)==0:
            f = s.cancel(f/(z-a))
            order += 1
        assert order >= h
        points.append({"point":a,"corank":h,"determinant_order":order})
    degree = int(s.degree(det,z))
    assert sum(p['corank'] for p in points) <= degree <= sum(row_degrees)
    assert sum(p['determinant_order'] for p in points) == degree
    return {"determinant":str(s.factor(det)),"degree":degree,
            "row_degrees":list(map(int,row_degrees)),"points":points}


def ordinary_vs_taylor():
    z,w = s.symbols('z w')
    checks=[]
    for p in [3,5,7]:
        for h in [1,2]:
            f = (z**p-w)**h
            for a in [0,1,2]:
                for j in range(p*h+2):
                    val = s.diff(f,z,j).subs({z:a,w:a})
                    assert val.is_Integer and int(val) % (p**h)==0
            top_taylor=s.diff(f,z,p*h)/s.factorial(p*h)
            assert s.expand(top_taylor)==1
            checks.append({"prime":p,"power":h,"ordinary_checked_through":p*h+1,
                           "top_taylor_coefficient":1})
    return checks


def label_interpolation():
    z = s.symbols('z')
    checks=[]
    for N in range(2,10):
        L = s.prod((z-b)/s.Integer(1-b) for b in range(2,N+1))
        assert s.degree(L,z)==N-1
        assert [L.subs(z,a) for a in range(1,N+1)] == [1]+[0]*(N-1)
        checks.append({"labels":N,"degree":N-1})
    return checks


def finite_ideal():
    indicator = s.Matrix([0,1,1,0,1])
    f = s.Matrix([0,2,-3,0,5])
    assert indicator.multiply_elementwise(indicator)==indicator
    assert indicator.multiply_elementwise(f)==f
    return {"indicator_idempotent":True,"ideal_element_factors_through_indicator":True}


def main():
    results={"scope":"Finite exact checks only; not a universal source lower bound.",
             "sparse_certificate":sparse_certificate(),
             "polynomial_multiplicity":polynomial_multiplicity(),
             "ordinary_vs_taylor":ordinary_vs_taylor(),
             "label_interpolation":label_interpolation(),
             "finite_ideal":finite_ideal(),"passed":True}
    dest=Path(__file__).resolve().parents[1]/'results'/'exact_checks.json'
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({"passed":True,"results":str(dest),"groups":5}))


if __name__=='__main__': main()
