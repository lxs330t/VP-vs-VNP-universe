# Structural audit: information lost by principal minors and unlabelled circuits

Date: 2026-11-26. All matrices and vector spaces in this note are over
\(\mathbb F_2\). Put

\[
K(A)=\{x:x_i(Ax)_i=0\text{ for every }i\}.
\]

The target problem is to decide whether some \(x\in K(A)\) satisfies
\(e^Tx=1\). These results audit candidate reductions; they are not
computational lower bounds. The constructions and proofs below were
independently derived in this research round. Global novelty is not claimed.

## 1. A transpose obstruction inside a single nonsymmetric component

**Proposition.** For every \(n\ge4\), there are two unit-diagonal, strongly
connected binary matrices having equal corresponding principal minors but
opposite answers to the target problem with the same functional
\(e=\mathbf1\).

**Construction.** Index coordinates from zero. Define \(A_n\) by

\[
(A_nx)_i=x_i+x_{i+1}\quad(0\le i<n-1),\qquad
(A_nx)_{n-1}=\sum_{i=0}^{n-1}x_i.
\tag{1}
\]

The second matrix is \(A_n^T\). Every diagonal entry is one. The
off-diagonal graph of \(A_n\) contains the directed chain
\(0\to1\to\cdots\to n-1\), and its final vertex points to every earlier
vertex. It is strongly connected; reversing every edge proves the same
for its transpose.

**Exact complementary set.** For \(i<n-1\), the equation
\(x_i(x_i+x_{i+1})=0\) says that \(x_i=1\) implies \(x_{i+1}=1\).
Consequently, every nonzero complementary vector is a suffix of ones.
The final coordinate is then one, so the last equation forces the length
of that suffix to be even. Conversely, every even suffix satisfies all
equations. Thus

\[
K(A_n)=\{0\}\cup
\left\{\mathbf1_{\{n-2j,\ldots,n-1\}}:
1\le j\le\lfloor n/2\rfloor\right\}.
\tag{2}
\]

Every member has even weight, and the target answer for \(A_n\) is NO.

For the transpose, set

\[
y=e_0+e_{n-2}+e_{n-1}.
\tag{3}
\]

This vector has odd weight. The only coordinates at which its
complementarity equations need checking are its three selected vertices.
The corresponding row evaluations of \(A_n^Ty\) are

\[
y_0+y_{n-1}=0,\qquad
y_{n-3}+y_{n-2}+y_{n-1}=0,\qquad
y_{n-2}+y_{n-1}=0.
\]

Here \(y_{n-3}=0\), including at \(n=4\). Thus \(y\in K(A_n^T)\), and
the transpose instance is YES.

Finally, for every principal index set \(S\),

\[
\det A_n[S]=\det(A_n[S]^T)=\det A_n^T[S].
\tag{4}
\]

This proves the proposition.

The smallest displayed pair is

\[
A_4=\begin{pmatrix}
1&1&0&0\\
0&1&1&0\\
0&0&1&1\\
1&1&1&1
\end{pmatrix},\qquad
K(A_4)=\{0000,0011,1111\},
\]

with coordinates written left to right as \((x_0,x_1,x_2,x_3)\).
The transpose has the odd witness \((1,0,1,1)^T\).

### Algorithmic meaning

An algorithm whose only input about \(A\) is its complete list of
principal minors cannot decide this target, even after restricting to a
single strongly connected component, unit diagonal and uniform target.
The obstruction is loss of orientation information, not a size bound on
the list. This strengthens the earlier reducible two-coordinate control.

It does not rule out an algorithm using the entries of \(A\), principal
minors of target-aware auxiliary matrices, or comparisons with rank-one
updates. In particular, it does not refute the exact support-inclusion
formulation in Round 9. No hardness conclusion follows: (2) decides every
target \(e\) for this family by checking only \(\lfloor n/2\rfloor\)
explicit vectors.

## 2. Strong unit-diagonal principal supports need not be a delta-matroid

Consider

\[
C=\begin{pmatrix}1&1&1\\1&1&1\\1&0&1\end{pmatrix}.
\tag{5}
\]

It has unit diagonal and a strongly connected off-diagonal graph. Its
nonsingular principal supports are exactly

\[
\mathcal F(C)=\{\varnothing,\{0\},\{1\},\{2\},\{1,2\}\}.
\tag{6}
\]

