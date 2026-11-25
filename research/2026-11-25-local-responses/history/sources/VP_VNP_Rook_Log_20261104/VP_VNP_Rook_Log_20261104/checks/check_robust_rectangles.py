from itertools import combinations, permutations
from math import comb, factorial
from fractions import Fraction

def rank_mod(A, p=1000003):
    if not A:
        return 0
    A = [[int(x) % p for x in row] for row in A]
    r = 0
    for c in range(len(A[0])):
        v = next((v for v in range(r, len(A)) if A[v][c]), None)
        if v is None:
            continue
        A[r], A[v] = A[v], A[r]
        inv = pow(A[r][c], -1, p)
        A[r] = [x * inv % p for x in A[r]]
        for v in range(r + 1, len(A)):
            if A[v][c]:
                t = A[v][c]
                A[v] = [(x-t*y) % p for x,y in zip(A[v],A[r])]
        r += 1
        if r == len(A):
            break
    return r

def matchings(rows, n, k):
    for I in combinations(rows, k):
        for J in combinations(range(n), k):
            for P in permutations(J):
                yield frozenset(zip(I,P))

def C(n,k):
    return comb(n,k) if 0 <= k <= n else 0

for n in range(2,9):
    for k in range(2,n+1):
        for a in range(1,k):
            b=k-a
            vals=[C(r,a)*C(n-r,b) for r in range(n+1)]
            rstar=a*(n+1)//k
            assert vals[rstar] == max(vals), (n,k,a,rstar,vals)
            T=C(n,k)**2*factorial(k)
            max_product=max(vals)**2*factorial(a)*factorial(b)
            q=Fraction(max(vals),C(n,k))
            assert Fraction(max_product,T) == q*q/C(k,a)
print('Exact rectangle maximum and integer maximizing cut: n=2,...,8 passed.')

for n in range(2,8):
    for k in range(n+1):
        for a in range(k+1):
            b=k-a
            AA=list(combinations(range(n),a))
            BB=list(combinations(range(n),b))
            D=[[not (set(A)&set(B)) for B in BB] for A in AA]
            r=rank_mod(D)
            assert r==C(n,min(a,b)), (n,k,a,r)
print('Disjointness ranks mod 1000003: n=2,...,7, all a+b<=n passed.')

for n,k,m in [(4,2,2),(6,3,3),(5,2,2),(6,2,3),(8,4,4)]:
    total_rank=0
    for a in range(k+1):
        left=list(matchings(range(m),n,a))
        right=list(matchings(range(m,n),n,k-a))
        # Preserve all distinct row-choice and injection monomials; duplicate
        # columns are collapsed only after generating their full bit patterns.
        row_patterns=[]
        for A in left:
            JA={j for i,j in A}
            row_patterns.append(tuple(not(JA & {j for i,j in B}) for B in right))
        # Exact collapse is rank preserving, verified by equality of tuples.
        U=list(dict.fromkeys(row_patterns))
        cols=list(dict.fromkeys(zip(*U))) if U else []
        compressed=list(map(list,zip(*cols))) if cols else []
        r=rank_mod(compressed)
        assert r==C(n,min(a,k-a)), (n,k,m,a,r)
        total_rank += r
    expected=sum(C(n,min(a,k-a)) for a in range(k+1))
    assert total_rank==expected
    print('Row cut rank', (n,k,m), '=',total_rank,'passed.')

# Exact polynomial-pair simulation of a determinant circuit, including
# negative constants, sharing, multiplication, and addition.
import sympy as sp
x=sp.symbols('x0:9')
L=sum(x)

class Gate:
    def __init__(self,f,d,eps,plus,minus):
        self.f=f; self.d=d; self.eps=eps
        self.plus=sp.Poly(plus,*x)
        self.minus=sp.Poly(minus,*x)
    def mul(self,o):
        return Gate(self.f*o.f,self.d+o.d,self.eps*o.eps,
                    (self.plus*self.__class__.poly(o.plus)+self.minus*self.__class__.poly(o.minus)).as_expr()/2,
                    (self.plus*self.__class__.poly(o.minus)+self.minus*self.__class__.poly(o.plus)).as_expr()/2)
    @staticmethod
    def poly(v): return v
    def add(self,o):
        assert self.d==o.d
        e=1/(1/self.eps+1/o.eps)
        aa=e/self.eps; bb=e/o.eps
        return Gate(self.f+o.f,self.d,e,
                    aa*self.plus.as_expr()+bb*o.plus.as_expr(),
                    aa*self.minus.as_expr()+bb*o.minus.as_expr())

inputs=[Gate(v,1,sp.Integer(1),L+v,L-v) for v in x]
minusone=Gate(sp.Integer(-1),0,sp.Rational(1,2),sp.Rational(1,2),sp.Rational(3,2))
terms=[]
for p in permutations(range(3)):
    inv=sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
    t=inputs[p[0]].mul(inputs[3+p[1]]).mul(inputs[6+p[2]])
    if inv%2: t=t.mul(minusone)
    terms.append(t)
out=terms[0]
for t in terms[1:]: out=out.add(t)
det=sp.Matrix(3,3,x).det()
assert sp.expand(out.f-det)==0
assert sp.expand(out.plus.as_expr()-(L**3+out.eps*det))==0
assert sp.expand(out.minus.as_expr()-(L**3-out.eps*det))==0
assert all(c>=0 for c in out.plus.coeffs()+out.minus.coeffs())
print('Two-output epsilon simulation of det_3 passed; epsilon =',out.eps)

# Check the cut-averaging coefficient on every actual matching at n=3,k=2.
n,k,a=3,2,1
allM=list(matchings(range(n),n,k))
cuts=list(range(1<<n))
for M in allM:
    successes=0
    for U in cuts:
        for V in cuts:
            aa=sum(bool(U>>i&1) and bool(V>>j&1) for i,j in M)
            bb=sum(not(U>>i&1) and not(V>>j&1) for i,j in M)
            successes += aa==a and bb==k-a
    assert Fraction(successes,len(cuts)**2)==Fraction(C(k,a),2**(2*k))
print('All-cut exact coefficient identity at n=3,k=2,a=1 passed.')
