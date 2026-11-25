# Deficiency-one cores: all-but-one constructive support and a symmetric subclass

Date: 2026-11-26. Status: paper proofs below; finite verification is recorded separately. These statements concern a restricted parameter class, not unrestricted P versus NP. Global novelty has not been established.

## 1. The minimal critical core

Let there be `t` clauses, each the disjunction of two affine Boolean forms. Write their linear parts as the block rows of an injective matrix

\[
B:\mathbb F_2^r\longrightarrow\mathbb F_2^{2t},\qquad r=t-1.
\]

For a set of clause indices `J`, let `B_J` contain its block rows. Assume

\[
\operatorname{rank} B_J\ge |J|\quad(J\subsetneq[t]). \tag{1}
\]

These are exactly the rank conditions of an inclusion-minimal maximum-deficient core of deficiency one. All arithmetic below is in `F_2`. Constant vectors range over all of `F_2^{2t}`; a constant vector `c` is feasible when some `z` makes every two-bit block of `Bz+c` nonzero.

Choose a matrix `N` whose columns complement `im B`, so `[B N]` is invertible. Put

\[
d=2t-r=t+1,\qquad c=Nb.
\]

Every constant vector is uniquely `Bz_0+Nb`; the `Bz_0` term is absorbed by changing the witness variable. Thus `b in F_2^d` parametrizes all affine cosets.

## 2. Deterministic all-but-one theorem

**Theorem.** In polynomial time one can construct a target `h in F_2^d` and `d` affine witness sections such that every target `b != h` is feasible. Consequently the complete target support is either all of `F_2^d`, or `F_2^d` with the single point `h` removed. The procedure does not decide feasibility at `h`.

The direct constructive argument was developed jointly with the coordinating agent. An earlier independent argument used the affine dependence of the deficiency-one fingerprint on constants; the direct proof avoids that fingerprint entirely.

### 2.1 One separating witness section

Let `a != 0` be any target direction. The augmented matrix `[B Na]` has rank `t`. Every proper block subfamily has rank at least its size by (1). Rado's theorem therefore supplies one row from each block whose `t` augmented rows are linearly independent. This choice can be found by intersection of a partition matroid with the represented linear matroid.

Let `W` be the selected `t by r` submatrix of `B`, and `N_*` the corresponding rows of `N`. Then

\[
\operatorname{rank}W=r,
\]

because adding the single column `N_*a` raises the rank to `t=r+1`. Let `v != 0` be the unique vector with

\[
v^T W=0.
\]

Define

\[
g=v^T N_*,\qquad f=1+\sum_{i=1}^t v_i. \tag{2}
\]

Augmented invertibility implies `g a=1`. To make the selected literal in each clause true, solve

\[
Wz=\mathbf 1+N_*b.
\]

The system has a unique solution precisely when

\[
\sum_i v_i+gb=0,
\]

or equivalently `gb+f=1`. Whenever this holds, that unique `z` satisfies every clause. It is an affine function of `b` on this hyperplane, obtained by fixing any `r` independent rows of `W` and solving them. The remaining row is guaranteed by the displayed consistency equation.

### 2.2 A basis of separating sections

Start with no rows in a matrix `G`. While `rank G<d`, select a nonzero `a in ker G`. Construct `(g,f)` by the preceding argument. Since `ga=1`, the new row `g` is outside the span of the previous rows of `G`. After `d` iterations, `G` is invertible.

Let `f` now denote the column of the `d` scalar offsets. Define

\[
Gh=f. \tag{3}
\]

If `b != h`, some row satisfies `g_i b+f_i=1`, and its stored affine section produces a witness. This proves the theorem with polynomial construction, storage, and readout costs. In particular, the theorem does not rely on enumerating the `2^d` targets or on testing the candidate exceptional target.

For `t=1,r=0`, the same proof uses the empty-column matrix `W`; it still works. The missing constant block is simply zero.

### 2.3 Dual support statement

Let `A=[A_1 ... A_t]` have full row rank `m=t+1`, with each `A_j:F_2^2 -> F_2^m`. Suppose

\[
\operatorname{rank} A_I\ge |I|+1\quad(\varnothing\ne I\subseteq[t]). \tag{4}
\]

Then

\[
\sum_{j=1}^t A_j(\mathbb F_2^2\setminus\{0\})
\]

is full or punctured at one computable candidate point, and every other point has a polynomially recoverable source label. To check the equivalence, a kernel basis `B` of `A` satisfies

