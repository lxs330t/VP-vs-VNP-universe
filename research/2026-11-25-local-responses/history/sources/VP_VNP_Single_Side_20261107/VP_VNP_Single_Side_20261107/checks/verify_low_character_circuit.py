#!/usr/bin/env python3
"""Exact finite checks for the one-bit Fourier flow circuit counterexample.
No assertion here substitutes for the proof for arbitrary H and n.
"""
from fractions import Fraction
from itertools import product
from collections import defaultdict, Counter
from pathlib import Path
import json, time


def incident_data(edges):
    vertices=sorted({u for e in edges for u in e})
    inc={u:[] for u in vertices}
    for e,(u,v) in enumerate(edges):
        inc[u].append((e,0));inc[v].append((e,1))
    return vertices,inc


def all_flows(edges):
    vertices,inc=incident_data(edges)
    free=sum(len(inc[u])-1 for u in vertices)
    for bits in product(range(2),repeat=free):
        freq=[[0,0] for _ in edges];offset=0
        for u in vertices:
            parity=0
            for e,a in inc[u][:-1]:
                x=bits[offset];offset+=1;freq[e][a]=x;parity^=x
            e,a=inc[u][-1];freq[e][a]=parity
        yield tuple(2*x+y for x,y in freq)


def syndrome(edges, word, subset):
    mask=0
    for e in subset:
        u,v=edges[e];x=word[e]
        if (x>>1)&1:mask^=1<<u
        if x&1:mask^=1<<v
    return mask


def paired_components(edges,word):
    vertices,inc=incident_data(edges)
    adjacency=[[] for _ in edges];pairs=[]
    for u in vertices:
        active=[e for e,a in inc[u] if ((word[e]>>(1-a))&1)]
        assert len(active)%2==0
        for x,y in zip(active[::2],active[1::2]):
            j=len(pairs);pairs.append((x,y,u))
            adjacency[x].append((y,j));adjacency[y].append((x,j))
    assert all(len(z)<=2 for z in adjacency)
    seen=set();orders=[]
    for seed in range(len(edges)):
        if seed in seen:continue
        component=set();stack=[seed]
        while stack:
            x=stack.pop()
            if x in component:continue
            component.add(x);stack.extend(y for y,_ in adjacency[x])
        endpoints=sorted(x for x in component if len(adjacency[x])<2)
        start=endpoints[0] if endpoints else min(component)
        order=[];previous_edge=None;x=start
        while x not in seen:
            seen.add(x);order.append(x)
            choices=sorted((y,j) for y,j in adjacency[x] if j!=previous_edge)
            if not choices:break
            y,j=choices[0];previous_edge=j;x=y
        assert set(order)==component
        orders.append(tuple(order))
    assert len(seen)==len(edges)
    return orders


def word_product_tree(edges,word):
    # A compact true binary product tree; leaves have one edge.
    nodes=[]
    def leaf(e):
        nodes.append((frozenset([e]),None,None));return len(nodes)-1
    def mul(a,b):
        assert nodes[a][0].isdisjoint(nodes[b][0])
        nodes.append((nodes[a][0]|nodes[b][0],a,b));return len(nodes)-1
    roots=[]
    for seq in paired_components(edges,word):
        g=leaf(seq[0])
        for e in seq[1:]:g=mul(g,leaf(e))
        roots.append(g)
    g=roots[0]
    for h in roots[1:]:g=mul(g,h)
    return nodes,g


def verify_all_k33_flows():
    edges=[(u,v) for u in range(3) for v in range(3,6)]
    k=len(edges);full=set(range(k));stats=Counter();maxima=Counter()
    for word in all_flows(edges):
        stats['flows']+=1
        assert syndrome(edges,word,full)==0
        nodes,root=word_product_tree(edges,word)
        for a,(A,_,_) in enumerate(nodes):
            wa=syndrome(edges,word,A).bit_count();maxima['forward_weight']=max(maxima['forward_weight'],wa)
            assert wa<=2;stats['forward_nodes']+=1
            for B,_,_ in nodes:
                if B<=A:
                    w=syndrome(edges,word,A-B).bit_count()
                    maxima['nested_difference_weight']=max(maxima['nested_difference_weight'],w)
                    assert w<=4;stats['nested_differences']+=1
            for e in A:
                w=syndrome(edges,word,A-{e}).bit_count()
                maxima['single_edge_deletion_weight']=max(maxima['single_edge_deletion_weight'],w)
                assert w<=4;stats['single_edge_deletions']+=1
                for replacement in range(4):
                    other=list(word);other[e]=replacement
                    w=syndrome(edges,other,A).bit_count()
                    maxima['single_edge_replacement_weight']=max(maxima['single_edge_replacement_weight'],w)
                    assert w<=4;stats['single_edge_replacements']+=1
        stack=[root]
        while stack:
            g=stack.pop();A,a,b=nodes[g]
            if 3*len(A)<=2*k:
                assert 3*len(A)>=k
                w=syndrome(edges,word,full-A).bit_count()
                maxima['frontier_context_weight']=max(maxima['frontier_context_weight'],w)
                assert w<=2;stats['frontier_stops']+=1
            else:
                assert a is not None
                stack.append(a if len(nodes[a][0])>=len(nodes[b][0]) else b)
    assert stats['flows']==4096
    return {'graph':'K_3,3','vertices':6,'edges':9,'statistics':dict(stats),'maxima':dict(maxima),'all_passed':True}


