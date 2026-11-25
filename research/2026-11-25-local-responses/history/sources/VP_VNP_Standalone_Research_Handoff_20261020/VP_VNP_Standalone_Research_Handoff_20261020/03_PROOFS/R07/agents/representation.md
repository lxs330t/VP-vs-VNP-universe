# Round 7 — representation, apolar multiplication, and limits of canonical spectra

**Scope.** Work over \(\mathbb C\). This branch derives explicit function–representation–operator models for the determinant and permanent, distinguishes the information retained by joint multiplication from the information discarded by spectra, and tests a concrete joint-operator invariant against small circuits. It does **not** prove a new general arithmetic-circuit lower bound. Literature results, reconstructed proofs, exact checks, and open steps are distinguished below. No novelty priority is claimed for the reconstructed statements.

## 1. Objects and conventions

Let
\[
R=\mathbb C[x_{ij}:1\le i,j\le n],\qquad
S=\mathbb C[d_{ij}:1\le i,j\le n],
\]
where \(d_{ij}\) acts on \(R\) as \(\partial/\partial x_{ij}\). For a nonzero homogeneous form \(p\in R_n\), define
\[
\operatorname{Ann}(p)=\{D\in S:D(\partial)p=0\},\qquad
A_p=S/\operatorname{Ann}(p).
\]
Its degree-\(k\) piece is \((A_p)_k\). Define the closed derivative space
\[
\mathscr D(p)=\operatorname{span}_{\mathbb C}\{D(\partial)p:D\in S\}.
\]
There is an exact vector-space isomorphism
\[
\mathcal E_p:A_p\longrightarrow\mathscr D(p),\qquad [D]\longmapsto D(\partial)p.
\tag{1.1}
\]
It reverses physical degree: \((A_p)_k\) maps to derivatives of degree \(n-k\). If \(M_{ij}\) means multiplication by \([d_{ij}]\) on \(A_p\), then
\[
\mathcal E_pM_{ij}=\partial_{ij}\mathcal E_p.
\tag{1.2}
\]
This is an actual operator intertwining relation. Multiplication by \(x_{ij}\) need not preserve \(\mathscr D(p)\), and consequently a full creation–annihilation CCR must **not** be asserted on this finite space. For example, \(\mathscr D(xy)=\langle xy,x,y,1\rangle\), but \(x\cdot xy=x^2y\notin\mathscr D(xy)\). On any finite-dimensional space a relation \([A,B]=I\) is impossible in characteristic zero because the trace of a commutator is zero.

The target forms are
\[
p_+(X)=\operatorname{per}_nX,
\qquad p_-(X)=\det_nX.
\]
All dimensions below count canonical derivative or apolar spaces, **not** minimal shared circuit states. That distinction is essential.

## 2. Exact algebra models, equal Hilbert functions, and unequal products

### Proposition R1 — explicit canonical algebras

**Assumptions and parameters.** \(n\ge1\), characteristic zero.

Let \(E,F\cong\mathbb C^n\), with ordered bases \(e_i,f_j\). Then
\[
A_{p_-}\cong\bigoplus_{k=0}^n\Lambda^kE\otimes\Lambda^kF,
\tag{2.1}
\]
with multiplication
\[
(u\otimes v)(u'\otimes v')=(u\wedge u')\otimes(v\wedge v').
\]
This multiplication is commutative: exchanging degrees \(k,\ell\) gives the square of \((-1)^{k\ell}\).

For the permanent, write
\[
Z(E)=\mathbb C[u_1,\ldots,u_n]/(u_1^2,\ldots,u_n^2),
\]
and similarly \(Z(F)\). Then
\[
A_{p_+}\cong\bigoplus_{k=0}^n Z(E)_k\otimes Z(F)_k,
\tag{2.2}
\]
with ordinary commutative multiplication.

