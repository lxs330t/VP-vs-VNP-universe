#!/usr/bin/env python3
"""Exact rational apolar-ideal and syzygy checks. No third-party packages.

Run: python3 targets.py. All row reductions take place over Q. Multigrading
splits the n=4 matrices into small blocks; no modular-to-Q inference is used.
The theorem proofs are in agents/targets.md; these are independent finite checks.
"""
from collections import defaultdict, Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations
from math import comb
from pathlib import Path
import json


def add_exp(a, b):
    return tuple(x+y for x,y in zip(a,b))


def monomials(N, d):
    out=[]
    for inds in combinations_with_replacement(range(N), d):
        e=[0]*N
        for i in inds: e[i]+=1
        out.append(tuple(e))
    return out


def var(N, i):
    v=[0]*N; v[i]=1; return tuple(v)


def grade(n,e):
    return tuple(sum(e[i*n+j] for j in range(n)) for i in range(n))+tuple(sum(e[i*n+j] for i in range(n)) for j in range(n))


def generators(n, sign):
    """sign=+1 determinant, sign=-1 permanent."""
    N=n*n; es=[var(N,i) for i in range(N)]; gs=[]; labels=[]
    def add(p,label): gs.append(p); labels.append(label)
    for i in range(N): add({add_exp(es[i],es[i]):1},f"square:{i//n+1},{i%n+1}")
    for i in range(n):
        for j,k in combinations(range(n),2):
            add({add_exp(es[i*n+j],es[i*n+k]):1},f"row:{i+1};{j+1},{k+1}")
    for j in range(n):
        for i,k in combinations(range(n),2):
            add({add_exp(es[i*n+j],es[k*n+j]):1},f"col:{j+1};{i+1},{k+1}")
    for i,k in combinations(range(n),2):
        for j,l in combinations(range(n),2):
            add({add_exp(es[i*n+j],es[k*n+l]):1,add_exp(es[i*n+l],es[k*n+j]):sign},f"rect:{i+1},{k+1};{j+1},{l+1}")
    assert len(gs)==comb(n+1,2)**2
    return gs,labels


def rref(a, nc=None):
    if not a: return [],[]
    a=[[Fraction(v) for v in row] for row in a]
    cols=len(a[0]) if nc is None else nc
    piv=[]; r=0
    for c in range(cols):
        p=next((i for i in range(r,len(a)) if a[i][c]),None)
        if p is None: continue
        a[r],a[p]=a[p],a[r]
        z=a[r][c]; a[r]=[x/z for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][c]:
                z=a[i][c]; a[i]=[u-z*v for u,v in zip(a[i],a[r])]
        piv.append(c); r+=1
        if r==len(a): break
    return a,piv


def nullspace(a, nc):
    if not a:
        return [[Fraction(i==j) for i in range(nc)] for j in range(nc)]
    rr,piv=rref(a,nc); free=[j for j in range(nc) if j not in piv]; out=[]
    for j in free:
        v=[Fraction(0)]*nc; v[j]=1
        for i,p in enumerate(piv): v[p]=-rr[i][j]
        out.append(v)
    return out


def rank_cols(cols, size):
    if not cols: return 0
    return len(rref([[v[i] for v in cols] for i in range(size)])[1])


def block_map(n,gs,d):
    mons=monomials(n*n,d-2); blocks=defaultdict(list)
    for gi,g in enumerate(gs):
        eg=next(iter(g))
        for m in mons: blocks[grade(n,add_exp(m,eg))].append((gi,m))
    data={}
    for gr,terms in blocks.items():
        outputs=sorted({add_exp(m,t) for gi,m in terms for t in gs[gi]})
        oi={e:i for i,e in enumerate(outputs)}
        mat=[[0]*len(terms) for _ in outputs]
        for j,(gi,m) in enumerate(terms):
            for e,c in gs[gi].items(): mat[oi[add_exp(m,e)]][j]+=c
        data[gr]=(terms,mat)
    return data


