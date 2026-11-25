from itertools import combinations, permutations
from math import comb, factorial

P = 1000003

def sign(p):
    return -1 if sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1,len(p))) % 2 else 1

def poly(n,k,kind):
    out={}
    for I in combinations(range(n),k):
        cols=([I] if kind=='E' else combinations(range(n),k))
        for J in cols:
            for a in permutations(range(k)):
                mon=tuple(sorted(I[i]*n+J[a[i]] for i in range(k)))
                out[mon]=sign(a) if kind=='E' else 1
    return out

def rank_mod(A):
    A=[[x%P for x in row] for row in A]
    if not A: return 0
    r=0
    for c in range(len(A[0])):
        p=next((j for j in range(r,len(A)) if A[j][c]),None)
        if p is None: continue
        A[r],A[p]=A[p],A[r]
        inv=pow(A[r][c],-1,P)
        A[r]=[(x*inv)%P for x in A[r]]
        for j in range(r+1,len(A)):
            q=A[j][c]
            if q:
                A[j]=[(x-q*y)%P for x,y in zip(A[j],A[r])]
        r+=1
        if r==len(A): break
    return r

def derivative_rows(n,k,t,kind):
    f=poly(n,k,kind)
    rows=[]
    keys=set()
    for I in combinations(range(n),t):
        for J in combinations(range(n),t):
            deriv=set(I[a]*n+J[a] for a in range(t))
            row={tuple(x for x in m if x not in deriv):c for m,c in f.items() if deriv.issubset(m)}
            rows.append(row)
            keys.update(row)
    keys=sorted(keys)
    return [[r.get(m,0) for m in keys] for r in rows]

checks=0
for n in range(1,6):
    for k in range(n+1):
        for t in range(k+1):
            expected=comb(n,min(t,k-t))**2
            vals={kind:rank_mod(derivative_rows(n,k,t,kind)) for kind in ['R','E']}
            assert vals=={'R':expected,'E':expected},(n,k,t,vals,expected)
            checks+=1
print('PASS catalecticants R and E: all n<=5, all 0<=t<=k<=n;',checks,'parameter triples; exact finite-field ranks agree with characteristic-zero theorem.')

def matmul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]

def trace(A): return sum(A[i][i] for i in range(len(A)))

def evalpoly(f,X):
    flat=sum(X,[])
    total=0
    for mon,c in f.items():
        v=c
        for j in mon: v*=flat[j]
        total+=v
    return total

for n in range(1,6):
    X=[[((3*i+7*j+i*j)%11)-5 for j in range(n)] for i in range(n)]
    powers=[X]
    for j in range(1,n): powers.append(matmul(powers[-1],X))
    es=[1]
    for k in range(1,n+1):
        a=sum((-1)**(j-1)*es[k-j]*trace(powers[j-1]) for j in range(1,k+1))
        assert a%k==0
        es.append(a//k)
        assert es[k]==evalpoly(poly(n,k,'E'),X)
print('PASS Newton-circuit coefficient identity: n<=5, all k.')

def permanents2_zero(A):
    n=len(A)
    return all(A[i][j]*A[r][s]+A[i][s]*A[r][j]==0 for i,r in combinations(range(n),2) for j,s in combinations(range(n),2))

A=[[0]*4 for _ in range(4)]
A[0][0]=A[0][1]=A[1][0]=1; A[1][1]=-1
assert permanents2_zero(A)
for i in range(4):
    for j in range(4):
        if i<2 and j<2: continue
        B=[r[:] for r in A];B[i][j]=1
        assert not permanents2_zero(B)
print('PASS supported 2x2 square-zero example and every one-entry extension obstruction.')
