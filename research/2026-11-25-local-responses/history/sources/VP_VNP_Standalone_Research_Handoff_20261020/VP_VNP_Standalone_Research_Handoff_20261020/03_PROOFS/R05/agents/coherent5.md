# Round 5 coherent-state branch: costed degree cuts, joint vanishing, and gradient fibers

Status: proved statements and explicit limitations. Field is **C** throughout.
No novelty claim and no VP versus VNP separation claim is made.

## 1. Fixed objects and assumptions

Let p be a nonzero homogeneous form of degree d in N variables. A coherent tuple is

\[
U_e\subseteq \operatorname{Sym}^e V,
\qquad U_e\subseteq\sum_{a+b=e}\operatorname{span}(U_aU_b),
\qquad U_d=\mathbb Cp.
\]

Its widths are r_e=dim U_e. In an optimum U_1 is the essential linear-variable
space of p, with dimension E(p). The accepted Round 4 invariant is

\[
\rho(p)=\min\sum_{e=1}^d r_e,
\qquad \mu(p)=\rho(p)-E(p)-1
          =\min\sum_{e=2}^{d-1}r_e.
\]

All spaces in a tuple are jointly chosen and all repeated uses share them. No
product-basis condition is assumed, so these widths are state costs, not exact
numbers of multiplication gates. The accepted conversions are

\[
\rho(p)\le2\operatorname{HMC}(p)+1,
\qquad \operatorname{HMC}(p)\le\rho(p)^2.
\]

Write kappa(p)=codim Crit(p) in affine space. This convention assigns kappa=N
when Crit(p)={0}. For a nonzero homogeneous form in characteristic zero,
1<=kappa<=E(p).

## 2. Audited common lemma: degree bands generate all higher states

**Theorem card B1.** Assumptions: d>=3, 2<=t and 2t-2<d, any coherent tuple.
Set B_t=[t,2t-2], r(B_t)=sum_{e in B_t}r_e and I_t=<U_e:e in B_t>.
Then U_e is contained in I_t for every e>=t, and

\[
r(B_t)\ge\operatorname{str}_{B_t}(p)
       \ge\left\lceil\frac{\kappa(p)}2\right\rceil.
\tag{B1}
\]

Here str_S(p) is the minimum R in a decomposition p=sum_{i=1}^R q_i g_i,
where q_i,g_i are positive-degree homogeneous forms and deg q_i belongs to S.
The factors g_i are unrestricted in this **necessary** lower-bound condition;
they are not asserted to be free states of a reconstructed circuit.

Proof. The assertion U_e subset I_t holds by definition for t<=e<=2t-2.
For e>=2t-1, every split e=a+b has a>=t or b>=t. The induction hypothesis and
the ideal property show U_a U_b subset I_t. Taking the defining linear span
proves U_e subset I_t. Choose homogeneous bases q_1,...,q_r of the band spaces.
Because p has degree d>max B_t, the homogeneous degree-d component of this
ideal membership gives

\[
p=\sum_{i=1}^r q_i g_i,
\qquad \deg g_i=d-\deg q_i>0.
\]

Let Z=V(q_1,...,q_r,g_1,...,g_r). It is nonempty since all forms vanish at 0.
The product rule gives Z subset Crit(p). By the height theorem,

\[
\kappa(p)\le\operatorname{codim}Z\le2r.
\]

The same height argument applies to an arbitrary strength decomposition.
This proves B1. It holds with cancellations, dependent spanning lists, all
operand types, and all legal topology choices.

Take t_j=2^j+1, j=0,...,L-1, with L=floor(log_2(d-1)). Their bands
[2^j+1,2^{j+1}] are disjoint internal degrees. Hence

\[
\boxed{\mu(p)\ge
\sum_{j=0}^{L-1}\operatorname{str}_{[2^j+1,2^{j+1}]}(p)
\ge\left\lceil\frac{\kappa(p)}2\right\rceil L.}
\tag{B2}
\]

