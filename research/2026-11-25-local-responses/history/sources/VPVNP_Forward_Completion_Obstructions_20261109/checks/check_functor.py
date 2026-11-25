"""Exact rational checks for the four-group projection/degeneration family.
Run: python3 check_functor.py
Uses SymPy; no floating-point conclusions.
"""
from itertools import product, combinations
import json
import sympy as sp


def tup_basis(dims):
    return list(product(*[range(d) for d in dims]))


def flatten(v, dims, S):
    S = tuple(sorted(S))
    C = tuple(i for i in range(len(dims)) if i not in S)
    rows, cols = tup_basis([dims[i] for i in S]), tup_basis([dims[i] for i in C])
    rd, cd = {t:i for i,t in enumerate(rows)}, {t:i for i,t in enumerate(cols)}
    out = sp.zeros(len(rows), len(cols))
    for j,t in enumerate(tup_basis(dims)):
        out[rd[tuple(t[i] for i in S)], cd[tuple(t[i] for i in C)]] = v[j]
    return out


def family(M=3):
    m=M-1
    dims=(m,m,m,M)
    tuples=tup_basis(dims)
    ix={t:i for i,t in enumerate(tuples)}
    a=sp.Matrix([[1]*M]); b=sp.Matrix([list(range(1,M+1))]); q=a+b
    c=sp.Matrix([[i*i for i in range(1,M+1)]])
    J=[]
    for normal in [a,b,q]:
        # The explicitly used bases, not arbitrary nullspace normalizations.
        if normal==a:
            cols=[sp.eye(M)[:,i]-sp.eye(M)[:,M-1] for i in range(m)]
        else:
            cols=[normal[0,M-1]*sp.eye(M)[:,i]-normal[0,i]*sp.eye(M)[:,M-1] for i in range(m)]
        J.append(sp.Matrix.hstack(*cols))
    Rs=[sp.zeros(len(tuples),1) for _ in range(3)]
    for r,i in product(range(m),repeat=2):
        for w in range(M):
            Rs[0][ix[r,i,r,w]]+=J[0][w,i]
            Rs[1][ix[r,r,i,w]]+=J[1][w,i]
            Rs[2][ix[r,r,i,w]]+=J[2][w,i]
    p=sum(Rs,sp.zeros(len(tuples),1))
    return dims, Rs, p, (a,b,q,c), J


def nodes(Rs,p):
    fs={S:sp.zeros(len(p),1) for j in range(5) for S in combinations(range(4),j)}
    fs[()]=fs[(0,1,2,3)]=p
    for e in range(3): fs[(e,)]=p/3
    for S,r in zip([(0,1),(1,2),(0,2)],Rs):
        fs[S]=r; fs[tuple(sorted(S+(3,)))]=r
    return fs


