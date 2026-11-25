# Rank-deficiency cores, affine sections, and restriction dynamics

Date: 2026-11-26. Status: paper proofs with an exact finite implementation and
independent exhaustive small-instance checks. This note proves preprocessing
statements, not a general polynomial-time SAT algorithm or a P-versus-NP
separation.

## 1. Scope and attribution

The independent-transversal criterion and its defect form are classical Rado
theory. Polynomial matroid intersection is classical. Kullmann's work applies
the corresponding matching/deficiency mechanism to ordinary CNF. During this
round a directly relevant November 23, 2026 preprint was found:

* OpenAI Codex and Yichuan Wang, **Solving affine-clause satisfiability by maximum
  rank deficiency**, airaxiv 2611.0031, version 1. Its Lemma 2 already states a
  full-rank deficient-core reduction with extension, and Lemma 3 gives the
  characteristic-two fingerprint criterion audited in Section 9 below.

Accordingly, the basic core reduction is not claimed as a new result. The
canonical minimum-core formulation, affine-section consequences, implementation,
restriction calculation, and dense-direction control below are explicit
reconstructions/refinements for this project. Their global priority is not
established. The preprint's broader randomized FPT algorithm requires a separate
audit; our finite fingerprint check is not that algorithm.

Primary sources:

1. D. J. A. Welsh, *Transversal Theory and Matroids*, Canadian Journal of
   Mathematics 21 (1969), 1323–1330, DOI
   <https://doi.org/10.4153/CJM-1969-145-0>. Page 1324 states Rado's theorem and
   Perfect's defect extension.
2. E. L. Lawler, *Matroid Intersection Algorithms*, Berkeley technical report
   (1971), later Mathematical Programming 9 (1975), 31–56:
   <https://www2.eecs.berkeley.edu/Pubs/TechRpts/1971/Archive/ERL-m-333.pdf>.
3. O. Kullmann, *An application of matroid theory to the SAT problem*, ECCC
   TR00-018: <https://eccc.weizmann.ac.il/eccc-reports/2000/TR00-018/index.html>.
   This concerns ordinary CNF deficiency, where row rank is the number of
   occurring coordinate variables; it must not automatically be identified with
   arbitrary parity clauses.
4. V. Arvind and V. Guruswami, *CNF Satisfiability in a Subspace and Related
   Problems*, IPEC 2021: <https://doi.org/10.4230/LIPIcs.IPEC.2021.5>.
5. OpenAI Codex and Y. Wang, airaxiv 2611.0031:
   <https://airaxiv.com/papers/pdf/2611.0031/?v=1>.

## 2. Affine clauses and the rank function

Let z range over F_2^d. A clause j has supplied affine truth bits

    ell_{ja}(z) = b_{ja} · z + c_{ja},   a in [q_j],

and is satisfied when at least one truth bit is 1. The formula F is their
conjunction. The implemented interface has q_j=2; the proofs in this note allow
arbitrary explicitly supplied q_j.

Put

    L_j = span{ b_{ja}: a in [q_j] },
    W_J = sum_{j in J} L_j,
    rho(J) = dim W_J,
    delta(J) = |J| - rho(J),
    k = max_{J subset E} delta(J),      E=[t].                    (2.1)

The empty set gives k>=0. Zero rows, constant clauses, repeated affine forms,
and tautological clauses are allowed. The canonical core below is defined for
the supplied list; optional deletion of tautologies changes that list and hence
can change its core.

The rank function rho is submodular. Indeed W_A+W_B=W_{A union B} and
W_{A intersection B} is contained in W_A intersection W_B. Hence

    rho(A)+rho(B) >= rho(A union B)+rho(A intersection B).

Therefore delta is supermodular.

Let nu be the maximum number of clauses from which one can choose linearly
independent row representatives. Each group may use a row basis of L_j; all
linear combinations do not need to be enumerated. Rado's defect theorem gives

    nu = min_{J subset E} (t-|J|+rho(J)) = t-k.                  (2.2)