Indeed, each singleton minor is one; the \(\{1,2\}\) minor is one;
the other two-coordinate minors vanish; and the full determinant
vanishes because the first two rows coincide.

Take \(X=\{1,2\}\), \(Y=\{0\}\) and \(u=0\in X\triangle Y\).
For \(v=0,1,2\), respectively, the sets
\(X\triangle\{u,v\}\) are
\(\{0,1,2\},\{0,2\},\{0,1\}\). None belongs to \(\mathcal F(C)\).
This violates the symmetric-exchange axiom of a delta-matroid.

Therefore an arbitrary nonsymmetric principal-support system does not
acquire the delta-matroid property merely by eliminating zero diagonals
and splitting strongly connected components. Algorithms for symmetric or
skew-symmetric matrix representations require a further proved reduction.

As an even simpler unrestricted control, a three-cycle permutation matrix
has principal supports \(\{\varnothing,\{0,1,2\}\}\), which also fails
symmetric exchange. Matrix (5) matters because it lies inside the
intrinsic unit-diagonal class.

## 3. Finding any nonzero complementary vector is elementary

**Proposition.** There is a deterministic polynomial-time procedure to
decide whether \(K(A)\ne\{0\}\) and find a nonzero member when one exists.

If some \(A_{ii}=0\), the unit vector \(e_i\) is complementary. Otherwise
\(A\) has unit diagonal. Form the directed graph having an arc
\(i\to j\) for \(i\ne j\) whenever \(A_{ij}=1\).

If this graph has a directed cycle, choose a shortest one. Among its
vertices there can be no arc other than the cycle's successor arcs:
any additional arc, followed by the appropriate portion of the cycle,
would give a shorter directed cycle. Every selected vertex therefore has
one selected outgoing neighbour. Its diagonal contribution is also one,
so the indicator of the cycle is complementary.

If the graph is acyclic, every nonempty induced subgraph has a vertex
with no outgoing neighbour in it. For the indicator of that support,
the corresponding row evaluates to its diagonal entry one, contradicting
complementarity. These two cases are exhaustive.

This proposition distinguishes ordinary rainbow-circuit existence in
\([A\ I]\) from the actual **target-odd** rainbow-circuit problem. A
procedure finding an arbitrary nonzero complementary vector can return
only target-even vectors on a NO instance. Repeating it or contracting
such vectors needs an additional, label-preserving invariant.

## 4. The even-digraph terminology does not directly classify the target

For \(A=I+B\), where \(B\) is a loopless directed adjacency matrix,
the uniform-target condition asks for an **odd-cardinality induced
vertex set whose internal outdegrees are all odd**.

The classical even-digraph problem instead concerns directed circuits
with even total weight under binary arc weightings. Its quantifiers are
different: an even digraph has an even-weight directed circuit for every
such weighting. See Robertson, Seymour and Thomas, *Permanents, Pfaffian
orientations, and even directed circuits* (1999),
<https://thomas.math.gatech.edu/PAP/even.pdf>.

A directed simple cycle of either length three or length four is
non-even in that terminology: put weight one on exactly one of its arcs.
For our target, however, the only complementary supports of \(I+B\)
are empty and the whole cycle. The length-three instance is YES and the
length-four instance is NO. Thus even/non-even recognition, without a
new reduction, does not determine the answer.

Likewise the existence of an odd directed cycle is insufficient: its
vertex set can have additional internal arcs, which change the parity of
outdegrees. The transpose family in Section 1 also disproves the general
equivalence between existence of an odd-order all-odd-outdegree induced
subgraph and existence of an all-odd-indegree one. The Cayley-graph
inversion symmetry used in cyclic-cover arguments is an extra hypothesis.

## 5. Exact computation record

`audit_structural_obstructions.py` uses only integer bit operations and
Gaussian elimination over \(\mathbb F_2\). It exhaustively checks (2) for
orders 4 through 12, checks the odd transpose witnesses, compares all
principal minors for orders 4 through 9, verifies both delta-matroid
counterexamples, and checks the elementary nonzero criterion for every
binary matrix of orders 1 through 3. The analytic arguments above prove
the claims at arbitrary order; finite tests are independent error checks.

The machine-readable result is `audit_structural_obstructions_results.json`.
