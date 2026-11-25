# Rank duality, spike controls, and deterministic quotient-center solvers

Date: 2026-11-26. Status: paper derivations plus exact implementation checks.
General P versus NP remains unresolved. The finite checks below do not replace
the proofs. Binary spikes and matroid critical numbers are classical objects;
the project contribution here is their explicit use as affine-clause controls,
the rank-duality accounting, and the discoverable quotient-center algorithms.

## 1. The rank-deficiency parameter in the original wiring coordinates

Let A have 2t columns, grouped into t two-column blocks, and let R=rank(A).
Suppose As=b is consistent. A kernel basis K parameterizes its solutions as
s=s0+Kz. For a block subset J, let K_J denote the rows of K in those blocks,
and let A_I denote the columns of A in blocks I. Then

\[
\operatorname{rank}K_J
=\dim\ker A-\dim\ker A_{J^c}
=2|J|-R+\operatorname{rank}A_{J^c}.
\tag{1}
\]

The first equality is rank-nullity for the coordinate projection of ker A
onto J. Its kernel consists exactly of vectors supported on J^c that lie in
ker A, hence has dimension 2|J^c|-rank(A_{J^c}). No assumption of full row
rank or nondegenerate individual blocks is needed.

Consequently, writing delta_K for the maximum rank deficiency of the affine
clauses after Gaussian elimination,

\[
\boxed{
\delta_K^*
=R-t+\max_{I\subseteq[t]}
\bigl(|I|-\operatorname{rank}A_I\bigr).
}
\tag{2}
\]

This identity distinguishes the kernel constraint planes from the original
contribution planes. They cannot be interchanged when discussing rank or
small-subfamily independence.

### The coloring hard family

The Round 8 coloring construction has one two-bit block for every vertex and
every edge, with equations c_u+c_v+e_uv=0. Its t=|V|+|E| blocks give a wiring
of rank R=2|E|, since each edge block contributes its own identity columns.
Taking I empty in (2) proves

\[
\delta_K^*\ge |E|-|V|.
\tag{3}
\]

On the minimum-degree-three hard family, |E|>=3|V|/2, and therefore
delta_K*>=|V|/2. An algorithm exponential in delta_K* is consequently not
a polynomial-time algorithm on these NP-complete controls. The conclusion
does not use any unproved lower bound or separation.

## 2. An infinite minimally unsatisfiable deficiency-one family

Fix r>=3. In F2^r write v=e1+...+er, and form the 2r+1 distinct points

\[
S_r=\{e_i,e_i+v:1\le i\le r\}\cup\{v\}.
\tag{4}
\]

These are the standard columns of the binary r-spike Z_r. The odd/even
critical-exponent distinction reconstructed below is classical; see Oxley
(1987), Section 4, Theorem 4.2. For variables
x,y in F2^r, impose one width-two affine clause for every a in S_r:

\[
(a\cdot x)\lor(a\cdot y)=1.
\tag{5}
\]

Its normal plane is L_a=span{(a,0),(0,a)}. For a subset J of spike points,

\[
\rho(J)=2\operatorname{rank}_{\mathbb F_2}\{a:a\in J\}.
\tag{6}
\]

### 2.1 Exact maximum deficiency and its unique core

For a point subset J, let p count legs {e_i,e_i+v} met by J, let d count
legs for which both points are selected, and let epsilon indicate selection
of the tip v. Thus |J|=p+d+epsilon.

If d+epsilon>0, v belongs to span(J). When p<r the rank is p+1; when p=r
it is r. For p<r,

\[
|J|-2\operatorname{rank}(J)=d+\epsilon-p-2\le-1.
\]

For p=r, the deficiency is d+epsilon-r, which is at most one and is one
only when d=r and epsilon=1, namely J=S_r.

If d=epsilon=0, at most one point from each leg is selected. These points
are independent for p<r: a dependence would express v using fewer than r
coordinate vectors. For p=r, the representing matrix is I+v sigma^T for
some binary sigma, so its rank is r or r-1. Hence its doubled deficiency
is at most 2-r<=-1.

The empty subset has deficiency zero. We have proved

\[
\boxed{\delta^*=1,\qquad
\text{the unique maximum-deficiency subfamily is the whole formula}.}
\tag{7}
\]

The core rank 2r grows without bound. Every local plane has dimension two,
and distinct local planes intersect only at zero. This rules out bounding
core rank by a function of deficiency alone, even in this structured class.