For completeness, the easy upper bound holds because selected representatives
from J have at most rho(J) independent vectors. For the reverse inequality,
adjoin k independent dummy vectors in a direct-sum space and make those same
dummy vectors available to every group. Every nonempty subfamily now has rank
at least its cardinality. Rado supplies a full independent transversal. At most
k selected vectors can be dummy vectors, leaving at least t-k original ones.

## 3. Canonical minimum maximum-deficiency core

Let M={J:delta(J)=k}. This family is nonempty and is closed under unions and
intersections: supermodularity makes both terms on its right-hand side equal k
whenever both terms on its left equal k. Consequently

    C_min = intersection_{J in M} J                            (3.1)

is itself in M and is the unique inclusion-minimal maximum-deficiency set.
Moreover,

    j in C_min  iff  k(E\{j}) < k(E),                          (3.2)

where k(S)=max_{J subset S}delta(J). The deletion changes k by at most one.
Thus t+1 independent-transversal computations suffice to find C_min, using
k(S)=|S|-nu(S). At k=0, the empty set is a maximizer and C_min is empty.

There is a useful matroid interpretation. The clause-index sets admitting
independent representatives are the independent sets of the Rado matroid M_R.
Its rank on E is nu. Since

    k(E\{j}) = t-1-r_R(E\{j}),

equation (3.2) says that C_min is precisely the set of non-coloops of M_R,
equivalently the union of all its circuits. In particular, if k=1 and C_min is
nonempty, the restriction of M_R to C_min is a single circuit. Indeed its nullity
is one, it has no coloops, and every proper subset has zero maximum deficiency.

This connects the construction to the cyclic-transversal-matroid mechanism in
ordinary matching autarkies; naming the core does not establish a new general
SAT method.

## 4. Quotient independence and exact extension

The following argument works for any maximum-deficiency core C, not only C_min.
Set W=W_C and r=dim W. For J subset E\C, maximality gives

    |C|+|J|-rho(C union J) <= |C|-rho(C),

so

    dim((W+W_J)/W) >= |J|.                                   (4.1)

Apply Rado in the quotient dual space (F_2^d)^*/W. Choose one row representative
u_j from each outside clause, with cosets independent modulo W. An original
literal can be chosen: the images of the supplied rows span the same quotient
spaces. It is also harmless to choose a linear combination of the affine truth
bits in a clause, as the implementation permits. Write that chosen affine form
as

    g_j(z)=u_j·z+a_j.

Let w_1,...,w_r be a basis of W and define

    P(z)=(w_1·z,...,w_r·z).

Core clauses depend only on w=P(z), defining a reduced predicate F_C on F_2^r.
The row family consisting of the w_i and all outside u_j is independent, of size

    r+(t-|C|)=t-k=nu.                                       (4.2)

For every w, the simultaneous equations

    P(z)=w,
    u_j·z=1+a_j  for all j outside C                         (4.3)

are therefore consistent. Gaussian elimination with a fixed choice of zero free
variables produces an affine map sigma:F_2^r -> F_2^d. It satisfies

    P sigma = identity,
    every outside clause is true on sigma(w),
    F(sigma(w)) = F_C(w) for every w.                        (4.4)

Conversely F(z)=1 implies F_C(P(z))=1. Hence

    F is satisfiable iff F_C is satisfiable.                 (4.5)

The map sigma P is an affine retraction. It preserves all core truth bits and
maps every satisfying assignment to a satisfying assignment. This is stronger
than just returning one completion after a core solver succeeds: the section is
computed before any core solution is known and works on all core coordinates.

Let D be the common kernel of all rows in (4.2). It has dimension d-nu. For each
core point w, all points sigma(w)+D satisfy the outside clauses. Therefore there
is an explicit injection

    SAT(F_C) x F_2^(d-t+k)  ->  SAT(F),

and the counts obey

    2^(d-t+k) #SAT(F_C) <= #SAT(F) <= 2^(d-r) #SAT(F_C).       (4.6)

The lower bound holds separately for every satisfying core fiber. The reduction
does not in general preserve exact counts or arbitrary weights.

## 5. Polynomial implementation and its interface

`rank_core.py` implements the two-form version with exact integer bit masks.
It includes:

