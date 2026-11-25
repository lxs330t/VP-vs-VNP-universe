# Round 6 branch: quadratic Fourier elimination and the cost of its certificates

Date: 2026-11-25. Authoring role: independent `quadratic_fourier` research agent.
Status: elementary analytic proofs below; finite exact checks executed; the P versus NP problem remains open. This is an intermediate branch note for integration into the repository, not an independent claim of priority.

## Executive result

The most useful positive result is an exact counting and witness algorithm with cost

\[
2^d\operatorname{poly}(n,m),
\]

where \(d\) is the dimension of the surviving quadratic parts after all affine linear combinations have been extracted and substituted. It replaces repeated derivative-fiber branching by a single Fourier sum over the remaining equation space. Scalar quadratic Gauss sums are evaluated by symplectic Gaussian elimination.

The preprocessing is **ElimLin**, an established algorithm. Its affine-coordinate invariance is established in Courtois–Sepehrdad–Susil–Vaudenay (FSE 2012). Consequently, trying more invertible affine coordinates cannot by itself improve the final affine consequences of that preprocessing.

Two certificate-cost obstructions were proved explicitly:

1. Certifying the sufficient condition that every nonzero quadratic combination has polar rank at least \(2m\) is coNP-complete, even on a family of quadratic maps for which every output fiber has a polynomial-time constructible witness.
2. A known common-isotropic block can be eliminated by a matrix-consistency predicate, but searching Boolean parameters that make the associated affine matrix invertible is NP-complete. Rank over a rational-function field or an extension field does not substitute for rank attained at a Boolean point.

The standard Fourier identities, ElimLin, high-rank equidistribution, and matrix-completion hardness are prior art. The exact synthesis and the code padding in Section 4 were derived for this project; global novelty has not been established.

## 1. A scalar quadratic character sum is completely tractable

Let \(q:\mathbb F_2^n\to\mathbb F_2\) be a multilinear Boolean polynomial of degree at most two. Let

\[
B_q(x,y)=q(x+y)+q(x)+q(y)+q(0)
\]

be its alternating polar form, and write \(r=\operatorname{rank}B_q\). Alternating rank is even. Define

\[
\beta(q)=2^{-n}\sum_x(-1)^{q(x)}.
\]

**Lemma 1.**

\[
\beta(q)\in\{0,\,2^{-r/2},\,-2^{-r/2}\}.
\tag{1}
\]

Both its exact value and its sign can be found in polynomial time.

**Magnitude proof.** With \(R=\operatorname{rad} B_q\),

\[
\begin{aligned}
\beta(q)^2
&=\mathbb E_{x,h}(-1)^{q(x+h)+q(x)}\\
&=2^{-n}\sum_{h\in R}(-1)^{q(h)+q(0)}.
\end{aligned}
\]

The restriction \(q(h)+q(0)\) to \(R\) is linear. Its character sum is either zero or \(|R|=2^{n-r}\), proving (1).

**Sign algorithm.** Symplectic Gaussian elimination supplies pairs \((u_j,v_j)\), \(j=1,\dots,r/2\), and a radical basis, with \(B_q(u_j,v_j)=1\) and all other pairings zero. Put \(a_j=q(u_j)+q(0)\) and \(b_j=q(v_j)+q(0)\). If \(q(w)+q(0)=1\) for any radical basis vector, the sum is zero. Otherwise

\[
\sum_x(-1)^{q(x)}
=(-1)^{q(0)+\sum_j a_jb_j}\,2^{n-r/2}.
\tag{2}
\]

This follows from \(\sum_{s,t\in\mathbb F_2}(-1)^{st+as+bt}=2(-1)^{ab}\). All intermediate integers have \(O(n)\) bits.

This calculation is classical quadratic-form theory. Luo–Cheng (2025), Theorem 4.1, explicitly groups solutions of systems of quadratic-form equations by ranks and types of their linear combinations; their rank convention differs from polar rank in characteristic two, so the direct proof above avoids conflating conventions.

## 2. Count after ElimLin, rather than branch at every variable

