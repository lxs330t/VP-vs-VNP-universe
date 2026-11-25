"""Exact finite checks of the typed-ABP tangent calculation. No network access."""
import json
import sympy as sp

def tangent_case(N, r):
    q = N-r
    U = sp.Matrix(N, r, lambda i,j: sp.Symbol(f'u{i}_{j}'))
    V = sp.Matrix(r, N, lambda i,j: sp.Symbol(f'v{i}_{j}'))
    A = sp.Matrix(N, q, lambda i,j: sp.Symbol(f'a{i}_{j}'))
    B = sp.Matrix(q, N, lambda i,j: sp.Symbol(f'b{i}_{j}'))
    params = list(U)+list(V)+list(A)+list(B)
    C, D = U*V, A*B
    vals = {}
    for i in range(N):
        for j in range(r): vals[U[i,j]] = int(i==j)
        for j in range(q): vals[A[i,j]] = int(i==j+r)
    for i in range(r):
        for j in range(N): vals[V[i,j]] = int(i==j)
    for i in range(q):
        for j in range(N): vals[B[i,j]] = int(i+r==j)
    Jnc=sp.Matrix(list(C)+list(D)).jacobian(params).subs(vals)
    Jc=sp.Matrix(list(C+D)).jacobian(params).subs(vals)
    dim_gauge=r*r+q*q
    nc_null=len(params)-Jnc.rank()
    quotient=Jnc.rank()-Jc.rank()
    assert nc_null==dim_gauge
    assert Jc.rank()==N*N
    assert quotient==2*r*q
    return dict(N=N,r=r,parameter_count=len(params),gauge_dimension=dim_gauge,
                noncommutative_jacobian_rank=Jnc.rank(),
                commutative_jacobian_rank=Jc.rank(),nongauge_invisible=quotient)

def ward_case():
    t=sp.Symbol('t')
    C=sp.Matrix([[1,t],[0,0]])
    D=sp.eye(2)-C
    W=sp.Matrix([[0,1],[-1,0]])
    dC=C.multiply_elementwise(W)
    dD=D.multiply_elementwise(W)
    assert C*C==C
    assert dC+dD==sp.zeros(2)
    assert dC==sp.Matrix([[0,t],[0,0]])
    return dict(idempotent=True,commutative_charge_zero=True,
                ordered_charge_nonzero_for_t_nonzero=True)

def reduced_system_case():
    # Source columns: x1*y1, x1*y2, x1*y2, x2*y2.
    A=sp.Matrix([[1,0,0,0],[0,1,1,0],[0,0,0,0],[0,0,0,1]])
    Q=sp.Matrix([1,0,0,1])
    C0=sp.Matrix([1,0,0,1])
    K=sp.Matrix([0,1,-1,0])
    z,t=sp.symbols('z t')
    C=C0+K*z
    assert A*C==Q and len(A.nullspace())==1
    target_h=sp.Matrix([1,t,-t,1])
    solution=sp.solve(list(C-target_h),[z])
    assert solution=={z:t}
    return dict(forward_kernel_dimension=1,remaining_parameter_count=1,
                backward_system_unique_solution='z=t')

if __name__=='__main__':
    result={'tangent_cases':[tangent_case(2,1),tangent_case(3,1),tangent_case(4,2)],
            'optimal_ward_counterexample':ward_case(),
            'reduced_common_system':reduced_system_case(),
            'status':'all checks passed'}
    print(json.dumps(result,indent=2))