* polynomial partition/linear matroid intersection by shortest augmenting paths;
* deletion-based computation of C_min;
* quotient representatives and core-coordinate extraction;
* the affine section on every core point;
* a checked witness extension on satisfying core points;
* pullback under a supplied affine map.

The candidate ground set contains at most 3t tagged nonzero vectors, retaining
the original affine combination for reconstruction. Using only the two supplied
rows would also suffice. The partition matroid permits at most one vector per
clause; the other matroid tests linear independence by elimination.

The exchange graph has partition-addable sources and linear-addable sinks.
Outside-to-inside arcs represent linear exchanges; inside-to-outside arcs
represent partition exchanges. A shortest augmenting path is found by BFS, and
its symmetric difference with the current common independent set increases
cardinality by one. Absence of an augmenting path certifies maximal cardinality
by the standard matroid-intersection theorem. A merely maximal greedy
transversal is not used.

A conservative operation count is polynomial: one intersection call performs
O(t^3) linear-independence tests on O(t) vectors, and at most t+2 calls are made.
Even naive O(t^2(d+1))-bit Gaussian tests give O(t^6(d+1)) elementary bit work, up to
standard encoding overhead, plus polynomial coordinate construction. This is a
reference implementation rather than an optimized complexity claim.

An empty core immediately yields a satisfying witness by the section. A nonempty
core is returned as a residual problem; the code does not call its failure NO.
The exponential `all_solutions` routine is explicitly a small-instance verifier,
not part of the polynomial preprocessing theorem.

## 6. Covariance and conditioning

An invertible affine change z=T y+v replaces each row b by bT and changes only
the affine constants otherwise. Every rho(J), k, and C_min is unchanged (up to
the original clause labels). Invertible recombination of the truth bits inside
one clause also preserves its nonzero predicate and its row space. The concrete
basis and section need not be numerically identical under these operations, but
their structural theorem is invariant.

For an affine restriction z=z_0+K y with image direction U, let U^perp have
dimension h. On the same clause list,

    rho_new(J)=rho(J)-dim(W_J intersection U^perp),
    delta_new(J)=delta(J)+dim(W_J intersection U^perp).        (6.1)

In particular

    k <= k_new <= k+h.                                     (6.2)

Plain variable restriction cannot reduce the raw maximum deficiency. Deleting
clauses that have become identically true can change this conclusion.

There is an exact controlled branching law. Suppose k>0, choose j in C_min,
fix a nonconstant affine truth bit (or a nonconstant within-clause combination)
of clause j to 1, and delete **only that satisfied clause**. Then

    k_new = k.                                             (6.3)

For the upper bound, every remaining subfamily J has delta(J)<=k-1, since every
maximum-deficiency subfamily originally contained j. A codimension-one
restriction loses at most one rank, so k_new<=k.

For the lower bound, write C=C_min and r=rho(C). Minimality implies
rho(C\{j})=r: if removing j lost any rank, its deficiency would remain at
least k, contradicting minimality. The chosen nonzero normal a belongs to L_j
and thus to W_C=W_{C\{j}}. Restricting to a·z=b therefore lowers this latter
span's rank by exactly one. The subfamily C\{j} now has deficiency

    (|C|-1)-(r-1)=k.

This proves equality. Thus a one-clause literal branch never decreases the raw
parameter on a canonical core. Additional deletion of newly true clauses or a
collective operation is necessary to obtain such a decrease. It is not enough
that the remaining ambient dimension decreases.

A collective budget makes the issue quantitative. Let C be any
maximum-deficiency core, with |C|=r+k. Impose h independent affine equations
whose normal space A lies in W_C, and delete q clauses Q subset C. If the
restriction is consistent, the maximum deficiency of the remaining formula
satisfies

    k_new >= k+h-q.                                       (6.4)

Indeed, let g=r-rho(C\Q). Then dim(A intersection W_{C\Q})>=h-g. By (6.1),
the deficiency of C\Q after restriction is at least

    (r+k-q)-(r-g)+(h-g)=k+h-q.

To lower maximum deficiency by s using this form of affine branch, one must
therefore remove at least h+s clauses. This is a necessary resource condition,
not a sufficient algorithm: those extra clauses must actually be satisfied
identically on the branch, or otherwise be removed by a sound equivalence.

