#!/usr/bin/env python3
"""Exact tree-Hankel upper witnesses for proved minimum-state-rank formulas.

The general lower bounds are in agents/target4_state_rank.md. These finite
calculations use exact Fraction Gaussian elimination from audit4's helpers.
"""
from collections import defaultdict
from pathlib import Path
import json

from audit4_tree_hankel import hankel, multiply

def leaves(tree):
    if isinstance(tree,str):
        return (tree,)
    return leaves(tree[0])+leaves(tree[1])

def abelianize(f):
    out=defaultdict(int)
    for tree,c in f.items():
        out[tuple(sorted(leaves(tree)))]+=c
    return {m:c for m,c in out.items() if c}

def fermat_cubic(N):
    f=defaultdict(int)
    for j in range(0,N,2):
        x=f'x{j}'
        if j+1 == N:
            f[((x,x),x)]+=1
        else:
            y=f'x{j+1}'
            q={(x,x):1,(x,y):-1,(y,y):1}
            for tree,c in multiply(q,{x:1,y:1}).items():
                f[tree]+=c
    expected={(f'x{j}',)*3:1 for j in range(N)}
    assert abelianize(f)==expected
    checked=hankel(dict(f))
    grades={1:N,2:(N+1)//2,3:1}
    assert checked['grade_ranks']==grades
    assert checked['rank']==N+(N+1)//2+1
    return dict(N=N,formula=N+(N+1)//2+1,**checked)

def fermat_quartic(N):
    f={((f'x{j}',f'x{j}'),(f'x{j}',f'x{j}')):1 for j in range(N)}
    assert abelianize(f)=={(f'x{j}',)*4:1 for j in range(N)}
    checked=hankel(f)
    assert checked['grade_ranks']=={1:N,2:N,4:1}
    assert checked['rank']==2*N+1
    return dict(N=N,formula=2*N+1,**checked)

def dyadic_quad(N,h):
    f={(f'x{j}',f'x{j}'):1 for j in range(N)}
    for _ in range(h):
        f=multiply(f,f)
    checked=hankel(f)
    grades={1:N}
    grades.update({2**(j+1):1 for j in range(h+1)})
    assert checked['grade_ranks']==grades
    assert checked['rank']==N+h+1
    # Every abelianized monomial has even exponents; coefficient sum is N^(2^h).
    assert sum(abelianize(f).values())==N**(2**h)
    return dict(N=N,h=h,degree=2**(h+1),formula=N+h+1,**checked)

def main():
    results={
        'status':'PASS',
        'fermat_cubics':[fermat_cubic(N) for N in range(1,9)],
        'fermat_quartics':[fermat_quartic(N) for N in range(1,9)],
        'dyadic_quadratic_powers':[dyadic_quad(N,h) for N in range(1,5) for h in range(3)]
                                  +[dyadic_quad(2,3)],
    }
    out=Path(__file__).resolve().parents[1]/'results'/'target4_state_rank.json'
    out.write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps({'status':'PASS','output':str(out),'cases':29}))

if __name__=='__main__':
    main()