In either case a basis is indexed by pairs \((I,J)\) of equal-sized subsets. Write the basis vectors as \(|I,J\rangle\). For disjoint \(I,K\) and disjoint \(J,L\),
\[
|I,J\rangle\,|K,L\rangle=
\begin{cases}
|I\cup K,J\cup L\rangle,&p_+,\\
\epsilon(I,K)\epsilon(J,L)|I\cup K,J\cup L\rangle,&p_-,
\end{cases}
\tag{2.3}
\]
where \(\epsilon(I,K)=(-1)^{\#\{(i,k)\in I\times K:i>k\}}\). Products are zero when a row or column is repeated.

**Proof.** Map \(d_{ij}\) to \(e_i\otimes f_j\) in (2.1), and to \(u_i\otimes v_j\) in (2.2). These maps generate the indicated diagonal subalgebras. A degree-\(k\) differential monomial that repeats a row or column annihilates both target forms. Otherwise it specifies a partial matching between \(k\) rows and \(k\) columns. Its derivative is a permanent of the complementary submatrix, or a signed determinant of that submatrix. All partial matchings with the same selected row and column sets therefore give the same nonzero derivative up to the matching sign. Distinct selected sets give derivatives with different row–column multidegrees and are linearly independent. Thus the kernels of the displayed algebra maps are exactly the apolar ideals. This proves (2.1)–(2.3). ∎

In particular,
\[
\dim(A_{p_+})_k=\dim(A_{p_-})_k=\binom nk^2,
\qquad
\dim A_{p_+}=\dim A_{p_-}=\sum_k\binom nk^2=\binom{2n}{n}.
\tag{2.4}
\]
The sum is Vandermonde's identity, obtained by counting \(n\)-subsets of two disjoint \(n\)-element sets according to the number chosen from the first.

**Dependencies and status.** The Hilbert function is Alper–Rowlands, Lemma 2.1 [AR]. The quadratic presentations are Shafiei, Theorems 2.12–2.13 [Sh], summarized as Theorem 2.2 in [AR]. The algebra proof above is an independent reconstruction of these standard descriptions. For clarity, the presentations are
\[
\begin{aligned}
\operatorname{Ann}(p_-)&=(d_{ij}^2,\ d_{ij}d_{i\ell},\ d_{ij}d_{kj},\ d_{ij}d_{k\ell}+d_{i\ell}d_{kj}),\\
\operatorname{Ann}(p_+)&=(d_{ij}^2,\ d_{ij}d_{i\ell},\ d_{ij}d_{kj},\ d_{ij}d_{k\ell}-d_{i\ell}d_{kj}),
\end{aligned}
\tag{2.5}
\]
with distinct rows and columns in the last terms. Equality of these ideals with the full apolar ideals follows from the basis argument, not merely from checking that the listed generators annihilate the targets.

**Complexity consequence and limit.** The canonical algebra has size asymptotic to \(4^n/\sqrt{\pi n}\) for both targets. Since the determinant has polynomial-size division-free circuits, no polynomial upper bound on canonical apolar length in terms of general circuit size can hold. A full canonical operator module is not automatically a small controller.

## 3. What natural individual spectra discard

### Proposition R2 — equal individual operator profiles and aggregate Laplacians

**Assumptions.** Give each basis \(|I,J\rangle\) the orthonormal inner product. This is a chosen canonical combinatorial metric, not a claim about every Fischer metric transported through \(\mathcal E_p\).

For either target, on degree \(k\),
\[
\operatorname{rank}\big(M_{ij}:(A_p)_k\to(A_p)_{k+1}\big)=\binom{n-1}{k}^2,
\tag{3.1}
\]
and
\[
\sum_{i,j}M_{ij}^{\dagger}M_{ij}\big|_{(A_p)_k}=(n-k)^2I,
\qquad
\sum_{i,j}M_{ij}M_{ij}^{\dagger}\big|_{(A_p)_k}=k^2I.
\tag{3.2}
\]
Consequently the aggregate commutator equals
\[
\sum_{i,j}[M_{ij}^{\dagger},M_{ij}]\big|_{(A_p)_k}=n(n-2k)I
\tag{3.3}
\]
for both targets.

**Proof.** \(M_{ij}\) sends \(|I,J\rangle\) to zero when \(i\in I\) or \(j\in J\); otherwise it sends it to a distinct basis vector with coefficient \(\pm1\). There are \(\binom{n-1}{k}^2\) eligible inputs. For a fixed basis input of degree \(k\), exactly \((n-k)^2\) generators are eligible. A degree-\(k\) output can be reached from exactly \(k^2\) preceding basis inputs by removing one selected row and one selected column. The signs disappear in both adjoint products. This proves all formulas. ∎

**Consequence.** The individual multiplication operators, their singular-value profiles, and these aggregate Laplacian spectra cannot distinguish permanent from determinant. No barrier to other operators is asserted. The information lies in the joint orientation of the operators and in coherent combinations, rather than in these counts.

**Status.** Reconstructed elementary operator lemma; exact finite checks for \(2\le n\le7\) accompany this report. No novelty priority is claimed.

## 4. A concrete coherent operator invariant: the square-zero cone

For any graded commutative algebra generated in degree one, define
\[
\mathcal Z_2(A)=\{a\in A_1:a^2=0\}.
\tag{4.1}
\]
Equivalently, in the regular representation, \(M_a^2=0\). This is a joint operator property: \(a\) ranges over coherent linear combinations of all generators.

### Proposition R3 — full square-zero-cone distinction

**Assumptions.** \(n\ge3\), over \(\mathbb C\). Identify \((A_{p_\pm})_1\) with matrices \(A=(a_{ij})\), via \(a=\sum a_{ij}[d_{ij}]\). Then
\[
\mathcal Z_2(A_{p_-})=\{A:\operatorname{rank}A\le1\},
\tag{4.2}
\]
an irreducible affine variety of dimension \(2n-1\). On the other hand,
\[
\mathcal Z_2(A_{p_+})=\{A:\text{every }2\times2\text{ permanent of }A\text{ vanishes}\},
\tag{4.3}
\]
and this is the union of:

* the \(n\) coordinate row spaces, each dimension \(n\);
* the \(n\) coordinate column spaces, each dimension \(n\);
* one quadric cone \(a_{ij}a_{k\ell}+a_{i\ell}a_{kj}=0\) in each of the \(\binom n2^2\) coordinate \(2\times2\) blocks, each dimension \(3\).

Thus
\[
\dim\mathcal Z_2(A_{p_+})=n,
\qquad
\#\operatorname{Irr}\mathcal Z_2(A_{p_+})=2n+\binom n2^2.
\tag{4.4}
\]
In particular the two apolar algebras are not graded-isomorphic for \(n\ge3\), despite (2.4).

**Proof of the equations.** By (2.3), the coefficient of \(|\{i,k\},\{j,\ell\}\rangle\), for \(i<k,j<\ell\), in \(a^2\) is
\[
2(a_{ij}a_{k\ell}-a_{i\ell}a_{kj})\quad\text{for }p_-,
\qquad
2(a_{ij}a_{k\ell}+a_{i\ell}a_{kj})\quad\text{for }p_+.
\tag{4.5}
\]
All such basis coefficients are independent. The determinant equations are exactly rank at most one. Their nonzero solutions are \(uv^{\mathsf T}\) with one scalar redundancy, which gives irreducibility and dimension \(2n-1\).

**Elementary support proof of the permanent classification.** Suppose all \(2\times2\) permanents vanish.

If a row contains at least three nonzero entries, choose any other row. On those three columns, the ratios of entries in the other row to the selected nonzero entries must be opposite for every pair. Three pairwise opposite numbers must all be zero in characteristic not two. The other row is therefore zero on those columns. Pairing one of those columns with any remaining column forces the other row to vanish everywhere. Thus only the original row is nonzero. The transposed statement holds for a column.

It remains to consider matrices in which every row and every column has support at most two. If every row has support at most one, two nonzero rows must use the same column: otherwise the opposite diagonal of the resulting rectangle is zero and the permanent is nonzero. Thus this case lies in one column space. Otherwise select a row with support exactly two, say in columns \(j,\ell\). Any other nonzero row must use both those columns: a single nonzero entry, either inside or outside these two columns, creates a nonzero rectangular permanent with the selected row. No other columns can occur. At most one further row can be nonzero, because three nonzero rows in those two columns would again require three pairwise opposite nonzero ratios. Hence the matrix lies in a \(2\times2\) block, and its only remaining equation is that block permanent. This proves the union description.

Each quadric is irreducible: \(ad+bc\) is a nondegenerate quadratic polynomial in four variables. No listed component contains another. A generic vector in a row or column space uses at least three entries, and a generic point of a block quadric uses all four block entries. This proves the component count. A graded algebra isomorphism induces an invertible linear map of degree-one spaces and preserves the square-zero cone, so the dimensions already prohibit an isomorphism. ∎

**Dependencies and status.** The permanent variety classification is a known result: Laubenbacher–Swanson, Theorem 4.1 and Corollary 4.3 [LS]. The support proof above reconstructs the set-theoretic assertion needed here; it makes no claim that the ideal generated by the \(2\times2\) permanents is radical. In fact that ideal generally is not radical. The apolar interpretation uses (2.5). This is a useful exact determinant/permanent distinction, **not a new circuit lower bound**.

### Corollary R4 — diagonal signs cannot repair the whole product

For \(n\ge3\), no invertible diagonal rescaling \(d_{ij}\mapsto a_{ij}d_{ij}\) carries the permanent apolar algebra to the determinant apolar algebra. Such a rescaling would require
\[
a_{ij}a_{k\ell}=-a_{i\ell}a_{kj}
\tag{4.6}
\]
on every rectangle. Fix two rows and three columns and set \(r_j=a_{ij}/a_{kj}\). Then \(r_j=-r_\ell\) for every pair of these columns. The first two pair equations give \(r_2=r_3\); the third gives \(r_2=-r_3\), impossible since the entries are nonzero and \(2\ne0\).

This identifies the precise distinction from full coefficient-Gram sign equivalence in Round 6: a unitary diagonal sign map on the **whole coefficient space** need not be induced by a rescaling of physical variables, and it need not preserve multiplication in the apolar algebra.

## 5. Parameterized failure of square-zero dimension as a circuit certificate

The distinction in Proposition R3 is real. It nevertheless does not supply the needed circuit-side upper bound. This can be proved inside the exact matching-support setting, including full support.

Index rows and columns by \(\mathbb Z/n\mathbb Z\). Define the cyclic matching monomials
\[
m_r(X)=\prod_{i\in\mathbb Z/n\mathbb Z}x_{i,i+r},
\qquad
g_n(X)=\sum_{r=0}^{n-1}m_r(X).
\tag{5.1}
\]
The \(n\) sets of variables appearing in these monomials partition all \(n^2\) variables.

### Proposition R5 — cheap concise supported mimic

**Assumptions.** \(n\ge3\). Then \(g_n\) is concise, matching-supported, computable using \(n(n-1)\) nonscalar products, and
\[
\mathcal Z_2(A_{g_n})=
\bigcup_{\substack{\text{choose one variable}\text{from each cyclic block}}}
\text{the span of the chosen variables}.
\tag{5.2}
\]
There are \(n^n\) distinct coordinate components, each of dimension \(n\). Thus
\[
\dim\mathcal Z_2(A_{g_n})=n=dim\mathcal Z_2(A_{p_+}).
\tag{5.3}
\]

**Proof.** Every variable occurs in exactly one monomial. Its first derivative is nonzero and has a distinct support, so the first derivatives are linearly independent; this proves conciseness. Products within one monomial take \(n-1\) nonscalar multiplications, followed by free addition.

For \(a=\sum a_{ij}d_{ij}\), the polynomial \(a^2g_n\) is a sum, for each block, over pairs of distinct variables in that block. Each summand has coefficient twice the product of the two corresponding entries of \(a\), and its remaining monomial is distinct from every other such summand. Distinctness uses \(n-2\ge1\); it fails when \(n=2\). Therefore \(a^2g_n=0\) exactly when at most one coefficient in each cyclic block is nonzero. This gives (5.2)–(5.3). ∎

**Complexity consequence.** A necessary small-circuit condition asserting a square-zero dimension greater than \(n\) is false, even for concise matching-supported forms. This failure cannot be blamed on inactive physical variables.

### Proposition R6 — explicit full-support cheap mimic

**Assumptions and range.** For every \(n\ge4\), set
\[
h_n(X)=g_n(X)+2\det_n(X).
\tag{5.4}
\]
Then:

1. every one of the \(n!\) perfect-matching coefficients is nonzero and all other coefficients are zero;
2. \(h_n\) is concise and belongs to VP;
3. \(\dim\mathcal Z_2(A_{h_n})=n\).

**Proof of support and cost.** If \(\sigma\) is a cyclic shift, its coefficient is \(1+2\operatorname{sgn}\sigma\in\{3,-1\}\). Otherwise its coefficient is \(2\operatorname{sgn}\sigma\in\{2,-2\}\). Thus full matching support holds. First derivatives have different row–column multidegrees, hence are linearly independent. Computing \(g_n\) and a division-free determinant circuit gives a polynomial circuit for \(h_n\). In the frozen profile model one may combine the Round-6 determinant profile with the monomial chains to obtain
\[
\mu(h_n)\le(n-2)n^2+n(n-2)=(n-2)(n^2+n).
\tag{5.5}
\]
No claim is made that this upper bound is minimal.

**Proof of the square-zero dimension.** Write \(a=\sum a_{ij}d_{ij}\) and suppose \(a^2h_n=0\). Choose two edges of any cyclic matching \(C_r\), in distinct rows \(i,k\), with columns \(j=i+r,\ell=k+r\). Put
\[
A=a_{ij}a_{k\ell},\qquad B=a_{i\ell}a_{kj}.
\]
For every bijection \(\tau\) between the remaining rows and columns, the coefficient of its degree-\(n-2\) matching monomial in \(a^2h_n/2\) is
\[
c_{a\cup\tau}A+c_{b\cup\tau}B=0,
\tag{5.6}
\]
where \(a\) denotes the selected diagonal, \(b\) its crossed diagonal, and
\[
c_\sigma=2\operatorname{sgn}\sigma+\mathbf1_{\{\sigma\text{ cyclic}\}}.
\]
Only one completion of \(a\) is cyclic, namely the original matching \(C_r\); call its complementary bijection \(\tau_0\). At most one completion of \(b\) is cyclic. When that completion exists, call it \(\tau_b\); it is distinct from \(\tau_0\), because two distinct cyclic shifts cannot agree on even one row.

Let \(s=\operatorname{sgn}C_r\). Equation (5.6) for \(\tau_0\) has row vector
\[
(1+2s,-2s).
\tag{5.7}
\]
If there is a completion \(\tau_1\) different from both possible exceptional completions, its row vector is \((2s',-2s')\), where \(s'\in\{1,-1\}\). The determinant with (5.7) is \(-2s'\ne0\); hence \(A=B=0\). Such a \(\tau_1\) exists whenever \(n\ge5\), since \((n-2)!\ge6\), and also when \(n=4\) and the crossed diagonal has no cyclic completion.

The only remaining case is \(n=4\) with two exceptional completions. They differ by swapping the two remaining columns. Consequently the second row vector is
\[
(-2s,1+2s).
\]
Together with (5.7) its determinant is
\[
(1+2s)^2-4=1+4s\in\{5,-3\},
\tag{5.8}
\]
again nonzero. Thus in every case \(A=0\).

We have proved that for every cyclic block, the product of any two distinct coefficients of \(a\) in that block vanishes. Therefore
\[
\mathcal Z_2(A_{h_n})\subseteq\mathcal Z_2(A_{g_n}),
\]
so its dimension is at most \(n\). Conversely every linear combination of differential variables from one fixed row has square zero on **every** matching-supported polynomial, because no matching monomial uses two entries from that row. Each row thus supplies an \(n\)-dimensional linear subspace of \(\mathcal Z_2(A_{h_n})\). The same holds for columns. Therefore the dimension is exactly \(n\). ∎

**Meaning.** Even full output support, conciseness, and the minimal possible square-zero dimension inside this matching-support class do not force circuit hardness. Proposition R6 does not prove that every finer invariant of the square-zero scheme fails, nor that every apolar syzygy invariant fails.

**A sharper description.** The proof actually gives
\[
\mathcal Z_2(A_{h_n})=\mathcal Z_2(A_{g_n})\cap\{A:\operatorname{rank}A\le1\}.
\tag{5.9}
\]
Indeed the established cyclic-block pair conditions give \(a^2g_n=0\); hence \(a^2h_n=0\) is then equivalent to \(a^2\det_n=0\). Conversely the two conditions imply the sum condition.

A nonzero rank-one matrix has rectangular support \(R\times C\). Condition (5.2) says that the map \((i,j)\mapsto j-i\) from \(R\times C\) to \(\mathbb Z/n\mathbb Z\) is injective, or equivalently
\[
(R-R)\cap(C-C)=\{0\}.
\tag{5.10}
\]
Thus (5.9) is a finite union of rank-one cones on these allowed rectangles. Such a cone has dimension \(|R|+|C|-1\), while injectivity implies \(|R||C|\le n\). If both sizes are at least two, its dimension is at most \(n-1\), because
\[
|R||C|-(|R|+|C|-1)=(|R|-1)(|C|-1)\ge1.
\]
Therefore the only dimension-\(n\) components are precisely the \(2n\) row and column spaces. For every \(n\ge4\), the permanent and the easy full-support control have both the same square-zero dimension and the same top-dimensional components, in the physical coordinate labels. Their smaller components and schemes can differ. This strengthens the calibration while preserving its precise limited scope.

**Novelty status.** The simple full-support control and its explicit completion proof were reconstructed in this round. The literature search found no exact priority match; that is not sufficient to claim originality. Its role here is adversarial calibration, not a claim of a new complexity theorem.

## 6. Symmetric-group representations: actual distinctions and their scope

Under row and column permutations, \(A_{p_+}\) and \(A_{p_-}\) are stable quotients. Their degree-\(k\) pieces carry different representations despite equal dimensions:
\[
(A_{p_+})_k\cong M^{(n-k,k)}\otimes M^{(n-k,k)},
\qquad
(A_{p_-})_k\cong\Lambda^k\mathbb C^n\otimes\Lambda^k\mathbb C^n.
\tag{6.1}
\]
Here \(M^{(n-k,k)}\) is the permutation representation on \(k\)-subsets. Its decomposition is
\[
M^{(n-k,k)}\cong\bigoplus_{j=0}^{\min(k,n-k)}S^{(n-j,j)}.
\tag{6.2}
\]
For \(1\le k\le n-1\),
\[
\Lambda^k\mathbb C^n\cong
S^{(n-k,1^k)}\oplus S^{(n-k+1,1^{k-1})}.
\tag{6.3}
\]
Equation (6.3) follows by splitting the permutation representation as the trivial representation plus the standard representation and taking exterior powers. Equation (6.2) is the usual Young-rule decomposition of a two-row permutation module. These standard formulas should be read with the degree-reversing map (1.1) in mind: on the derivative side, the semi-invariance character of the determinant twists the apparent action. Comparing derivative modules without this twist would be a convention error.

The differences in (6.1) are useful for identifying the actual quadratic relation orientation. For example the determinant quadratic apolar generators form \(\operatorname{Sym}^2E\otimes\operatorname{Sym}^2F\), while the complementary degree-two quotient is \(\Lambda^2E\otimes\Lambda^2F\). The determinant's first linear syzygy representation is
\[
(S_{(3)}E\otimes S_{(2,1)}F)\oplus
(S_{(2,1)}E\otimes S_{(3)}F),
\]
as [AR], Propositions 7.1–7.2, explicitly proves. These are identities about the actual apolar resolution; they are not identities satisfied by every small general circuit.

**Important implementation limit.** A symmetric output does not imply an equivariant small-state implementation. One can act on every input of a small circuit and obtain another small circuit, but it does not follow that the span of the original internal states carries the whole group action at the same cost. Explicit averaging over \(S_n\times S_n\) can have factorial overhead. Symmetry-restricted lower bounds, such as [LR], therefore require their symmetry hypothesis; no symmetrization transfer is assumed here.

## 7. Fixed-order apolar tests and the coefficient-degree budget

This section gives a limited, quantified connection to the Round-6 saturation theorem. It does **not** say that all syzygy methods fail.

Let \(N\) be the number of physical variables and \(d\) the physical degree. The second catalecticant
\[
C_2(p):S_2\to R_{d-2},\qquad D\mapsto Dp
\]
has entries linear in output coefficients and \(Q=\binom{N+1}{2}\) columns. On a chart where \(\operatorname{rank}C_2(p)=r\) and a chosen \(r\times r\) minor \(\Delta\ne0\), Cramer's rule gives a basis of its kernel whose coefficients have homogeneous polynomial numerators of degree \(r\) and common denominator \(\Delta\), also degree \(r\). Multiplying the basis vectors by \(\Delta\) produces actual polynomial quadrics \(g_j(p)\), still spanning the kernel on the chart.

For fixed \(e\ge0\), consider the multiplication matrix
\[
\mu_e(p):S_e\otimes\operatorname{span}\{g_j(p)\}\to S_{e+2}.
\]
Its entries have coefficient degree \(r\). It has
\[
B_e=\binom{N+e+1}{e+2}
\]
rows, so any \(R\times R\) minor has coefficient degree
\[
k=rR\le Q B_e=O(N^{e+4})\quad(e\text{ fixed}).
\tag{7.1}
\]
The true degree can be smaller; (7.1) is only an upper bound for this explicit chart construction.

Suppose such a minor, after all required chart issues are handled, is asserted to give a nonzero polynomial identity \(F\) on **all** budget-\(s\) circuit outputs. Let \(\ell(d)\) denote an addition-chain length for \(d\). Round-6 unconditional saturation prohibits this once
\[
s\ge k(\ell(d)-1).
\tag{7.2}
\]
If the assertion instead concerns every exact output in matching support and \(d=n\), the support-conditioned saturation theorem prohibits a nonzero identity once
\[
s\ge k(d-2).
\tag{7.3}
\]
Thus a fixed-order polynomial matrix of polynomial coefficient degree, considered as a global universal vanishing certificate, cannot by itself cover arbitrarily large polynomial budgets.

**Qualification.** A condition imposed only on a fixed apolar-rank stratum or only on a chart is not yet a global identity. Saturation cannot simply be applied to that local condition. One must show how all circuits outside the stratum are handled, and how denominators, rank jumps and other charts are covered. Neither the known determinant/permanent syzygy difference nor [FGOV]'s small-strength equations supplies this missing general-circuit argument.

In particular, [AR], Theorem 1.2, gives
\[
\beta_{2,4}(A_{p_-})=0,
\qquad
\beta_{2,4}(A_{p_+})=2\binom n2\binom n4.
\]
The first difference is at \(n=4\), not \(n=3\). This is an exact parameterized apolar distinction. It has no established implication that general small circuits must have the determinant value of this Betti number. [AR], §1.2 explicitly describes the search for such general complexity consequences as unresolved. [FGOV], Theorem 4.1, proves a degree-60 equation for cubic slice rank two in five variables; it does not claim an arbitrary-budget general-circuit criterion.

## 8. The constructive continuous formulation and FRO

The root/model branches investigate a cubic stationary action encoding a circuit's forward and reverse equations. This representation branch records the invariant-content distinction, rather than duplicating their construction.

There are two different maps:

1. \(p\mapsto\mathscr D(p)\) is canonical and linear on individual derivative coordinates, but its full vector-space dimension can be exponential for an easy target.
2. A small circuit \(C\mapsto\mathscr S_C(x,z)\), with a small number of hidden variables \(z\), is a noncanonical continuous witness. Its stationary equations encode the shared forward values and reverse adjoints. The critical value recovers \(p(x)\).

The relevant operator relation at a nondegenerate stationary branch \(z=z(x)\) is the Hessian Schur complement
\[
\nabla_x^2p=
\mathscr S_{xx}-\mathscr S_{xz}\mathscr S_{zz}^{-1}\mathscr S_{zx},
\tag{8.1}
\]
with the root/model branches responsible for precise signs, hypotheses and budget equivalence. Its derivation is implicit differentiation of \(\mathscr S_z(x,z(x))=0\), giving \(z_x=-\mathscr S_{zz}^{-1}\mathscr S_{zx}\), followed by differentiation of \(p_x=\mathscr S_x\).

### Proposition R7 — hidden Hessian spectra are gauge dependent

**Assumptions.** \(\mathscr S\) is a polynomial action, \(z=S w\) for a constant invertible matrix \(S\), and the hidden Hessian is nondegenerate at the branch under study.

The substitution preserves hidden dimension, total degree, stationary critical value and nondegeneracy, but transforms the hidden Hessian as
\[
\widetilde{\mathscr S}_{ww}=S^{\mathsf T}\mathscr S_{zz}S.
\tag{8.2}
\]
It preserves the Schur complement (8.1) exactly. Therefore ordinary eigenvalues of the hidden Hessian are not invariants of the output or of hidden-variable count. At a fixed point, every nondegenerate symmetric form over \(\mathbb C\) is congruent to the identity.

**Proof.** Chain rule gives \(\widetilde{\mathscr S}_{xw}=\mathscr S_{xz}S\), \(\widetilde{\mathscr S}_{wx}=S^{\mathsf T}\mathscr S_{zx}\), and (8.2). Substitute \((S^{\mathsf T}HS)^{-1}=S^{-1}H^{-1}S^{-\mathsf T}\) into (8.1). The factors cancel. Congruence classification follows by symmetric Gaussian elimination in characteristic not two. ∎

**Consequence.** A useful continuous operator certificate must retain an appropriate joint block realization or gauge-invariant elimination datum. Raw hidden-Hessian spectra discard too much, just as the aggregate spectra in Proposition R2 do. This does not rule out spectra of properly defined intrinsic operators or a more constrained gauge group in a specialized model.

The exact established precedent [BT] is especially relevant: it constructs multiplication matrices of an apolar quotient and obtains commuting ROABPs. Thus function → quotient algebra → actual multiplication operators → algorithm is already a rigorous paradigm. Its resulting width is controlled by derivative-space dimension, which is exponential for the determinant example. A general circuit proof must retain nonlinear shared realization beyond this canonical linear state count.

## 9. What this branch closes, and what remains open

**Closed with complete proofs.** Equal Hilbert profiles and canonical algebra models; equal individual multiplication ranks and aggregate spectra; unequal coherent square-zero geometry; impossibility of diagonal sign algebra conjugacy; cheap supported and full-support families with permanent's square-zero dimension; hidden-Hessian congruence invariance.

**Known external theorem rather than new work.** Full apolar generators and Hilbert functions; minimal first syzygy counts; classification of the \(2\times2\)-permanental variety; commuting-ROABP construction; symmetry-restricted determinantal lower bounds.

**Not closed.** No invariant has been proved to be forced, at a suitably growing scale, by every small general circuit and then violated by permanent. No small-circuit upper bound for full derivative-module dimension exists in the needed polynomial form. No cost-free extraction of equivariant state modules or apolar syzygies is assumed. No statement about border complexity follows from exact-support incidence without an additional closure theorem.

**Most precise next task for this branch.** Work with an actual budgeted joint block realization (for example the stationary-action forward/reverse blocks), quotient its harmless gauge, and define an invariant that is stable under adding redundant states. Prove its upper bound on every budgeted realization before asking whether permanent violates it. The familiar target-intrinsic apolar structures remain valuable calibration data, but the full-support control (5.4) must be included in every square-zero-dimension test.

## 10. Exact finite checks

Run `python3 tests/representation_exact.py` from this round's directory. The script uses Python integers only and writes `tests/representation_exact_results.json`.

* Canonical Hilbert functions, individual operator ranks and aggregate counts checked for \(2\le n\le7\).
* Associativity checked on 16,432 basis triples for \(n=2,3\), both products.
* Formula (4.5) checked on 50 deterministic integer examples for \(2\le n\le6\).
* Set-theoretic permanent support classification checked on all 81 matrices of size \(2\times2\) and all 19,683 matrices of size \(3\times3\) with entries in \(\{-1,0,1\}\).
* Completion coefficient rank-two witnesses in Proposition R6 checked for every cyclic edge pair for \(4\le n\le8\): respectively 24, 50, 90, 147 and 224 cases.
* Full support coefficients checked by complete permutation enumeration for \(4\le n\le7\).

All checks passed. These checks test formulas and edge cases; the parameterized results depend on the proofs above.

## 11. Raz–Narayanan elusive maps: exact relevance to the critical-jet map

This section was added after reading Narayanan's 2026 primary report [Na], §§1.2–1.3 and Definitions 1, 3–5, together with Raz's original [Ra], Propositions 3.6–3.7 and Corollaries 3.8–3.10. The symbols below distinguish the number of physical variables from the number of coefficient parameters.

### 11.1 The sufficient construction in the literature

A polynomial map \(f:\mathbb C^u\to\mathbb C^q\) is \((s,r)\)-elusive if
\[
f(\mathbb C^u)\not\subseteq G(\mathbb C^s)
\quad\text{for every polynomial }G:\mathbb C^s\to\mathbb C^q
\text{ of degree at most }r.
\tag{11.1}
\]
This quantifies over **every** such parameter map, not just one universal circuit map. The degree of a coordinate map is not its arithmetic-circuit complexity.

Narayanan considers monomial coordinate maps \(f_i(z)=z^{\alpha_i}\). With a positive integer weight vector \(\beta\), let \(B=\{\langle\alpha_i,\beta\rangle\}_i\). Choose output-coordinate monomials of degree at most \(k\) whose composed exponents are distinct elements of the iterated sumset \(k^{\le}B\). Their span \(L\) satisfies
\[
\dim L=|k^{\le}B|.
\]
For any degree-\(r\) competing map with \(s\) parameters,
\[
\operatorname{rank}(G^*|_L)\le\binom{s+kr}{kr}.
\tag{11.2}
\]
Hence the strict inequality
\[
|k^{\le}B|>\binom{s+kr}{kr}
\tag{11.3}
\]
produces a nonzero output-coordinate polynomial vanishing on the competitor but not identically on the monomial target. The roots-of-unity/Chebotarev argument further supplies a uniform finite hitting set on which at least one target point avoids the competitor. Thus the rank/kernel logic directly resembles the pullback interface of this project.

Theorem 2 of [Na] places an explicit expanding exponent matrix in the parameter regime required by Raz's Corollary 3.9 and obtains VP\(\ne\)VNP **conditionally on constructing that matrix**. The theorem retains a superpolynomial competing parameter budget, controlled coordinate exponents, and uniform poly-definability. It is not an already proved separation. Theorem 1 constructs an elusive curve with exponential coordinate degree; the paper explicitly explains that this degree prevents it from yielding the desired lower bound. Definitions 3–4 require a single uniform coefficient-defining circuit, including binary coordinate indices. Merely producing one explicit point, one nonuniform coordinate table, or a high-degree evasive curve does not satisfy these quantitative requirements.

### Proposition R8 — full elusiveness is impossible for the present weighted target at the critical-map parameters

**Assumptions.** \(n\ge2\), \(N=n^2\), \(W_n=\mathbb C[X]_n\), and
\[
\Psi_{+,n}:\mathbb C^N\to W_n,
\qquad
T\longmapsto\operatorname{per}_n(T\odot X).
\tag{11.4}
\]
Let \(P\ge N\), and \(r\ge n\). Then \(\Psi_{+,n}\) is **not** \((P,r)\)-elusive.

**Proof.** Its coefficient in the perfect-matching coordinate indexed by \(\sigma\) is
\[
\prod_{i=1}^n t_{i,\sigma(i)},
\]
of parameter degree exactly \(n\); every forbidden coefficient is zero. Let \(\pi:\mathbb C^P\to\mathbb C^N\) retain the first \(N\) coordinates. The explicit competing map
\[
G=\Psi_{+,n}\circ\pi
\tag{11.5}
\]
has degree \(n\le r\) and image exactly \(\Psi_{+,n}(\mathbb C^N)\). It is therefore a counterexample to the universal quantifier in (11.1). ∎

For the normalized critical-jet map in model Proposition M8,
\[
\Gamma_{N,M,n}:\mathbb C^P\to W_n,
\quad
P=\binom{N+M+3}{3}-M-\frac{M(M+1)}2,
\quad r=2n-2.
\tag{11.6}
\]
The action's free pure-\(X\) linear coefficients already give \(P\ge N\). Also \(2n-2\ge n\) for \(n\ge2\). Thus Proposition R8 applies at **every** critical-map hidden budget, regardless of the hardness of permanent. Even if irrelevant direct action coefficients are removed in degrees \(n\ge4\), the mixed linear \(X\)-\(Y\) coefficients alone supply \(MN\ge N\) parameters when \(M\ge1\). No claim that the relevant map \(\Gamma\) is easy or hard is needed for this non-elusiveness observation: the competing map (11.5) is allowed by definition, even though its coordinates are not given free simultaneous arithmetic computation in our circuit model.

**A matching raw-count limitation.** For every coefficient-test subspace \(L\) of degree at most \(k\),
\[
\operatorname{rank}(\Psi_{+,n}^*|_L)
\le\binom{N+nk}{nk}
\le\binom{P+(2n-2)k}{(2n-2)k}.
\tag{11.7}
\]
The first inequality holds because the composed functions have degree at most \(nk\) in \(N\) entry weights. The second follows by padding variables and raising the allowed degree. Therefore comparing the target only with the **generic parameter-dimension bound** (11.2) cannot force a rank gap at the parameters (11.6), for any \(k\). A huge evaluation weight vector \(\beta\) cannot increase the number of distinct composed exponent vectors beyond this source-variable count. This does not rule out a smaller, structure-specific upper bound on the actual \(\Gamma\) pullback.

**Precise consequence.** Narayanan's full-elusiveness sufficient construction cannot be substituted directly into the weighted-permanent/critical-jet instance with these parameter budgets. It remains a useful source of techniques and possible alternative target families. Proposition R8 does not say that \(\Psi_{+,n}\) is contained in this **particular** critical-jet map.

### 11.2 The positive interface: evading one genuinely universal budgeted map is enough

The problem needed here is the weaker, map-specific assertion
\[
\Psi_{+,n}(\mathbb C^N)\not\subseteq
\operatorname{im}\Gamma_{N,M,n},
\tag{11.8}
\]
or the stronger closed-image assertion with \(\overline{\operatorname{im}\Gamma}\). It is unnecessary to evade all polynomial maps with the same \((P,r)\). Model Proposition M8 proves that \(\Gamma_{N,2m,n}\) covers all degree-\(n\) outputs of circuits with at most \(m\) nonscalar products. Thus actual evasion of this full map, unlike evasion of an arbitrarily restricted subfamily, gives a valid general-circuit statement.

There is no hidden simplification from using the weighted family. Its relation to a single permanent is exact. For any linear physical substitution \(X\mapsto LX\), the action \(A(LX,Y)\) retains its normalized seed and hidden Hessian, its branch is \(Y_A(LX)\), and its degree-\(n\) critical jet is \(\Gamma(A)(LX)\). Hence the full image of \(\Gamma_{N,M,n}\) is closed under physical linear substitution. In particular,
\[
\operatorname{per}_n\in\operatorname{im}\Gamma_{N,M,n}
\quad\Longleftrightarrow\quad
\Psi_{+,n}(\mathbb C^N)\subseteq\operatorname{im}\Gamma_{N,M,n}.
\tag{11.9}
\]
The forward implication substitutes \(x_{ij}\mapsto t_{ij}x_{ij}\); the reverse chooses every \(t_{ij}=1\). The same equivalence holds with the Zariski closure: every fixed physical linear substitution maps the image into itself and, by continuity, maps its closure into itself.

Consequently, proving (11.8) with \(M=2m\) implies \(\operatorname{MC}(\operatorname{per}_n)>m\). Proving the closed-image version excludes even the closure of the \(m\)-product circuit output set, since that set is contained in the image and closure preserves containment. To reach VP\(\ne\)VNP via permanent, this must succeed with unbounded polynomial budgets, not just one fixed \(m\) or one special normalized subfamily. A support-conditioned closure must still retain the different closure order emphasized in the round contract; it is not automatically this unconditional closed-image assertion.

The constructive lesson from [Na] is therefore specific: seek a space of tests whose **actual** critical-map pullback has a controlled kernel and whose target pullback does not kill that kernel. Sumset expansion and Fourier minors are possible tools for the second task when the test restriction permits them; they do not supply the missing structure-specific first bound for \(\Gamma\). All matching-only, sign-blind monomial, and coefficient-degree saturation constraints of Round 6 continue to apply.

## Primary sources and precise scope

**[Sh]** Masoumeh Sepideh Shafiei, *Apolarity for determinants and permanents of generic matrices*, arXiv:1212.0515, https://arxiv.org/pdf/1212.0515. Theorems 2.12–2.13: quadratic generators. Theorem 3.5: cactus/smoothable/Waring lower bounds, not general circuit bounds.

**[AR]** Jarod Alper and Rowan Rowlands, *Syzygies of the apolar ideals of the determinant and permanent*, arXiv:1709.09286, https://arxiv.org/html/1709.09286v1. Lemma 2.1: Hilbert functions. Theorem 1.2: first syzygy counts, including quadratic relation generators for permanent. §1.2: general complexity motivation and absence there of a new complexity implication. §2.5: target symmetry groups. Propositions 7.1–7.3: actual determinant resolution representations.

**[LS]** Reinhard C. Laubenbacher and Irena Swanson, *Permanental Ideals*, arXiv:math/9812112, https://arxiv.org/abs/math/9812112, author PDF https://www.math.purdue.edu/~iswanso/permanent.pdf. Theorem 4.1: minimal components of the \(2\times2\)-permanental variety. Corollary 4.3: component count. Theorem 5.4: radical; the quadratic ideal itself is generally not radical.

**[BT]** Vishwas Bhargava and Anamay Tengse, *Explicit Commutative ROABPs from Partial Derivatives*, arXiv:2407.10143, https://arxiv.org/html/2407.10143v1. Theorem 1.6: commutative ROABP width at most full derivative dimension for homogeneous forms. §§3–4: apolar multiplication matrices and determinant worked example. The FSTTCS publication uses a different theorem numbering; specify the arXiv version when quoting 1.6.

**[FGOV]** Cosimo Flavi, Fulvio Gesmundo, Alessandro Oneto and Emanuele Ventura, *Polynomials of small slice rank and strength*, arXiv:2509.12322, https://arxiv.org/html/2509.12322v1. §4 describes a syzygy construction and its unresolved independence difficulty in general. Theorem 4.1 proves the cubic slice-rank-two/five-variable degree-60 equations. Those equations do not cut out precisely that variety; see the following discussion in §4.1.

**[LR]** J. M. Landsberg and Nicolas Ressayre, *Permanent v. determinant: An exponential lower bound assuming symmetry and a potential path towards Valiant's conjecture*, arXiv:1508.05788, author PDF https://math.univ-lyon1.fr/~ressayre/PDFs/permdetsym.pdf. Use solely as a primary precedent for the importance of the explicit equivariance restriction. No general symmetry-preserving circuit conversion is imported.

**[Na]** Anand Kumar Narayanan, *Arithmetic circuit lower bounds from sumset expansion*, ECCC TR26-138 (2026), https://eccc.weizmann.ac.il/report/2026/138/ and https://eccc.weizmann.ac.il/report/2026/138/download. Definition 1: full elusiveness. §1.3: monomial pullback, iterated sumsets and kernel/hitting-set argument. Theorem 1: exponentially high-degree elusive curves. Theorem 2: conditional VP/VNP consequence of an explicit exponent-expander construction at the required parameters. Definitions 3–4: poly-definability and uniform explicit presentations. The ECCC primary PDF was successfully read; arXiv:2607.15848 was supplied by root, but the arXiv abstract URL was unavailable in this branch's tool, so bibliographic claims here rely on ECCC.

**[Ra]** Ran Raz, *Elusive Functions and Lower Bounds for Arithmetic Circuits*, Theory of Computing 6 (2010), 135–177, https://theoryofcomputing.org/articles/v006a007/v006a007.pdf. Definitions 1.1 and 1.3: elusiveness and poly-definability. Proposition 3.7: a specific universal bounded-degree map forced by a small circuit for a packaged polynomial. Corollaries 3.8–3.9: sufficiently strong uniformly explicit elusive maps imply general arithmetic-circuit and permanent lower bounds. The implication depends on all its parameter and packaging hypotheses, not merely on noncontainment in a chosen arbitrary map.