## 7. Maximum deficiency one does not bound core size

For n>=1 consider

    x_1 AND [AND_{i=1}^{n-1} (1+x_i OR x_{i+1})] AND (1+x_n). (7.1)

It has n+1 clauses of coefficient rank n and is inconsistent: the first unit
and the implications force every variable to 1, contradicting the last unit.
Replacing the last unit by x_n makes the unique assignment (1,...,1) satisfy it.
Both versions have the same row-space arrangement.

For any proper subfamily, partition its selected clauses into consecutive
segments of the path. An internal segment of a clauses uses a+1 variables; a
segment meeting one endpoint uses a variables. A proper segment cannot meet
both endpoints, and distinct segments use disjoint variable sets. Hence every
proper subfamily has at least as many occurring variables as clauses. Its rank
is that variable count. Thus the full list is the unique maximum-deficiency
set, k=1, C_min=E, and the core dimension is n.

Consequently neither the core dimension nor its clause count is bounded by a
function of k. An algorithm that enumerates core points is not FPT merely
because preprocessing has been performed.

## 8. A rank-three, four-clause inconsistent example

With variables z,y,x, take

    (z OR y), (z OR (y+1)), ((z+1) OR x), ((z+1) OR (x+1)).    (8.1)

The first pair forces z=1; the second pair forces z=0. The full row rank is
three. Every proper subset has rank at least its cardinality, so k=1 and the
entire list is C_min. This example has no initial unit clause and is included in
the implementation's executable demonstration.

## 9. Independent audit of the source fingerprint criterion

For a full-rank matched core with m=r+k clauses, give every original literal
occurrence an independent formal variable lambda_{ja} and work in characteristic
two:

    Z(lambda)=sum_{w in F_2^r} product_j
                    (sum_a lambda_{ja} ell_{ja}(w)).          (9.1)

Lemma 3 of the November 23 preprint says that Z is formally nonzero exactly
when the core is satisfiable. Its non-cancellation argument is sound:

1. At a satisfying w*, fix a true literal v in each of r matched clauses.
2. Retain all true literals; for each false u, permit the true affine form u+v.
   The new true forms have exactly the same normal span as the original clause.
3. Rado supplies one true form per matched clause with r independent normals.
   Setting all these forms to 1 uniquely determines w*.
4. Pick a true original literal in each of the k remaining clauses. These
   choices correspond to F_2 weights in (9.1), including two weights for u+v.
   Their product is the singleton indicator of w*, so Z evaluates to 1.

The reverse implication is immediate, since an unsatisfied clause kills every
summand. Multilinearity in each clause's weight vector then implies that some
choice of one original literal per clause has an odd number of common Boolean
solutions. Such a common solution set is affine, so odd cardinality means it is
a singleton. This also justifies the source's witness-recovery step after a
nonzero evaluation has been found.

The matched-core hypothesis is essential. For the single raw clause x OR y on
F_2^2, the formula is satisfiable at three points but

    sum_{x,y} (lambda_1 x+lambda_2 y)=0

as a formal characteristic-two polynomial. The rank-Hall step first reduces
this example to the empty core, where the fingerprint is 1.

The finite verifier explicitly enumerates every monomial coefficient of (9.1)
on small cores, using separate occurrence variables. It verifies nonzero iff
SAT and singleton recovery. This is an independent finite audit of Lemma 3;
it does not implement or prove the 2^k evaluation bound.

## 10. Verification record

Run:

    python verify_rank_core.py

The exact suite covers all 64 formulas with d=0,t=3; all 4096 formulas with
d=1,t=3; all 4096 formulas with d=2,t=2; 1200 seeded random formulas with d<=6,
t<=7; 240 invertible affine coordinate changes; and 240 affine restrictions.
The reference rank oracle enumerates vector spans as sets instead of using the
implementation's Gaussian routine. It enumerates all clause subsets to find
the true maximum deficiency and the intersection of all maximizers.

For every checked core point it verifies the affine section, projection
identity, outside-clause satisfaction, and preservation of individual core
truth bits. For every satisfying core point it checks existence and the
fiber-size lower bound. The formal fingerprint equivalence is checked in 9936
of these instances, together with the raw x OR y counterexample. Chain controls
include dimension 24 and core size 25, for both NO and unique-YES formulas.
See `rank_core_results.json` for the machine-readable PASS result.

