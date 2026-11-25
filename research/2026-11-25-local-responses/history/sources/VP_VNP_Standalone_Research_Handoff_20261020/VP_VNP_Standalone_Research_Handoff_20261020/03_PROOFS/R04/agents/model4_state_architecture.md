# Exact graded-state architecture for the minimum lift rank

Internal derivation; no novelty or VP/VNP separation claim. This supplements `model4.md` Section 3.1 and uses the nonassociative Hankel identification independently proved in `audit4.md` Section 5.

## 1. Objects and cost

Let V be the N-dimensional space of linear forms, W_e=Sym^e V, and let p∈W_d be nonzero, d≥2. Define

    η(p)=min ∑_{e=1}^d dim U_e,

where U_1⊂V, U_d=ℂp, and, for every e≥2,

    U_e⊂∑_{a+b=e}U_a·U_b.

All spaces in this tuple are chosen jointly and every repeated occurrence denotes the same space. There is no single-product basis condition. The input space U_1 is counted. Earlier root/audit synthesis proves

    η(p)=ρ(p):=min_{π(f)=p} rank H_f,
    ρ(p)≤2 HMC(p)+1,
    HMC(p)≤ρ(p)^2.

Here f ranges over all homogeneous ordered nonassociative lifts, π forgets parentheses/order, and H_f is the tree-context Hankel matrix. In particular, a large rank for one chosen lift does not lower-bound ρ.

## 2. Width profiles and polynomial maps

Fix nonnegative integer widths r_1,…,r_d, with r_1≥1 and r_d=1. Let r=∑r_e. Write u_e(x) for a column vector of r_e degree-e state polynomials. Choose arbitrary parameters

    A∈Hom(ℂ^N,ℂ^{r_1}),
    B_{e;a,b}∈Hom(ℂ^{r_a}⊗ℂ^{r_b},ℂ^{r_e})
                       for a,b≥1, a+b=e≤d.

Both ordered splits may be included; their commutative redundancy is harmless and should not be mistaken for an independent image direction. Define recursively

    u_1(x)=Ax,
    u_e(x)=∑_{a+b=e} B_{e;a,b}(u_a(x)⊗u_b(x)),
    Ψ_r(A,B)=u_{d,1}(x).

This is a polynomial parameter map from an affine space Θ_r to W_d. The use of the same vector u_a in every term retains all state reuse.

### Exact coverage theorem

For every integer R≥2,

    {p≠0:ρ(p)≤R}
      = (⋃_{∑ r_e≤R, r_d=1} im Ψ_r) \ {0}.

Proof, left to right. Choose a coherent tuple attaining η=ρ. Select a basis u_e of each U_e and take u_d=(p). The inclusion condition expresses every coordinate polynomial of u_e as a linear combination of basis products from the lower spaces. Those coefficients define the B tensors; the coefficients of u_1 define A. This recovers p by the displayed recursion.

Proof, right to left. Given parameters, let U_e be the span of the coordinate polynomials of u_e. The recursion gives the coherent inclusions, dim U_e≤r_e, and U_d=ℂp when the output is nonzero. Thus η(p)≤∑r_e≤R. Rank loss or zero intermediate vectors do not invalidate the argument.

The zero target can be included separately with ρ(0)=0. This convention has no effect on the permanent question.

There are at most binom(R+d−3,d−1) nonzero-target width profiles: subtract one from r_1, fix r_d=1, and count nonnegative width vectors of total at most R−2. Some profiles produce only zero, and may be retained without harm.

The exact scalar parameter count is

    P_r=Nr_1+∑_{e=2}^d∑_{a+b=e}r_e r_a r_b
        ≤NR+R^3.

This is polynomial in the width budget and physical input dimension. The number of profiles, the coefficient dimension, and the needed equation degree need not be polynomial; the theorem does not assert an efficient universal elimination algorithm.

The coordinate ring of Θ_r is a domain, so the output ideal ker Ψ_r^* of each profile is prime. The all-profile output ideal is their intersection, hence radical. It describes the closure of the union. Exact target membership is instead nonemptiness of one of the fibers Ψ_r(A,B)=p.