def syzygy_data(n, sign):
    gs,labels=generators(n,sign); N=n*n
    three=block_map(n,gs,3); four=block_map(n,gs,4)
    kernels={gr:nullspace(mat,len(terms)) for gr,(terms,mat) in three.items()}
    beta23=sum(map(len,kernels.values()))
    grown=defaultdict(list)
    for gr,ks in kernels.items():
        terms=three[gr][0]
        for vi in range(N):
            v=var(N,vi)
            newgr=tuple(a+b for a,b in zip(gr,grade(n,v)))
            newterms=four[newgr][0]; lookup={tm:i for i,tm in enumerate(newterms)}
            for syz in ks:
                col=[Fraction(0)]*len(newterms)
                for c,(gi,m) in zip(syz,terms):
                    if c: col[lookup[(gi,add_exp(m,v))]]+=c
                grown[newgr].append(col)
    k4=0; grownrank=0; surviving=[]
    for gr,(terms,mat) in four.items():
        rank=len(rref(mat)[1]); kd=len(terms)-rank
        rk=rank_cols(grown[gr],len(terms)); q=kd-rk
        assert q>=0
        k4+=kd; grownrank+=rk
        if q: surviving.append({"multidegree":list(gr),"dimension":q,"F1_dimension":len(terms),"kernel_dimension":kd,"linear_multiple_rank":rk})
    beta24=k4-grownrank
    hs4=comb(n,4)**2 if n>=4 else 0
    beta34=comb(N+3,4)-len(gs)*comb(N+1,2)+beta23*N+beta24-hs4
    expected23=4*comb(n+1,3)*comb(n+2,3)
    expected24=0 if sign==1 else 2*comb(n,2)*comb(n,4)
    assert beta23==expected23 and beta24==expected24
    return {"n":n,"sign":"det" if sign==1 else "per","beta_1_2":len(gs),"beta_2_3":beta23,"degree4_syzygy_dimension":k4,"linear_multiple_rank":grownrank,"beta_2_4":beta24,"beta_3_4":beta34,"surviving_multidegrees":surviving,"exact_field":"Q"}


def perm_poly(n, sign):
    out={}
    for sig in permutations(range(n)):
        e=[0]*(n*n)
        for i,j in enumerate(sig): e[i*n+j]=1
        parity=sum(sig[i]>sig[j] for i in range(n) for j in range(i+1,n))%2
        out[tuple(e)]=(-1 if parity else 1) if sign==1 else 1
    return out


def derivative(p,e):
    out={}
    for a,c in p.items():
        if any(v>u for u,v in zip(a,e)): continue
        b=tuple(u-v for u,v in zip(a,e)); factor=1
        for u,v in zip(a,e):
            for j in range(v): factor*=u-j
        out[b]=out.get(b,0)+c*factor
    return {k:v for k,v in out.items() if v}


def catalecticants(n,sign):
    p=perm_poly(n,sign); result=[]
    for k in range(n+1):
        ds=[derivative(p,e) for e in monomials(n*n,k)]
        outs=sorted({a for q in ds for a in q})
        mat=[[q.get(a,0) for q in ds] for a in outs]
        rk=len(rref(mat)[1]); assert rk==comb(n,k)**2; result.append(rk)
    return result


def solve_columns(cols, target):
    """A rational solution, or None; free coordinates set to zero."""
    mat=[[c[i] for c in cols]+[target[i]] for i in range(len(target))]
    rr,piv=rref(mat,len(cols))
    if any(all(not v for v in row[:-1]) and row[-1] for row in rr): return None
    ans=[Fraction(0)]*len(cols)
    for i,p in enumerate(piv): ans[p]=rr[i][-1]
    return ans


