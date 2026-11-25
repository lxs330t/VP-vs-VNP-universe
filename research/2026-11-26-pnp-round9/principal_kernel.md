# Principal kernels, pivot witnesses, and the unresolved PME bridge

Date: 2026-11-26. This is an exact reduction/audit note. It does not establish
a general deterministic polynomial-time solver for deficiency-one cores.

## 1. The complementarity target

For a binary square matrix A, let

\[
K(A)=\{x\in\mathbb F_2^n:x_i(Ax)_i=0\text{ for every }i\}.
\]

The deficiency-one normal form asks whether there is x in K(A) with
\(e^Tx=1\). Equivalently, it asks whether e fails to annihilate
\(\operatorname{span}K(A)\). The normal-form derivation is in
`deficiency_one.md`; this note starts from that exact target.

Write \(\iota_S\) for extension of a vector on S by zero outside S. Then

\[
K(A)=\bigcup_{S\subseteq[n]}\iota_S\ker A[S].                 \tag{1}
\]

If x is complementary, choose S=supp(x). Conversely, an extended kernel vector
only has active coordinates in S, where its product constraints vanish. Hence

\[
e\perp\operatorname{span}K(A)
\iff
e_S^T\in\operatorname{rowspan}A[S]\quad\text{for every }S.     \tag{2}
\]

This universal principal-submatrix condition is exact, but it is not itself a
polynomial algorithm.

## 2. A minimum odd witness has principal nullity one

Suppose there is an e-odd complementary vector. Choose one with inclusion-minimal
support S. Its restriction to S is the all-ones vector, and it belongs to
\(\ker A[S]\).

If that kernel had dimension at least two, the restriction of the nonzero
functional e_S to it would have a nonzero kernel vector u. Thus
\(e_S^Tu=0\), and x+u would be an e-odd kernel vector supported on a proper
subset of S. Its extension is complementary, contradicting minimality. Therefore

\[
\dim\ker A[S]=1.                                           \tag{3}
\]

Write the nonzero left-kernel vector as l. Since the right kernel is generated
by the all-ones vector, over F_2 the nonzero adjugate has the form

\[
\operatorname{adj}A[S]=\mathbf1\,l^T.                       \tag{4}
\]

Some l_i is one. Its diagonal cofactor is then one, so

\[
\det A[S\setminus\{i\}]=1.                                \tag{5}
\]

This additional principal-cofactor fact gives a pivot normal form for every
YES instance, not merely a rank-one-nullity witness.

## 3. Every odd witness can be exposed as a zero diagonal after a pivot

For P with A[P] nonsingular, define linear maps T and U by their rows:

\[
T_i=\begin{cases}A_i&i\in P,\\e_i^T&i\notin P,\end{cases}
\qquad
U_i=\begin{cases}e_i^T&i\in P,\\A_i&i\notin P.\end{cases}
\]

Here the e_i are standard basis vectors, distinct from the target functional e.
The map T is invertible because its principal pivot block is A[P]. Set

\[
A^{*P}=UT^{-1},\qquad e^{*P}=T^{-T}e.                       \tag{6}
\]

For y=Ax, these maps exchange x_i and y_i exactly on P. Thus they preserve
every product x_i y_i and induce the bijection

\[
T K(A)=K(A^{*P}),\qquad e^Tx=(e^{*P})^T(Tx).               \tag{7}
\]

For the minimal witness S from Section 2, choose i satisfying (5) and put
P=S\{i}. All (Ax)_j on P are zero, x is zero outside S, and x_i=1. Consequently
\(Tx=e_i\). Equations (6)–(7) imply

\[
(A^{*P})_{ii}=0,\qquad (e^{*P})_i=1.
\]

Conversely these two conditions make e_i an odd complementary vector of the
pivoted matrix, whose inverse image is a witness for the original problem.
We have therefore proved

\[
\boxed{\begin{aligned}
\exists x\in K(A):e^Tx=1
\iff{}&\exists P\subseteq[n],\ i\notin P:\\
&\det A[P]=1,\quad(A^{*P})_{ii}=0,\quad(e^{*P})_i=1.
\end{aligned}}                                             \tag{8}
\]

The empty pivot set is allowed. This is a useful target for a future orbit
search or invariant. Enumerating all pivot sets still costs exponentially many
steps; no polynomial orbit-search bound is claimed.

## 4. Rank-one updates: exact principal-support inclusion

For each standard basis vector e_i, put

\[
A^{(i)}=A+e_i e^T.
\]

The determinant lemma, valid also for singular matrices, gives

\[
\det A^{(i)}[S]=\det A[S]
 +e_S^T\operatorname{adj}(A[S])(e_i)_S.                     \tag{9}
\]

If e annihilates every principal kernel, the second term vanishes whenever
A[S] is singular. Conversely a minimal odd witness has (4), and
\(e_S^T\operatorname{adj}A[S]\ne0\), so some update makes this singular
principal submatrix nonsingular. Therefore

\[
\boxed{
e\perp\operatorname{span}K(A)
\iff
\forall i,S:\quad
\det A[S]=0\Longrightarrow\det A^{(i)}[S]=0.
}                                                          \tag{10}
\]

Equivalently, the principal-nonsingularity support of every A^{(i)} is contained
in that of A. Over F_2, the algebraic condition can be written

\[
(1+\det A[S])\,
e_S^T\operatorname{adj}(A[S])(e_i)_S=0\quad\forall i,S.      \tag{11}
\]

The singularity mask is essential. For the one-by-one matrix A=[1] and target
e=[1], K(A)={0}, so the target answer is NO, although e^T adj(A)=1. Requiring
adjugate annihilation on nonsingular principal blocks would be false.