This is a uniform-in-degree bound. It gives only a polynomial permanent lower
bound when kappa(per_n)=O(n), and no superpolynomial conclusion.

## 3. Optimizing intervals: exact weighted packing, no fractional bonus

**Theorem card B3.** Suppose numbers s_t are established lower bounds for
str_{B_t}(p). For any nonnegative weights w_t with

\[
\sum_{t:e\in B_t}w_t\le1\qquad(2\le e\le d-1),
\]

one has mu(p)>=sum_t w_t s_t. The best such bound equals

\[
\boxed{\max\left\{\sum_{t\in T}s_t:
             B_t\text{ are pairwise disjoint for }t\in T\right\}.}
\tag{B3}
\]

Proof. Sum the band inequalities with weights w_t, and exchange the finite sums.
The resulting coefficient of r_e is at most 1. For equality with the integral
packing optimum, let A_{t,e}=1_{e in B_t}. A has the consecutive-ones property in
its rows, so it is totally unimodular (equivalently apply the standard
consecutive-ones criterion to A transpose). The dual polytope
{w>=0:A^T w<=1} therefore has integral vertices. Each w_t is 0 or 1 because
B_t is nonempty; feasibility says exactly that selected intervals are disjoint.

In particular, when all s_t are the same number s, the maximum number of
disjoint bands is floor(log_2(d-1)). Indeed, ordered disjoint starts satisfy
t_{j+1}>=2t_j-1 and t_0>=2, so t_j>=2^j+1. The end of the kth interval is
at least 2^k and must be <=d-1. The dyadic choice attains this count.

This rules out an apparent improvement by overlapping the same interval
constraints with fractional weights. Additional gain requires new inequalities,
not a different summation of these identical marginals.

## 4. All degree cuts and a genuinely joint profile constraint

Fix the **actual degree support** A={e:r_e>0}, containing 1,d. Every nonzero
state degree has at least one decomposition e=a+b with a,b in A. A subset
S subset A\{1,d} is a degree cut if d cannot be generated from 1 by repeated
additions whose intermediate degrees avoid S. Equivalently every full binary
degree tree supported on A and ending at d contains a node in S.

**Theorem card C1.** For every such cut,

\[
p\in I_S:=\langle U_e:e\in S\rangle,
\quad
\sum_{e\in S}r_e\ge\operatorname{str}_S(p)
\ge\lceil\kappa(p)/2\rceil.
\tag{C1}
\]

Proof. If a degree e is unreachable without S, each split e=a+b has an
unreachable child, unless e is itself in S. Induction gives U_e subset I_S.
Apply the argument of B1 at e=d. The bands are universal cuts valid for every
support. General cuts depend on the support and must not be imposed as
unconditional inequalities on a profile permitting avoidance of S.

There is a stronger refinement which uses **how many** selected states a
supported multiplication tree is forced to contain. Define, recursively,

\[
\nu_S(1)=0,
\qquad
\nu_S(e)=\max\left\{{\bf1}_{e\in S},
  \min_{\substack{a+b=e\\a,b\in A}}
               [\nu_S(a)+\nu_S(b)]\right\}.
\tag{C2}
\]

Each minimum has at least one term. Empty state degrees are excluded rather
than given a fictitious decomposition. The maximum incorporates the fact that
an S-state itself is a generator of I_S. The recursion permits all degree
splits, hence does not choose a preferred topology or impose associativity.

**Theorem card C2: joint ideal-adic order.** Every coherent tuple with support A
satisfies

\[
\boxed{U_e\subseteq I_S^{\nu_S(e)}.}
\tag{C3}
\]

Proof. U_1 is in I_S^0. A product of an I_S^a element with an I_S^b element is
in I_S^{a+b}; summing over all splits gives the minimum in C2. If e belongs
to S, the independent generator membership U_e subset I_S also holds.
Intersecting the two nested ideal powers gives the maximum in C2. This proves
the induction, including all cancellations (which can only increase order).

