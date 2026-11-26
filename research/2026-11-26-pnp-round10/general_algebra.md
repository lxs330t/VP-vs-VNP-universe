# General algebra: singular-safe fingerprints and odd rainbow circuits

Date: 2026-11-26. This is the independent general-algebra branch and audit of
the Round 10 production solver. The evaluator and witness extraction are exact
and deterministic once a nonzero fingerprint evaluation is supplied. Finding
such an evaluation uses randomization in the general solver. No deterministic
general polynomial-time decision algorithm is established.

The randomized parameterized result already has an antecedent in OpenAI Codex
and Yichuan Wang, *Solving affine-clause satisfiability by maximum rank
deficiency*, airaxiv 2611.0031, November 23, 2026. The present derivation makes
the deficiency-one numerical evaluator singular-safe by an explicit rank
analysis and implements the complete complementarity witness extraction.
It is an independently reconstructed and checked algorithmic interface, not
a priority claim for randomized tractability.

Primary source:
<https://airaxiv.com/papers/view/2611.0031/?next=/papers/>.
The actual PDF was retrieved in this round and is cached outside the
repository. Its regular-pivot formula is consistent with the full-rank branch
below; the argument here also treats the singular numerical branches directly.

## 1. A parity fingerprint with one excess factor

Let F be any field of characteristic two. Let B be an (r+1)-by-r matrix over F,
with rows b_i, and let c_i be arbitrary elements of F. Define

\[
 Z(B,c)=\sum_{z\in\mathbb F_2^r}\prod_{i=0}^{r}(c_i+b_i z).
\]

The summation domain is binary even when the coefficients lie in a larger
field. For a monomial in the coordinates of z, its sum over the binary cube is
one exactly when every variable appears with positive exponent. Each factor
is affine, so only terms of total degree r and r+1 contribute.

The degree-r terms choose one constant and use each of the r variables once.
The degree-(r+1) terms choose no constant and repeat exactly one variable.
In characteristic two the permanent and determinant of a scalar matrix agree.
Therefore, writing B_{-i} for a deleted row and B_{-i,-k;-j} for two deleted
rows and a deleted column, we have the division-free identity

\[
\boxed{
 Z(B,c)=\sum_i c_i\det B_{-i}
 +\sum_{j=1}^{r}\sum_{i<k}
       B_{ij}B_{kj}\det B_{-i,-k;-j}.
}\tag{1}
\]

For r=0 the answer is c_0. For positive r, (1) immediately proves that Z=0
when rank B is at most r-2. The apparent large minor sum in the remaining
cases reduces to cubic field-operation cost.

## 2. The full-column-rank branch

Suppose rank B=r. Select r independent rows D, and write the omitted row as
b_a=alpha^T D. Permute the selected rows into the same order in all formulas.
The constant part of (1) is

\[
 \det D\left(c_a+\sum_i\alpha_i c_i\right).
\]

The collision part is linear in the omitted row. Replace that row by each
selected row D_i in turn. The two corresponding linear factors are then equal,
and their product is the square of a linear form. Characteristic two removes
all cross terms. After Boolean reduction, the repeated factor becomes the
linear form with coefficients D_{ij}^2. Its contribution is the determinant
of D with row i replaced by that squared row. The row-replacement determinant
identity gives

\[
\boxed{
 Z(B,c)=\det D\left[
 c_a+\sum_i\alpha_i c_i
 +\sum_i\alpha_i\sum_j D_{ij}^{2}(D^{-1})_{ji}
 \right].
}\tag{2}
\]

The last diagonal is that of D^{(2)}D^{-1}, where D^{(2)} means entrywise field
squaring. Integer squaring, matrix squaring, and entrywise field squaring must
not be confused. Rank-profile elimination, inversion, alpha, and the diagonal
calculation use O(r^3) field operations.

## 3. The singular rank-(r-1) branch

Suppose rank B=r-1. Select an invertible (r-1)-square minor M by omitting rows
a,b and column c. Normalize a left-null basis p,q and a right-null vector v by

