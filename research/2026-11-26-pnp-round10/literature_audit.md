# Primary-literature audit for target-odd binary complementarity

Date: 2026-11-26. This note records the hypotheses actually checked in
retrieved primary sources and separates them from the project's deductions.
It is not a comprehensive priority search or an assertion that an unnamed
problem is globally open.

The target is

\[
\exists x\in\mathbb F_2^n:
\quad x_i(Ax)_i=0\ (i\in[n]),\qquad e^Tx=1.
\tag{1}
\]

## 1. Current algorithmic baseline: the rank-deficiency preprint

OpenAI Codex and Yichuan Wang, *Solving affine-clause satisfiability by
maximum rank deficiency*, November 23, 2026, airaxiv 2611.0031 v1.

- Entry: <https://airaxiv.com/papers/view/2611.0031/?next=/papers/>
- Actual PDF: <https://airaxiv.com/papers/pdf/2611.0031/?t=1795383815&v=1>

Theorem 1 states a randomized algorithm with time
\(2^k\operatorname{poly}(L)\log(1/\epsilon)\) and polynomial space, for
arbitrary-width affine clauses. Here
\(k=\max_J(|J|-\dim V_J)\), where \(V_J\) spans **all** literal normals
in clauses indexed by \(J\). It is not the maximum nullity of an individual
selection of one normal per clause. Returned assignments are checked;
an unsuccessful run returns failure, not a certified refutation.

There is a direct applicability check for (1). If \(e=0\), the answer is
NO. Otherwise parameterize the affine hyperplane \(e^Tx=1\) as
\(x=c+By\), where the image of \(B\) is \(\ker e^T\). The remaining
clauses are

\[
(x_i=0)\ \lor\ ((Ax)_i=0),\quad i\in[n].
\tag{2}
\]

For a clause subset \(J\), its literal normals include the restricted
coordinate rows \(B_J\), of rank at least \(|J|-1\). Restriction to a
codimension-one hyperplane can lose at most one independent coordinate
normal. Hence its deficiency is at most one. The full family has rank
\(n-1\), so its maximum deficiency is exactly one before removing
constant clauses. Thus the preprint's stated theorem supplies a one-sided
randomized polynomial-time baseline for (1); a universal deterministic
algorithm is not supplied by that theorem.

The actual four-page PDF was downloaded and read again this round. The
regular-pivot evaluator in Section IV was also passed to the algebra agent.
It computes a coefficient in a square-zero algebra after eliminating the
pivot variables; singular numerical weights are handled by interpolation.
Its witness-recovery step preserves a nonzero evaluation while replacing
each clause weight vector by a unit vector, then solves the selected
consistent linear equations. The paper's Lean verification remains
author-reported here: no linked formal project was replayed. The source
is a recent preprint, not a replacement for checking its mathematics.

## 2. Linear matroid parity already has deterministic algorithms

Satoru Iwata and Yusuke Kobayashi, *A Weighted Linear Matroid Parity
Algorithm*:

- <https://arxiv.org/abs/1905.13371>
- <https://epubs.siam.org/doi/10.1137/17M1141709>

This gives a deterministic polynomial-time algorithm for weighted matroid
parity when a linear representation is supplied. The problem selects
complete pairs whose union is independent. Our target instead selects a
rainbow dependence and imposes an odd label. No equivalence follows from
the shared word “parity.”

A newer primary source was also checked:

Kou Hamada and Satoru Iwata, *A Shortest Augmenting Path Algorithm for
Linear Matroid Parity*, arXiv:2610.03030 v2, October 15, 2026:
<https://arxiv.org/abs/2610.03030>.

Its abstract states a deterministic \(O(nr^2\log r)\) algorithm for an
explicit linear representation, with an \(O(nr^2)\) version using fast
matrix multiplication. This is a stronger available algorithmic tool;
the unresolved step in this project is a valid representation of (1) as
an input to that tool, with all target constraints preserved.

## 3. Rainbow-circuit theorems retain a missing distinguished condition

Kristóf Bérczi and Tamás Schwarcz, *Rainbow and monochromatic circuits
and cocircuits in binary matroids*, Discrete Mathematics 345(6) (2022),
112830. The arXiv title uses “cuts.”

- <https://arxiv.org/abs/2012.05037>
- <https://arxiv.org/pdf/2012.05037>
- <https://doi.org/10.1016/j.disc.2022.112830>

The actual v3 PDF was read, including Theorem 1 and its proof. The theorem
says that a rank-\(r\) binary matroid colored with exactly \(r\) colors
has a rainbow circuit or a monochromatic cocircuit. Corollary 3 classifies
colorings with **no rainbow circuit at all** as standard colorings. The
proof uses a weak-map flat decomposition; it is not stated for a circuit
through a distinguished element or with a prescribed binary label.

The algebra agent's exact representation is useful for locating this gap.
In \(M=[A\ I]\), pair the two columns with index \(i\) and give a
dependence \((x,Ax)\) the label \(e^Tx\). It is rainbow exactly when
\(x\) is complementary. Every odd rainbow dependence contains an odd
rainbow circuit, by binary circuit decomposition. Equivalently append
the label row and a distinguished column:

