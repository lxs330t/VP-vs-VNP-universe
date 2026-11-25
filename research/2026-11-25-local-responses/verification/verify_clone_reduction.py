from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out


def falling_poly(d):
    ans = [1]
    for j in range(d):
        ans = mul(ans, [-j,1])
    return ans


def evaluate(poly, q):
    ans=0
    for x in reversed(poly):
        ans=ans*q+x
    return ans


def tiny_clone_enumeration():
    # H is a two-edge star, with two labels at each of its three vertices.
    W = [((2,3),(5,7)), ((11,13),(17,19))]
    expected = sum(W[0][a][b]*W[1][a][c] for a,b,c in product(range(2),repeat=3))
    # Incidence-label formula over the base graph; coefficient q^3 is -expected.
    F = [0]*5
    for a1,b,a2,c in product(range(2),repeat=4):
        poly=mul(falling_poly(2) if a1==a2 else [0,0,1],[0,0,1])
        weight=W[0][a1][b]*W[1][a2][c]
        for j,x in enumerate(poly): F[j] += weight*x
    assert F[3] == -expected
    for q in range(5):
        edges=[]
        for col in range(2):
            for a,b in product(range(2),repeat=2):
                for i,j in product(range(q),repeat=2):
                    edges.append(((a,i),(col,b,j),col,W[col][a][b]))
        # Explicit graph matching enumeration, including the full color sieve.
        sums = defaultdict(int)
        colorful = 0
        for x,y in combinations(edges,2):
            if x[0]==y[0] or x[1]==y[1]: continue
            cols = (1<<x[2]) | (1<<y[2])
            w=x[3]*y[3]
            for S in range(4):
                if cols & ~S == 0: sums[S]+=w
            if cols==3: colorful+=w
        sieved=sum(((-1)**(2-S.bit_count()))*sums[S] for S in range(4))
        assert sieved == colorful == evaluate(F,q)
    return F,expected


def triangle_incidence(m):
    pairs=list((a,b) for a in range(m) for b in range(m) if a!=b)
    edge_types=[(0,1),(0,2),(1,2)]
    weights={(0,1):2,(0,2):3,(1,2):5}
    # Two incidences choose independent endpoint-pair labels at each right node.
    # Degree=2 at all six pattern nodes, so a agreeing pattern nodes contribute
    # q^(12-a)*(q-1)^a, making the q^6 coefficient especially transparent.
    equal_weight=Counter()
    for assignment in product(pairs,repeat=6):
        orig=[[],[],[]]
        agreeing=0
        w=1
        for e,(i,j) in enumerate(edge_types):
            leftpair,rightpair=assignment[2*e:2*e+2]
            orig[i].append(leftpair[0])
            orig[j].append(rightpair[1])
            agreeing += leftpair==rightpair
            w *= weights.get(tuple(sorted(leftpair)),7)
        agreeing += sum(x[0]==x[1] for x in orig)
        equal_weight[agreeing] += w
    F=[0]*13
    for a,w in equal_weight.items():
        for j in range(a+1):
            F[12-a+j]+=w*comb(a,j)*((-1)**(a-j))
    expected=0
    for S in combinations(range(m),3):
        expected += weights.get(tuple(sorted((S[0],S[1]))),7)*weights.get(tuple(sorted((S[0],S[2]))),7)*weights.get(tuple(sorted((S[1],S[2]))),7)
    assert all(x==0 for x in F[:6])
    assert F[6]==6*expected
    return F,expected,equal_weight


if __name__=='__main__':
    F,Z=tiny_clone_enumeration()
    print('two-edge star: explicit cloned-graph matchings q=0..4 and inclusion-exclusion verified')
    print('F(q) coefficient array:',F,'; Hom=',Z,'; [q^3]F=',F[3])
    for m in (2,3):
        F,C,counts=triangle_incidence(m)
        print('K3 incidence, m=',m,': base incidence assignments=',(m*(m-1))**6)
        print('F(q) coefficient array:',F,'; Cl=',C,'; [q^6]F=',F[6])
    print('PASS: all checks exact over integers; no floating point used.')