\[
\operatorname{rank}B_J=2|J|-m+\operatorname{rank}A_{J^c}.
\]

Substitute `m=t+1`; (4) becomes (1) for every proper `J`.

This extends the previously proved connected-overlap one-hole rule to arbitrary collective dependencies satisfying (4). Pairwise overlap is not assumed. The new exceptional-point test is not automatically solved by the extension.

## 3. A second proof via the characteristic-two fingerprint

Give each literal occurrence a variable `lambda_ij` and set

\[
Z_c(\lambda)=\sum_{z\in\mathbb F_2^r}
\prod_{i=1}^t\left(\sum_{j=1}^2\lambda_{ij}((Bz+c)_{ij})\right).
\]

On a matched full-rank core, `Z_c` is nonzero as a formal polynomial iff the affine clause system is feasible. A proof appears in Lemma 3 of Codex and Yichuan Wang, *Solving affine-clause satisfiability by maximum rank deficiency*, airaxiv 2611.0031, 2026-11-23. It was independently reconstructed here. At a satisfying point, within each matched clause one can replace a false literal `u` by `u+v` for a true literal `v`; these true forms preserve the clause's normal span. Rado then gives `r` true forms with independent normals, isolating that satisfying point. These replacements are specializations of the occurrence weights, so the fingerprint is nonzero even when the displayed literal list was not explicitly enlarged.

When `t=r+1`, any term containing two constants has degree at most `r-1` in `z` and sums to zero on the Boolean cube in characteristic two. Hence `Z_c` is affine-linear in `c`. Its identically-zero locus is an affine subspace invariant under translations by `im B`. If this locus contained two distinct cosets of `im B`, their affine span would enlarge the variable space by one dimension. The enlarged row family would satisfy the full Rado condition, contradicting infeasibility throughout that affine span. Thus the zero locus is empty or a single coset.

This proof is useful conceptually, but Section 2 gives the stronger explicit target and witness-section construction.

## 4. Exact binary complementarity normal form

For a given target, write the two literal truth forms of clause `i` as `a_i z+c_i` and `b_i z+d_i`. Encode the equations that each literal is true by vectors

\[
p_i=(a_i,1+c_i),\qquad q_i=(b_i,1+d_i)
\]

in `F_2^t`, with distinguished constant vector `e_0=(0,...,0,1)`. A satisfying assignment corresponds to a linear functional `w` with `w(e_0)=1` such that for each `i`, at least one of `w(p_i),w(q_i)` is zero.

If the augmented row family has rank only `r`, then `e_0` is outside its span: projection onto the original normal coordinates has rank `r`, so it is injective on that span. The functional annihilating this span and taking value one on `e_0` gives a solution immediately. Otherwise the whole augmented rank is `t`; every proper clause set already satisfies the Hall condition by (1), so Rado finds a transversal basis. Exchange the two literal names if necessary, and use this basis as coordinates so `p_i` is the `i`th standard basis vector. Write `V_i=q_i` for the alternative columns and `e` for the coordinates of `e_0`.

The remaining exact problem is

\[
\exists w\in\mathbb F_2^t:\quad e^T w=1,
\qquad w_i(V^T w)_i=0\quad\forall i. \tag{5}
\]

This is a finite-field complementarity problem. Conversely, arbitrary `V,e!=0` gives a width-two affine-clause problem of maximum rank deficiency at most one by restricting `w` to the hyperplane `e^T w=1`; each clause contains the coordinate normal `w_i`, so any block set loses at most one rank under the restriction. Thus solving all of (5) would close the deterministic deficiency-one target.

For `K(A)={w: w_i(Aw)_i=0 for all i}`, the decision in (5) asks whether `e` annihilates `span K(A)`. A minimal-support `w in K(A)` with `e^T w=1` has principal nullity one: if `A[S]` had kernel dimension at least two, there would be a nonzero kernel vector `u` with `e_S^T u=0`; then `w+u`, supported on a proper subset of `S`, would remain in `K(A)` and retain odd `e`-parity. Therefore any search can restrict to nullity-one principal-submatrix witnesses, but no general deterministic polynomial search for them is proved here.

## 5. A complete deterministic symmetric subclass

**Theorem.** Suppose `A=A^T` over `F_2`. Put `d=diag A`, and form the undirected graph with edge `ij` iff `i!=j` and `A_ij=1`. For each connected component `C`,