## 3. Coefficient degrees and the FRO source

Every coordinate of u_e has parameter bidegree

    (deg_A,deg_B)=(e,e−1).

For e=1 this is immediate. In one term B_{e;a,b}(u_a⊗u_b), the A degrees add to a+b=e; the B degrees add to (a−1)+(b−1)+1=e−1. Induction proves the claim, including reuse powers of the same labels.

Thus Ψ_r has bidegree (d,d−1), total degree 2d−1. For coefficient degree D, the exact finite pullback is

    Φ_{r,D}:Sym^D(W_d^*)→
       Sym^{dD}(A^*)⊗Sym^{(d−1)D}(B^*),
    Φ_{r,D}(F)=F(Ψ_r(A,B)).

The entire finite source must be retained. A physical U(N) transformation acts on A's input index, while all state-basis indices are separate gauge indices. Isotropic Gaussian/Fischer metrics are invariant under the compact physical group. On coefficient-function spaces E=Φ^†, EE^† is positive. To place the coherent vectors in Sym^D(W_d) use the antiunitary Riesz map, or equivalently the antiholomorphic Bargmann source convention.

## 4. State-basis gauge and exact balance identities

Let g_e∈GL(r_e), and set g_d=1 to keep the terminal coordinate fixed. The parameter action is

    A' = g_1 A,
    B'_{e;a,b} = g_e B_{e;a,b}(g_a^{-1}⊗g_b^{-1}).

An induction on e gives u'_e=g_e u_e: the two child basis changes cancel the two inverse factors in B', leaving g_e multiplying the old parent vector. Therefore Ψ_r(A',B')=Ψ_r(A,B).

If arbitrary g_d is admitted, either transform an output covector by c'·g_d=c, or, with r_d=1 and fixed coordinate readout, retain the covariance Ψ_r(A',B')=g_dΨ_r(A,B). These are different conventions and must not be mixed.

### Scalar gauge generators

Let N_A and N_{e;a,b} be Euler number operators on the corresponding parameter blocks. For each degree j define

    W_j = 1_{j=1}N_A
        + ∑_{a+b=j}N_{j;a,b}
        − ∑_{e,a+b=e}(1_{a=j}+1_{b=j})N_{e;a,b}.

The multiplicity two when a=b=j is essential. Differentiating scalar gauges g_j=t_j I yields, for every coefficient-degree-D pullback,

    W_j Φ_{r,D}(F)=D 1_{j=d}Φ_{r,D}(F).

In particular the internal state degrees are balanced. The weighted sum ∑_j jW_j=N_A gives N_A=dD. The unweighted sum ∑_j W_j=N_A−N_B gives N_B=(d−1)D. Thus the bidegree is also the conservation law of state-index flow.

### Full matrix gauge generators

For X∈gl(r_j), define the first-order differential operator

    ℛ_j(X)G = d/dt G(exp(tX)·(A,B))|_{t=0}.

The action is explicitly linear on each parameter block. At an output-j B block the variation is XB; at a first-child-j block it is −B(X⊗I); at a second-child-j block it is −B(I⊗X); at j=1 the additional variation of A is XA. If both children have degree j, include both negative terms. For every j<d,

    ℛ_j(X)Φ_{r,D}(F)=0.

These are exact operator identities arising from the coherent architecture. The compact gauge subgroup ∏_{j<d}U(r_j) also preserves the standard Gaussian parameter metric. The identities are useful source constraints, but do not determine the actual output-pullback image.

## 5. Gauge invariance is still larger than the actual image

Take N=1, d=4, and r_1=r_2=r_3=r_4=1. Name the scalar parameters a and b_{e;a,b}. Then the coefficient of x^4 in the output is

    a^4 [b_{2;1,1}(b_{3;1,2}+b_{3;2,1})
                    (b_{4;1,3}+b_{4;3,1})
          + b_{4;2,2}b_{2;1,1}^2].

The five displayed expanded monomials are linearly independent, have bidegree (4,3), and separately obey every scalar/full gauge identity (all widths are one). But the physical coefficient space W_4 is one dimensional, so the coefficient-degree-one actual pullback image is only the single line generated by their sum.