Consider the exact system

\[
q_1(x)=\cdots=q_m(x)=0.
\tag{3}
\]

Let \(d_0\) be the dimension of the span of its polar forms (equivalently, of the coefficient vectors of the degree-two multilinear parts).

### 2.1 Effective affine preprocessing

Row-reduce the degree-two coefficient vectors, carrying along each entire polynomial. All zero rows in the degree-two part produce affine equations. Solve the affine equations by Gaussian elimination. If inconsistent, reject. Otherwise parameterize their common solution space by an affine bijection \(x=x_0+Tz\), restrict every equation, and repeat.

At each nontrivial iteration the affine dimension decreases, so there are at most \(n+1\) iterations. Restriction never raises degree or increases the dimension of the quadratic span. At termination there are \(d\le d_0\) equations \(p_1,\dots,p_d\) in \(\nu\le n\) variables whose polar forms are linearly independent, or no equations at all. The affine parameterization is one-to-one, so it preserves the number of solutions, without an extra multiplicity factor.

This procedure is ElimLin. Its output linear-consequence space is canonical and invariant under affine bijective input changes and invertible equation mixing. The FSE 2012 analysis gives this explicitly. We do not claim the preprocessing as new.

**Direct affine-invariance proof.** A coordinate-free formulation makes the exact scope transparent. Start with the affine space \(A_0=\mathbb F_2^n\). At stage \(j\), let \(U_j\) be the linear span of the restrictions \(q_i|_{A_j}\), as Boolean polynomial functions, and let \(L_j=U_j\cap\operatorname{Aff}(A_j)\). Set

\[
A_{j+1}=\{x\in A_j: \ell(x)=0\text{ for every }\ell\in L_j\}.
\]

An inconsistent stage is empty; otherwise \(A_{j+1}\) is an affine subspace. Row reduction extracts exactly \(L_j\). On restriction to \(A_{j+1}\), the affine rows vanish, so the remaining pivot rows span precisely the restrictions of the original equations. Thus the implementation above realizes this recursion. Every strict nonempty stage lowers dimension, so it terminates.