def local_rho(sign):
    """The 2-row, 4-column sector, over Q, with canonical linear relations."""
    pairs=list(combinations(range(4),2))
    # A_I=b_(I^c)e_(a_I), B_I=a_(I^c)e_(b_I),
    # C_ij;k,l=a_k b_l e_(a_i b_j + sign a_j b_i).
    terms=[("A",ij) for ij in pairs]+[("B",ij) for ij in pairs]
    for ij in pairs:
        k,l=[v for v in range(4) if v not in ij]
        terms.extend([("C",ij,k,l),("C",ij,l,k)])
    ti={tm:i for i,tm in enumerate(terms)}
    linear=[]; labels=[]
    for i,j in pairs:
        for k in range(4):
            if k in (i,j): continue
            l=next(v for v in range(4) if v not in (i,j,k))
            # b_l times a_k h_ij - b_j(a_i a_k) - sign*b_i(a_j a_k)
            v=[0]*24
            v[ti[("C",(i,j),k,l)]]=1
            v[ti[("A",tuple(sorted((i,k))))]]-=1
            v[ti[("A",tuple(sorted((j,k))))]]-=sign
            linear.append(v); labels.append(f"b{l+1} L^a_{{{i+1}{j+1};{k+1}}}")
            # a_l times b_k h_ij - a_i(b_j b_k) - sign*a_j(b_i b_k)
            v=[0]*24
            v[ti[("C",(i,j),l,k)]]=1
            v[ti[("B",tuple(sorted((j,k))))]]-=1
            v[ti[("B",tuple(sorted((i,k))))]]-=sign
            linear.append(v); labels.append(f"a{l+1} L^b_{{{i+1}{j+1};{k+1}}}")
    rho=[0]*24; rho[ti[("A",(0,1))]]=1; rho[ti[("B",(2,3))]]=-1
    lam=[int(tm[0]=="A") for tm in terms]
    if sign==-1:
        assert all(sum(a*b for a,b in zip(lam,col))==0 for col in linear)
        assert sum(a*b for a,b in zip(lam,rho))==1
        assert solve_columns(linear,rho) is None
    solution=solve_columns(linear,rho)
    six_term=None
    if sign==1:
        assert solution is not None
        idx={label:i for i,label in enumerate(labels)}
        six_term=[(-1,"b4 L^a_{23;1}"),(1,"a1 L^b_{23;4}"),(-1,"b4 L^a_{13;2}"),(1,"a2 L^b_{13;4}"),(1,"b4 L^a_{12;3}"),(-1,"a3 L^b_{12;4}")]
        out=[sum(c*linear[idx[label]][i] for c,label in six_term) for i in range(24)]
        assert out==[2*v for v in rho]
    return {"sign":"det" if sign==1 else "per","F1_dimension":24,"linear_multiple_rank":rank_cols(linear,24),"rho_in_linear_span":solution is not None,"rho_linear_decomposition":None if solution is None else [{"coefficient":str(c),"relation":label} for c,label in zip(solution,labels) if c],"twice_rho_six_term_identity":six_term,"per_lambda_values":[int(x) for x in lam],"lambda_rho":sum(a*b for a,b in zip(lam,rho))}


def hessian_identity(n,sign):
    p=perm_poly(n,sign); N=n*n; es=[var(N,i) for i in range(N)]
    def at_identity(q):
        return sum(c for e,c in q.items() if all(not z or i//n==i%n for i,z in enumerate(e)))
    h=[[at_identity(derivative(p,add_exp(es[i],es[j]))) for j in range(N)] for i in range(N)]
    assert len(rref(h)[1])==N
    for i in range(N):
        for j in range(N):
            a,b=divmod(i,n); c,d=divmod(j,n)
            expected=0
            if a==b and c==d and a!=c: expected=1
            elif a!=b and c==b and d==a: expected=-1 if sign==1 else 1
            assert h[i][j]==expected
    return {"n":n,"sign":"det" if sign==1 else "per","rank":N,"eigenvalues":{"n-1":1,"-1_diagonal":n-1,"+1_offdiagonal":n*(n-1)//2,"-1_offdiagonal":n*(n-1)//2}}


def main():
    records=[]
    for n in (2,3,4):
        for sign in (1,-1):
            rec=syzygy_data(n,sign)
            rec["catalecticants"]=catalecticants(n,sign)
            rec["apolar_length"]=sum(rec["catalecticants"])
            assert rec["apolar_length"]==comb(2*n,n)
            records.append(rec)
            print(n,rec["sign"],rec["beta_2_3"],rec["beta_2_4"],rec["beta_3_4"],flush=True)
    path=Path(__file__).with_name("targets_results.json")
    local=[local_rho(s) for s in (1,-1)]
    assert [v["linear_multiple_rank"] for v in local]==[18,17]
    hs=[hessian_identity(n,s) for n in (2,3,4) for s in (1,-1)]
    controls=[]
    for n in (4,6,8,10,20):
        m=n//2; l=n-m; beta=comb(m+1,2)**2*comb(l+1,2)**2
        controls.append({"n":n,"block_det_product_beta24":beta,"per_beta24":2*comb(n,2)*comb(n,4),"block_per3_monomial_beta24":36*(n-3)+comb(n-3,2)})
    path.write_text(json.dumps({"method":"Rational row reduction in row/column multigraded blocks","records":records,"local_rho":local,"hessians_at_identity":hs,"control_formulas":controls},indent=2))


if __name__=="__main__": main()
