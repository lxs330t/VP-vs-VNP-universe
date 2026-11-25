"""Exact rational checks for common response tensors and counterexamples.

Report: report/VP_VNP_R08.pdf, Section 2 (normalization), Section 5
(responses through degree eight and one-state classification), and Section 6
(isotropic cancellation and the two-square product). Only Python's standard
library is used. These finite instances do not prove the general statements.
Run code/reproduce_all.py to save the JSON result under validation.
"""

if not __debug__:
    raise RuntimeError("Run without -O/-OO; these exact checks require assert.")

from fractions import Fraction as F
from itertools import product
import json
NAMES=('x','y','z0','z1','z2','u','v','k','q','c','root')
NV=len(NAMES)
ZERO=(0,)*NV
class P:
    def __init__(self,data=0):
        if isinstance(data,P): self.d=data.d.copy()
        elif isinstance(data,dict): self.d={e:F(a) for e,a in data.items() if a}
        else: self.d={ZERO:F(data)} if data else {}
    def __add__(self,other):
        other=P(other); out=self.d.copy()
        for e,a in other.d.items(): out[e]=out.get(e,F(0))+a
        return P(out)
    __radd__=__add__
    def __neg__(self): return P({e:-a for e,a in self.d.items()})
    def __sub__(self,other): return self+-P(other)
    def __rsub__(self,other): return P(other)+-self
    def __mul__(self,other):
        other=P(other); out={}
        for e,a in self.d.items():
            for f,b in other.d.items():
                g=tuple(i+j for i,j in zip(e,f))
                out[g]=out.get(g,F(0))+a*b
        return P(out)
    __rmul__=__mul__
    def __truediv__(self,scalar): return self*F(1,scalar)
    def __pow__(self,n):
        assert n>=0
        result,a=P(1),self
        while n:
            if n&1: result=result*a
            a,n=a*a,n//2
        return result
    def hpart(self,degree): return P({e:a for e,a in self.d.items() if e[0]+e[1]==degree})
def var(name):
    e=[0]*NV; e[NAMES.index(name)]=1
    return P({tuple(e):1})
def equal(a,b,label):
    diff=P(a)-b
    assert not diff.d,(label,diff.d)
def add(a,b): return [x+y for x,y in zip(a,b)]
def scale(c,a): return [c*x for x in a]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def matvec(A,v): return [dot(row,v) for row in A]
def ccoef(i,j,k):
    a,b,c=sorted((i,j,k))
    return (3*a+2*b+c+1)%7-3
def cvec(a,b):
    return [sum(ccoef(i,j,k)*a[j]*b[k] for j,k in product(range(3),repeat=2)) for i in range(3)]
def ctriple(a,b,c): return dot(a,cvec(b,c))
x,y=var('x'),var('y')
z=[var('z0'),var('z1'),var('z2')]
Q=[x*x+2*x*y-y*y,2*x*x-x*y+3*y*y,-x*x+3*x*y+y*y]
L=[[x,x-2*y,2*x+y],[x-2*y,-y,x+y],[2*x+y,x+y,-2*x+y]]
Z={2:scale(-1,Q)}
for degree in range(3,7):
    cur=scale(-1,matvec(L,Z[degree-1]))
    for a in range(2,degree-1):
        b=degree-a
        if b>=2: cur=add(cur,scale(F(-1,2),cvec(Z[a],Z[b])))
    Z[degree]=cur
branch=[sum(Z[k][j] for k in Z) for j in range(3)]
potential=dot(branch,branch)/2+dot(Q,branch)+dot(branch,matvec(L,branch))/2+ctriple(branch,branch,branch)/6
LQ=matvec(L,Q); L2Q=matvec(L,LQ); L3Q=matvec(L,L2Q); L4Q=matvec(L,L3Q)
q2=cvec(Q,Q)
formulas={4:-dot(Q,Q)/2,5:dot(Q,LQ)/2,6:-dot(Q,L2Q)/2-ctriple(Q,Q,Q)/6,
          7:dot(Q,L3Q)/2+ctriple(Q,Q,LQ)/2,
          8:-dot(Q,L4Q)/2-ctriple(Q,Q,L2Q)/2-ctriple(Q,LQ,LQ)/2-dot(q2,q2)/8}