Let J_j(p)=V(partial^alpha p:|alpha|<=j) and kappa_j(p)=codim J_j(p).
For homogeneous p and j<d, one may equivalently use the derivatives of exact
order j by Euler identities. If nu_S(d)>=j+1, differentiation of a product of
j+1 ideal generators at most j times leaves at least one vanishing generator.
Consequently

\[
V(I_S)\subseteq J_j(p),
\qquad
\boxed{\sum_{e\in S}r_e\ge\kappa_j(p).}
\tag{C4}
\]

In particular, nu_S(d)>=2 gives kappa(p)<=r(S), improving C1's factor two.
This is profile dependent; without the support restriction the assertion may
fail because a long chain of degree-one attachments can produce adic order one.

### A strict separation from every marginal codimension cut

Take d=7 and support A={1,2,3,4,6,7}, with

\[
(r_2,r_3,r_4,r_6)=(2,1,1,1).
\]

Every degree cut has weight at least 2: the minimal cuts are {2}, {3,4},
{3,6}, and {4,6}. Thus **all** inequalities r(S)>=ceil(kappa/2) pass the
hypothetical value kappa=4. But for S={2}, C2 gives

\[
(\nu(1),\nu(2),\nu(3),\nu(4),\nu(6),\nu(7))=(0,1,1,1,2,2).
\]

Therefore kappa<=r_2=2, and the profile cannot compute a form with kappa=4.
This demonstrates an extra joint compatibility condition, not just a different
linear combination of cut-rank inequalities.

The exact script checks all cuts in this example and expands a symbolic generic
realization to verify membership in <q_1,q_2>^2. It does not claim existence of
a kappa=4 output in this profile; the theorem proves that such an output is
impossible.

### Limitation of codimension-only cut systems

All kappa_j(p) are at most E(p)<=N. The full-support assignment r_e=N for
2<=e<=d-1 passes every inequality C4, and every codimension-only version of C1.
Thus optimizing only these codimensions and degree-support constraints can
never certify mu>N(d-2). The actual degree-restricted strengths str_S(p) may
contain much more information; the statement is not a barrier against those
stronger quantities or against FRO as a whole.

## 5. Uniform strengthening of the Round 4 quartic bound

**Theorem card C3.** For every homogeneous form of degree d>=4,

\[
\boxed{\mu(p)\ge\kappa(p),
\qquad \rho(p)\ge E(p)+\kappa(p)+1.}
\tag{C5}
\]

Proof. Put I=<U_e:2<=e<=d-2>. Coherence implies U_{d-1} subset I: every
positive split of d-1>=3 has a child of degree between 2 and d-2.
Write c_1,...,c_{r_{d-1}} for a basis of U_{d-1}. The output decomposition is

\[
p=Q+\sum_{i=1}^{r_{d-1}}L_i c_i,
\qquad Q\in I^2,
\]

where each L_i is linear. Indeed, every root split other than 1+(d-1) has both
factors in I. Set J=I+<L_1,...,L_{r_{d-1}}>. Then c_i belongs to I subset J,
and therefore p belongs to J^2. The ideal J is generated by at most
sum_{e=2}^{d-1}r_e elements. Hence V(J) subset Crit(p), and the height theorem
gives kappa<=sum_{e=2}^{d-1}r_e. Minimize over tuples.

The cubic exception is real: Fermat cubics have mu=ceil(N/2) and kappa=N.
For d=4 this reconstructs the accepted Round 4 quartic proof. For all d>=4 it
is compatible with B2; one takes the maximum of the two bounds. This extension
alone is polynomial and is not a VP versus VNP advance.

### Exact ideal-power calibration for permanent