\[
\operatorname{span}K(A_C)=\ker(d_C^T). \tag{6}
\]

Consequently (5), with `A=V^T`, has a solution iff some component satisfies

\[
e_C\notin\{0,d_C\}. \tag{7}
\]

A witness can be recovered by graph search and binary linear algebra, in polynomial time.

**Proof.** If `w in K(A_C)`, then

\[
0=\sum_i w_i(A_Cw)_i=w^T A_Cw=d_C^T w,
\]

because off-diagonal terms cancel in characteristic two. This proves one inclusion.

Every unlooped vertex `u` (`d_u=0`) gives a valid singleton vector `e_u in K(A_C)`. If two looped vertices are joined by an induced path whose internal vertices are unlooped, its indicator vector also belongs to `K(A_C)`: each endpoint has its diagonal contribution plus one path neighbor, while each internal vertex has two path neighbors and no diagonal contribution. These sums are zero. Removing the internal singleton vectors in the linear span gives the sum of the two looped endpoint unit vectors.

Along a path between arbitrary looped vertices, split at every intervening looped vertex. Each segment of an induced path has unlooped interior. Summing the resulting endpoint pairs shows that every pair of looped vertices has its unit-vector sum in `span K(A_C)`. These pairs span the even-parity subspace on looped vertices; together with the unlooped singleton vectors they span `ker d_C^T`. This proves (6).

For constructive readout, if an unlooped vertex has `e_u=1`, use its singleton. Otherwise all unlooped `e` labels are zero. Condition (7) then means that two looped vertices in the same component have different labels. Take a shortest path between some such pair, and locate consecutive looped vertices whose labels differ. The subpath between them is induced with unlooped interior, and its indicator has odd `e`-parity. It is the required witness. If no such component exists, `e` annihilates every solution by (6).

The symmetric hypothesis is material. For example, the directed-cycle matrix with rows `(101),(011),(110)` has `K={000,111}`. Its annihilator contains nontrivial even-parity vectors not obtained from the symmetric component rule. No claim that every deficiency-one instance can be normalized symmetrically is made.

The symmetry test can be stated before choosing a transversal basis. Put `P=[p_1 ... p_t]`, `Q=[q_1 ... q_t]` after the chosen within-clause exchanges. Since `V=P^{-1}Q`,

\[
PQ^T+QP^T=P(V^T+V)P^T.
\]

Consequently symmetry is equivalent to the directly checkable alternating-form identity `sum_i(p_i q_i^T+q_i p_i^T)=0`. This identity is unchanged by exchanging the two columns in any pair. In symplectic language, it says that the row space of `[P Q]` is Lagrangian for the standard pairing. This is an exact algebraic correspondence, not an assumption that all cores have this property.

The packaged finite check enumerates all symmetric binary matrices of orders one through five: 33,866 matrices and 1,065,508 pairs `(A,e)`. In every case the predicted span dimension, decision criterion, and constructed witnesses agree with exhaustive enumeration of `K(A)`. The asymptotic theorem is established by the proof above, not by this finite enumeration.

### 5.1 Strong components and diagonal perturbations

**Lemma.** If the off-diagonal directed graph of a binary matrix `A` is strongly connected, then for every nonzero `h`,

\[
\operatorname{span}K(A)+\operatorname{span}K(A+\operatorname{diag}h)
=\mathbb F_2^n. \tag{8}
\]

**Proof.** Suppose a nonzero `e` annihilates both spans. Restrict `w` to the affine hyperplane `e^T w=1`. Complementarity becomes the clauses `(1+w_i) OR (1+(Aw)_i)`. Their normal rank is `n-1`, because the first normal in every clause is a coordinate functional restricted to that hyperplane. For a proper nonempty block set `J`, the coordinate normals indexed by `J` are independent before restriction. Strong connectivity gives an edge from `J` to its complement, so the row normals from those clauses span at least `|J|+1` dimensions before restriction. Passing to the quotient by `<e>` loses at most one dimension. Thus all proper block subfamilies have rank at least their size, and these clauses form a critical deficiency-one core.

Replacing `A` by `A+diag h` can be undone at the linear-part level by adding the first literal to the second in each block where `h_i=1`. This invertible within-block change preserves whether the block is nonzero. Afterward it changes only the second constant in that block. The resulting constant difference `(0,h)` is outside the image of the restricted-variable map: all first coordinates of that map record the variable displacement itself, so zero first coordinates force zero displacement and hence zero second coordinates. We have obtained two distinct infeasible target cosets for one critical core, contradicting Section 2. This proves (8).

