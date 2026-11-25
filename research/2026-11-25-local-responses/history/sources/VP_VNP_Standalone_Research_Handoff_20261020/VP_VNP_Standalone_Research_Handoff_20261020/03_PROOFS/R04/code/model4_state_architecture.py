#!/usr/bin/env python3
"""Exact rational gauge and state-flow checks; standard library only."""
from fractions import Fraction
from pathlib import Path
import json

from model4_profile import add, scale, mul, power, var


def inverse(M):
    n=len(M)
    A=[[Fraction(z) for z in row]+[Fraction(i==j) for j in range(n)]
       for i,row in enumerate(M)]
    for j in range(n):
        p=next(i for i in range(j,n) if A[i][j])
        A[j],A[p]=A[p],A[j]
        z=A[j][j]
        A[j]=[a/z for a in A[j]]
        for i in range(n):
            if i!=j and A[i][j]:
                z=A[i][j]
                A[i]=[a-z*b for a,b in zip(A[i],A[j])]
    return [row[n:] for row in A]


def matmul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)]
            for row in A]


def evaluate(widths,A,B,N):
    U={1:[add(*(scale(var(N,j),z) for j,z in enumerate(row))) for row in A]}
    for e in range(2,max(widths)+1):
        U[e]=[]
        for k in range(widths[e]):
            terms=[]
            for a in range(1,e):
                b=e-a
                for i in range(widths[a]):
                    for j in range(widths[b]):
                        z=B[e,a,b,k,i,j]
                        if z:
                            terms.append(scale(mul(U[a][i],U[b][j]),z))
            U[e].append(add(*terms))
    return U


def gauge_transform(widths,A,B,g):
    inv={e:inverse(M) for e,M in g.items()}
    newA=matmul(g[1],A)
    newB={}
    for e in range(2,max(widths)+1):
        for a in range(1,e):
            b=e-a
            for k in range(widths[e]):
                for i in range(widths[a]):
                    for j in range(widths[b]):
                        newB[e,a,b,k,i,j]=sum(
                            g[e][k][l]*B[e,a,b,l,u,v]*inv[a][u][i]*inv[b][v][j]
                            for l in range(widths[e])
                            for u in range(widths[a])
                            for v in range(widths[b]))
    return newA,newB


def gauge_check():
    widths={1:2,2:2,3:1,4:1}
    N=3
    A=[[1,2,-1],[2,-1,1]]
    B={}
    counter=0
    for e in range(2,5):
        for a in range(1,e):
            b=e-a
            for k in range(widths[e]):
                for i in range(widths[a]):
                    for j in range(widths[b]):
                        B[e,a,b,k,i,j]=(counter%5)-2
                        counter+=1
    U=evaluate(widths,A,B,N)
    assert U[4][0]
    gauges={1:[[1,1],[0,1]],2:[[0,1],[1,1]],3:[[2]],4:[[1]]}
    newA,newB=gauge_transform(widths,A,B,gauges)
    Unew=evaluate(widths,newA,newB,N)
    for e in widths:
        for k in range(widths[e]):
            want=add(*(scale(U[e][j],gauges[e][k][j]) for j in range(widths[e])))
            assert Unew[e][k]==want,(e,k)
    assert Unew[4][0]==U[4][0]
    gauges[4]=[[3]]
    covA,covB=gauge_transform(widths,A,B,gauges)
    Ucov=evaluate(widths,covA,covB,N)
    assert Ucov[4][0]==scale(U[4][0],3)
    return {'N':N,'widths':widths,'total_width':sum(widths.values()),
            'A_parameters':len(A)*len(A[0]),'B_parameters':len(B),
            'target_monomials':len(U[4][0]),
            'all_intermediate_gauge_identities':True,
            'fixed_terminal_output_equal':True,
            'terminal_scalar_covariance':3,
            'arithmetic':'exact Fractions'}


def symbolic_balance_check():
    # Parameter order: a, b211, b312, b321, b413, b422, b431.
    params=[var(7,i) for i in range(7)]
    a,b211,b312,b321,b413,b422,b431=params
    u1=a
    u2=mul(b211,mul(u1,u1))
    u3=add(mul(b312,mul(u1,u2)),mul(b321,mul(u2,u1)))
    coeff=add(mul(b413,mul(u1,u3)),mul(b422,mul(u2,u2)),
              mul(b431,mul(u3,u1)))
    blocks=[None,(2,1,1),(3,1,2),(3,2,1),(4,1,3),(4,2,2),(4,3,1)]
    assert len(coeff)==5
    checks=[]
    for D in range(1,7):
        pp=power(coeff,D)
        for exponents in pp:
            assert exponents[0]==4*D
            assert sum(exponents[1:])==3*D
            balance=[exponents[0],0,0,0]
            for index,(e,c1,c2) in enumerate(blocks[1:],start=1):
                z=exponents[index]
                balance[e-1]+=z
                balance[c1-1]-=z
                balance[c2-1]-=z
            assert balance==[0,0,0,D],balance
        checks.append({'D':D,'monomials':len(pp),'bidegree':[4*D,3*D],
                       'state_balances':[0,0,0,D]})
    return {'parameter_order':['a','b211','b312','b321','b413','b422','b431'],
            'coefficient_terms':[{'exponents':ex,'coefficient':c} for ex,c in coeff.items()],
            'balanced_source_independent_monomials':5,
            'actual_degree_one_pullback_rank':1,
            'distinct_tree_shapes_after_order_merging':2,
            'copy_checks':checks}


def main():
    result={'status':'PASS','gauge':gauge_check(),
            'bidegree_and_balance':symbolic_balance_check()}
    dest=Path(__file__).resolve().parents[1]/'results'/'model4_state_architecture.json'
    dest.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'PASS','output':str(dest),
                      'gauge_parameters':result['gauge']['A_parameters']+result['gauge']['B_parameters'],
                      'copy_checks':len(result['bidegree_and_balance']['copy_checks'])}))


if __name__=='__main__':
    main()
