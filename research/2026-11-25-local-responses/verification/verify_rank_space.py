"""Exact generic-pivot and edge-case checks; requires SymPy.

The inverse uses the coefficient recurrence, then the occupancy DP is
compared with an independent enumeration of all partial matchings.
No floating point or asymptotic inference occurs in these checks.
"""
from itertools import combinations, permutations
from math import comb, factorial
import sympy as s


def rook(matrix, h):
    n=matrix.rows
    if h==0:
        return s.Integer(1)
    return s.expand(sum(
        s.prod(matrix[i,j] for i,j in zip(I,Jp))
        for I in combinations(range(n),h)
        for J in combinations(range(n),h)
        for Jp in permutations(J)))


def add(a,b):
    return [s.expand(x+y) for x,y in zip(a,b)]


def multiply(a,b):
    degree=len(a)-1
    out=[s.Integer(0)]*(degree+1)
    for i,x in enumerate(a):
        for j,y in enumerate(b[:degree+1-i]):
            out[i+j]+=x*y
    return [s.expand(x) for x in out]


def matrix_coefficients(matrix,z,K):
    return [matrix.applyfunc(lambda f:s.expand(f).coeff(z,j)) for j in range(K+1)]


def occupancy(matrix_series,h):
    K=len(matrix_series)-1
    n,r=matrix_series[0].shape
    zero=[s.Integer(0)]*(K+1)
    one=[s.Integer(1)]+[s.Integer(0)]*K
    dp={(0,)*r:one}
    for i in range(n):
        out=dict(dp)
        for alpha,coefficient in dp.items():
            if sum(alpha)==h:
                continue
            for b in range(r):
                beta=list(alpha)
                beta[b]+=1
                beta=tuple(beta)
                entry=[matrix_series[j][i,b] for j in range(K+1)]
                out[beta]=add(out.get(beta,zero),multiply(coefficient,entry))
        dp=out
    assert len(dp)<=comb(h+r,r)
    return dp


def simulate(P, variables, base, I, J, h, delta, label):
    n=P.rows
    if h==0:
        assert rook(P,h)==1
        print('PASS:',label,'(zero-order constant)')
        return
    if not I:
        assert P==s.zeros(n)
        assert rook(P,h)==0
        print('PASS:',label,'(zero-rank constant)')
        return
    z=s.Symbol('_jet_z')
    K=delta*h
    Pz=P.subs({x:a+z*(x-a) for x,a in zip(variables,base)}, simultaneous=True)
    for f in Pz:
        assert s.Poly(f,z).degree()<=delta or f==0
    Pcoef=matrix_coefficients(Pz,z,K)
    Ccoef=[M.extract(I,J) for M in Pcoef]
    rank=len(I)
    assert Ccoef[0].det()!=0
    Q0=Ccoef[0].inv()  # Only the constant matrix is inverted.
    assert all(not any(v in f.free_symbols for v in variables) for f in Q0)
    Q=[Q0]
    for degree in range(1,K+1):
        term=sum((Ccoef[j]*Q[degree-j] for j in range(1,degree+1)),s.zeros(rank))
        Q.append((-Q0*term).applyfunc(s.expand))
    U=[M.extract(range(n),J) for M in Pcoef]
    rows=[M.extract(I,range(n)) for M in Pcoef]
    Vt=[]
    for degree in range(K+1):
        Vt.append(sum((Q[j]*rows[degree-j] for j in range(degree+1)),s.zeros(rank,n)).applyfunc(s.expand))
    for degree in range(K+1):
        product=sum((U[j]*Vt[degree-j] for j in range(degree+1)),s.zeros(n))
        assert (product-Pcoef[degree]).applyfunc(s.simplify)==s.zeros(n)
    a=occupancy(U,h)
    b=occupancy([M.T for M in Vt],h)
    result=[s.Integer(0)]*(K+1)
    for alpha,coefficient in a.items():
        if sum(alpha)!=h:
            continue
        weight=s.Integer(1)
        for exponent in alpha:
            weight*=factorial(exponent)
        result=add(result,[weight*x for x in multiply(coefficient,b[alpha])])
    reconstructed=s.expand(sum(result))
    expected=rook(P,h)
    assert s.simplify(reconstructed-expected)==0
    direct_path=rook(Pz,h)
    assert s.simplify(sum(result[j]*z**j for j in range(K+1))-direct_path)==0
    print('PASS:',label,'; response =',expected)


if __name__=='__main__':
    x,y,w,eps=s.symbols('x y w eps')
    skew=s.Matrix([[0,x,y],[-x,0,w],[-y,-w,0]])
    assert skew.det()==0
    simulate(skew,(x,y,w),(1,0,0),(0,1),(0,1),2,1,'skew rank 2, h=2')
    simulate(skew,(x,y,w),(1,0,0),(0,1),(0,1),1,1,'skew rank 2, h=1')
    polynomial=s.Matrix([[x*x+1,y],[x*(x*x+1),x*y]])
    assert polynomial.det()==0
    simulate(polynomial,(x,y),(0,0),(0,),(0,),1,3,'polynomial rank 1, degree 3, h=1')
    simulate(polynomial,(x,y),(0,0),(0,),(0,),2,3,'polynomial rank 1, degree 3, h=2')
    laurent=s.Matrix([[eps*x,y],[x,y/eps]])
    assert laurent.det()==0
    simulate(laurent,(x,y),(1,0),(0,),(0,),2,1,'Laurent rank 1, poles cancel, h=2')
    assert rook(laurent,2)==2*x*y
    simulate(s.zeros(2),(x,),(0,),(),(),1,1,'rank 0, h=1')
    simulate(skew,(x,y,w),(1,0,0),(),(),0,1,'h=0')
    for h in range(1,13):
        for r in range(1,13):
            B=comb(h+r,r)
            assert B*(r**r)>=(h+r)**r
            assert B*(h**h)>=(h+r)**h
    print('PASS: binomial lower inequalities for 1<=h,r<=12 (integer arithmetic).')
    print('All checks passed. Finite checks do not certify an external complexity lower bound.')
