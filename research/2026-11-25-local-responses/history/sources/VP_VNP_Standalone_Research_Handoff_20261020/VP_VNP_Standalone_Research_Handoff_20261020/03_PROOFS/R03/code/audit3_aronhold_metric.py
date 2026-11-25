"""Independent sparse Riesz-metric audit; no imports from the producer's code."""
import json
from pathlib import Path
from fractions import Fraction
from math import factorial,prod
R=Path(__file__).resolve().parents[1]
d=json.load(open(R/'results/local_elimination3_aronhold_polynomials.json'))
alpha=d['coefficient_order']
S={tuple(t['exponents']):t['coefficient'] for t in d['S']}
T={tuple(t['exponents']):t['coefficient'] for t in d['T']}
def conv(A,B):
 C={}
 for a,x in A.items():
  for b,y in B.items():
   c=tuple(u+v for u,v in zip(a,b));C[c]=C.get(c,0)+x*y
 return {a:x for a,x in C.items() if x}
F=[conv(conv(S,S),S),conv(T,T)]
w=[prod(factorial(v) for v in a) for a in alpha]
D=12
norm={b:Fraction(prod(factorial(v) for v in b),factorial(D)*prod(a**v for a,v in zip(w,b))) for b in set(F[0])|set(F[1])}
G=[[sum(Fraction(F[i].get(b,0)*F[j].get(b,0))*n for b,n in norm.items()) for j in range(2)] for i in range(2)]
assert G==[[Fraction(20125,11),Fraction(10045,11)],[Fraction(10045,11),Fraction(88445,22)]]
u=[1,-1];row=[sum(u[i]*G[i][j] for i in range(2)) for j in range(2)];N=sum(row[i]*u[i] for i in range(2));A=[[Fraction(u[i])*row[j]/N for j in range(2)] for i in range(2)]
def mm(X,Y):return [[sum(X[i][k]*Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
assert mm(A,A)==A
assert mm(G,A)==mm([[A[j][i] for j in range(2)] for i in range(2)],G)
assert [sum(A[i][j]*[217,64][j] for j in range(2)) for i in range(2)]==[0,0]
assert [sum(A[i][j]*u[j] for j in range(2)) for i in range(2)]==u
c=[int(a in ([3,0,0],[0,3,0],[0,0,3])) for a in alpha]
def ev(P):return sum(v*prod(a**b for a,b in zip(c,e)) for e,v in P.items())
evalF=list(map(ev,F));p2=sum(a*a*b for a,b in zip(c,w));weight=Fraction((evalF[0]-evalF[1])**2,N*p2**12)
assert weight==Fraction(22,88515)
out={'producer_polynomials':'local_elimination3_aronhold_polynomials.json','independent_expansion_terms':[len(P) for P in F],'Fischer_cubic_basis_norms':w,'Riesz_Gram':[[str(x) for x in row] for row in G],'Delta_Riesz_norm_squared':str(N),'projector':[[str(x) for x in row] for row in A],'idempotence':True,'G_self_adjoint':True,'allowed_Riesz_line':[217,64],'Fermat_coefficient_evaluations':evalF,'Fermat_Fischer_norm_squared':p2,'Fermat_projector_weight':str(weight)}
(R/'results/audit3_aronhold_metric.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
