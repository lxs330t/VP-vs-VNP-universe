"""Finite exact checks for AA-to-compatible-flow transfer, not a general proof.

Run: python3 checks/verify_transfer.py
Requires: sympy. Uses no network and no external repository code.
"""
import itertools
import json
from pathlib import Path
import sympy as sp


def flips(m):
    out = []
    for j in range(m):
        a = sp.zeros(2**m)
        for x in range(2**m):
            a[x ^ (1 << (m-1-j)), x] = 1
        out.append(a)
    return out


def prod_matrix(items, size):
    z = sp.eye(size)
    for x in items:
        z = z*x
    return z


def initial(poly, variables):
    p = sp.Poly(sp.expand(poly), *variables)
    low = min(sum(a) for a, c in p.terms() if c != 0)
    return sp.expand(sum(c*sp.prod(v**b for v, b in zip(variables,a))
                         for a,c in p.terms() if sum(a)==low))


def agreement_check():
    s = sp.symbols('s0:2')
    x = flips(2)
    eye = sp.eye(4)
    # Source spaces R_1=H_1 tensor |0>, R_2=|0> tensor H_2.
    # An intentionally nonorthogonal source-adapted basis.
    v = sp.Matrix.hstack(eye[:,0]+eye[:,2], eye[:,1], eye[:,2])
    wings = [{0},{1},{0}]
    gram = v.T*v
    kernel = prod_matrix([s[j]*eye+x[j] for j in range(2)],4)
    k = v.T*kernel*v
    row_matrix, q = sp.zeros(3), sp.zeros(3)
    for a, wing in enumerate(wings):
        lam = prod_matrix([eye-s[j]*x[j] for j in sorted(wing)],4)
        row_matrix[a,:] = (v[:,a].T*lam*v)
        q[a,:] = v[:,a].T*prod_matrix([x[j] for j in sorted(wing)],4)*prod_matrix(
            [s[j]*eye+x[j] for j in range(2) if j not in wing],4)*v
    p = row_matrix*gram.inv()
    factors = sp.diag(*[sp.prod(1-s[j]**2 for j in a) for a in wings])
    assert (p*k-factors*q).applyfunc(sp.expand) == sp.zeros(3)
    assert p.subs(dict.fromkeys(s,0)) == sp.eye(3)
    dk, dq = sp.factor(k.det()), sp.factor(q.det())
    assert initial(dk,s) == initial(dq,s)
    defects=[]
    for a in x:
        intersection=2*v.cols-sp.Matrix.hstack(v,a*v).rank()
        defects.append(v.cols-intersection)
    for powers,c in sp.Poly(initial(dk,s),*s).terms():
        assert all(a<=b for a,b in zip(powers,defects))
    witnesses=[]
    initial_powers={a for a,c in sp.Poly(initial(dk,s),*s).terms() if c}
    for tau in itertools.permutations(range(3)):
        product=sp.prod(q[a,tau[a]] for a in range(3))
        for power,c in sp.Poly(sp.expand(product),*s).terms():
            if c and power in initial_powers and all(a<=b for a,b in zip(power,defects)):
                witnesses.append({'permutation':tau,'powers':power})
    assert witnesses
    return {'determinant':str(dk),'initial':str(initial(dk,s)),
            'defects':defects,'witness':witnesses[0]}


def three_source_check():
    # Tensor basis order xyz, each bit in {0,1}.
    basis=sp.eye(8)
    def vec(terms):
        a=sp.zeros(8,1)
        for bits,c in terms:
            idx=bits[0]*4+bits[1]*2+bits[2]
            a+=c*basis[:,idx]
        return a
    rx=sp.Matrix.hstack(*[vec([((a,0,1),1),((a,1,0),-1)]) for a in (0,1)])
    ry=sp.Matrix.hstack(*[vec([((1,a,0),1),((0,a,1),-1)]) for a in (0,1)])
    rz=sp.Matrix.hstack(*[vec([((0,1,a),1),((1,0,a),-1)]) for a in (0,1)])
    sources=[rx,ry,rz]
    assert all(sp.Matrix.hstack(a,b).rank()==4 for a,b in itertools.combinations(sources,2))
    all_columns=sp.Matrix.hstack(*sources)
    assert all_columns.rank()==4 and len(all_columns.nullspace())==2
    z=sp.symbols('z_x z_y z_z')
    g=sp.eye(8)
    for a,t in zip(sources,z):
        g+=t*a*(a.T*a).inv()*a.T
    dg=sp.factor(g.det())
    expected=(1+sum(z)+sp.Rational(3,4)*(z[0]*z[1]+z[0]*z[2]+z[1]*z[2]))**2
    assert sp.expand(dg-expected)==0
    return {'source_dimensions':[2,2,2],'pair_intersections':[0,0,0],
            'sum_dimension':4,'kernel_dimension':2,'polynomial':str(dg)}


def target_and_symmetry_check():
    x=flips(3)
    s=sp.symbols('s0:3')
    v=sp.eye(8)[:,0]+sp.eye(8)[:,7]
    a=prod_matrix([s[j]*sp.eye(8)+x[j] for j in range(3)],8)
    value=sp.factor((v.T*a*v)[0]/2)
    assert value==1+sp.prod(s)
    c=sp.Matrix([[1,3],[0,0]])
    j=sp.Matrix([[0,1],[1,0]])
    c_sym=(c+j*c*j)/2
    assert c*c==c
    assert c_sym+j*sp.zeros(2)==j*c_sym*j
    original=2+c.rank()+(sp.eye(2)-c).rank()
    symmetric=2+c_sym.rank()+(sp.eye(2)-c_sym).rank()
    assert symmetric<=2*original
    return {'copy_tensor_kernel':str(value),'original_lift_states':original,
            'symmetrized_lift_states':symmetric,'symmetric_first_matrix':str(c_sym)}


def restriction_and_scale_check():
    v=sp.ones(8,1)
    ranks=[]
    for a in range(8):
        p=sp.zeros(8);p[a,a]=1
        ranks.append((p*v).rank())
    assert sum(ranks)==8 and v.rank()==1
    eps=sp.symbols('epsilon',real=True)
    # X is diagonal in its +/- eigenbasis.
    x=sp.diag(1,-1)
    p=sp.Matrix([[1,eps],[eps,eps**2]])/(1+eps**2)
    comm=p*x-x*p
    magnitude=sp.factor(sp.trace(comm.T*comm)/2)
    assert magnitude==4*eps**2/(1+eps**2)**2
    return {'rank_before_restrictions':1,'rank_sum_after_three_bits':sum(ranks),
            'rank_defect_for_nonzero_epsilon':1,'squared_defect_magnitude':str(magnitude)}


if __name__=='__main__':
    results={'agreement_and_wings':agreement_check(),
             'three_way_kernel':three_source_check(),
             'target_and_symmetry':target_and_symmetry_check(),
             'restrictions_and_magnitude':restriction_and_scale_check()}
    destination=Path(__file__).with_name('results.json')
    destination.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(results,ensure_ascii=False,indent=2))