Let sigma_k(p) be the least number of positive-degree homogeneous generators
of a proper homogeneous ideal J for which p belongs to J^k. The proof above
actually gives sigma_2(p)<=mu(p) for d>=4. If p belongs to J^k, every derivative
of order at most k-1 vanishes on V(J), so

\[
\sigma_k(p)\ge\kappa_{k-1}(p).
\tag{C6}
\]

For permanent and 2<=k<=n, the derivatives of exact order k-1 comprise all
(n-k+1)-subpermanents: differentiation is nonzero precisely when selected cells
use distinct rows and columns, and any complementary square submatrix can be
obtained this way. Xie's 2026 Theorem 1.1, if accepted after the target branch's
independent audit, therefore gives kappa_{k-1}(per_n)=kn. Conversely, take J
generated by the kn entries in any chosen k rows. Every permanent monomial
contains exactly one factor from each of those rows, so per_n belongs to J^k.
Thus

\[
\boxed{\sigma_k(\operatorname{per}_n)=kn\qquad(2\le k\le n).}
\tag{C7}
\]

The direct upper bound needs no external result; the equality uses Xie's
proper-subpermanent dimension theorem. In particular, ideal-square rank is
exactly 2n and every growing ideal-power rank remains at most n^2. A lower-bound
program based only on these unweighted generator numbers therefore has a
precise polynomial ceiling even though it uses genuine scheme membership.
The computation cost of the coefficient/tail functions remains indispensable.

### Permanent-specific joint profile obstruction and its exact ceiling

Combining C3--C4 with C7 yields, for every actual coherent support A and
every S subset A\{1,n},

\[
\boxed{\nu_S(n)\ge k\ge2
\quad\Longrightarrow\quad
\sum_{e\in S}r_e\ge kn.}
\tag{C8}
\]

For nu_S(n)=1 the ordinary-strength/codimension argument gives r(S)>=n.
For example, let n be even, n>=4, and allow only degree 1 and even positive
state degrees. With S={2}, every supported split of an even degree e>=4 has
two even children: the alternative 1+(e-1) is unavailable. Induction gives
nu_{\{2\}}(e)=e/2. Thus

\[
\boxed{r_2\ge n^2/2.}
\tag{C9}
\]

This is an explicit restricted-profile consequence, valid with all reuse and
cancellation. More generally, if n=bk, k>=2 and

\[
\operatorname{per}_n=P(q_1,\ldots,q_r),
\quad\deg q_i=b,\quad\deg P=k,
\]

then per_n belongs to <q_1,...,q_r>^k, so r>=kn=n^2/b. This is a common
prefix-space bound, stronger than merely factoring the output into unrelated
products. The tail P remains uncharged in this restricted necessary condition.

Nevertheless **all these codimension constraints together have an O(n^2)
state-profile relaxation**. Take full support A={1,...,n}, input width r_1=n^2,
output width r_n=1, and r_e=n for every internal e. The left-comb degree tree
successively uses 2,3,...,n. Along this tree all selected S-nodes are nested;
equivalently C2 admits the split e=1+(e-1), giving inductively nu_S(e)<=1.
Thus no higher-order C8 constraint is activated by any S. Every remaining
nonempty degree-cut constraint r(S)>=n is satisfied. Global C5 is satisfied
for n>=4 because mu=n(n-2)>=2n. The resulting total state budget is

\[
\mu=n(n-2),\qquad \rho=2n^2-2n+1.
\tag{C10}
\]

This is only a feasible point of the **codimension relaxation**. It does not
assert that actual coherent polynomial spaces of these widths compute
permanent, or that actual degree-restricted strengths str_S(per_n) are <=n.
Those actual image/strength constraints are precisely information omitted by
the relaxation. The exact script checks all S for full supports through n=14,
and the analytic left-comb proof holds for every n.

## 6. Geometric strengthening and why permanent linear spaces cap it

The following is a mixed-degree adaptation of GGIL2022 Theorem 14.