\[
 p_a=q_b=v_c=1,\qquad p_b=q_a=0.
\]

All these vectors are obtained by solving against M. In particular, the
left-null space has dimension two and the right-null space dimension one.
The maximal minors factor as

\[
 \det B_{-i,-k;-j}
 =\det M\,(p_iq_k+p_kq_i)v_j.
\tag{3}
\]

One proof is to use a row and column rank factorization of B. Its maximal
row minors give the alternating two-form of the two-dimensional left kernel,
and its maximal column minors give the right-kernel coordinate. The normalizing
minor with omitted rows a,b and column c fixes the scale to det M. Equivalently,
expansion after expressing every row and column through M proves (3) directly.

For any column u of B, both p^Tu and q^Tu vanish. Expanding their product in
characteristic two yields

\[
 \sum_{i<k}(p_iq_k+p_kq_i)u_iu_k
 =\sum_i p_iq_i u_i^2.
\tag{4}
\]

All the r-square minors in the constant part of (1) vanish. Substituting
(3)-(4) into the collision part gives

\[
\boxed{
 Z(B,c)=\det M\sum_i p_iq_i\sum_j v_j B_{ij}^{2}.
}\tag{5}
\]

This is again O(r^3) field operations and is valid for every singular
rank-(r-1) matrix, without a promise about randomly chosen pivots. Equations
(1)-(5) completely cover all numerical inputs of the required shape.

### A necessary singular-field control

Over F_4, let omega^2+omega+1=0, take r=2, c=0, and let all three rows of B
equal (1,omega). Then rank B=1, yet

\[
 Z(B,0)=\sum_{z\in\mathbb F_2^2}(z_1+\omega z_2)^3
 =\omega+\omega^2=1.
\]

For p=(1,1,0), q=(1,0,1), v=(omega,1), equation (5) gives the same answer.
Thus a numerical evaluator that returns zero whenever B fails full column
rank is incorrect over an extension field. Over F_2 alone the rank-(r-1)
branch does vanish because B_{ij}^2=B_{ij}; that special fact cannot be carried
over to the random extension-field weights.

## 4. Why the general complementarity fingerprint is nonzero exactly on YES

For A in F_2^{n-by-n} and nonzero e, set

\[
 K(A)=\{x:x_i(Ax)_i=0\text{ for all }i\}.
\]

Parameterize the affine hyperplane e^Tx=1 by x=x_0+Tz, z in F_2^{n-1}.
The two truth literals in clause i are

\[
 \ell_i(z)=1+x_i,\qquad m_i(z)=1+(Ax)_i.
\]

Introduce independent variables lambda_i,mu_i and define the polynomial

\[
 \mathcal Z(\lambda,\mu)
 =\sum_{z\in\mathbb F_2^{n-1}}
   \prod_{i=1}^{n}(\lambda_i\ell_i(z)+\mu_i m_i(z)).
\tag{6}
\]

It has total degree n and is homogeneous of degree one in each weight pair.
If no odd complementary point exists, every binary z has one clause with
both truth literals zero, so every summand is zero and the polynomial vanishes.

For the converse, choose an odd complementary x with inclusion-minimal support
S. It lies in the kernel of A[S]. That kernel has dimension one: if it had
dimension at least two, the functional e_S would have a nonzero kernel vector
u within ker A[S]. Then x+u would be another odd complementary vector supported
on a proper subset of S. This contradicts minimality. This argument also
shows that the unique nonzero kernel vector is the all-ones vector on S.

Select m_i for i in S and ell_i for i outside S. The selected truth equations
equal to one say

\[
 x_{S^c}=0,\qquad A[S]x_S=0,\qquad e_S^Tx_S=1.
\]

They have exactly one solution. Hence the coefficient of the corresponding
weight monomial in (6) is one. We have proved, without requiring a critical
core or invoking a SAT oracle,

