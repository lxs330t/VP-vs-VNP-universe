#!/usr/bin/env python3
"""Exact Macaulay certificate for the simple dense projected-MC3 quartic."""
import json
from pathlib import Path
from representation3_permanent_slice import monomials
r=json.loads(Path('vp_round3/results/representation3_jacobian_N3.json').read_text())
P={tuple(e):a for e,a in zip(r['monomial_order'],r['quartic_coefficients']) if a}
N=3;degree=7;prime=1009
rows=monomials(N,degree);idx={e:i for i,e in enumerate(rows)}
cols=[]
for i in range(N):
    G={}
    for e,a in P.items():
        if e[i]:
            f=list(e);f[i]-=1;G[tuple(f)]=a*e[i]
    for m in monomials(N,degree-3):
        v=[0]*len(rows)
        for e,a in G.items():v[idx[tuple(x+y for x,y in zip(e,m))]]=a%prime
        cols.append(v)
basis={};selected=[];pivs=[];prod=1
for c,v0 in enumerate(cols):
    v=list(v0)
    for rr in sorted(basis):
        a=v[rr]
        if a:v=[(x-a*y)%prime for x,y in zip(v,basis[rr])]
    rr=next((j for j,a in enumerate(v) if a),None)
    if rr is None:continue
    z=v[rr];prod=prod*z%prime;inv=pow(z,-1,prime)
    basis[rr]=[x*inv%prime for x in v];pivs.append(rr);selected.append(c)
    if len(selected)==len(rows):break
invs=sum(a>b for i,a in enumerate(pivs) for b in pivs[i+1:])
minor=(-prod if invs%2 else prod)%prime
result={'N':N,'quartic':[[list(e),a] for e,a in P.items()],'macaulay_degree':degree,'matrix_rows':len(rows),'matrix_columns':len(cols),'rank_mod_prime':len(selected),'prime':prime,'selected_minor_determinant_mod_prime':minor,'selected_columns':selected,'pivot_row_order':pivs}
Path('vp_round3/results/representation3_smooth_projected_witness.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