**Theorem card G1.** Suppose the projective hypersurface Z(p) contains no
irreducible subvariety of codimension at most c and degree less than s, where
0<=c<N, s>=2. If B subset {1,...,d-1} has maximum b>=2, then

\[
\operatorname{str}_B(p)\ge
\min\{c+1,\lceil\log_b s\rceil\}.
\tag{G1}
\]

Proof. A decomposition with r factors q_i of degrees at most b gives
V(q_1,...,q_r) subset Z(p). If r<=c<N, its projectivization is nonempty by
height, each component has codimension at most r, and generalized Bezout bounds
its component degrees by product_i deg q_i<=b^r. The assumed absence forces
b^r>=s. If r>c, r>=c+1 instead. This proves G1.

For B_t, insert b=2t-2 and sum disjoint bands. But Z(per_n) contains a linear
space obtained by setting one whole row to zero, of codimension n and degree 1.
Thus a hypothesis of G1 with s>=2 fails as soon as c>=n. The largest lower bound
available through this absence condition is at most n, the same scale as
kappa(per_n)/2 if kappa(per_n)=2n. This is an explicit obstruction to using
GGIL's geometric absence statement alone to make the permanent band bound
superlinear in n. It does not rule out scheme-sensitive ideal membership.

## 7. Controls: Fermat and Gaussian powers

For F_{N,d}=sum_i x_i^d, kappa_j=N for every j<d. For every nonempty
B subset {1,...,d-1},

\[
\boxed{\operatorname{str}_B(F_{N,d})=\lceil N/2\rceil.}
\tag{T1}
\]

Lower bound: kappa=N in the strength-height argument. Upper bound: fix e in B;
pair the variables. Each binary polynomial x^d+y^d splits into d linear
factors over C, so group any e factors as q and the remaining d-e as g.
An unpaired last pure power also splits into degrees e and d-e. There are
ceil(N/2) terms. Thus even the exact degree-restricted strengths have this
value, despite the much larger growing-degree cost of computing Fermat forms.

For q_N=sum_i x_i^2 and p=q_N^{2^h}, d=2^{h+1}, h>=1, one has kappa=1 and
mu=h by Round 4. Every admissible band B_t contains an even integer in [2,d-2],
so q_N^{2^h} factors at a degree in B_t, giving str_{B_t}=1. B2 yields exactly
mu>=floor(log_2(d-1))=h. Thus the band bound is sharp on the cheap reused
Gaussian powers and does not repeat the raw-catalecticant failure.

For Fermat d=2^h, an explicit tuple has U_{2^j}=span{x_i^{2^j}:1<=i<=N}
for 1<=j<h and output span{F_{N,d}}, giving mu<=N(h-1). The band bound gives
only ceil(N/2)(h-1). The next section improves its leading asymptotic constant.

## 8. Independent review of the root's stronger gradient-fiber bridge

The root proposed a separate route that is stronger than the band bound for
large degree. I independently checked the essential hypotheses and counting.

**Theorem card F1: gradient-slice construction.** Let kappa=codim Crit(p).
There exist a linear injection V:C^kappa->C^N and R:C^N->C^kappa such that

\[
H(x)=R\nabla p(Vx),\qquad H^{-1}(0)=\{0\}.
\tag{F1}
\]

Proof. The projectivized critical locus has dimension N-kappa-1. A generic
P^{kappa-1} misses it since their dimension sum is N-2. Therefore
g(x)=nabla p(Vx) is nonzero at every projective point. In Mat_{kappa,N}, the
incidence {(R,[x]):R g(x)=0} has dimension kappa*N-1: for each [x], the
kappa row conditions are independent and P^{kappa-1} has dimension kappa-1.
Its projection to matrix space is closed because the projective factor is
proper, and is a proper subset by dimension. Choose R outside it.

