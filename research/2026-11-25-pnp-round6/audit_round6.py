"""Independent exact checks for Round 6 semantic-translation and product lemmas."""
import json, random
from pathlib import Path
RNG=random.Random(2026112506)

def evaluate(poly,x):
    return sum((x&m)==m for m in poly)%2

def span(vs):
    out={0}
    for v in vs:
        out|={w^v for w in tuple(out)}
    return out

def anf_degree(values,n):
    coef=list(values)
    for j in range(n):
        for x in range(1<<n):
            if x&(1<<j): coef[x]^=coef[x^(1<<j)]
    return max((x.bit_count() for x,c in enumerate(coef) if c),default=-1)

translation_checks=0
nonempty_systems=0
for n in range(1,7):
    mons=[mask for mask in range(1<<n) if mask.bit_count()<=2]
    for _ in range(120):
        polys=[{a for a in mons if RNG.randrange(4)==0} for _ in range(RNG.randrange(1,7))]
        S={x for x in range(1<<n) if all(evaluate(p,x)==0 for p in polys)}
        if not S: continue
        nonempty_systems+=1
        a=min(S)
        V=span(x^a for x in S)
        predicted=set()
        for v in V:
            constant_ok=all(evaluate(p,a^v)==0 for p in polys)
            radical_ok=all(evaluate(p,v^u)^evaluate(p,v)^evaluate(p,u)^evaluate(p,0)==0 for p in polys for u in V)
            if constant_ok and radical_ok:predicted.add(v)
        actual={v for v in range(1<<n) if {x^v for x in S}==S}
        assert actual==predicted,(n,polys,S,predicted,actual)
        assert len(actual)&(len(actual)-1)==0
        translation_checks+=1

product_checks=0
for n,s in [(3,0),(4,1),(5,1),(5,2),(6,1)]:
    mons=[mask for mask in range(1<<(n+s)) if mask.bit_count()<=2]
    for _ in range(100):
        polys=[{a for a in mons if RNG.randrange(5)==0} for _ in range(RNG.randrange(1,6))]
        R={x for x in range(1<<n) if any(all(evaluate(p,x|(y<<n))==0 for p in polys) for y in range(1<<s))}
        T=set(range(1<<n))-R
        if not T:continue
        a=min(T)
        picked=[next(p for p in polys if evaluate(p,a|(y<<n))) for y in range(1<<s)]
        values=[int(all(evaluate(p,x|(y<<n)) for y,p in enumerate(picked))) for x in range(1<<n)]
        supp={x for x,v in enumerate(values) if v}
        deg=anf_degree(values,n)
        assert a in supp and supp<=T
        assert deg<=2*(1<<s)
        assert len(supp)>=(1<<(n-deg))
        if len(T)==1:assert deg==n
        product_checks+=1

result={"seed":2026112506,"translation_stabilizer_exact_checks":translation_checks,"nonempty_quadratic_systems":nonempty_systems,"product_separator_and_Reed_Muller_checks":product_checks,"status":"PASS","scope":"Finite exact sanity checks; proofs are in INDEPENDENT_AUDIT.md."}
path=Path(__file__).with_name('audit_round6_results.json')
path.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
