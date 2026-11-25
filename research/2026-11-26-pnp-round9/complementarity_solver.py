"""Constructive critical-deficiency-one normalization and restricted solver.

The solver is complete when zero-field strongly connected components are
symmetric; arbitrary components activated by a nonzero downstream field are
also supported. Other residuals return UNKNOWN, never UNSAT.
"""
from dataclasses import dataclass
from typing import Sequence

from rank_core import (Clause,Candidate,coordinates,independent_transversal,
                       parity,preprocess,rank,solve_linear)
from complementarity_scc import complementary,solve as solve_complementarity

@dataclass(frozen=True)
class ComplementarityNormalForm:
    clauses: tuple[Clause,...]
    dimension: int
    matrix: tuple[int,...]
    constant_vector: int
    selected_basis: tuple[int,...]
    selected_literals: tuple[int,...]

    def original_point(self,w:int) -> int:
        t=self.dimension+1
        if w<0 or w>>t or not parity(w&self.constant_vector):
            raise ValueError('functional must take value one on the constant vector')
        x=solve_linear(((p,(w>>i)&1) for i,p in enumerate(self.selected_basis)),t)
        assert x>>self.dimension==1
        return x&((1<<self.dimension)-1)

    def lift(self,w:int) -> int:
        if not complementary(self.matrix,w):
            raise ValueError('functional is not complementary')
        z=self.original_point(w)
        assert all(c.satisfied(z) for c in self.clauses)
        return z

    def encode(self,z:int) -> int:
        if z<0 or z>>self.dimension:raise ValueError('point outside core cube')
        x=z|(1<<self.dimension)
        return sum(parity(p&x)<<i for i,p in enumerate(self.selected_basis))

def normalize_critical(clauses:Sequence[Clause],dimension:int,*,verify=True):
    """Return (normal_form,None), or (None,immediate_satisfying_point).

    The caller supplies a minimal maximum-deficient core of deficiency one.
    Its promise is checked in polynomial time by default.
    """
    clauses=tuple(clauses);t=len(clauses);r=dimension
    if t!=r+1 or rank(a for c in clauses for a in c.rows)!=r:
        raise ValueError('core must have t=r+1 and full normal rank r')
    if verify:
        reduction=preprocess(clauses,r)
        if reduction.deficiency!=1 or len(reduction.core_indices)!=t:
            raise ValueError('not a minimal maximum-deficiency-one core')
    augmented=tuple(tuple(a|((1^c)<<r) for a,c in zip(cl.rows,cl.constants))
                    for cl in clauses)
    arank=rank(a for pair in augmented for a in pair)
    if arank==r:
        x=solve_linear([(a,0) for pair in augmented for a in pair]+[(1<<r,1)],r+1)
        z=x&((1<<r)-1)
        assert all(cl.satisfied(z) for cl in clauses)
        return None,z
    if arank!=t:raise AssertionError('unexpected augmented rank')
    candidates=[Candidate(i,a,a,0,1<<j) for i,pair in enumerate(augmented)
                for j,a in enumerate(pair) if a]
    transversal=independent_transversal(candidates)
    if len(transversal)!=t:raise AssertionError('critical-core Hall invariant failed')
    selected={c.group:c for c in transversal}
    basis=tuple(selected[i].vector for i in range(t))
    literals=tuple(selected[i].combination.bit_length()-1 for i in range(t))
    # The alternative columns V_i become rows of A=V^T.
    A=tuple(coordinates(augmented[i][1-literals[i]],basis) for i in range(t))
    e=coordinates(1<<r,basis)
    return ComplementarityNormalForm(clauses,r,A,e,basis,literals),None

def solve_critical(clauses:Sequence[Clause],dimension:int,*,verify=True):
    normal,point=normalize_critical(clauses,dimension,verify=verify)
    if normal is None:
        return {'status':'SAT','witness':point,'reason':'all literal equations consistent'}
    answer=solve_complementarity(normal.matrix,normal.constant_vector)
    result={'status':answer['status'],'normalized_matrix':list(normal.matrix),
            'normalized_constant':normal.constant_vector}
    if answer['status']=='SAT':
        result['witness']=normal.lift(answer['witness'])
        result['complementary_witness']=answer['witness']
    elif answer['status']=='UNKNOWN':result['reason']=answer['reason']
    else:result['reason']='exact supported-SCC solution-span criterion'
    return result

def solve_affine_clauses(clauses:Sequence[Clause],dimension:int):
    """Include canonical-core preprocessing and original-variable recovery."""
    reduction=preprocess(clauses,dimension)
    if reduction.deficiency==0:
        return {'status':'SAT','witness':reduction.extend(0),'deficiency':0,
                'reason':'rank-Hall representative section'}
    if reduction.deficiency!=1:
        return {'status':'UNKNOWN','deficiency':reduction.deficiency,
                'reason':'maximum deficiency exceeds one'}
    result=solve_critical(reduction.core_clauses,reduction.core_dimension,verify=False)
    result['deficiency']=1;result['core_size']=len(reduction.core_indices)
    if result['status']=='SAT':
        result['core_witness']=result['witness']
        result['witness']=reduction.extend(result['core_witness'])
    return result