class ExactDAG:
    def __init__(self,edges):
        self.edges=edges;self.k=len(edges);self.blank=(-1,)*self.k
        self.nodes=[];self.inputs={}
        for e in range(self.k):
            for a,b in product(range(2),repeat=2):
                p={}
                for s,t in product(range(2),repeat=2):
                    key=list(self.blank);key[e]=2*s+t
                    p[tuple(key)]=Fraction((-1)**(s*a+t*b),4)
                self.inputs[(e,a,b)]=self.add_node('input',(),frozenset([e]),p,{'e':e,'a':a,'b':b})
    def add_node(self,op,args,typ,p,meta=None):
        self.nodes.append({'op':op,'args':args,'type':typ,'p':p,'meta':meta})
        return len(self.nodes)-1
    def c(self,x):
        return self.add_node('const',(),frozenset(),{self.blank:Fraction(x)})
    def add_poly(self,p,q):
        z=p.copy()
        for a,c in q.items():
            z[a]=z.get(a,Fraction(0))+c
            if z[a]==0:del z[a]
        return z
    def mul_poly(self,p,q):
        z={}
        for a,c in p.items():
            for b,d in q.items():
                assert all(x<0 or y<0 for x,y in zip(a,b))
                key=tuple(max(x,y) for x,y in zip(a,b))
                z[key]=z.get(key,Fraction(0))+c*d
                if z[key]==0:del z[key]
        return z
    def add(self,a,b):
        A=self.nodes[a];B=self.nodes[b];assert A['type']==B['type']
        return self.add_node('add',(a,b),A['type'],self.add_poly(A['p'],B['p']))
    def mul(self,a,b):
        A=self.nodes[a];B=self.nodes[b];assert A['type'].isdisjoint(B['type'])
        return self.add_node('mul',(a,b),A['type']|B['type'],self.mul_poly(A['p'],B['p']))
    def balanced_sum(self,gs):
        gs=list(gs)
        while len(gs)>1:
            gs=[self.add(gs[i],gs[i+1]) if i+1<len(gs) else gs[i] for i in range(0,len(gs),2)]
        return gs[0]
    def fourier_leaf(self,e,w):
        s,t=w>>1,w&1;terms=[]
        for a,b in product(range(2),repeat=2):
            terms.append(self.mul(self.c((-1)**(s*a+t*b)),self.inputs[(e,a,b)]))
        g=self.balanced_sum(terms)
        key=list(self.blank);key[e]=w
        assert self.nodes[g]['p']=={tuple(key):Fraction(1)}
        return g
    def build(self):
        roots=[]
        for word in all_flows(self.edges):
            leaves={e:self.fourier_leaf(e,w) for e,w in enumerate(word)}
            components=[]
            for seq in paired_components(self.edges,word):
                g=leaves[seq[0]]
                for e in seq[1:]:g=self.mul(g,leaves[e])
                components.append(g)
            g=components[0]
            for h in components[1:]:g=self.mul(g,h)
            roots.append(g)
        summed=self.balanced_sum(roots)
        v=len(incident_data(self.edges)[0])
        self.output=self.mul(self.c(Fraction(2)**(v-2*self.k)),summed)
    def weight(self,key):
        subset=[e for e,x in enumerate(key) if x>=0]
        return syndrome(self.edges,key,subset).bit_count()
    def max_weight(self,p):return max((self.weight(a) for a in p),default=0)
    def check_type(self,p,typ):
        assert all(frozenset(i for i,x in enumerate(a) if x>=0)==typ for a in p)
    def all_pair_reverse(self):
        counts=Counter();maxima=Counter();by_port=Counter()
        one={self.blank:Fraction(1)}
        for u in range(len(self.nodes)):
            response={u:one}
            for g in range(u,-1,-1):
                q=response.get(g)
                if not q:continue
                G=self.nodes[g]
                self.check_type(q,self.nodes[u]['type']-G['type'])
                w=self.max_weight(q)
                assert w<=4,(u,g,w,G['op'])
                maxima['all_pairs']=max(maxima['all_pairs'],w)
                maxima[G['op']+'_port']=max(maxima[G['op']+'_port'],w)
                counts['nonzero_pairs']+=1;by_port[G['op']]+=1
                if G['op'] not in ('add','mul'):continue
                a,b=G['args']
                if G['op']=='add': qa=qb=q
                else:
                    qa=self.mul_poly(q,self.nodes[b]['p']);qb=self.mul_poly(q,self.nodes[a]['p'])
                response[a]=self.add_poly(response.get(a,{}),qa)
                response[b]=self.add_poly(response.get(b,{}),qb)
        return {'statistics':dict(counts),'by_port_type':dict(by_port),'maxima':dict(maxima)}
    def true_frontier(self):
        response={self.output:{self.blank:Fraction(1)}};stops=[]
        for g in range(self.output,-1,-1):
            h=response.get(g)
            if not h:continue
            G=self.nodes[g];deg=len(G['type'])
            if 3*deg<=2*self.k:
                assert 3*deg>=self.k
                stops.append((g,h));continue
            a,b=G['args']
            if G['op']=='add':
                response[a]=self.add_poly(response.get(a,{}),h)
                response[b]=self.add_poly(response.get(b,{}),h)
            else:
                assert G['op']=='mul'
                if len(self.nodes[a]['type'])<len(self.nodes[b]['type']):a,b=b,a
                z=self.mul_poly(h,self.nodes[b]['p'])
                response[a]=self.add_poly(response.get(a,{}),z)
        reconstructed={};maximum=0
        for g,h in stops:
            self.check_type(h,frozenset(range(self.k))-self.nodes[g]['type'])
            maximum=max(maximum,self.max_weight(h));assert maximum<=2
            reconstructed=self.add_poly(reconstructed,self.mul_poly(self.nodes[g]['p'],h))
        assert reconstructed==self.nodes[self.output]['p']
        return {'stop_count':len(stops),'max_multiplier_character_weight':maximum,'exact_reconstruction':True}
    def verify_output_all_X_coefficients(self):
        P=self.nodes[self.output]['p'];vertices,inc=incident_data(self.edges)
        legal=illegal=0
        for assignment in product(range(4),repeat=self.k):
            value=Fraction(0)
            for frequency,c in P.items():
                parity=sum(((f>>1)*(a>>1)+(f&1)*(a&1)) for f,a in zip(frequency,assignment))%2
                value+=c*((-1)**parity)
            consistent=all(len({(assignment[e]>>(1-a))&1 for e,a in inc[u]})==1 for u in vertices)
            assert value==int(consistent),(assignment,value,consistent)
            if consistent:legal+=1
            else:illegal+=1
        return {'legal_coefficients_checked':legal,'illegal_coefficients_checked':illegal,'all_exact':True}


def verify_dag(name,edges):
    D=ExactDAG(edges);D.build()
    maximum=0
    for G in D.nodes:
        D.check_type(G['p'],G['type']);maximum=max(maximum,D.max_weight(G['p']))
    assert maximum<=2
    return {'graph':name,'n':2,'edges':len(edges),'vertices':len(incident_data(edges)[0]),'nodes':len(D.nodes),
            'forward_max_character_weight':maximum,'output':D.verify_output_all_X_coefficients(),
            'all_original_gate_pair_responses':D.all_pair_reverse(),'actual_frontier':D.true_frontier(),
            'all_passed':True}


if __name__=='__main__':
    started=time.time()
    result={'field':'exact rational arithmetic','scope':'Finite verification of construction and all source categories; the arbitrary-graph theorem is proved separately.',
            'k33_all_binary_flows':verify_all_k33_flows(),
            'actual_DAGs':[verify_dag('C4',[(0,1),(1,2),(2,3),(3,0)]),verify_dag('P4_edges',[(0,1),(1,2),(2,3),(3,4)])]}
    result['elapsed_seconds']=round(time.time()-started,3)
    out=Path(__file__).with_name('verify_low_character_circuit_results.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