\[
 \mathcal Z\not\equiv0
 \quad\Longleftrightarrow\quad
 \exists x\in K(A):e^Tx=1.
\tag{7}
\]

This is also consistent with the full-rank matched-core argument from the
rank-deficiency preprint. The minimal-support proof gives a direct completeness
check for arbitrary A and e in the production interface.

## 5. Deterministic extraction after one nonzero evaluation

Suppose numerical weight pairs give a nonzero value of (6). Keep the other
pairs fixed and focus on one pair. Homogeneity gives

\[
 \mathcal Z(\lambda_i,\mu_i)
 =\lambda_i\mathcal Z(1,0)+\mu_i\mathcal Z(0,1).
\]

At least one of the two endpoint evaluations is nonzero. Fix that endpoint
and continue. After at most 2n endpoint evaluations, every factor is one of
the original binary truth literals and the fingerprint is still nonzero.
The final value is one, the parity of the number of solutions of a linear
system on n-1 binary variables. A binary affine linear system has either
zero solutions or a power of two. Thus parity one means it has exactly one
solution. Gaussian elimination finds it and x=x_0+Tz restores the original
complementarity witness.

The original equations and odd functional are checked before returning SAT.
No additional randomization is used during extraction. With the cubic
evaluator, this stage costs O(n^4) field operations plus binary elimination.

Uniform independent weights in a field F_q yield, by the standard
Schwartz-Zippel bound, a probability at most n/q of evaluating a nonzero
fingerprint to zero. Taking q at least 2n makes t independent misses have
probability at most 2^{-t}. Such a miss is NOT_FOUND, not a deterministic
UNSAT certificate. The zero target e=0 is a separate immediate NO case.

## 6. A precise signed rainbow-circuit formulation

Let M=[A I] be the binary matrix whose columns are grouped into pairs
(A_i,unit_i). Here A_i denotes column i, not row i. Put parity label e_i on
A_i and zero on unit_i. A kernel dependency of M has the form (x,Ax).
It uses at most one member of each pair exactly when x is complementary.
Its parity label is e^Tx.

Every nonempty binary dependence is a disjoint union of circuits. Therefore
an odd rainbow dependence contains an odd rainbow circuit, and conversely
an odd rainbow circuit supplies a complementary witness. Consequently

\[
 \exists x\in K(A):e^Tx=1
 \quad\Longleftrightarrow\quad
 M\text{ contains an odd-labeled rainbow circuit}.
\tag{8}
\]

The distinguished-element version appends the label as a new row and adds
u=(0,1) as a column with a fresh color. It asks for a rainbow circuit containing
u. The distinguished-element requirement is essential.

Berczi and Schwarcz, *Rainbow and monochromatic circuits and cocircuits in
binary matroids*, Discrete Mathematics 345 (2022), article 112830,
<https://arxiv.org/abs/2012.05037>, give an unpointed rainbow-circuit or
monochromatic-cocircuit alternative. Their ordinary alternative does not
preserve the parity label or force the distinguished element into the circuit.
The literature branch read the actual paper and found no such strengthened
claim there. Deterministic linear matroid parity is an available tool, but
equation (8) is not itself a proved reduction to matroid parity.

Indeed, existence of some nonzero complementary point is elementary: a zero
diagonal supplies a singleton; if all diagonal entries are one, a shortest
directed cycle in the off-diagonal support graph is chordless and supplies a
complementary cycle indicator. If that graph is acyclic, no nonzero point can
satisfy the implication that every selected vertex has a selected outneighbor.
The odd target, rather than ordinary circuit existence, contains the residual
difficulty.

## 7. Independent checks and remaining boundary

general_algebra.py was written independently of fingerprint_solver.py and
compared with the definition by direct binary-cube summation. The verification
suite exhausts all coefficient matrices and constants through r=3 over F_2
and through r=2 over F_4. It also checks every rank stratum over F_4, F_8 and
F_16 through r=8, compares against the division-free minor expansion, and
cross-checks the production evaluator.