For any affine bijection \(T:A'_0\to A_0\), pullback preserves degree at most two, affine functions, spans, intersections, and zero loci. Induction gives \(A'_j=T^{-1}A_j\) and \(U'_j=T^*U_j\). Hence the final affine subspace, its dimension, consistency, and final \(d\) are coordinate-invariant. At a nonempty fixed point \(U_\infty\cap\operatorname{Aff}(A_\infty)=\{0\}\), so the polar map on \(U_\infty\) is injective and \(d=\dim U_\infty\). Invertible equation mixing preserves \(U_j\) from the outset. This proves the claimed invariance without relying on pivot choices. It does not cover nonlinear substitutions or enriching the span with products of equations; those are additional algorithms.

### 2.2 Fourier algorithm

Character orthogonality gives

\[
N=\#\{z:p(z)=0\}
=2^{-d}\sum_{\lambda\in\mathbb F_2^d}
\sum_{z\in\mathbb F_2^\nu}(-1)^{\lambda\cdot p(z)}.
\tag{4}
\]

Every inner sum is a scalar quadratic Gauss sum, evaluated by (2). Therefore:

**Theorem 2.** Given a system of Boolean quadratic equations, its exact number of solutions is computable in

\[
O(2^d\operatorname{poly}(n,m))
\tag{5}
\]

bit operations, where \(d\) is the quadratic-span dimension remaining after ElimLin. If nonzero, a witness is found in \(O(n2^d\operatorname{poly}(n,m))\) time by self-reduction. Each pinning is an affine restriction, so the parameter never increases.

The sum in (4) is over an explicitly enumerated set of size \(2^d\); it is not asserted to be polynomial when \(d\) is linear. The output count has at most \(n+1\) bits; exact cancellation is performed with integers, not floating point.

**A useful family.** Suppose \(q_i=q+\ell_i+c_i\) share the same quadratic part. Then all differences are affine. After solving them, only one scalar quadratic remains; the whole system is solvable and countable in polynomial time. Repeated one-variable derivative splitting can still branch at many stages; (4) merges that work globally.

**Decision versus thermal weights.** Invertible mixing of equations preserves their simultaneous zero set and the zero-energy count. It need not preserve \(\sum_i q_i(x)\) as an integer-valued Hamiltonian. Therefore this is a direct decision/counting simplification, not an automatic identity for the original finite-temperature partition function.

## 3. High rank supplies a sufficient existence certificate, with explicit thresholds

Let \(Q=(q_1,\dots,q_m):\mathbb F_2^n\to\mathbb F_2^m\), constants allowed, and put

\[
\beta_\lambda=\mathbb E_x(-1)^{\lambda\cdot Q(x)},\qquad
r_* = \min_{\lambda\ne0}\operatorname{rank} B_{\lambda\cdot Q}.
\]

For any \(b\),

\[
\Pr[Q(x)=b]
=2^{-m}\left(1+\sum_{\lambda\ne0}(-1)^{\lambda\cdot b}\beta_\lambda\right).
\tag{6}
\]

Consequently

\[
\left|2^m\Pr[Q(x)=b]-1\right|
\le (2^m-1)2^{-r_*/2}.
\tag{7}
\]

**Corollary 3.** If \(r_*\ge2m\), every output fiber is nonempty; indeed each contains at least \(2^{n-2m}\) points. Conversely, if any fiber is empty, some nonzero equation combination has polar rank at most \(2m-2\).

The latter is only a necessary low-rank obstruction. A low-rank combination does not imply infeasibility, and it need not be cheap to locate the minimum-rank combination.

For comparison, Parseval and Cauchy–Schwarz give

\[
\operatorname{TV}(Q(U_n),U_m)
\le\frac12\sqrt{\sum_{\lambda\ne0}\beta_\lambda^2}
\le\frac12\sqrt{(2^m-1)2^{-r_*}}.
\tag{8}
\]

Approximate distributional uniformity needs rank roughly \(m\), whereas guaranteed nonemptiness of every single fiber from this criterion needs rank roughly \(2m\). An exponentially small exceptional fiber is invisible at constant total variation accuracy.

The high-rank atom principle is established quadratic Fourier analysis. Green's Montréal notes, Lemma 4.2, state a version over \(\mathbb F_5\); (1)–(7) are the direct Boolean-characteristic proof and exact constants for the present setting.

## 4. Certifying the high-rank hypothesis can be harder than finding a witness

Let \(G\in\mathbb F_2^{\ell\times k}\) have full column rank, and let \(C=\operatorname{im}G\) be the binary linear code it generates. Introduce \(x,y\in\mathbb F_2^\ell\) and define

\[
Q_G(x,y)=G^{\mathsf T}(x\odot y)\in\mathbb F_2^k.
\tag{9}
\]

**Every target is easy.** To solve \(Q_G(x,y)=b\), set \(x=\mathbf1\) and solve the surjective linear system \(G^{\mathsf T}y=b\).

**Yet the pencil rank encodes code distance.** For \(\lambda\ne0\),

\[
\lambda\cdot Q_G(x,y)
=\sum_{j=1}^\ell (G\lambda)_j x_jy_j.
\]

The polar matrix is a direct sum of rank-two hyperbolic blocks at the nonzero positions of \(G\lambda\). Hence

\[
\operatorname{rank}B_{\lambda\cdot Q_G}
=2\operatorname{wt}(G\lambda),\qquad
r_*(Q_G)=2d(C).
\tag{10}
\]

Thus optimizing the rank certificate is NP-hard by minimum-distance hardness, although a solution of every output fiber is provided by one Gaussian solve.

### 4.1 Hardness at precisely the sufficient threshold \(2m\)

The threshold in Corollary 3 can itself be fixed relative to the number of equations. Given a positive-dimensional code of length \(\ell\), dimension \(k\), and an integer target \(1\le t\le\ell\), let

\[
r=\max\{1,\lceil k/t\rceil\},\qquad m=rt.
\]

Repeat each coordinate of \(C\) exactly \(r\) times. Add \(m-k\) disjoint one-dimensional repetition-code blocks, each of length \(r(t+1)\). The resulting code \(C'\) has dimension \(m\), polynomial length, and

\[
d(C')=
\begin{cases}
rd(C),&m=k,\\
\min\{rd(C),r(t+1)\},&m>k.
\end{cases}
\]

In either case

\[
d(C')\ge m\quad\Longleftrightarrow\quad d(C)\ge t.
\tag{11}
\]

The size bound is explicit: \(r\le k\), \(m\le k+t\), and the new block length is \(r\ell+(m-k)r(t+1)\), polynomial in the original matrix size. The restriction \(t\le\ell\) loses no hard cases: for full-column-rank positive-dimensional codes, thresholds \(t\le1\) and \(t>\ell\) are decidable immediately. This avoids a binary-encoded enormous threshold hidden in the padding size.

Use (9) with a generator of \(C'\). The resulting map has \(m\) output equations, is surjective with the explicit polynomial-time right inverse above, and

\[
\forall\lambda\ne0:\operatorname{rank}B_{\lambda\cdot Q_{G'}}\ge2m
\quad\Longleftrightarrow\quad d(C)\ge t.
\tag{12}
\]

The complement has a polynomial certificate \(\lambda\) and a polynomial rank test. Since deciding whether a binary linear code has a nonzero word of weight at most a supplied threshold is NP-complete (Vardy), (12) proves:

**Theorem 4.** Testing the universal high-rank condition in Corollary 3 is coNP-complete, including on the explicitly surjective maps (9).

This is a reduction about the cost of a sufficient certificate. It neither says that these maps are hard to invert nor supplies a lower bound for SAT. It is a particularly sharp cheap-object test: certifying the sufficient condition may be hard even while the desired conclusion has an elementary constructive proof.

## 5. A common radical gives an exact branch quotient

There is a constructive part of the Fourier structure that is always cheap to exploit. Let

\[
R=\bigcap_i\operatorname{rad}B_{q_i},\quad
\ell(v)=Q(v)+Q(0)\quad(v\in R),\quad L=\operatorname{im}\ell.
\]

The map \(\ell:R\to\mathbb F_2^m\) is linear and

\[
Q(w+v)=Q(w)+\ell(v).
\]

Choose a complement \(W\) of \(R\) and a quotient map \(\pi\) with kernel \(L\). Then

\[
\#\{x:Q(x)=b\}
=2^{\dim R-\dim L}\,
\#\{w\in W:\pi Q(w)=\pi b\}.
\tag{13}
\]

All spaces, maps and witness lifts are found by linear algebra. This exactly merges translations that merely move the output inside \(L\). In Fourier space it is the statement that \(\beta_\lambda=0\) whenever \(\lambda\) is nonzero on \(L\).

This quotient is a useful extra preprocessing step, but it uses a literal common radical. It does not assert that arbitrary semantically equivalent branches admit such translations.

### 5.1 Exact count and witness proof

Every \(x\) has a unique decomposition \(w+r\), with \(w\in W\), \(r\in R\). For fixed \(w\), the equation becomes \(\ell(r)=b+Q(w)\). This is solvable exactly when \(\pi Q(w)=\pi b\); when solvable, its fiber has \(2^{\dim R-\dim L}\) elements. Summing over \(w\) proves (13). Choose a linear right inverse \(J:L\to R\) of \(\ell\). A witness lifts explicitly by

\[
w\longmapsto w+J(b+Q(w)).
\tag{13a}
\]

In particular, the quotient preserves existence even when no nonzero translation preserves the zero fiber. It transports output values inside \(L\), which is a larger operation than quotienting only by periods that leave every output unchanged.

### 5.2 Executable iteration and its cost

`quadratic_radical_solver.py` implements this as a separate extension of the verified Fourier solver. It alternates ElimLin and the radical/output-image quotient, retains every affine and radical lifting map, and accumulates the integer multiplier \(2^e\), where \(e\) is the sum of the \(\dim R-\dim L\) terms. The original count is \(2^e\) times the final residual count. Witness maps are applied in reverse order.

At a quotient step on \(n\) variables and \(m\) equations:

- Stack the \(m\) polar matrices and compute their common kernel \(R\).
- Evaluate \(\ell\) on a basis of \(R\), compute an image basis, its linear right inverse, and an annihilator basis for the quotient output map \(\pi\).
- Extend the radical basis to a basis of the input, form the required linear combinations of equations, and restrict them to the chosen complement \(W\).

Using straightforward dense elimination and the evaluation-based restriction routine in the implementation, a conservative per-step bound is \(O(mn^4+m^2n^2+n^3)\) scalar field operations for positive \(m,n\); degenerate zero-dimensional cases are immediate. Here \(mn^4\) allows \(O(n^2)\) evaluations of each quadratic, each costing \(O(n^2)\), and \(m^2n^2\) allows forming all output combinations. Matrix-based substitution can improve this bound. All represented matrices and coefficient vectors have polynomial size. Witness lifting is polynomial: evaluate \(Q(w)\) and apply the precomputed linear right inverse. No search over radical points is performed.

Each nontrivial quotient reduces the number of input variables, so there are at most the original \(n\) quotient steps. ElimLin itself is polynomial. Let \(d_f\) be the final independent quadratic-span dimension. The complete count therefore costs

\[
\operatorname{poly}(n,m)+2^{d_f}\operatorname{poly}(n,m),
\tag{13b}
\]

and a witness costs another factor at most \(n\) through self-reduction. The final \(d_f\) cannot exceed the dimension following the initial ElimLin pass. At an ElimLin fixed point, restriction to a complement of a common radical is injective on the polar-form span. Consequently the quotient's surviving output equations still have independent polar forms; subsequent ElimLin calls are harmless consistency checks, while further output quotients can expose new common radical directions.

### 5.3 A family missed by ordinary period elimination

For \(i=1,\ldots,m\), take

\[
q_i(x,y,z)=z_i+x_i y_i.
\tag{13c}
\]

The initial quadratic dimension is \(m\), and no nonzero equation combination is affine, so ElimLin does not shrink the instance. The zero set has no nonzero additive translation stabilizer: if translation by \((a,b,c)\) preserves it, then for every \(x,y\),

\[
c_i=a_i y_i+b_i x_i+a_i b_i,
\]

forcing \(a_i=b_i=c_i=0\). Nevertheless, the common polar radical consists of the \(z\) directions and \(\ell\) maps it isomorphically onto the output space. The first quotient removes all equations; a second quotient absorbs the remaining \(2m\) free variables. Thus \(d_f=0\), the exact count is \(2^{2m}\), and witnesses are reconstructed in polynomial time. The method also survives invertible affine changes hiding these coordinates.

The implementation was run with \(m=50\), \(n=150\): it returned count \(2^{100}\), a valid witness, zero remaining variables, and one trivial scalar Gauss sum. The base \(2^{50}\) Fourier enumeration was not run for this case. Ten boundary cases and 100 small systems were additionally checked against both brute force and the base solver, with 629 individual quotient witnesses checked. Fifty of those systems deliberately hide radical directions with random affine coordinate changes. The recorded subsecond runtime is a measurement of this structured case, not evidence for polynomial-time general MQ solving.

## 6. Block elimination exposes Boolean matrix completion

Suppose a known subspace \(U\) is common totally isotropic: \(B_{q_i}|_{U\times U}=0\) for all \(i\). Choose \(\mathbb F_2^n=W\oplus U\), write \(x=w+u\), and fix bases. Then

\[
Q(w+u)=a(w)+D(w)u,
\tag{14}
\]

where \(a\) is quadratic and the entries of \(D\) are affine functions of \(w\). Therefore

\[
\#\{u:Q(w+u)=b\}
=
\begin{cases}
2^{\dim U-\operatorname{rank}D(w)},&b+a(w)\in\operatorname{im}D(w),\\
0,&\text{otherwise}.
\end{cases}
\tag{15}
\]

In particular, any Boolean \(w\) making \(D(w)\) full row rank provides a solution for every target \(b\). This is a correct block version of the Round 5 derivative-fiber rule. It replaces explicit enumeration of the inner block by Gaussian elimination.

### 6.1 A finite-field obstruction to a tempting shortcut

Consider

\[
M(z)=\begin{pmatrix}z&z\\1&z\end{pmatrix}
\quad\text{over }\mathbb F_2.
\tag{16}
\]

Its determinant is the nonzero formal polynomial \(z^2+z\). Thus it is invertible over \(\mathbb F_2(z)\), and at \(z=\alpha\in\mathbb F_4\setminus\mathbb F_2\). Nevertheless it is singular for both Boolean values \(z=0,1\). Polynomial identity testing, generic rank over an extension, and noncommutative rank cannot supply the required Boolean point.

This distinction is structural: in the Boolean function ring \(\mathbb F_2[z]/(z^2-z)\), the determinant in (16) is identically zero.

### 6.2 NP-completeness persists with an explicit huge isotropic block

Given any affine matrix pencil \(M(w)\in\mathbb F_2^{s\times s}\), introduce an unknown matrix \(V\in\mathbb F_2^{s\times s}\) and impose

\[
M(w)V=I_s.
\tag{17}
\]

These are Boolean quadratic equations. The entire \(s^2\)-dimensional \(V\)-space is common totally isotropic. At fixed \(w\), (17) is solved by ordinary linear algebra, and it is solvable precisely when \(M(w)\) is invertible. Finding a Boolean full-rank completion of a pencil is NP-complete, so a large, known easy inner block does not make the remaining outer search easy.

For a self-contained hardness bridge, arithmetize a Boolean formula \(\varphi\) into an arithmetic formula \(f_\varphi\) over \(\mathbb F_2\) that equals its truth value at Boolean points. For a CNF, use a product of clause indicators \(1+\prod\)(false-literal indicators). A polynomial-size acyclic arithmetic branching program computes this formula, with path sum \(f_\varphi\). If \(A(w)\) is its strictly upper triangular weighted adjacency matrix, then \(I-A\) has determinant one and its inverse is \(I+A+\cdots+A^{s-1}\). The bordered matrix

\[
\begin{pmatrix}I-A(w)&e_t\\e_s^{\mathsf T}&0\end{pmatrix}
\]

has determinant \(f_\varphi(w)\) in characteristic two. Hence it is invertible at a Boolean input if and only if the input formula is satisfiable. This proves the requisite hardness without changing the evaluation domain.

Harvey–Karger–Yekhanin, *The Complexity of Matrix Completion*, Corollary 10, proves a stronger occurrence-restricted statement: over \(\mathbb F_q\), hardness remains when every variable appears at most \(q\) times and numeric entries are zero or one. Over \(\mathbb F_2\), two occurrences suffice. This primary paper is distinct from earlier Buss–Frandsen–Shallit work cited in matrix-rank surveys.

## 7. Verification executed

The accompanying standard-library program `verify_quadratic_fourier.py` was run successfully with seed 2026112506. It compares independent truth-table enumeration with algebraic computations, using only exact integers.

| Check | Instances |
|---|---:|
| Symplectic Gauss sum and polar-rank magnitude | 700 |
| ElimLin plus Fourier exact zero counts | 540 |
| High-rank surjectivity / absent-fiber low-rank condition | 540 |
| Codeword weight equals half the polar rank | 780 |
| Code padding hits precisely the threshold \(d(C')\ge m\) | 540 |
| Common-isotropic block count formula | 800 |
| Boolean versus extension-field rank counterexample | 1 |

The counts are finite sanity checks, not proofs of asymptotic hardness or general algebraic statements. The high-rank condition may hold rarely among random tests; the code-rank and Gauss identities are checked directly in all listed cases. No Lean formalization was run.

A separate reusable reference implementation, `quadratic_fourier_solver.py`, exposes `encode_polynomial`, `evaluate`, `gauss_sum`, `elimlin`, and `solve`. It retains unconstrained variables, carries an explicit affine lifting map, counts using integer Gauss sums, and constructs a witness by self-reduction. Its contract is unweighted exact counting of Boolean quadratic common zeros. The quadratic-span parameter is reported after preprocessing; the count and witness costs retain the factor \(2^d\).

`test_quadratic_fourier_solver.py` was also executed successfully. It checks eleven named boundary cases (including no variables, free variables, inconsistent affine rows, contradiction after a second elimination pass, and inconsistent independent quadratic equations), 100 random systems with \(n\le7\) against exhaustive enumeration, 100 scalar Gauss sums, 100 affine-coordinate changes, and 100 invertible equation mixings. The affine tests compare the entire final affine subspaces, not merely their dimensions. Results are in `quadratic_fourier_solver_results.json`. This is a targeted correctness check of the executable claim, not a performance benchmark or a test of a general polynomial-time solver.

## 8. Primary sources and attribution

1. Nicolas T. Courtois, Pouyan Sepehrdad, Petr Sušil, Serge Vaudenay, *ElimLin Algorithm Revisited*, FSE 2012. Preproceedings PDF inspected: https://www.iacr.org/workshops/fse2012/FSEpreproceedings/PDF/43.pdf . Theorem 7 gives canonical linear consequences and polynomial cost; the following affine-change section proves invariance. Final DOI: https://doi.org/10.1007/978-3-642-34047-5_18 . The final IACR archive URL returned 403 on direct open; the preproceedings text was available.
2. Xiaodie Luo and Kaimin Cheng, *Counting solutions to a system of quadratic form equations over finite fields*, AIMS Mathematics 10 (2025), 13741–13754, https://doi.org/10.3934/math.2025619 ; primary PDF https://www.aimspress.com/aimspress-data/math/2025/6/PDF/math-10-06-619.pdf . Theorem 4.1 and the concluding section were inspected. The paper explicitly leaves counting rank/type classes as a potentially difficult step; an exact character identity is not a polynomial-time algorithm for arbitrary systems.
3. Ben Green, *Montréal Notes on Quadratic Fourier Analysis*, arXiv:math/0604089. Primary author notes https://www.math.cmu.edu/users/math/lohp/j/sources/Ben%20Green/Quadratic%20Fourier%20analysis.pdf . Lemma 4.2 is the high-rank atom-size principle over \(\mathbb F_5\); characteristic-two statements here are proved directly.
4. Alexander Vardy, *The intractability of computing the minimum distance of a code*, IEEE Transactions on Information Theory 43 (1997), 1757–1766, https://doi.org/10.1109/18.641542 . Publisher DOI resolves but was bot-blocked. The earlier author-uploaded STOC 1997 manuscript abstract, *Algorithmic complexity in coding theory and the minimum distance problem*, DOI https://doi.org/10.1145/258533.258559 , was readable through search and states exact minimum-distance NP-completeness. The theorem is an established input; its original reduction was not re-proved here.
5. Nicholas J. A. Harvey, David R. Karger, Sergey Yekhanin, *The Complexity of Matrix Completion*. Primary author-hosted PDF https://www.math.uwaterloo.ca/~harvey/Publications/MatrixHardness/MatrixHardness.pdf . Corollary 10 and the explicit polynomial \(z^2-z\) example were inspected.

## 9. What this branch changes in the next experiment

Implement the derivative-fiber solver only after ElimLin, cheap witness checks, and the common-radical quotient. At each residual node compare branching cost with the exact \(2^d\) Fourier count; a small quadratic equation span can collapse many derivative branches. Treat known-isotropic block consistency as another exact representation, but retain its Boolean outer search explicitly.

An actual further gain must improve the cost of combining the \(2^d\) Gauss sums, exploit input-specific cancellations with verifiable certificates, or find a different way to solve the outer Boolean matrix-consistency predicate. Affine coordinate search alone cannot improve ElimLin's fixed point. Certifying a universal high-rank property may be coNP-hard even where a witness is immediate. None of these observations is a general algorithmic lower bound, and none closes P versus NP.