Finite checking supports implementation correctness but does not establish the
unbounded theorems by itself. No proof-assistant verification of this code or
this note has been performed.

## 11. Deficiency one need not provide a sparse affine direction

One tempting transfer from ordinary bounded-deficiency CNF would seek a
coordinate occurring in few clauses, perhaps after a linear change of basis.
The following control rules out that structural guarantee for parity clauses.

**Theorem.** For every r>=15, with m=r+1 there are rank-two matrices
B_1,...,B_m in F_2^{2 by r} such that:

1. Every proper J subset [m] has dim(sum_{j in J} rowspan B_j)>=|J|.
   The full family has rank r, maximum deficiency one, and C_min=[m].
2. Every nonzero v in F_2^r has B_j v !=0 for more than m/8 indices j.
3. The affine clauses B_j z+(1,0) !=0 are all satisfied by z=0.

Thus in every invertible affine coordinate system each individual coordinate
occurs in linearly many clauses, even though a satisfying assignment is known.
This is a limitation of sparse-coordinate arguments, not a time lower bound.
Auxiliary-variable encodings and more general nonlinear representations are
outside this obstruction's scope.

**Proof.** Choose all 2m rows independently and uniformly in F_2^r.

For a specified nonempty proper J of size j, its 2j rows have rank less than j
only if all lie in some (j-1)-dimensional subspace. The number of such subspaces
is at most

    4 * 2^((j-1)(r-j+1)).

This standard elementary counting bound follows from the Gaussian-binomial
product; its denominator product is greater than 1/4 (separate the factors
1/2 and 3/4 and use product_{h>=3}(1-2^-h)>=1-sum_{h>=3}2^-h=3/4).
The probability all 2j independent rows lie in a fixed such subspace is
2^(-2j(r-j+1)). Therefore

    Pr[Hall failure] <= 4 sum_{j=1}^r
           binom(r+1,j) 2^(-(j+1)(r-j+1)).                   (11.1)

Write m=r+1 and q=m 2^(-m/2). Substituting k=m-j, split the sum at k=m/2.
For k<=m/2 its terms are bounded by (q/2)^k. For k>m/2, put j=m-k;
the terms are bounded by 2^(-m/2) q^j. Consequently (11.1) is at most

    4 [ q/(2-q) + 2^(-m/2) q/(1-q) ].                       (11.2)

For m>=16, q<=1/16 and 2^(-m/2)<=1/256, so this is at most
257/960<1/3. If all proper Hall inequalities hold, any subfamily of size r
already has rank r, proving full rank as well.

For fixed v!=0, its m two-bit images are independent uniform elements of
F_2^2. Let A(v) be their number of nonzero values. For x=1/16, Markov's
inequality applied to x^{A(v)} gives

    Pr[A(v)<=m/8] <= [ ((1+3x)/4) x^(-1/8) ]^m
                  = (19 sqrt(2)/64)^m.

Union over fewer than 2^r=2^(m-1) nonzero directions gives

    Pr[some sparse direction] < (1/2)(19 sqrt(2)/32)^m < 1/2, (11.3)

since 19^2*2<32^2.

Finally, a random two-row block has rank less than two with probability

    1-(1-2^-r)(1-2^(1-r)) < 3*2^-r.

The chance that any block fails rank two is less than 3m 2^(-r), which for
m>=16 is at most 3/2048<1/6. The sum of the three bad-event bounds is strictly
less than one, proving existence. Choosing constants (1,0) yields the stated
zero witness without changing any row-space or direction property. Under
z=T y+z_0, coordinate i affects exactly those blocks with B_j T e_i!=0;
T e_i is nonzero, so the same linear lower bound applies in every basis. QED.

The supplied `verify_dense_directions.py` produces an exact r=15,m=16 control
at its first seeded sample. It checks all 65535 proper subfamilies and all
32767 nonzero directions. The minimum number of affected clauses is four,
while the known satisfying assignment is zero. The explicit rows and result
are saved in `dense_direction_results.json`.
