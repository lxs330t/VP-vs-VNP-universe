from dataclasses import dataclass
from functools import lru_cache
from itertools import product
from collections import defaultdict
import json
import sympy as sp

@dataclass(eq=False)
class Node:
    name: str
    op: str
    support: frozenset
    poly: dict
    children: tuple=()
    scalar: int|None=None
    coord: tuple|None=None

def add_poly(p,q):
    r=dict(p)
    for m,c in q.items():r[m]=r.get(m,0)+c
    return {m:c for m,c in r.items() if c}
def mul_poly(p,q):
    r=defaultdict(int)
    for m,c in p.items():
        for t,d in q.items():
            assert not ({x[0] for x in m}&{x[0] for x in t})
            r[tuple(sorted(m+t))]+=c*d
    return {m:c for m,c in r.items() if c}
def const(c,name='c'):
    return Node(name,'c',frozenset(),{():c} if c else {},scalar=c)
def var(e,a,b,name=None):
    x=(e,a,b)
    return Node(name or f'X{e}_{a}_{b}','x',frozenset([e]),{(x,):1},coord=x)
def add(a,b,name='add'):
    assert a.support==b.support
    return Node(name,'+',a.support,add_poly(a.poly,b.poly),(a,b))
def mul(a,b,name='mul'):
    assert not a.support&b.support
    return Node(name,'*',a.support|b.support,mul_poly(a.poly,b.poly),(a,b))
def neg(a):return mul(const(-1),a,'neg')
def sub(a,b,name='sub'):return add(a,neg(b),name)
def sum_nodes(ns,name='sum'):
    ns=list(ns);assert ns
    z=ns[0]
    for x in ns[1:]:z=add(z,x,name)
    return z
def prod_nodes(ns,name='prod'):
    ns=list(ns)
    if not ns:return const(1)
    z=ns[0]
    for x in ns[1:]:z=mul(z,x,name)
    return z

def graph_vertices(graph,S):return set(v for e in S for v in graph[e])
def boundary(graph,S):
    return graph_vertices(graph,S)&graph_vertices(graph,set(graph)-set(S))
def consistent_monomial(graph,m,U=None):
    seen={}
    for e,a,b in m:
        for v,l in zip(graph[e],(a,b)):
            if U is not None and v not in U:continue
            if v in seen and seen[v]!=l:return False
            seen[v]=l
    return True
def restrict_poly(graph,p,alpha):
    return {m:c for m,c in p.items() if all(v not in alpha or alpha[v]==lab for e,a,b in m for v,lab in zip(graph[e],(a,b)))}
def reachable(root):
    out=set()
    def rec(g):
        if g in out:return
        out.add(g)
        for c in g.children:rec(c)
    rec(root)
    return out
def gate_count(root):return sum(g.op in '+*' for g in reachable(root))
def formula_count(root):return int(root.op in '+*')+sum(formula_count(c) for c in root.children)
def all_legal(graph,root):return all(all(consistent_monomial(graph,m) for m in g.poly) for g in reachable(root))
def positive_parse_poly(g):
    if g.op=='c':return {():abs(g.scalar)} if g.scalar else {}
    if g.op=='x':return g.poly
    a,b=g.children
    return add_poly(positive_parse_poly(a),positive_parse_poly(b)) if g.op=='+' else mul_poly(positive_parse_poly(a),positive_parse_poly(b))

def normalize(graph,root,memoize=False):
    cache={};contexts=defaultdict(dict)
    def rec(g,alpha):
        alpha={v:a for v,a in alpha.items() if v in graph_vertices(graph,g.support)}
        assert set(alpha)==boundary(graph,g.support),(g.name,alpha,boundary(graph,g.support))
        key=(g,tuple(sorted(alpha.items())))
        if memoize and key in cache:return cache[key]
        wanted=restrict_poly(graph,g.poly,alpha)
        contexts[g][key[1]]=wanted
        if not g.poly:
            out=Node('zero','c',g.support,{},scalar=0)
        elif g.op=='c':out=const(g.scalar,g.name)
        elif g.op=='x':out=Node(g.name,'x',g.support,wanted,coord=g.coord) if wanted else Node('zero','c',g.support,{},scalar=0)
        elif g.op=='+':out=add(rec(g.children[0],alpha),rec(g.children[1],alpha),g.name)
        else:
            a,b=g.children
            I=graph_vertices(graph,a.support)&graph_vertices(graph,b.support)
            lam={}
            for v in I:
                labels=[]
                for child in (a,b):
                    labs={lab for m in child.poly for e,x,y in m for w,lab in zip(graph[e],(x,y)) if w==v}
                    assert len(labs)==1,(g.name,v,labs)
                    labels.append(next(iter(labs)))
                assert labels[0]==labels[1]
                lam[v]=labels[0]
            if any(v in alpha and alpha[v]!=a for v,a in lam.items()):out=Node('zero','c',g.support,{},scalar=0)
            else:
                extended=alpha|lam
                out=mul(rec(a,extended),rec(b,extended),g.name)
        assert out.poly==wanted,(g.name,alpha)
        if memoize:cache[key]=out
        return out
    out=rec(root,{})
    return out,contexts