### 2.2 Satisfiability and counting

Set h_i=(x_i,y_i) in F2^2 and A=sum_i h_i. The constraints are

\[
A\ne0,\qquad h_i\ne0,\qquad h_i+A\ne0\quad(1\le i\le r).
\tag{8}
\]

For fixed A!=0, choose B outside span(A). Each h_i must lie in
{B,B+A}. Consequently

\[
\sum_i h_i=(r\bmod2)B+
\left(\#\{i:h_i=B+A\}\bmod2\right)A.
\tag{9}
\]

It equals A if and only if r is even and the displayed count is odd.
Thus the formula is UNSAT for odd r and SAT for even r. Its number of
solutions is

\[
\boxed{0\text{ for odd }r;\qquad 3\,2^{r-1}\text{ for even }r.}
\tag{10}
\]

For odd r, deleting any one clause makes it satisfiable:

* Delete the tip clause: choose nonzero h_i summing to zero. Use the three
  distinct nonzero labels once and fill the remaining even number of slots
  with equal pairs.
* Delete h_i!=0: choose A!=0, set h_i=0, and select an odd number of B+A
  among the remaining even number r-1 of labels.
* Delete h_i+A!=0: set h_i=A and set every remaining h_j=B.

This proves minimal unsatisfiability, with explicit witnesses for every
single-clause deletion. It also provides a short parity refutation despite
unbounded core rank. The r=3 instance is the seven-point Fano construction.

## 3. Arbitrary affine shifts still have a constant-state solver

Allow arbitrary forbidden labels p_i,q_i,c in F2^2:

\[
h_i\ne p_i,\qquad h_i+A\ne q_i,\qquad A\ne c,
\qquad A=\sum_i h_i.
\tag{11}
\]

For each of the three allowed values a of A, the ith label lies in
F2^2\{p_i,q_i+a}, a set of size two or three. A dynamic program for the
running sum of h_i has four states. It checks whether the final sum equals
a and records predecessors. This solves all affine shifts, not just the
homogeneous parity example.

## 4. Discovering a broader common-tip class

The preceding solver generalizes to a structure recognizable from the
input normal planes, without knowing a spike coordinate system.

Input: an odd number t=2p+1 of rank-two clauses

\[
B_jz\ne c_j,\qquad B_j\in\mathbb F_2^{2\times n}.
\]

Let R be the rank of all clause normals. A **common-tip decomposition**
consists of one input normal plane T, with every other plane disjoint from
T, and a pairing (i,j) of the remaining planes satisfying

\[
\dim(T+L_i+L_j)=4.
\tag{12}
\]

We do not require L_i and L_j to be disjoint from each other.

### 4.1 Polynomial discovery

Enumerate the t choices of the input tip. Reject a candidate if some other
plane meets it nontrivially. On the other t-1 planes form the compatibility
graph with an edge exactly when (12) holds. Find a maximum matching in this
general graph by the standard polynomial matching algorithm. A perfect
matching is a decomposition. Otherwise try the next tip.

All tests are ranks of explicit binary matrices. The implementation uses
NetworkX's general-graph maximum-cardinality matching routine; it does not
enumerate pairings. Any perfect matching obtained in this way is valid for
the normalization and state bound below. Failure returns UNSUPPORTED.

### 4.2 Normalize each pair

Choose the two supplied tip forms as a vector-valued linear map a=Tz.
For a compatible pair, the four rows of (B_i,T) are independent and span
the rows of B_j. Compute 2-by-2 matrices P_i,Q_i with

\[
B_j=P_iB_i+Q_iT.
\tag{13}
\]

P_i is invertible because L_j meets T trivially. Q_i need not be invertible.
Define Y_i=P_iB_iz. For fixed a, the two clauses become

\[
Y_i\notin\{P_ic_i,\ c_j+Q_i a\}.
\tag{14}
\]

Each allowed table has two or three labels. This normalization remains
valid after arbitrary invertible ambient changes and independent changes
of the two-form basis within every clause.

### 4.3 The only remaining coupling has dimension q=t+1-R

Let E map z to (Y_1,...,Y_p,a). Its row span equals that of all original
normals, so rank(E)=R. Its image is cut out by a basis N of
ker(E^T), with

\[
q=2p+2-R=t+1-R.
\tag{15}
\]

Writing the relations as sum_i N_iY_i+N_Ta=0, for each allowed tip value
run an additive DP in F2^q, adding N_iY_i for each local choice. The target
is N_Ta. Thus the total time and space, after polynomial discovery, are

\[
\boxed{2^q\operatorname{poly}(L),\qquad q=t+1-R\le\delta^*+1.}
\tag{16}
\]

The inequality follows by taking the full clause set in the definition of
maximum deficiency. Therefore the recognized class has a deterministic
FPT algorithm in maximum rank deficiency. In particular, when delta*<=1,
there are at most four syndrome states, regardless of ambient dimension.

The DP produces a joint tuple in im(E). Gaussian elimination recovers an
original z. Exact counting is also possible for this complete recognized
formula: every tuple in im(E) has 2^(n-R) preimages, so multiply the tuple
count by that factor. This counting claim must not be extended across the
general rank-core deletion, which preserves existence but need not preserve
fiber counts.

### 4.4 Scope and provenance

This is a restricted deterministic lift. It does not cover every
deficiency-one instance, since no theorem makes the common-tip perfect
pairing universal. Its bounded-syndrome DP is an established algorithmic
mechanism, now exposed after a discoverable change of representation.
It does not establish a general lower bound or P=NP.

## 5. A sparse satisfying control defeats raw uniform sampling

Deficiency one does not guarantee inverse-polynomial satisfying density,
even when all clauses have rank two and the unique maximum-deficient core
is the whole formula. Let n>=2, use variables z,x1,...,xn, and put
u=x1+...+xn. Consider

\[
((1+z)\lor u)\land((1+z)\lor(1+u))
\land\bigwedge_{i=1}^n(z\lor(1+x_i)).
\tag{17}
\]

The first two clauses force z=0; then every x_i=0. There is exactly one
satisfying assignment among 2^(n+1) candidates. All normal planes have
rank two. For a subfamily with both initial clauses and k<n later clauses,
the rank and clause count are both k+2, because the missing coordinates
keep u independent from the selected coordinate forms. With all n later
clauses, the rank is n+1 and the clause count n+2. Subfamilies containing
at most one initial clause have nonpositive deficiency. Therefore the
maximum deficiency is one, attained only by the whole formula.

This family is easy after a two-clause merge; it is not a hardness result.
It shows why a bounded-deficiency algorithm must exploit structure rather
than rely on the density of satisfying assignments under uniform sampling.
It lies outside the common-tip recognizer above, which correctly returns
UNSUPPORTED rather than UNSAT.

## 6. A stronger quotient-center construction

The common-tip matching formulation can be generalized and simplified.
Let U be an h-dimensional subspace of the total normal span, and project
each clause plane to the quotient by U. Group clauses whose projected
normal spaces are equal. A nonzero group has dimension k_c in {1,2}; the
zero-dimensional group consists of clauses depending only on U. Put

\[
s=\sum_c k_c,\qquad \sigma=t-s.
\tag{18}
\]

Choose a basis of U and lifts of a basis of each distinct quotient space.
Every original clause form has a unique expression in its group lift
coordinates and the center coordinates. After fixing the h center bits,
each group is represented by a table of at most four allowed labels; all
clauses in the group are evaluated on that same label. No enumeration
over a larger group table is required.

The joint map E from the original variable z to center plus group
coordinates has h+s rows. Its row span is exactly the original total
normal space: each selected lift belongs to that span, and conversely
each original normal is reconstructed from its group lifts and U.
Thus rank(E)=R and its image is specified by

\[
q=h+s-R=h+(t-R)-\sigma\le h+\delta^*-\sigma
\tag{19}
\]

independent linear relations. For each of 2^h center labels, the same
additive-syndrome DP over F2^q checks compatibility of the group labels.
The total cost is

\[
\boxed{2^{h+q}\operatorname{poly}(L).}
\tag{20}
\]

The DP also counts exactly and lifts an original-variable witness by
Gaussian elimination. As before, exact tuple counts are multiplied by
2^(n-R). This assertion concerns the complete formula on which the
algorithm is run, not an arbitrary existence-only core reduction.

### 6.1 Polynomial discovery of useful small centers

The implementation considers U=0 and every line or plane contained in
one input rank-two normal plane. There are at most 1+4t candidates.
Canonical Gaussian row reduction groups equal quotient spaces and
computes h,q for each candidate; it selects a minimum h+q center. This
requires no perfect-matching dependency and works with degenerate
rank-zero and rank-one clauses as well. Its resource cap returns UNKNOWN.

For any recognized candidate satisfying sigma>=h-1, a deficiency-one
input has q<=2. Since the searched centers have h<=2, both enumeration
and DP have constant state size. This is a deterministic polynomial
algorithm on a larger, effectively recognized subclass. No theorem says
every deficiency-one instance satisfies this condition.

For a common-tip paired system, take h=2. Paired planes have the same
projected space, and the tip itself projects to zero. Hence s<=t-1,
sigma>=1 and q<=delta*+1. The old compatibility graph is a union of
cliques corresponding to equal quotient planes; general graph matching
was sufficient but unnecessary. The earlier implementation is retained
as an independent reference, while the quotient-center solver is broader.

For the sparse satisfying family (17), take U=span(z), h=1. The two
initial clauses project to the same line span(u), while each later
clause projects to span(x_i). Thus s=n+1, sigma=1 and q=1. The unique
satisfying assignment is recovered with two center choices and two
syndrome states despite its exponentially small uniform probability.

### 6.2 A control beyond the original common-tip class

In four variables, take the five normal pairs and forbidden labels

\[
((2,7),3),\ ((14,13),3),\ ((5,14),1),\ ((2,1),2),\ ((11,1),0),
\]

where integers encode binary normals with the least significant bit
first. The root's independent search supplied this deficiency-one UNSAT
control. The old common-tip recognizer returns UNSUPPORTED. The quotient
center U=span{1,10} has h=2, s=4, q=2 and decides UNSAT exactly. This
demonstrates a strict extension of the first recognizer, not universality.

## 7. Verification and source pointers

`verify_audit_spike_geometry.py` independently checks rank duality on random
binary matrices and every block subset; checks all deficiency subsets and
all Boolean assignments for spikes of ranks 3 through 7; checks every
single-clause deletion for odd ranks in that range; compares arbitrary
affine shifts and scrambled coordinates against exhaustive counting; and
solves a rank-100 spike without enumerating its 2^200 assignments. It also
checks the unique-solution full-core controls for n=2,...,8, cross-checks
the quotient-center solver on 168 arbitrary small formulas including
degenerate clauses, and finds the unique solution of the n=100 sparse
control without enumerating its 2^101 assignments.
See `audit_spike_verification.json` for the actual run record.

Primary sources for the classical objects and mechanisms:

* A. E. Brouwer, *An inequality in binary vector spaces*, Discrete Math.
  59 (1986), 315-317: https://ir.cwi.nl/pub/2507/2507D.pdf . Its main theorem
  bounds the normal rank of an irredundant affine cover by one less than
  the number of covering subspaces.
* *On the structure of spikes*: https://arxiv.org/abs/1810.08416 . The
  spike family itself is classical; no novelty is claimed for its columns.
* J. G. Oxley, *The binary matroids with no 4-wheel minor*, Trans. Amer.
  Math. Soc. 301(1) (1987), 63-75, Section 4, Theorem 4.2:
  https://www.math.lsu.edu/~oxley/bin_no_4_wheel.pdf . This includes the
  odd/even critical-exponent behavior of binary spikes.
* J. Geelen and P. Nelson, *Odd circuits in dense binary matroids*:
  https://www.math.uwaterloo.ca/~apnelson/oddcycles.pdf . The standard
  critical-number formulation connects two simultaneous parity forms to
  a codimension-two flat avoiding the represented point set.
* J. Edmonds, *Paths, trees, and flowers*, Canad. J. Math. 17 (1965),
  449-467, is the classical general-graph matching antecedent.

The exact source/classification search and the separate November 2026
rank-deficiency preprint audit are recorded in `literature_audit.md`.

## 8. A cyclic-cover control beyond all tested small-center shortcuts

The following seven-clause example is adapted from the established
seven-coordinate exception in James Aaronson, Carla Groenland and Tom
Johnston, *Cyclically covering subspaces in F2^n*, JCTA 181 (2021), 105436,
Observation 3.10 and Proposition 4.1:
https://tomjohnston.co.uk/papers/cyclically-covering-subspaces.pdf .
The underlying cyclic-cover example is theirs; the explicit rank-deficiency,
center and complementarity accounting below is reconstructed here.

Let C be the adjacency matrix of the directed graph on Z/7Z with arcs
i -> i+1 and i -> i+2, and put A=I+C. Consider

\[
K(A)=\{w\in\mathbb F_2^7:w_i(Aw)_i=0\text{ for every }i\}.
\tag{21}
\]

Every nonzero vector in K(A) has weight four. Here is a direct proof,
independent of enumeration. At each position with w_i=1, the constraint
requires w_(i+1) and w_(i+2) to differ. Consequently a nonzero cyclic word
has neither 00 nor 111: a run of at least two zeros would be preceded by
a forbidden 100, and 111 violates the constraint directly. Between successive
zeros there are therefore one or two ones. If z is the number of zeros,
then 2z<=7<=3z, forcing z=3 and weight four. The all-zero word is the only
remaining case. Hence

\[
\mathbf1^Tw=0\qquad\text{for every }w\in K(A).
\tag{22}
\]

Restrict to the affine hyperplane sum_i w_i=1 by setting
w_6=1+sum_(i=0)^5 w_i. The seven complementarity constraints become the
following affine avoidance clauses in six variables, in the same
(normal_0,normal_1,forbidden_label) encoding used by the implementation:

```text
(1, 7, 3), (2, 14, 3), (4, 28, 3), (8, 56, 3),
(16, 15, 1), (32, 30, 1), (63, 60, 0).
```

This formula is UNSAT by (22). Its total normal rank is six and its number
of clauses is seven. The first normals are the six coordinate vectors and
their sum, so every proper subset of the first normals is independent.
Thus every proper clause subfamily has rank at least its size, while the
whole family has deficiency one. The unique maximum-deficient core is the
entire formula.

Exact finite checks establish the following useful scope controls:

* Every nonzero variable direction touches at least three clauses.
* The paired alternating-form normal matrix is nonzero, with integer rows
  [42,1,40,5,32,21]. Thus the isotropic criterion does not apply.
* Among the polynomially searched input-plane centers, the minimum h+q is
  eight, attained by U=0 with q=8.
* Exhaustive enumeration of all 715 ambient centers of dimension at most
  two gives no center satisfying sigma>=h-1. The best ambient center has
  h=2,q=4; U=span{1,28} is one example.

The last search is an exponential finite audit, not the discovery algorithm.
These facts disprove the proposed union of low-occurrence, isotropic and
dimension-at-most-two high-savings-center criteria. They do not establish
hardness: the cyclic-word argument is a short exact refutation.

### 8.1 A growing nonsymmetric strongly connected control

For any m>=1, replace each of the seven vertices by m vertices and put

\[
A_m=I_{7m}+C\otimes J_m,
\tag{23}
\]

where J_m is the all-ones matrix. This matrix has one strongly connected,
nonsymmetric off-diagonal block. Given w in K(A_m), define the seven group
parities p_g=sum_(a=1)^m w_(g,a). If p_g=1, at least one selected coordinate
in group g imposes p_(g+1)+p_(g+2)=1. Therefore p belongs to K(A), and

\[
\sum_{g,a}w_{g,a}=\sum_g p_g=0.
\tag{24}
\]

Conversely, any p in K(A) lifts by choosing one coordinate in each group
with p_g=1 and no coordinates in groups with p_g=0. Thus the projected
feasible set is exactly K(A). For the uniform parity target this is an
exact reduction to seven residual bits, with a direct witness lift.

Restriction to sum_(g,a)w_(g,a)=1 gives 7m affine clauses on 7m-1 variables,
total normal rank 7m-1, and unique full maximum-deficient core of deficiency
one: the restricted coordinate normals form a single circuit, so every
proper subset is independent. The UNSAT decision still has the constant
seven-parity proof. This supplied grouping is not an intrinsic hardness
example, and its size is not a lower bound on decision complexity.

A useful subsequent lift is effective discovery of such parity quotients
from binary twin classes of A-I, or a more general equitable partition with
exact linear parity interfaces. The complete-bipartite, no-internal-arc
structure used in (23) must be verified; an ordinary equitable partition
alone does not justify the projection. A nonuniform target e requires extra
within-group information: e^Tw need not be determined by the seven group
parities. No general quotient-discovery algorithm is claimed here.

`audit_cyclic_cover_control.py` reproduces the seven-coordinate checks and
the complete dimension-at-most-two center search, and independently checks
the parity projection on the m=2 blowup. Its run record is
`cyclic_cover_control_verification.json`.