def contraction(v,dims,f):
    M=dims[-1]
    return sp.Matrix([sum(f[w]*v[j*M+w] for w in range(M)) for j in range(len(v)//M)])


def apply_w(v,dims,A):
    M=dims[-1]
    return sp.Matrix.vstack(*[A*v[j*M:(j+1)*M,0] for j in range(len(v)//M)])


def middle_matrices(dims, Js):
    V=sp.prod(dims[:-1]); h=V*dims[-1]
    edges=[(0,0),(1,0),(1,1),(2,1),(0,2),(2,2)]
    Bs=[sp.kronecker_product(sp.eye(V),Js[r]) for l,r in edges]
    ds=[B.cols for B in Bs]; E=sum(ds)
    A=sp.zeros(3*h,E); C=sp.zeros(3*h,E); off=0
    for (l,r),B,d in zip(edges,Bs,ds):
        A[r*h:(r+1)*h,off:off+d]=B
        C[l*h:(l+1)*h,off:off+d]=B
        off+=d
    return A,C


def status(dims,Rs,p,Js):
    A,C=middle_matrices(dims,Js)
    plus=sp.Matrix.vstack(*Rs); minus=sp.Matrix.vstack(p/3,p/3,p/3)
    K=C.col_join(A); rhs=minus.col_join(plus)
    return {"edge_parameters":K.cols,"forward_rank":A.rank(),
            "forward_augmented":A.row_join(plus).rank(),
            "backward_rank":C.rank(),"backward_augmented":C.row_join(minus).rank(),
            "joint_rank":K.rank(),"joint_augmented":K.row_join(rhs).rank()}


def check_main():
    dims,Rs,p,(a,b,q,c),Js=family(3)
    fs=nodes(Rs,p)
    ranks={str(S):flatten(f,dims,S).rank() for S,f in fs.items()}
    assert sum(ranks.values())==26
    for j in range(5):
        assert sum((f for S,f in fs.items() if len(S)==j),sp.zeros(len(p),1))==p
    for i in range(3):
        for coord in range(3):
            proj=sp.zeros(1,3); proj[0,coord]=1
            assert flatten(apply_w(p,dims,proj),(2,2,2,1),(i,)).rank()==2
    D=contraction(p,dims,a+2*b)/3-contraction(Rs[0],dims,b)
    expected=sp.zeros(8,1)
    for r,i in product(range(2),repeat=2):
        expected[(r*2+i)*2+r]+=sp.Rational(3-(i+1),3)
    assert D==expected and D!=sp.zeros(8,1)
    bad=status(dims,Rs,p,Js)
    assert bad["forward_rank"]==bad["forward_augmented"]
    assert bad["backward_rank"]==bad["backward_augmented"]
    assert bad["joint_augmented"]==bad["joint_rank"]+1
    projected=[]
    for r in [1,2]:
        for I in combinations(range(3),r):
            P=sp.Matrix.vstack(*[sp.eye(3)[i,:] for i in I])
            newdims=(2,2,2,r)
            newRs=[apply_w(R,dims,P) for R in Rs]; newp=apply_w(p,dims,P)
            newJs=[sp.eye(r)]*3
            st=status(newdims,newRs,newp,newJs)
            assert st["joint_rank"]==st["joint_augmented"]
            newranks={str(S):flatten(f,newdims,S).rank() for S,f in nodes(newRs,newp).items()}
            if r==2: assert newranks==ranks
            projected.append({"coordinates":[i+1 for i in I],"ranks_preserved":newranks==ranks,**st})
    # Fixed-output deformation at t=1, plus symbolic pole identity.
    u=sp.Matrix([sp.Rational(4,5),-sp.Rational(1,5),0])
    u1=sp.Matrix([-sp.Rational(2,5),sp.Rational(2,5),0])
    u2=sp.Matrix([sp.Rational(6,5),-sp.Rational(3,5),0])
    assert u1+u2==u and (a*u1)[0]==(b*u2)[0]==(c*u)[0]==0 and (q*u)[0]==1
    W0=contraction(Rs[2],dims,c)
    t=sp.symbols('t')
    Rt=[Rs[0]+t*sp.kronecker_product(W0,u1),Rs[1]+t*sp.kronecker_product(W0,u2),
        Rs[2]-t*sp.kronecker_product(W0,u)]
    assert sum(Rt,sp.zeros(len(p),1))==p
    assert contraction(Rt[0],dims,a)==sp.zeros(8,1)
    assert contraction(Rt[1],dims,b)==sp.zeros(8,1)
    assert sp.simplify(contraction(Rt[2],dims,q+t*c))==sp.zeros(8,1)
    # Solve the three normal equations independently in each V coefficient.
    N=sp.Matrix.vstack(a,b,q+t*c)
    Acoords=[]
    desired_b=contraction(Rt[0]-p/3,dims,b)
    desired_qt=contraction(p/3,dims,q+t*c)
    for z in range(8):
        Acoords.append(sp.simplify(N.inv()*sp.Matrix([0,desired_b[z],desired_qt[z]])))
    Av=sp.Matrix.vstack(*Acoords)
    pole=sp.simplify(contraction(Av,dims,c)-D/t-contraction(p/3,dims,c)+sp.Rational(2,5)*W0)
    assert pole==sp.zeros(8,1)
    t1Rs=[R.subs(t,1) for R in Rt]
    t1Js=Js[:2]+[sp.Matrix.hstack(*(q+c).nullspace())]
    t1ranks={str(S):flatten(f,dims,S).rank() for S,f in nodes(t1Rs,p).items()}
    assert t1ranks==ranks
    good=status(dims,t1Rs,p,t1Js)
    assert good["joint_rank"]==good["joint_augmented"]
    # Rank-drop false obstruction: original and projected three-group data.
    dd=(2,2,1); tt=tup_basis(dd); ix={v:i for i,v in enumerate(tt)}
    Q1=sp.zeros(4,1); Q2=sp.zeros(4,1)
    Q1[ix[0,0,0]]=Q1[ix[0,1,0]]=1
    Q2[ix[1,0,0]]=-1;Q2[ix[1,1,0]]=1
    pp=Q1+Q2
    assert flatten(pp,dd,(0,)).rank()==2
    projected_pp=sp.Matrix([pp[ix[x,0,0]] for x in range(2)])
    projected_q1=sp.Matrix([Q1[ix[x,0,0]] for x in range(2)])
    assert projected_pp.rank()==1 and projected_pp.row_join(projected_q1).rank()==2
    return {"M":3,"physical_dimensions":dims,"node_ranks":ranks,"total_rank":26,
            "obstruction_vector":[str(x) for x in D],"full_bad":bad,"all_coordinate_projections":projected,
            "deformation_t1":good,"deformation_node_ranks_preserved":True,"pole_identity_verified":True,
            "rank_drop_false_failure_verified":True,
            "explicit_R_columns":[[[int(R[(x*4+y*2+z)*3+w]) for w in range(3)]
                 for x,y,z in product(range(2),repeat=3)] for R in Rs]}


if __name__=="__main__":
    data=check_main()
    print(json.dumps(data,indent=2,ensure_ascii=False))
