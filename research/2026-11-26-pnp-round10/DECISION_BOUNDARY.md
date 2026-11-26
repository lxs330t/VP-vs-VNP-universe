# One parity target, joint syndromes, and the P-versus-NP boundary

Date: 2026-11-26. The general single-functional complementarity problem now
has a fully implemented one-sided randomized polynomial search algorithm in
this project. Randomized tractability has the prior rank-deficiency antecedent
identified in Round 9. A universal deterministic polynomial procedure remains
unproved here. This note explains precisely why even such a deterministic
single-target procedure would not, by itself, decide arbitrary SAT.

## 1. All single-functional answers reveal exactly a linear span

For K(A)={x:x_i(Ax)_i=0 for every i}, define

\[
H_A(e)=\bigvee_{x\in K(A)}[e^Tx=1].
\]

Then

\[
H_A(e)=0\iff e\in\operatorname{span}(K(A))^\perp.
\tag{1}
\]

Consequently the complete list of answers for every e determines the linear
span, but generally not the complementary set itself. An actual-solution
basis of that span suffices to recover a witness for every YES single target.
It does not guarantee that several requested parities hold on the same vector.

For example, let A=0 and B=[[0,1],[1,0]]. Both solution spans are F2^2, so
all nonzero single targets are YES. But K(A)=F2^2 while
K(B)={00,10,01}. The joint target x_1=x_2=1 distinguishes them.

This is a limitation of the fixed-A, single-functional summary. It is not a
lower bound against algorithms that modify A, introduce new representations,
or prove a different reduction. Those extra operations need their own proofs.

## 2. Multiple linear constraints already restore NP-completeness

Consider the generalized explicit-input problem

\[
\exists x:\quad x\in K(A),\qquad Cx=b.
\tag{2}
\]

It is in NP. It is NP-complete even when A is a direct sum of the fixed
symmetric two-by-two swap matrix

\[
J=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\tag{3}
\]

Here is an explicit reduction, equivalent to the established three-point
linear-wiring reduction in Round 8. Given a graph G=(V,E), make one two-bit
block y_v for each vertex and one block y_a for each edge. Set

\[
A=\bigoplus_{j\in V\cup E}J.
\]

Then y in K(A) means every block lies in {00,01,10}. Write
s_j=y_j+(1,1). These shifted labels lie in F2^2 minus zero, giving three
possible colors. For each edge a=uv, impose the two linear equations

\[
y_u+y_v+y_a=(1,1).
\tag{4}
\]

After the shift, this is s_a=s_u+s_v. The edge label is nonzero exactly when
s_u differs from s_v. Thus a solution of (2)-(4) is exactly a proper labeled
three-coloring of G, with its edge labels uniquely determined. The construction
has 2(|V|+|E|) variables and 2|E| linear constraints. The latter constraints
are independent, because each edge contributes a private two-bit block.

Graph 3-colorability is the only external hardness input. Primary reference:
Garey, Johnson and Stockmeyer, *Some simplified NP-complete graph problems*,
Theoretical Computer Science 1 (1976), 237-267,
<https://doi.org/10.1016/0304-3975(76)90059-1>.
The affine three-point mechanism is not claimed as new CSP theory.

For this same matrix A, EVERY nonzero single target e has a trivial unit-vector
witness, since every unit vector lies in K(A). Nevertheless imposing all rows
of C simultaneously is NP-complete. The problem is the shared witness required
by the joint readout, even though each block and each individual parity query
is easy. Matrix symmetry and constant block size do not remove this joint cost.

## 3. Where the one-excess-factor evaluator applies

On one affine parity hyperplane, n variables become r=n-1 free coordinates,
and the fingerprint has n=r+1 affine factors. Binary-cube summation in
characteristic two kills every monomial missing a free coordinate. Therefore
only two patterns survive: each variable once and one constant; or each
variable once and one variable repeated. This is the exact reason for the
cubic evaluator in general_algebra.md.

With q independent equations Cx=b, the free dimension instead becomes n-q,
while n factors remain. Up to q extra occurrences survive. The completed
one-collision formula does not apply unchanged. The external rank-deficiency
preprint handles a general maximum-deficiency parameter by a 2^k algorithm;
no uniform polynomial bound on k follows from the single-target construction.

This is a precise link to the original correlation-order motivation: useful
summation can annihilate most expansion terms, but the surviving joint
readout must still be computed. A short output or a cheap collection of
separate parity answers does not supply that joint computation.

## 4. A concrete obstruction to collapsing all random weights

For A=J and e=(1,1), put x=(1+z,z). The two clause pairs are (z,1+z)
and (1+z,z). Their fingerprint is

\[
\mathcal Z(\lambda_0,\mu_0,\lambda_1,\mu_1)
=\mu_0\lambda_1+\lambda_0\mu_1.
\tag{5}
\]

The instance is YES, but the specialization (lambda_i,mu_i)=(1,t) for both
clauses makes (5) identically zero over every characteristic-two field.
Thus a common scalar weight or its exhaustive univariate interpolation is
not a valid universal replacement for independent occurrence weights.
Choosing the pairs (1,0),(0,1) gives value one and a valid witness.

This counterexample does not rule out a different small explicit hitting set
with asymmetric weights. It specifies why the simplest proposed deterministic
specialization fails, even on a two-variable easy control.

## 5. The next genuinely stronger target

Two distinct tasks remain:

1. Derandomize the single-functional fingerprint, for example by a valid
   deterministic hitting construction, a target-preserving reduction to
   linear matroid parity, or a complete polynomial exchange procedure.
2. Preserve enough joint information to handle multiple parity constraints,
   without allowing the surviving representation, coefficient access, or
   readout to become exponential. The reduction above shows that a universal
   deterministic polynomial solution to this second task would imply P=NP.

Solving the first would close the current deficiency-one deterministic target.
It would not automatically close the second. No separation is proved by the
absence of either construction.

There is also a useful consistency check on proposed SAT reductions. The
single-functional language is in RP by the proved one-sided randomized
algorithm and is in NP by its explicit witness. A deterministic polynomial
many-one reduction from arbitrary SAT to that language would already imply
NP=RP, since RP is contained in NP. Such a reduction is therefore a substantial
additional claim, not a consequence of the algebraic normal form alone. After
derandomization, the same reduction would imply P=NP.