## 5. What the principal-minor equivalence theorem does and does not supply

Chatterjee, Ghosh, Gurjar and Raj prove deterministic polynomial-time testing of
principal-minor equivalence over any field. Their Theorem 1.3 also tests equality
of two symbolic determinants when each variable's coefficient matrix has rank
at most one. Primary sources:

* ECCC TR24-150, Theorems 1.2–1.3:
  <https://eccc.weizmann.ac.il/report/2024/150/download/>.
* STOC 2025 version, DOI 10.1145/3717823.3718146:
  <https://www.cse.iitb.ac.in/~rgurjar/papers/PMESTOC25.pdf>.

The paper tests equality of corresponding minors, or equivalently
\(\det(A+\operatorname{diag}z)=\det(B+\operatorname{diag}z)\).
Equation (10) is instead a support-inclusion test. The coefficientwise
singularity mask in (11) has not been encoded here into their algorithm's input
class. In particular, forming a sum of bordered determinants only obtains the
unmasked adjugate terms and does not solve the problem.

There is also a small obstruction to treating the principal-minor data of A
alone as sufficient. Consider

\[
A=\begin{pmatrix}0&0\\1&1\end{pmatrix},\qquad
B=\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
e=\binom01.
\]

All corresponding principal minors of A and B agree. Nevertheless,

\[
K(A)=\{00,10,11\},\qquad K(B)=\{00,10\},
\]

where coordinates in this display are (x_1,x_2). The target answer is YES for A
and NO for B. Off-diagonal information invisible to principal minors can matter
to the target functional.

This does not rule out a target-aware reduction using larger auxiliary matrices.
It identifies why merely invoking principal-minor equivalence, without such a
reduction, does not close deterministic deficiency one.

## 6. A deterministic triangular control

For upper triangular A, one can directly compute a basis of span K(A) consisting
of actual members of K(A), without enumerating principal subsets. Process rows
from n down to 1, maintaining actual complementary generators on the suffix.

* If A_ii=0, add the singleton e_i.
* If A_ii=1 and some existing generator v has A_i v=1, add e_i+v.
* Otherwise add nothing.

Upper triangularity ensures that setting x_i does not change any already
processed row. If A_ii=0, the singleton is complementary and supplies the new
coordinate in the span. If A_ii=1, x_i=1 is possible exactly when some suffix
solution v has A_i v=1. This is equivalent to the same condition on one of the
stored spanning generators. The new point e_i+v is complementary, and its sum
with the old generator v is e_i. This proves the induction.

Thus span K(A) is the coordinate subspace generated by vertices that can reach
a zero-diagonal vertex in the directed off-diagonal graph. Testing e against the
stored actual generators returns a witness or a correct NO answer in polynomial
time. Matrices with acyclic off-diagonal graph can first be topologically
permuted into this form.

This control was independently reconstructed during the principal-kernel audit;
it is contained in the broader symmetric-SCC algorithm being developed in the
same round. It is not a new general complementarity solver.

## 7. Exact verification and remaining question

`principal_kernel.py` verifies all binary matrices of orders one through three,
plus 100 seeded matrices of order four: 630 matrices, 5764 target pairs, and
4346 minimal odd witness/pivot checks. It tests (10) directly, verifies all
pivoted complementary points and target parities for each chosen witness, and
checks the triangular spanning algorithm. The small PME counterexample is
included. The result is recorded in `principal_kernel_results.json` as PASS.

The exact remaining algorithmic problem is to test (10), or equivalently find
a witness in (8), deterministically in polynomial time. The current note neither
proves nor disproves the existence of a polynomial reduction to principal-minor
equivalence. No unrestricted P-versus-NP consequence is asserted.

## 8. Independent cross-audit of the candidate-hole construction

The core-algorithm agent separately read `candidate_hole.py` against Section 2
of `deficiency_one.md`. The following correspond exactly:

1. The polynomial precondition check is equivalent to rank r=t-1 and every
   proper block subset having rank at least its size.
2. For a nonzero quotient direction a, the augmented occurrence rows have full
   rank t and satisfy Rado's condition. The selected transversal therefore has
   t independent augmented rows; its unaugmented part W has rank t-1.
3. Its unique left relation v gives g=v^T N_* and
   f=1+parity(v). The stored chart covers exactly gb+f=1, where the selected
   equations have a unique solution.
4. Choosing each probe in the previous normals' kernel and obtaining ga=1
   strictly increases their rank. After t+1 charts, Gh=f is a single target.
5. Decoding c=B*x_0+N*b and replacing the canonical witness z by z+x_0
   correctly restores the original occurrence constants.
6. The t=1,r=0 edge case is handled, and the candidate returns UNKNOWN both
   when it is feasible and when it is missing.

An independent rerun of `python verify_candidate_hole.py` passed. It covers all
critical normal arrangements through r=2 (1, 9, and 2322 arrangements), plus
83 seeded arrangements of ranks 3 through 6, all quotient targets, every chart's
singleton identity, and the original-constant decoding controls. Its sampled
support types comprise 272 full and 2143 punctured instances, confirming that
the candidate cannot automatically be declared absent.

The spread and Fano controls in `deficiency_one_verification.test_controls()`
were also rerun and passed. Their analytical justifications were checked:
the five two-planes in F_2^4 and their orthogonal complements are spreads;
the seven Fano labels have subfamily rank 2q and at most 2^q-1 members at label
rank q. Both are inconsistent critical deficiency-one cores with pairwise
transverse normal planes. They refute a compulsory pairwise-overlap mechanism;
they do not refute the all-but-one target-support theorem.
