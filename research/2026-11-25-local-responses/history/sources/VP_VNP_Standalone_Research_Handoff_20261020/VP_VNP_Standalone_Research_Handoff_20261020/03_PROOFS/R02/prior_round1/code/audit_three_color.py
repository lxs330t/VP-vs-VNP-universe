from itertools import permutations,product
from collections import defaultdict,Counter
from math import factorial
from fractions import Fraction
N=9;D=3;n=3
P=list(permutations(range(n)))
S=[(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)) for p in P]
M=[tuple(n*i+p[i] for i in range(n)) for p in P]

def build(signs):
 out=defaultdict(int);inp={}
 for ix in product(range(len(M)),repeat=D):
  cols=tuple(M[i] for i in ix)
  c=1
  for i in ix:c*=signs[i]
  inp[cols]=c
  options=[]
  for b in range(D):
   dest=[a for a in range(D) if a!=b]
   opts=[]
   for order in permutations(cols[b]):
    opts.append((order[2],dict(zip(dest,order[:2]))))
   options.append(opts)
  for choice in product(*options):
   target=tuple(tuple(sorted([choice[a][0]]+[choice[b][1][a] for b in range(D) if b!=a])) for a in range(D))
   out[target]+=c
 out={k:v for k,v in out.items() if v}
 inner=sum(inp.get(k,0)*c for k,c in out.items())
 norm=sum(c*c*product_factorial(k) for k,c in out.items())
 return {'nonzero_output_monomials':len(out),'expectation':str(Fraction(inner,6**3)),'output_norm_squared':str(Fraction(norm,6**3))}
def product_factorial(key):
 z=1
 for col in key:
  for mult in Counter(col).values():z*=factorial(mult)
 return z
print('per',build([1]*6))
print('det',build(S))