This argument proves the span identity. A witness version follows constructively from the all-but-one sections: for a specified nonzero functional `e`, at least one of the two target cosets is different from the computed exceptional candidate, and its stored section gives an odd-`e` complementary vector for one of the two matrices.

### 5.2 A deterministic algorithm when every strong component is symmetric

**Theorem.** If each strongly connected diagonal block of `A` is symmetric, one can compute `span K(A)` in polynomial time, together with a basis consisting of actual vectors of `K(A)`. In particular, one can decide and construct a solution with prescribed odd functional `e` in polynomial time. The full matrix need not be symmetric.

Order the strong components so that row dependencies go toward already processed components. At a new component, write

\[
A=\begin{pmatrix} B&C\\0&D\end{pmatrix},
\]

where `D` consists of processed components and `B` is symmetric with connected off-diagonal graph. Suppose actual vectors `y_1,...,y_s in K(D)` form a basis of `span K(D)`, as supplied inductively. For fixed `y in K(D)`, the permitted upper vectors are

\[
x\in K(B+\operatorname{diag}(Cy)),
\]

because `x_i^2=x_i`.

If `Cy_j=0` for every basis vector, the external field vanishes on all of `K(D)`. Hence the full solution set is `K(B) times K(D)` and the two solution-span bases can be embedded separately.

Otherwise choose an actual `y_j` with `h=Cy_j!=0`. The two symmetric matrices `B` and `B+diag h` have the same connected off-diagonal graph and distinct diagonal vectors. By (6), their complementary spans are kernels of these two diagonal functionals. They together span the whole upper coordinate space: either one functional is zero, or they are distinct nonzero functionals over `F_2`. Construct actual bases `X_0` for `span K(B)` and `X_h` for `span K(B+diag h)` using the path proof above. Then

\[
\{(0,y_l):1\le l\le s\}
\cup\{(x,0):x\in X_0\}
\cup\{(x,y_j):x\in X_h\}
\]

consists entirely of actual complementary solutions and spans `F_2^{|B|} times span K(D)`. Gaussian elimination selects an independent subset of these original vectors, keeping the property that every stored basis vector is an actual solution. This completes the induction.

This establishes the first supported SCC class. The extension in Section 5.3 handles nonsymmetric components receiving a nonzero external field. Neither result supplies the intrinsic span of an arbitrary isolated nonsymmetric strong component.

The wrapper `complementarity_solver.py` accepts original affine two-form clauses. It performs canonical rank-core preprocessing, normalizes a critical deficiency-one core using a transversal of **original augmented literal rows**, invokes the supported-SCC solver, and reconstructs the original witness. An augmented rank-`r` family is handled directly by solving all literal equations simultaneously. Deficiency greater than one, or an unsupported zero-field nonsymmetric residual SCC, returns `UNKNOWN`. The normalizer never treats `p_i+q_i` as a legal original literal equation: only the two supplied augmented rows are candidates for its transversal basis.

Exact implementation checks cover all binary matrices through order four and additional random matrices of orders five through twelve; their current counts are in `complementarity_scc_verification.json`. On accepted matrices the constructed basis agrees in span with all exhaustively enumerated complementary vectors, and every stored basis vector itself satisfies complementarity. The separate `verify_complementarity_solver.py` compares the normalization point by point and checks every lifted source witness against the input clauses.

### 5.3 Constructive activation of arbitrary strong components

The general span lemma (8) yields an additional deterministic algorithm, including when `B` is nonsymmetric.

**Paired-diagonal oracle.** Given a strongly connected binary `B`, nonzero `h`, and nonzero functional `e`, construct an `e`-odd vector belonging to either `K(B)` or `K(B+diag h)`. Parametrize the hyperplane `e^T w=1` as

\[
w=w_0+Kz.
\]

Use the critical clauses `(1+w_i) OR (1+(Bw)_i)` from the proof of (8). The second matrix, after the specified within-clause changes, has the same linear normal matrix and differs only in the second occurrence constants by `h`. The two constant vectors therefore represent different target cosets. Construct the all-but-one cover once for these normal rows; at least one target differs from its candidate. That target's affine chart returns `z`, and the displayed parametrization returns the desired `w`. All transformations and witness checks are explicit. This oracle is implemented in `paired_diagonal.py`.

