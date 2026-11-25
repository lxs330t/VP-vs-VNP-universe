"""Exact verification of the three-group fixed-node d^3 family.

This checks fixed ordered lifts, not global beta optimality.  All arithmetic
is rational and all coefficients are retained, including illegal labels.
"""
from itertools import permutations, product, combinations
import json
import sympy as sp


def parity(pi):
    return (-1) ** sum(pi[i] > pi[j] for i in range(3) for j in range(i+1,3))


def check(d):
    inds=list(product(range(d),repeat=3))
    V={a:sp.Rational(1+7*a[0]-5*a[1]+3*a[2]+a[0]*a[1],5) for a in inds}
    pis=list(permutations(range(3)))
    q={}
    for pi in pis:
        for a in inds:
            diag=int(a[0]==a[1]==a[2])
            # Source -> singleton -> pair -> sink with the stated B matrices.
            B=sp.Rational(1,2)*int(a[pi[0]]==a[pi[1]]==a[pi[2]])
            B+=3*parity(pi)*V[a]
            path=sp.Rational(1,3)*B
            target=sp.Rational(diag,6)+parity(pi)*V[a]
            assert path==target
            q[pi,a]=path
    for a in inds:
        assert sum(q[pi,a] for pi in pis)==int(a[0]==a[1]==a[2])
    node_ranks={}
    for j in [1,2]:
        for S in combinations(range(3),j):
            comp=tuple(i for i in range(3) if i not in S)
            for a in inds:
                Fs=sum(q[pi,a] for pi in pis if set(pi[:j])==set(S))
                assert Fs==sp.Rational(int(a[0]==a[1]==a[2]),3)
            prefixes=[(p,a) for p in permutations(S) for a in product(range(d),repeat=j)]
            suffixes=[(p,a) for p in permutations(comp) for a in product(range(d),repeat=3-j)]
            M=sp.zeros(len(prefixes),len(suffixes))
            for ii,(pi,a) in enumerate(prefixes):
                for jj,(rho,b) in enumerate(suffixes):
                    labels=[0]*3
                    for i,x in zip(pi,a):labels[i]=x
                    for i,x in zip(rho,b):labels[i]=x
                    M[ii,jj]=q[pi+rho,tuple(labels)]
            rank=M.rank()
            assert rank==d
            node_ranks[''.join(str(i+1) for i in S)]=rank
    # Verify cancellation at the actual middle transitions, before contraction.
    forward=backward=0
    for T in combinations(range(3),2):
        ell=next(i for i in range(3) if i not in T)
        for b in range(d):
            for vals in product(range(d),repeat=2):
                coefficients=0
                label=dict(zip(T,vals))
                for i,j in permutations(T):
                    a=[0]*3;a[i]=label[i];a[j]=label[j];a[ell]=b
                    coefficients+=sp.Rational(1,2)*int(label[i]==label[j]==b)+3*parity((i,j,ell))*V[tuple(a)]
                assert coefficients==int(vals[0]==vals[1]==b)
                forward+=1
    for i in range(3):
        rem=tuple(j for j in range(3) if j!=i)
        for a0 in range(d):
            for vals in product(range(d),repeat=2):
                label=dict(zip(rem,vals));value=0
                for j,ell in permutations(rem):
                    a=[0]*3;a[i]=a0;a[j]=label[j];a[ell]=label[ell]
                    value+=sp.Rational(1,6)*int(a0==label[j]==label[ell])+parity((i,j,ell))*V[tuple(a)]
                assert value==sp.Rational(int(a0==vals[0]==vals[1]),3)
                backward+=1
    return {'d':d,'ordered_block_ranks':node_ranks,'rank_sum_with_endpoints':6*d+2,
            'all_fixed_node_tensors_equal_p_over_3':True,
            'all_noncommutative_path_coefficients_checked':6*d**3,
            'forward_coefficients_checked':forward,'backward_coefficients_checked':backward,
            'global_beta_optimality_claimed':False}


if __name__=='__main__':
    print(json.dumps({'exact_checks':[check(2),check(3)]},ensure_ascii=False,indent=2))