All components of H have the same degree delta=d-1. Since their zero fiber
is {0}, they form a homogeneous system of parameters and a regular sequence
in C[x_1,...,x_kappa]. The induced finite map has generic fiber scheme length
delta^kappa. Equivalently use Bezout for H_i(x)=b_i: there are no roots at
infinity, and a generic b avoids ramification in characteristic zero.

**Necessary precision.** Generically finite alone is insufficient. The
homogeneous map (x,y)->(x^2,xy) is generically finite of degree 2, not 4; its
zero fiber contains x=0. F1 deliberately proves the stronger zero-fiber
condition. For a general finite slice of degree delta_fiber, the bridge below
uses that actual fiber length, not a formal product of degrees.

**Theorem card F2: checked multihomogeneous count.** The root's forward/reverse
encoding has mu forward variables y, mu reverse adjoints lambda, and kappa
physical slice variables x. The forward equations have bidegree at most (2,0)
in groups X=(x,y), Lambda=lambda; the reverse and output equations have
bidegree at most (1,1). Their exact affine solution set over a prescribed output
is the graph of the original gradient fiber, since both forward and reverse
equations are triangular. Multi-projective Bezout therefore bounds the number
of its isolated solutions, counted with multiplicity, by the coefficient

\[
[X^{\mu+\kappa}\Lambda^\mu]
(2X)^\mu(X+\Lambda)^{\mu+\kappa}
=2^\mu\binom{\mu+\kappa}{\kappa}.
\]

Consequently

\[
\boxed{(d-1)^\kappa\le
2^{\mu(p)}\binom{\mu(p)+\kappa}{\kappa}.}
\tag{F2}
\]

The relevant product Bezout bound applies to isolated affine zeros even if
additional projective components occur at infinity; those can only consume
intersection capacity. This theorem needs the root's explicit triangular
forward/reverse derivation, not an assumption that arbitrary state transitions
are associative. Source paper-level attribution remains to be completed;
the mechanism is in the classical Strassen/Baur--Strassen/Bezout family.

Put x=mu/kappa and L=log_2(d-1). The elementary binomial bound gives

\[
L\le x+\log_2(e(x+1)).
\]

If x>=L there is nothing to prove; otherwise x+1<=L+1. Thus the completely
explicit lower bound is

\[
\boxed{\mu(p)\ge
\kappa\max\{0,L-\log_2(e(L+1))\}.}
\tag{F3}
\]

In particular mu>=kappa(log_2 d-log_2 log_2 d-O(1)). For Fermat
F_{N,2^h}, F2 and the explicit upper construction give

\[
N(h-\log_2h-O(1))\le\mu(F_{N,2^h})\le N(h-1).
\tag{F4}
\]

Thus its leading state-cost asymptotic is N*h as h tends to infinity, uniformly
in N. This is a useful nonconstant-degree calibration, not a hard family in VNP.

The Gaussian controls also pass F2: kappa=1 and mu=h give
2^h(h+1)>=2^{h+1}-1 for h>=1. The quadratic h=0 case has delta=1 and is
vacuous. The exact script verifies these integer inequalities in several
growing ranges.

**Ceiling of this route.** If all evidence used is a gradient slice of dimension
D<=N and coordinate degree delta<=d-1, the least mu allowed by F2 is at most
D*ceil(log_2 delta), since 2^mu alone already reaches delta^D there. Therefore
this fiber-degree mechanism by itself cannot prove superpolynomial cost when
N,d are polynomially bounded. Scheme structure, actual-image syzygies, or a
different invariant would have to contribute beyond the fiber length.

## 9. Literature audit: what is reconstruction and what remains unclaimed

