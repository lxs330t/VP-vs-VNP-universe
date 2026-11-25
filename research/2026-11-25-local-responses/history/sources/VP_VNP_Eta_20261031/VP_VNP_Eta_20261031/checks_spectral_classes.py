from fractions import Fraction as F
from itertools import permutations, combinations
from collections import defaultdict,Counter
from math import factorial,comb

def typ(p):
 seen=set();out=[]
 for i in range(len(p)):
  if i in seen:continue
  j=i;l=0
  while j not in seen:seen.add(j);l+=1;j=p[j]
  if l>1:out.append(l)
 return tuple(sorted(out))
def roots(n,k):
 return [h*(n-h+1)+a for h in range(1,k+1) for a in range(h*(h-1)+1)]
def naive(n,k):
 e=tuple(range(n));v={e:F(1)};C=comb(n,2)
 for r in roots(n,k):
  out=defaultdict(F)
  for p,c in v.items():
   out[p]+=(1-F(C,r))*c
   for i,j in combinations(range(n),2):
    q=list(p);q[i],q[j]=q[j],q[i];out[tuple(q)]+=c/r
  v={p:c for p,c in out.items() if c}
 return v
def transitions(mu,n):
 m=Counter(mu);m[1]=n-sum(mu);out=defaultdict(int)
 lens=[a for a in sorted(m) if m[a]]
 def add(rem,ins,c):
  q=m.copy()
  for a in rem:q[a]-=1
  for a in ins:q[a]+=1
  out[tuple(a for a in sorted(q) if a>1 for _ in range(q[a]))]+=c
 for ii,a in enumerate(lens):
  for b in lens[ii:]:
   if a==b:
    if m[a]>=2:add([a,a],[2*a],a*a*comb(m[a],2))
   else:add([a,b],[a+b],a*b*m[a]*m[b])
 for l in lens:
  for a in range(1,l//2+1):
   b=l-a;c=l*m[l] if a<b else (l*m[l])//2
   add([l],[a,b],c)
 assert sum(out.values())==comb(n,2),(mu,out)
 return out

def audit(n,k):
 ps=list(permutations(range(n)));types=sorted(set(map(typ,ps)));v=naive(n,k);D=len(roots(n,k));C=comb(n,2)
 u={mu:F(mu==()) for mu in types}
 N={mu:transitions(mu,n) for mu in types}
 for r in roots(n,k):
  u={mu:(1-F(C,r))*u[mu]+sum(c*u[nu] for nu,c in N[mu].items())/r for mu in types}
 assert all(v.get(p,F(0))==u[typ(p)] for p in ps)
 assert sum(v.values())==1
 assert all(sum(typ(p))<=2*D for p in v)
 for h in range(k+1):
  d=defaultdict(F)
  for p,c in v.items():
   for I in combinations(range(n),h):d[(I,tuple(p[i] for i in I))]+=c
  assert len(d)==comb(n,h)**2*factorial(h)
  assert set(d.values())=={F(factorial(n-h),factorial(n))}
 print('PASS',n,k,'D',D,'nonzero permutations',len(v),'types',len(types),'negative',sum(c<0 for c in v.values()))
for p in [(4,1),(5,2),(6,2),(4,3)]:audit(*p)