For all binary matrices of orders one through three and every nonzero target,
the suite checks the odd-rainbow equivalence. It compares the production
fingerprint to direct summation in the original x coordinates, so the affine
parameterization is tested independently. Every extracted source witness is
checked against the original equations. Exact counts and outcomes are in
general_algebra_results.json.

The missing universal deterministic step is now particularly explicit: find
a nonzero evaluation of the structured polynomial (6), or certify that it is
identically zero, without the random sampling step. Neither the numerical
singular-safe evaluator nor the short final witness solves that construction
problem automatically. No unrestricted P-versus-NP consequence follows from
the completed randomized interface.

## 8. Why the immediate matroid-intersection rank test is vacuous

Let M' denote the lifted columns (A_i,e_i),(unit_i,0), and let P be the
partition matroid allowing at most one element from each original pair.
Let u=(0,1). The unit-column transversal has size n and is independent both
in M' and in the contraction M'/u. Since P has rank n, for every input

\[
 \max\{|I|:I\in\mathcal I(M')\cap\mathcal I(P)\}
 =\max\{|I|:I\in\mathcal I(M'/u)\cap\mathcal I(P)\}=n.
\tag{9}
\]

Adding u as an element of a fresh color makes the maximum size n+1 for every
input, since the unit columns together with u are independent. These rank
comparisons therefore cannot decide the target.

There is nevertheless an exact full-transversal formulation. A YES instance
has a full transversal T that is independent in M' and spans u. To prove this,
use the minimal odd support S from Section 4 and select A_i for i in S and
unit_i otherwise. Its top n-by-n matrix has rank n-1 because its remaining
principal kernel is ker A[S]. The appended e row increases rank to n because
it is nonzero on that kernel. The corresponding lifted dependence spans u.
Conversely, a full transversal that spans u gives an odd rainbow dependence
and hence a complementary witness. Thus the unresolved condition is

\[
 \exists T:\quad T\text{ is a full independent transversal of }M',
 \qquad u\in\operatorname{span}T.
\tag{10}
\]

Maximizing the common independent-set size does not enforce the second part
of (10). It is a membership condition in the span of one compatible selection,
not the span of the union of separately available elements.

A related parity-contraction test has the opposite quantifier. If a linear
matroid parity instance has maximum matching size nu, then quotienting its
representation by a nonzero vector u, while retaining the same paired ground
set, leaves that maximum equal to nu exactly when
some maximum matching has span excluding u. Indeed, an independent union of
nu pairs retains its rank 2nu after contraction exactly in that case. Thus
a drop in the maximum detects that u lies in the span of *every* maximum
matching. It does not detect membership in the span of *some* maximum
matching. This observation blocks that specific direct invocation of the
parity algorithm, while leaving richer constructions open.

### Arbitrarily large simultaneous exchanges can be necessary

Take A=I+C_n, where C_n is a directed cycle permutation and n>=2, and let
e be any unit vector. Its complementary vectors are exactly zero and the
all-ones vector: selecting a vertex forces selection of its successor.
Hence this is an easy YES family.

Every proper principal submatrix A[S] is nonsingular, since the induced
off-diagonal digraph on a proper set has no cycle. The full matrix has nullity
one, generated by the all-ones vector. Starting from the unit-column
transversal, a full transversal that flips to A-columns on S therefore spans
u exactly when S is the full vertex set. Every proper flip set fails the
target-spanning condition.

This refutes a universal rule that tries only a bounded number of simultaneous
pair exchanges from that initial transversal. It is not a lower bound for
adaptive pivot algorithms, which can recognize the directed cycle immediately,
nor does it rule out a more sophisticated reduction to linear matroid parity.

The contrast A=I_n, with the same nonzero target, is NO, while both maximum
intersection ranks in (9) remain n. The finite verifier checks both controls
and the precise lifted ranks; it never treats a failure of this rank-gap test
as inherent computational hardness.