Even after merging ordered split redundancy, the two different tree shapes remain: a^4 b_{2;1,1} b_{3;1,2} b_{4;1,3} and a^4 b_{2;1,1}^2 b_{4;2,2}. Thus the issue is not merely ordering the two children. Gauge invariants retain tree-shape information that the commutative output sums together.

This example is a precise warning against replacing Φ's image by the whole invariant/balanced parameter space. The architecture supplies an exact, costed framework; proving a lower bound still requires controlling its actual map or showing all exact target fibers empty.

## 6. Polynomial-family equivalence and the missing theorem

For polynomial physical degree d and input dimension N, the following polynomial bounds are equivalent:

    ordinary arithmetic circuit size,
    MC,
    HMC,
    η=ρ,
    a width budget R admitting the displayed state recursion.

The conversions are MC≤HMC≤binom(d,2)MC, ρ≤2HMC+1, HMC≤ρ^2, and an MC-m sequence can be written as an ordinary circuit of size O(m(N+m)) by expanding its at most two dense operand combinations per product.

Consequently a superpolynomial lower bound for the minimum coherent width ρ(per_n) would suffice for VP≠VNP over ℂ. No such lower bound is proved here. The substantive remaining task is to rule out ALL profiles of polynomial total width while retaining their joint B parameters; finding a large invariant space, a hard selected lift, or a low rank for one profile is insufficient.

## 7. Exact check

`code/model4_state_architecture.py` verifies the basis-gauge identity over exact rational coefficients on a nontrivial width profile, checks every intermediate u'_e=g_eu_e, verifies parameter bidegrees and all scalar gauge balances through D=6, and checks the five-dimensional balanced-source versus one-dimensional actual-image example. It writes `results/model4_state_architecture.json`. These are finite regressions supplementing the proofs above.

## 8. Optional classical exact-fiber compression by generic evaluations

This section is an elementary instance of the classical correct-test-sequence phenomenon, not a new lower-bound result. See Luis Miguel Pardo and Daniel Sebastián, *A promenade through Correct Test Sequences I: Degree of constructible sets, Bézout's Inequality and density*, arXiv:2012.15296v2, https://arxiv.org/abs/2012.15296 . The abstract identifies the Heintz–Schnorr origin and the constructible-family generalization. The following special statement is proved directly and does not invoke an unread theorem.

Fix one architecture with P parameters and one target p. Let k>P. There is a dense Zariski-open set of k-tuples z=(z_1,…,z_k)∈(ℂ^N)^k such that, simultaneously for EVERY parameter point θ,

    Ψ_θ=p  iff  Ψ_θ(z_j)=p(z_j) for all j.

Proof. Let Z be the parameter locus where Ψ_θ−p is identically zero; it is algebraic because coefficient equality is finite. Over Θ\Z consider the incidence set

    ℰ={(θ,z_1,…,z_k):(Ψ_θ−p)(z_j)=0 for all j}.

For each such θ the difference is a nonzero degree-d homogeneous polynomial, so its zero locus in ℂ^N has dimension N−1. Thus

    dim ℰ≤P+k(N−1)<kN.

The projection of ℰ into the evaluation-tuple space is constructible and its closure has the same dimension upper bound. Its complement is a nonempty Zariski-open set. Any tuple in that complement has the asserted simultaneous correctness property. The forward implication always holds.

There are finitely many width profiles. Intersecting their open sets gives one common correct evaluation tuple with

    k=NR+R^3+1

points for the whole width-R family and this fixed target. Hence the exact target fibers can nonuniformly be described by polynomially many evaluation equations rather than exponentially many coefficient equations. The parameters are still shared between every evaluation.

This statement supplies neither an explicit efficiently computable evaluation tuple nor efficiently computable target values p(z_j). For permanent, the latter may themselves be difficult. It is therefore a structural exact-fiber reduction, not a PIT derandomization algorithm or a complexity lower bound. Generic sampling over continuous distributions gives probability one, but a bit-complexity guarantee would require additional degree/height estimates that are not proved here.