**Activated-component extension.** Suppose a processed downstream actual solution `y_h` creates a nonzero field `h=Cy_h` in an arbitrary strongly connected upper block `B`. Starting with no upper vectors, choose a nonzero functional `e` annihilating those already constructed and call the paired-diagonal oracle. Its returned vector `x` has `e^Tx=1`, so it increases their rank. Embed it as `(x,0)` if `x in K(B)` and as `(x,y_h)` if `x in K(B+diag h)`. Each embedded vector is an actual solution. Together with the already stored `(0,y_h)`, these vectors span a new pure upper direction. After at most `dim B` oracle calls they span the entire upper space. Gaussian elimination keeps a basis of original actual solutions, as in Section 5.2.

Thus `complementarity_scc.py` now supports arbitrary activated strongly connected blocks. A zero-field symmetric block is handled intrinsically by the graph theorem; a zero-field nonsymmetric block returns `UNKNOWN`. The status `UNSAT` is produced only after the entire solution span has been constructed by supported steps and the target functional annihilates that span.

The new verifier `verify_paired_diagonal.py` exhausts the strongly connected binary matrices of orders one through three with every nonzero pair `(h,e)`, checks additional larger matrices, and verifies full-span recovery on activated nonsymmetric examples. It also retains the isolated seven-cycle matrix `I+P+P^2` with `e=1` as an exact UNSAT control on which the restricted solver correctly returns `UNKNOWN`.

## 6. Nonlocal exact controls

### 6.1 Four-dimensional spread

Partition the fifteen nonzero vectors of `F_2^4` into five two-dimensional subspaces. Their orthogonal complements form another spread. Taking these five complements as forbidden zero sets covers the whole space. The corresponding five clauses have total normal rank four and maximum rank deficiency one. Their normal planes are pairwise transverse. This excludes any theorem requiring a nonzero pairwise intersection in every unsatisfiable deficiency-one core.

### 6.2 Six-dimensional Fano control

Let `a,b in F_2^3` and impose the seven clauses

\[
(v\cdot a)\lor(v\cdot b),\qquad 0\ne v\in\mathbb F_2^3.
\]

The system is unsatisfiable: the span of `a,b` has dimension at most two, so some nonzero `v` annihilates both. The normal plane of a clause is `span{(v,0),(0,v)}`; different planes intersect trivially. A subfamily whose labels span a `q`-dimensional space has normal rank `2q` and at most `2^q-1` members. For `q=1,2,3`, this gives maximum deficiency one, attained only by all seven clauses. Thus even a small critical core can contain collective geometry invisible to pairwise overlaps.

## Sources and provenance

- R. Rado, *A theorem on independence relations*, Q. J. Math. 13 (1942), 83–89. The independent-representative criterion is also explicitly stated in D. J. A. Welsh, *Transversal Theory and Matroids*, https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F01356CBECD75DDB09C199FBCF127380/S0008414X00042735a.pdf/div-class-title-transversal-theory-and-matroids-div.pdf .
- J. Edmonds, *Matroid intersection*, Ann. Discrete Math. 4 (1979), 39–49. Polynomial construction is an imported algorithmic theorem, not reproved here.
- Codex and Yichuan Wang, *Solving affine-clause satisfiability by maximum rank deficiency*, airaxiv 2611.0031, 2026-11-23, https://airaxiv.com/papers/view/2611.0031/ . Recent preprint, independently audited in this round; no assumption of community validation. Its `2^k poly(L)` randomized result supersedes treating randomized bounded-deficiency solvability as a new target.
- V. Arvind and V. Guruswami, *CNF Satisfiability in a Subspace and Related Problems*, IPEC 2021, https://doi.org/10.4230/LIPIcs.IPEC.2021.5 .
- A. E. Brouwer, *An inequality in binary vector spaces*, Discrete Math. 59 (1986), 315–317, https://ir.cwi.nl/pub/2507/2507D.pdf .
- J. Bamberg, Y. Filmus, F. Ihringer, S. Kurz, *Affine vector space partitions*, Designs, Codes and Cryptography (2023), https://doi.org/10.1007/s10623-023-01263-z . Partitions are narrower than the overlapping covers in the present problem; their results are not substituted for a cover classification.

The all-but-one witness construction, complementarity normal form, symmetric-component proof, and Fano control were derived during this research iteration. No comprehensive priority claim is made. The generic deterministic exceptional-target test remains unresolved here.