\[
\widehat M=
\begin{pmatrix}A&I&0\\e^T&0&1\end{pmatrix},
\qquad u=\binom01.
\tag{3}
\]

The question becomes existence of a rainbow circuit containing \(u\),
with the old pairs as colors and \(u\) a singleton color. It has
\(n+1\) colors and rank \(n+1\), so the numerical hypothesis of the
theorem holds. Its conclusion need not contain \(u\).

In fact, for \(e\ne0\) and a strongly connected off-diagonal graph on
at least two vertices, (3) has no monochromatic cocircuit. A row covector
\((\lambda,t)\) yields entries \((\lambda^TA+te^T,\lambda^T,t)\).
Support in an old color forces \(t=0\), \(\lambda=e_i\), and the
off-diagonal part of row \(i\) to vanish, contrary to strong connectivity.
Support only in the color of \(u\) forces \(\lambda=0\) and \(te=0\),
so it is zero. The theorem therefore guarantees some rainbow circuit
even on strongly connected NO instances; such circuits avoid \(u\).

Section 3 of `audit_structural_obstructions.md` proves that finding any
nonzero member of \(K(A)\) is elementary. Thus an unpointed circuit
algorithm cannot by itself settle the target-odd question. We did not
find a pointed or odd-label extension in this source. This is a statement
about what the inspected theorem supplies, not a nonexistence claim about
all possible reductions.

## 4. Delta-matroids and principal-minor algorithms need their hypotheses

Round 9 already checked the symmetric-representation conditions in
Brijder and Traldi, *Isotropic matroids I: Multimatroids and neighborhoods*:
<https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i4p1/pdf/>.
The relevant two-sheltering and isotropic representations require
symmetry. This audit does not remove that condition.

The new explicit matrix with row masks \([7,7,5]\) is unit diagonal and
strongly connected, yet its nonsingular principal supports violate
symmetric exchange. Thus even the current intrinsic nonsymmetric class
is not automatically a delta-matroid representation.

Similarly, Round 9's exact principal-support inclusion criterion is not
principal-minor equality. The deterministic equality theorem of
Chatterjee, Ghosh, Gurjar and Raj remains relevant, but no new invocation
of it is justified by a coefficientwise singularity mask:

- <https://eccc.weizmann.ac.il/report/2024/150/download/>
- <https://www.cse.iitb.ac.in/~rgurjar/papers/PMESTOC25.pdf>

The new transpose family strengthens the information-loss control: for
all \(n\ge4\), two strong unit-diagonal matrices have all corresponding
principal minors equal and opposite answers for \(e=\mathbf1\).
This excludes a decision based only on the original matrix's principal
minors. Target-aware auxiliary matrices remain a possible avenue.

## 5. Induced outdegree parity is not the classical even-digraph problem

Neil Robertson, P. D. Seymour and Robin Thomas, *Permanents, Pfaffian
orientations, and even directed circuits*, Annals of Mathematics 150
(1999), 929–975:
<https://thomas.math.gatech.edu/PAP/even.pdf>.

The primary paper gives polynomial algorithms for the equivalent
Pfaffian/even-directed-circuit recognition problems treated there. An
even digraph has an even-weight directed circuit for every binary
weighting of its arcs. Our \(A=I+B,e=\mathbf1\) target concerns an
odd number of selected vertices with every induced outdegree odd.
These quantifiers and objects differ. Directed cycles of lengths three
and four are both non-even in the classical sense, but give opposite
answers to our target. The detailed control appears in the companion
structural audit.

Other superficially related search terms also need care. The literature's
“even kernel” can impose an independent set and even neighbourhood counts
at all vertices. A binary-constrained linear complementarity problem over
the reals uses a different arithmetic model. Neither hardness statement
transfers to (1) from terminology alone.

## 6. Cyclic covering supplies genuine structure, with a restricted symmetry

James Aaronson, Carla Groenland and Tom Johnston, *Cyclically covering
subspaces in \(\mathbb F_2^n\)*, Journal of Combinatorial Theory A 181
(2021), 105436:

- <https://arxiv.org/abs/1903.10613>
- <https://tomjohnston.co.uk/papers/cyclically-covering-subspaces.pdf>
- <https://doi.org/10.1016/j.jcta.2021.105436>

Proposition 4.1 identifies a cyclic-cover condition, at odd length, with
absence of an odd-order induced Cayley subdigraph whose outdegrees are
all odd. Observation 3.10 supplies the seven-coordinate nonsymmetric
exception. Lemma 4.2's in/out symmetry uses the inversion automorphism
of the Cayley representation; it is not a statement for arbitrary
digraphs. Our transpose family gives a direct obstruction to that broader
interpretation. The related conjectures in the 2021 text are historical
statements, not by themselves evidence of their November 2026 status.

Four newer primary preprints were therefore retrieved as actual PDFs.
Their abstracts, introductions and theorem passages related to covering,
cyclic codes and symmetry were inspected:

| Primary source | Retrieved version | Relevant content and boundary |
|---|---|---|
| Yangcheng Li and Pingzhi Yuan, *Cyclically covering subspaces and additive perfect codes*, <https://arxiv.org/abs/2611.13044> | v1, November 9, 2026 | Characterizes positive covering codimension using cyclic codes over vector alphabets and studies perfect-code parameters. It does not state a general algorithm for (1). |
| Yangcheng Li and Pingzhi Yuan, *Discrete Fourier Transform Approach to Cyclically Covering Subspaces of \(\mathbb F_q^n\)*, <https://arxiv.org/abs/2606.13307> | v2, July 31, 2026 | Fourier/trace criteria and parameter bounds; the inspected theorems do not replace the target-aware existence test by a generic deterministic procedure. |
| Xuan Wang and Minjia Shi, *Cyclic codes and cyclically covering subspaces*, <https://arxiv.org/abs/2607.24351> | v2, August 3, 2026 | Includes \(h_2(2p)=2\) when \(p\ge5\) is prime and 2 is primitive modulo \(p\), plus cyclic/constacyclic code conditions. This parameter result is different from deciding arbitrary \((A,e)\). |
| Yangcheng Li, Pingzhi Yuan, Shuang Li and Yuanpeng Zeng, *On cyclically covering subspaces of \(\mathbb F_q^n\)*, <https://arxiv.org/abs/2602.04558> | v2, November 18, 2026 | Invariant-subspace and trace criteria for vanishing covering codimension and further parameter results. The inspected results do not assert a generic nonsymmetric target solver. |

This bounded reading did not identify a resolution of the exact induced
outdegree symmetry conjecture needed for a universal classification.
It must not be described as an exhaustive proof that no resolution exists.
The structure agent's new cyclic tiling analysis is separately proved in
this round and is not attributed to these papers without an exact match.

## 7. Retrieval and cross-audit record

The following actual PDFs were cached outside the repository and converted
to text. Full source PDFs are not republished in this research package.

| File | Bytes | SHA256 |
|---|---:|---|
| airaxiv rank-deficiency paper | 334863 | `1b5f89a379d1303bb46fa92e2eee0c7daa356c9936867b10f95e6df1758559e3` |
| arXiv 2012.05037 | 398739 | `23c3b06b8b03111b09321755b46da60609a12b51a6154768b948856879058ee7` |
| arXiv 2602.04558 | 540029 | `813c5d5b20cc94d6219b479769755d2710446e0fefe28626cf56393c6e33e725` |
| arXiv 2606.13307 | 557322 | `151cb61cde75769c2f4ae966aca6e6d0e64edeae926d99c0e41db39b036e9154` |
| arXiv 2607.24351 | 416441 | `ef87136f735eb9dacf182cdc85e2176d647b1d4788b423ad972686de0e589240` |
| arXiv 2611.13044 | 189774 | `f62e9249f5bb995003e00e97fb0fbe0034eaf99f63e5efacf0b8655fffd131bf` |

The structural agent's eight-entry module interface, its exact count and
witness composition, the uniform-twin span formula, and the cyclic tiling
arguments were independently checked against their equations. The module
cost charges the discovered quotient width; a constant-size interface
does not make its construction universally efficient. The twin proof
uses actual quotient witnesses, so a linear combination is never silently
returned as a complementary point. The cycle swap gives adjacent-pair
span, and explicit odd tilings supply the final missing dimension in the
claimed length range. These are mathematical cross-checks, separate from
the structure agent's recorded finite tests.

The algebra agent's `general_algebra.md`, Sections 1–5, was then checked
independently. The row-allocation expansion has exactly a constant term
case and a single repeated-coordinate case. A repeated row produces
entrywise field squares, which verifies the full-rank formula. The
corank-one maximal-minor factorization and the product of two left-kernel
relations give the singular formula. Its nonzero singular example over
\(\mathbb F_4\) is valid. The minimal odd-support argument gives a
principal kernel of dimension one and hence a weight monomial with a
unique hyperplane solution. Endpoint specialization then recovers an
actual witness. This is an independent proof audit, not a duplicate of
that branch's numerical-comparison count.

## 8. Consequences for the next research step

1. The one-sided randomized deficiency-one baseline must be attributed
   and its failure outcome must not be called a deterministic NO certificate.
2. A matroid-parity reduction must encode the distinguished or odd-label
   condition; an arbitrary rainbow circuit is insufficient.
3. Arbitrary nonsymmetric principal supports do not satisfy the exchange
   axioms required by delta-matroid algorithms, even after the easy
   structural cleanup.
4. Original principal minors discard information needed by the target.
   A viable determinant route must retain that information through its
   auxiliary construction or use a stronger invariant.
5. The constructive modular and cyclic families are growing positive
   results. None provides a universal structural decomposition or a
   lower bound for unrestricted SAT.

No general deterministic decision procedure, NP-hardness classification
of (1), or resolution of P versus NP is established by this audit.