def test13():
    graph={0:(0,1),1:(1,2),2:(2,3),3:(3,0)}
    a=[var(0,i,1) for i in (1,2,3)];b=var(1,1,1);c=var(2,1,1);d=var(3,1,1)
    f=mul(sum_nodes(a),b,'f');p2=mul(a[1],b,'p2');p3=mul(a[2],b,'p3')
    ac=mul(f,c);t2=mul(p2,c);t3=mul(p3,c)
    u=sub(sub(ac,t2),t3);o=mul(u,d)
    assert gate_count(o)==13 and all_legal(graph,o)
    oldpos=positive_parse_poly(o)
    oldbad=[m for m in oldpos if not consistent_monomial(graph,m)]
    sharp,_=normalize(graph,o)
    newpos=positive_parse_poly(sharp)
    assert sharp.poly==o.poly
    assert all(consistent_monomial(graph,m) for m in newpos)
    assert formula_count(sharp)<=formula_count(o)
    return {'old_circuit_gates':gate_count(o),'old_formula_gates':formula_count(o),'new_formula_gates':formula_count(sharp),'old_illegal_parse_monomials':len(oldbad),'new_illegal_parse_monomials':0}

def test9():
    graph={0:(0,1),1:(1,2),2:(2,3)}
    x=var(0,1,1);w=var(0,2,1);y1=var(1,1,1);y2=var(1,1,2);z=var(2,1,1)
    g=sub(add(x,w),w,'g')
    f=mul(g,add(y1,y2));t=mul(x,y2);u=sub(f,t);o=mul(u,z)
    assert gate_count(o)==9 and all_legal(graph,o)
    q=mul(add(y1,y2),z)
    bad=[m for m in q.poly if not consistent_monomial(graph,m)]
    assert len(bad)==1
    sharp,_=normalize(graph,o)
    assert sharp.poly==o.poly and all(consistent_monomial(graph,m) for m in positive_parse_poly(sharp))
    return {'gates':9,'all_original_gates_legal':True,'quotient_illegal_monomials':bad,'normalization_correct':True}

def test_contexts(b,n):
    graph={}
    u=[];v=[];s=[];delta=[]
    for i in range(b):
        graph[2*i]=(3*i,3*i+1);graph[2*i+1]=(3*i+1,3*i+2)
        ui=[sum_nodes(var(2*i,x,a) for x in range(n)) for a in range(n)]
        vi=[sum_nodes(var(2*i+1,a,y) for y in range(n)) for a in range(n)]
        u.append(ui);v.append(vi);s.append(sum_nodes(ui));delta.append(sum_nodes(mul(x,y) for x,y in zip(ui,vi)))
    D=[const(1)]
    for i in range(b):D.append(mul(D[-1],delta[i]))
    S=[None]*(b+1);S[b]=const(1)
    for i in range(b-1,-1,-1):S[i]=mul(s[i],S[i+1])
    g=S[0];g.name='g'
    E=g
    for i in range(b):
        pieces=[]
        for a in range(n):
            B=prod_nodes([D[i],sub(s[i],u[i][a]),S[i+1]],f'B_{i}_{a}')
            restricted=sub(E,B,f'F_{i}_{a}')
            pieces.append(mul(restricted,v[i][a]))
        E=sum_nodes(pieces,f'E_{i+1}')
    assert E.poly==D[b].poly
    assert all_legal(graph,E)
    assert all(g.poly for g in reachable(E))
    sharp,contexts=normalize(graph,E,memoize=True)
    effective=[p for p in contexts[g].values() if p]
    assert len(effective)==n**b
    union=set()
    for p in effective:
        assert not (union&set(p));union.update(p)
    assert sharp.poly==E.poly
    pos=positive_parse_poly(sharp)
    assert all(consistent_monomial(graph,m) for m in pos)
    assert set(pos)==set(E.poly)
    return {'components':b,'n':n,'edges':2*b,'original_gates':gate_count(E),'g_contexts':len(effective),'independent_restricted_states':n**b,'cloned_gates':gate_count(sharp),'target_monomials':len(E.poly),'positive_parse_support_correct':True}

def block_test(graph,S,U,n):
    edgevars={e:[(e,a,b) for a in range(n) for b in range(n)] for e in graph}
    rows=[tuple(sorted(t)) for t in product(*(edgevars[e] for e in sorted(S)))]
    C=set(graph)-set(S)
    cols=[tuple(sorted(t)) for t in product(*(edgevars[e] for e in sorted(C)))]
    M=sp.ones(len(rows),len(cols))
    P=sp.Matrix([[int(consistent_monomial(graph,r+c,U)) for c in cols] for r in rows])
    assert M.rank()==1 and P.rank()==n**len(U)
    invalidrows=sum(not consistent_monomial(graph,r,U) for r in rows)
    invalidcols=sum(not consistent_monomial(graph,c,U) for c in cols)
    return {'rows':len(rows),'cols':len(cols),'pins':len(U),'input_rank':1,'projected_rank':int(P.rank()),'invalid_rows':invalidrows,'invalid_cols':invalidcols}

if __name__=='__main__':
    results={
      'formula_13_gate':test13(),
      'quotient_9_gate':test9(),
      'contexts':[test_contexts(3,2),test_contexts(2,3)],
      'block_diagonal':[
        block_test({0:(0,1),1:(1,2),2:(2,3),3:(3,0)},{0,2},{0,1},2),
        block_test({0:(0,1),1:(0,2),2:(0,3)},{0,1},{0},2)
      ],
      'status':'all exact assertions passed; finite checks do not replace general proofs'
    }
    print(json.dumps(results,ensure_ascii=False,indent=2))