for degree,expected in formulas.items(): equal(potential.hpart(degree),expected,f'p{degree}')
b1=[x+2*y,3*x-y,-x+y]; b2=Q
Y=add(z,scale(-1,b1)); a0=x*x*y+3*x*y*y
old=a0+dot(add(b1,b2),Y)+dot(Y,Y)/2+dot(Y,matvec(L,Y))/2+ctriple(Y,Y,Y)/6
anew=a0-dot(b1,b1)/2-dot(b2,b1)+dot(b1,matvec(L,b1))/2-ctriple(b1,b1,b1)/6
qnew=add(add(b2,scale(-1,matvec(L,b1))),scale(F(1,2),cvec(b1,b1)))
lnew=[[L[i][j]-sum(ccoef(i,j,k)*b1[k] for k in range(3)) for j in range(3)] for i in range(3)]
new=anew+dot(z,z)/2+dot(qnew,z)+dot(z,matvec(lnew,z))/2+ctriple(z,z,z)/6
equal(old,new,'normalization shift')
u,v=var('u'),var('v')
iq=[x*x-y*y,x*x+y*y,2*x*y]; jq=[u*u-v*v,u*u+v*v,2*u*v]
equal(iq[0]**2-iq[1]**2+iq[2]**2,0,'isotropic diagonal')
equal(iq[0]*jq[0]-iq[1]*jq[1]+iq[2]*jq[2],-2*(x*v-y*u)**2,'isotropic cross pairing')
# Remove the nonzero i scalar from the second row before testing its determinant.
U=[[1,0,-1],[1,0,1],[0,2,0]]
detU=U[0][0]*(U[1][1]*U[2][2]-U[1][2]*U[2][1])-U[0][1]*(U[1][0]*U[2][2]-U[1][2]*U[2][0])+U[0][2]*(U[1][0]*U[2][1]-U[1][1]*U[2][0])
assert detU!=0
k,q,c,r=[var(name) for name in ('k','q','c','root')]
# Clear 6*c^2 denominator, then reduce root^2=k^2-2*c*q.
lhs=3*k*(-k+r)**2+6*c*q*(-k+r)+(-k+r)**3
rhs=2*(k**3-3*c*k*q-(k*k-2*c*q)*r)
reduced=P(0); root_index=NAMES.index('root')
for e,a in (lhs-rhs).d.items():
    m=e[root_index]; ee=list(e); ee[root_index]=0
    reduced+=P({tuple(ee):a})*(k*k-2*c*q)**(m//2)*r**(m%2)
equal(reduced,0,'one-state closed critical-value formula')
y6,z6=-x**4,-x**2
equal(z6+x*x,0,'x6 first stationary equation')
equal(y6+z6*z6,0,'x6 second stationary equation')
equal(y6*z6+x*x*y6+z6**3/3,-x**6/3,'x6 complete value')
y8,z8,w8=-x**4,-2*x**6,-x**2
equal(y8+w8*w8,0,'x8 first stationary equation')
equal(w8+x*x,0,'x8 second stationary equation')
equal(z8+2*y8*w8,0,'x8 third stationary equation')
equal(y8*y8/2+z8*w8+x*x*z8+y8*w8*w8,-x**8/2,'x8 complete value')
equal(((u+v)/2)**2-((u-v)/2)**2,u*v,'two-square product')
print(json.dumps({'status':'pass','checks':['coupled M=3,N=2 p4 through p8','complete linear-mixed normalization identity','isotropic diagonal, cross pairing, full coefficient image','one-state value formula modulo quadratic equation','exact sixth and eighth power stationary branches','off-multidegree cancellation in two-square product'],'arithmetic':'exact rational sparse polynomials; Python standard library','scope':'finite consistency checks; full statements rely on written proofs'},ensure_ascii=False,indent=2))
