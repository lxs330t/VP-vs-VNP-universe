"""Finite checks of graph incidence weights and matching boundary labels.

Every party is a whole edge with dimension n^2. This script deliberately
enumerates all incidence basis labels and all allowed edge cuts, rather than
treating incidences as newly allowed parties.
"""
from itertools import product, combinations
from pathlib import Path
import json

def check_graph(edges,n):
    vertices=sorted(set(v for e in edges for v in e))
    incidences=[(v,e) for e,ends in enumerate(edges) for v in ends]
    at={v:[i for i,(w,e) in enumerate(incidences) if w==v] for v in vertices}
    def weight(labels):
        answer=[]
        for v in vertices:
            anchor=at[v][-1]
            for i in at[v][:-1]:
                for a in range(n):
                    answer.append(int(labels.get(i)==a)-int(labels.get(anchor)==a))
        return tuple(answer)
    zero=(0,)*(sum(len(at[v])-1 for v in vertices)*n)
    count_zero=0
    for values in product(range(n),repeat=len(incidences)):
        labels=dict(enumerate(values))
        consistent=all(len({labels[i] for i in at[v]})==1 for v in vertices)
        is_zero=weight(labels)==zero
        assert consistent==is_zero
        count_zero+=int(is_zero)
    assert count_zero==n**len(vertices)
    k=len(edges)
    cases=[]
    for size in range(k+1):
        if not k<=3*size<=2*k:
            continue
        for selected in combinations(range(k),size):
            S=set(selected)
            left=[i for i,(v,e) in enumerate(incidences) if e in S]
            right=[i for i in range(len(incidences)) if i not in left]
            p={weight(dict(zip(left,a))) for a in product(range(n),repeat=len(left))}
            q={weight(dict(zip(right,a))) for a in product(range(n),repeat=len(right))}
            paired=p.intersection({tuple(-x for x in w) for w in q})
            boundary=[v for v in vertices if any(incidences[i][1] in S for i in at[v])
                      and any(incidences[i][1] not in S for i in at[v])]
            assert len(paired)==n**len(boundary)
            cases.append(dict(cut=list(selected),boundary=len(boundary),paired_weights=len(paired)))
    return dict(edges=edges,n=n,zero_weight_basis_count=count_zero,cuts=cases)

cases=[check_graph([(0,1),(1,2),(2,3),(3,0)],2),
       check_graph([(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)],2)]
# A separate combinatorial verification of the no-common-quadric parity test.
parity=[]
for k in range(4,13):
    cuts=[sum(1<<i for i in S) for j in range(k+1) if k<=3*j<=2*k
          for S in combinations(range(k),j)]
    surviving=[A for A in range(1<<k) if A.bit_count()%2==0
               and all((A&S).bit_count()%2==1 for S in cuts)]
    assert not surviving
    parity.append(dict(k=k,surviving_components=len(surviving)))
out=dict(all_checks_passed=True,graphs=cases,quadratic_parity=parity)
path=Path(__file__).with_name('graph_weight_checks.json')
path.write_text(json.dumps(out,indent=2))
print(json.dumps(dict(all_checks_passed=True,graphs=len(cases),
                      cuts=sum(len(x['cuts']) for x in cases),
                      parity_cases=len(parity))))