1. **Gesmundo--Ghosal--Ikenmeyer--Lysikov, FSTTCS 2022**,
   *Degree-Restricted Strength Decompositions and Algebraic Branching Programs*.
   Primary publisher PDF:
   https://drops.dagstuhl.de/storage/00lipics/lipics-vol250-fsttcs2022/LIPIcs.FSTTCS.2022.20/LIPIcs.FSTTCS.2022.20.pdf
   Prop. 6 is strength>=ceil(codim Sing/2). Definition 10 is fixed-degree
   restricted strength. Theorem 12 sums those strengths over **every ABP layer**;
   Corollary 13 obtains (d-1)ceil(kappa/2). Theorem 14 is the low-degree
   subvariety absence refinement. ABP layers cannot be charged as circuit
   states: shared circuits may skip arbitrary degree layers by squaring. B1--B2
   reconstruct a cut/height method with dyadic cuts valid for shared circuits.
   This does not identify the band statement as a novel result.

2. **Chen--Kayal--Wigderson, 2011**, *Partial Derivatives in Arithmetic
   Complexity (and beyond)*. Author-hosted primary PDF:
   https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/CKW11/CKW11.pdf
   Section 9, Theorem 9.9 bounds multiplication cost by graph degree;
   Theorem 9.10 is Baur--Strassen differentiation; Corollary 9.11 recovers
   Omega(N log d) for Fermat forms. F1--F4 belong to this established degree
   method, adapted to the coherent-state quadratic encoding and the precise
   product Bezout count. No claim that a new general-circuit method was found.

3. **Flavi--Gesmundo--Oneto--Ventura, 2025**,
   *Polynomials of small slice rank and strength*.
   Primary full text https://arxiv.org/html/2509.12322v1
   It constructs determinantal equations from special syzygies among partial
   derivatives, beyond the singular-locus condition (Sec. 4). Theorem 4.1 is
   an explicit cubic/strength-two calibration; Sec. 4.1 exhibits additional
   components. It is a credible next source for relations missed by plain
   codimension, but the paper's equations do not automatically give circuit
   lower bounds or degree-uniform quantitative growth.

4. **Guo, 2026**, *An n^2 log log n Lower Bound for Permanent Circuits with
   Valid Division*. Primary full text https://arxiv.org/html/2609.29568v2
   The root/target/model branches own its detailed dependency audit. The
   inspected Cor. 2.3 assumes an actual smooth homogeneous affine slice; its
   map-degree statement must not be replaced by generic finiteness. The
   matching-minor construction and finite-flat deformation require separate
   proof review; this branch has not certified the full paper.

5. **Ying Xie, 2026**, *Dimensions of permanental varieties in arbitrary size*.
   Primary full text https://arxiv.org/html/2609.27320v1
   Theorem 1.1 states dim V_h(n,n)=n(h-1) for 1<=h<n; Cor. 1.2 gives
   kappa(per_n)=2n, and Cor. 6.2 gives ordinary strength exactly n. I opened
   and read its full dimension argument; the target branch owns the independent
   detailed audit. The higher ideal-power calibration C7 explicitly records
   this theorem as its external dependency. Its exceptional h=n case is
   important: sigma_1(per_n)=1, not n, and C7 only asserts k>=2.

Searches also covered circuit frontier/depth reduction, polynomial ideal
complexity, hyperplane arrangement derivative growth and GCT. No retrieved
primary source established the precise full support-adic recursion C2--C4.
Absence from these searches is not a novelty certificate.

## 10. Deliverables and actual conclusions

Files owned by this branch:

- agents/coherent5.md: this proof report.
- code/coherent5.py: dependency-free integer/symbolic finite checks.
- results/coherent5.json: exact computed results, all eight check groups pass.

The positive closure is: audited band theorem; exact interval-packing
optimization; stronger joint profile-adic constraints; uniform mu>=kappa for
d>=4; independent verification of the root's stronger gradient-slice bridge
and its Fermat asymptotics. The negative closure is equally precise: ordinary
codimension-only cuts and fiber-degree-only arguments have polynomial ceilings.
No permanent cost beyond the separately justified geometric/fiber estimates,
and no superpolynomial lower bound, is established here.
