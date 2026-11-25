# Round 7 model branch: shared differentiation, critical lifts, and the information barrier

Date: 2026-10-19. Field: \(\mathbb C\); all algebraic statements also hold in characteristic zero. This report establishes model and extraction statements, not a superpolynomial lower bound or a VP/VNP separation. Classical automatic differentiation is attributed below. The detailed algebraic formulations and constants are independently reconstructed here; no priority claim is made.

## 1. Objects and conventions

Let \(R=\mathbb C[\theta]\) be a coefficient ring. Derivatives below act only on physical variables \(x=(x_1,\ldots,x_N)\), so \(R\) consists of scalars. A division-free computation with \(m\) product gates can be written
\[
z_a=u_av_a,\qquad
u_a=\alpha_{a0}+\sum_j\alpha_{aj}x_j+\sum_{b<a}\alpha_{ab}^{z}z_b,
\qquad
v_a=\beta_{a0}+\sum_j\beta_{aj}x_j+\sum_{b<a}\beta_{ab}^{z}z_b,
\tag{1}
\]
and
\[
p=c_0+\sum_jc_j^x x_j+\sum_{a=1}^m c_a z_a.
\tag{2}
\]
All displayed coefficients belong to \(R\). All affine operations over \(R\) are free. Each product is charged at most one unit; a product that becomes scalar after a specialization can only reduce cost. This normal form contains every division-free circuit: contract its affine subcircuits between consecutive multiplication gates. It does not impose homogeneity or forbid cancellation.

**Uniformity caveat.** A statement over \(R\) produces polynomially parameterized transitions valid at every \(\theta\), with no genericity or denominator assumptions. It does not say that computing an arbitrary coefficient polynomial in \(\theta\) is free when \(\theta\) itself is charged as an input. We are differentiating a uniform family of physical circuits relative to its coefficient ring.

Write \(\operatorname{MC}_R(F_1,\ldots,F_t)\) for joint nonscalar multiplicative complexity over \(R\). An upper bound by \(m\) follows whenever an explicit \(m\)-product realization is given. The round-6 shared homogeneous-state parameter \(\mu\) is different from \(\operatorname{MC}\); its conversion remains \(\mu(H_dp)\le(d-2)\operatorname{MC}(p)\).

## 2. Exact common forward–reverse transitions

### Proposition M1: the factor-three joint gradient theorem

**Assumptions:** (1)–(2), arbitrary \(N,m\ge0\), division-free. **Conclusion:**
\[
\boxed{\operatorname{MC}_R(p,\partial_1p,\ldots,\partial_Np)\le3m.}
\tag{3}
\]
**Dependencies:** the product rule and a triangular reverse sweep. This is the division-free specialization of Baur–Strassen, Theorem 1; the proof below supplies polynomial uniformity over \(R\). **Consequence:** a lower bound on the joint derivative computation transfers to the scalar circuit with a factor-three loss. **Limit:** it does not imply that every decomposition, projection, apolar basis, or syzygy of the derivative tuple is cheaply computable.

**Proof.** Let \(\lambda_a\) be the reverse adjoint of register \(z_a\). Initialize \(\lambda_a=c_a\) and \(g_j=c_j^x\). For \(a=m,m-1,\ldots,1\), form
\[
A_a=\lambda_a v_a,\qquad B_a=\lambda_a u_a,
\tag{4}
\]
using at most two products, and make the free updates
\[
\lambda_b\mathrel{+}=\alpha_{ab}^{z}A_a+\beta_{ab}^{z}B_a\quad(b<a),
\qquad
g_j\mathrel{+}=\alpha_{aj}A_a+\beta_{aj}B_a.
\tag{5}
\]
This is the repeated substitution of
\(dz_a=v_a\,du_a+u_a\,dv_a\) into \(dp=c^x\cdot dx+\sum_ac_a\,dz_a\).
At termination \(dp=\sum_jg_jdx_j\), hence \(g_j=\partial_jp\). The forward computation costs \(m\), and (4) costs at most \(2m\). Only additions and multiplications occur, so the construction remains polynomial at all parameter values. \(\square\)

### The triangular transport matrices

Define an \(m\times m\) strictly lower triangular matrix \(M\) and an \(m\times N\) matrix \(C\) by
\[
M_{ab}=\alpha_{ab}^{z}v_a+\beta_{ab}^{z}u_a\quad(b<a),\qquad
C_{aj}=\alpha_{aj}v_a+\beta_{aj}u_a,
\tag{6}
\]
with \(M_{ab}=0\) for \(b\ge a\). Let \(G_{aj}=\partial_jz_a\), and set \(D=I-M\). Differentiating (1) yields
\[
DG=C,\qquad
G=D^{-1}C,\qquad
\lambda=D^{-T}c,
\qquad
\boxed{\nabla p=c^x+C^T\lambda.}
\tag{7}
\]
These are polynomial identities: \(M^m=0\), so
\[
D^{-1}=I+M+\cdots+M^{m-1},\qquad \det D=1.
\tag{8}
\]
The inverse notation in (7) hides no division. Equations (6)–(8) retain which same forward registers generate every reverse transition. Replacing \(M,C,\lambda\) by arbitrary unrelated polynomial arrays discards this fact.

## 3. A real shared Hessian factorization and its ceiling

For each gate define its total operand gradients
\[
a_a=\nabla u_a=\alpha_a^x+\sum_{b<a}\alpha_{ab}^{z}\nabla z_b,
\qquad
b_a=\nabla v_a=\beta_a^x+\sum_{b<a}\beta_{ab}^{z}\nabla z_b.
\tag{9}
\]

### Proposition M2: gatewise Hessian identity

**Assumptions:** as in M1. **Conclusion:**
\[
\boxed{H_p=\sum_{a=1}^m\lambda_a(a_ab_a^T+b_aa_a^T).}
\tag{10}
\]
Equivalently, with \(U\) having rows \(a_1^T,b_1^T,\ldots,a_m^T,b_m^T\),
\[
H_p=U^T\,\operatorname{diag}\!\left(
\begin{bmatrix}0&\lambda_1\\\lambda_1&0\end{bmatrix},\ldots,
\begin{bmatrix}0&\lambda_m\\\lambda_m&0\end{bmatrix}
\right)U.
\tag{11}
\]
All entries are polynomials and share the transitions in (6)–(9).

**Proof.** Since the operands are affine in preceding registers,
\[
H_{z_a}=v_a\sum_{b<a}\alpha_{ab}^{z}H_{z_b}
+u_a\sum_{b<a}\beta_{ab}^{z}H_{z_b}
+a_ab_a^T+b_aa_a^T.
\tag{12}
\]
The initial Hessian is \(H_p=\sum_ac_aH_{z_a}\). Eliminate \(H_{z_m},H_{z_{m-1}},\ldots\) using (12). The coefficient accumulated on \(H_{z_a}\) is exactly \(\lambda_a\) from the reverse sweep (5). This proves (10). \(\square\)

**Precise complexity consequence.** Over \(\mathbb C(x)\), and after every point specialization,
\[
\operatorname{rank}H_p\le2m,
\qquad
\operatorname{MC}(p)\ge\tfrac12\operatorname{rank}H_p.
\tag{13}
\]
The bound is sharp as a rank mechanism: \(p=\sum_{a=1}^m x_ay_a\) has Hessian rank \(2m\) and an \(m\)-product realization. Since \(H_p\) is \(N\times N\), (13) alone can never yield more than \(N/2\) as a numerical lower bound. For permanent \(N=n^2\), this is at most quadratic in \(n\).

The full shared factorization carries more structure than its rank, but no theorem here proves that this extra structure separates permanent. In particular, integrability \(H=H^T\) and exactness of \(\nabla p\) hold for every polynomial.

**Cheap extraction actually established.** All \(\nabla z_a,a_a,b_a\) can be formed by forward differentiation of each original gate in the \(N\) coordinate directions: at most \((1+2N)m\) products including the original forward pass. Adding the common reverse adjoints costs at most \(2m\), so all factors in (11) have joint cost at most \((2N+3)m\). Alternatively, reverse-differentiating each intermediate output separately gives the looser \(m+2m^2+2m\) bound. Neither construction justifies a cheap basis for any kernel or syzygy module extracted from those factors.

**Control check.** At the all-ones matrix, for \(n\ge2\),
\[
H_{\mathrm{per}_n}(\mathbf1)=(n-2)!\,(J_n-I_n)\otimes(J_n-I_n),
\tag{14}
\]
which has full rank \(n^2\). At \(X=I_n\),
\[
H_{\det_n}(I_n)[B]=(\operatorname{tr}B)I_n-B^T,
\tag{15}
\]
also has full rank \(n^2\): the scalar, symmetric traceless, and skew-symmetric subspaces have eigenvalues \(n-1,-1,+1\), respectively. Thus this Hessian rank test treats both targets alike. These elementary evaluations are independently derived from the first two derivatives of the permutation formulas; they are not new lower-bound claims.

## 4. Parameterized extraction beyond the first derivative

### Proposition M3: compressed Hessians and higher jets

**Assumptions:** (1)–(2); \(r\) directions \(v_1,\ldots,v_r\in R^N\), constant with respect to \(x\). **Conclusions:**
\[
\boxed{\operatorname{MC}_R(p,\nabla p,H_pv_1,\ldots,H_pv_r)
\le(3+6r)m.}
\tag{16}
\]
For \(q\ge1\), all ordinary partial derivatives through total order \(q\) satisfy
\[
\boxed{\operatorname{MC}_R\big((\partial^\alpha p)_{|\alpha|\le q}\big)
\le3\binom{2N+q-1}{q-1}m.}
\tag{17}
\]
More generally, applying directional jets of order \(q-1\) in \(r\) directions to the common tuple \((p,\nabla p)\) costs at most
\[
3\binom{2r+q-1}{q-1}m.
\tag{18}
\]
**Dependencies:** M1 and truncated polynomial multiplication. Pearlmutter's Section 3 supplies the classical Hessian–vector method; the explicit affine-free bounds here are reconstructed rather than quoted.

**Proof.** Run the \(3m\)-product circuit for \((p,\nabla p)\) with input
\(x+\sum_{i=1}^r t_iv_i\) in
\[
R[x][t_1,\ldots,t_r]/\langle t^\alpha:|\alpha|\ge q\rangle.
\]
For a gate \(z=uv\), its coefficient of \(t^\gamma\) is
\[
z_\gamma=\sum_{\alpha+\beta=\gamma}u_\alpha v_\beta.
\tag{19}
\]
There are
\[
\#\{(\alpha,\beta)\in\mathbb N^{2r}:|\alpha|+|\beta|\le q-1\}
=\binom{2r+q-1}{q-1}
\]
ordered products over all output coefficients of a single gate. Every affine operation remains affine coefficientwise. This proves (18). For \(q=2\), constant and linear coefficients are \(p,\nabla p\) and their directional derivatives, yielding (16). For (17), use \(r=N\) coordinate directions; every derivative \(\partial^\alpha p\), \(|\alpha|=q\), occurs as a derivative of order \(q-1\) of one component of \(\nabla p\). Factorials are scalar constants. \(\square\)

**Ranges and limits.** For fixed \(q\), the overhead is polynomial in \(N\); for \(q\) growing with \(N\), it can be superpolynomial. The theorem is a sufficient upper bound, not an optimal extraction cost. One may not demand a budget-independent controller for all derivative orders. Directions that are themselves nonlinear functions of \(x\), or kernel bases selected from a derivative matrix, are not covered without accounting for their construction and derivatives.

This gives a useful transfer rule: a lower bound \(B\) on the indicated joint jet task implies only
\[
\operatorname{MC}(p)\ge
\frac{B}{3\binom{2N+q-1}{q-1}}.
\tag{20}
\]
The overhead must be retained when \(q\) grows.

## 5. Canonical jets have exactly the same coefficient information

Let \(W_d=\mathbb C[x]_d\). For \(d\ge1\) define
\[
\mathcal J:W_d\longrightarrow V_d:=W_d\oplus W_{d-1}^{\oplus N},
\qquad p\longmapsto(p,\partial_1p,\ldots,\partial_Np).
\tag{21}
\]
Let \(A=\operatorname{Sym}(W_d^*)\) and \(B=\operatorname{Sym}(V_d^*)\) be their coefficient coordinate rings. Coefficient degree is different from physical degree \(d\).

### Proposition M4: same-degree coefficient-ring and support-quotient equivalence

**Assumptions:** a fixed homogeneous degree \(d\ge1\), any polynomial profile map \(\Phi:\Theta\to W_d\), and any linear output space \(S\subseteq W_d\). **Conclusions:**

1. \(\mathcal J\) is a split injective linear map, and
   \[
   \boxed{B/\ker\mathcal J^*\simeq A}
   \tag{22}
   \]
   is an isomorphism preserving coefficient degree.
2. For every degree bound \(k\) and every test space \(L\subseteq B_{\le k}\),
   \[
   \operatorname{rank}((\mathcal J\Phi)^*|_L)
   =\operatorname{rank}(\Phi^*|_{\mathcal J^*L}).
   \tag{23}
   \]
   Every ordinary degree-\(k\) test has a degree-\(k\) representative on the jet tuple.
3. Let \(I(S)\subseteq A\) and \(I(\mathcal J S)\subseteq B\) be their linear vanishing ideals, and
   \[
   J_{\mathrm{bad}}=\langle\Phi^*I(S)\rangle\subseteq\mathbb C[\Theta].
   \]
   Then
   \[
   \boxed{\langle(\mathcal J\Phi)^*I(\mathcal J S)\rangle
   =J_{\mathrm{bad}}.}
   \tag{24}
   \]
   In the quotient \(\mathbb C[\Theta]/\sqrt{J_{\mathrm{bad}}}\),
   \[
   \ker\overline{(\mathcal J\Phi)^*}
   =(\mathcal J^*)^{-1}(\ker\bar\Phi^*).
   \tag{25}
   \]
   The analogous identity holds with \(J_{\mathrm{bad}}\) itself, without taking its radical.

**Proof.** Projection to the first coordinate is a left inverse of \(\mathcal J\). Therefore \(\mathcal J^*\) is a graded surjective homomorphism with kernel generated by the linear compatibility equations \(g_i-\partial_i p=0\). This proves (22); composition of pullbacks proves (23). Pulling back the linear annihilator of \(\mathcal J S\) along \(\mathcal J\) gives exactly the linear annihilator of \(S\): inclusion is immediate, and every linear functional on \(W_d\) extends along the split embedding. The generated parameter ideals are therefore equal, proving (24). Composition followed by the same quotient map proves (25). \(\square\)

**Gradient only.** The output coordinate \(p\) can be omitted at fixed positive degree: Euler's identity gives a linear left inverse
\[
\mathcal E(g)=\frac1d\sum_i x_i g_i.
\tag{26}
\]
The image of \(p\mapsto\nabla p\) is exactly the homogeneous curl-free tuples:
\[
\partial_i g_j=\partial_j g_i.
\tag{27}
\]
Indeed, if (27) holds, then
\(\partial_j\mathcal E(g)=\frac1d(g_j+\sum_i x_i\partial_i g_j)=g_j\).
These are universal linear compatibility equations, not budget-sensitive circuit identities.

**Coordinate-support version.** If \(S\) is spanned by monomials, the obvious forbidden-support coefficients of the derivative tuple produce the same ideal. A forbidden coefficient \(p_\alpha\), \(|\alpha|=d>0\), appears in \(\partial_ip\) as \(\alpha_ip_\alpha\) for any \(i\) with \(\alpha_i>0\); the corresponding monomial cannot be permitted in that derivative component unless \(x^\alpha\) was permitted in \(S\). This also proves (24) directly for permanent's matching support.

**Higher jets.** Including any finite family of canonical derivatives together with \(p\) gives the same split linear embedding, hence all conclusions (22)–(25) persist. No coefficient-degree test becomes more expressive solely by adding derivatives. In particular, the round-6 same-degree saturation and support-masking obstructions transfer unchanged. This is an exact equivalence, not a heuristic.

**Closure scope.** A split linear embedding is a closed immersion; hence
\(\overline{\mathcal J(Y)}=\mathcal J(\overline Y)\) for every subset \(Y\subseteq W_d\). Applying this to \(Y=\operatorname{im}\Phi\cap S\) preserves exactly the support-conditioned closure. It does not identify
\(\overline{\operatorname{im}\Phi\cap S}\) with
\(\overline{\operatorname{im}\Phi}\cap S\).

## 6. The natural Fischer metric makes the information barrier spectral too

Equip homogeneous polynomial spaces with the Fischer Hermitian inner product
\[
\langle x^\alpha,x^\beta\rangle_F=\delta_{\alpha\beta}\,\alpha!.
\tag{28}
\]
Multiplication by \(x_i\) is the adjoint of \(\partial_i\). Therefore on \(W_d\),
\[
\boxed{\mathcal J^\dagger\mathcal J
=I+\sum_i x_i\partial_i=(d+1)I.}
\tag{29}
\]
Thus \(\mathcal J/\sqrt{d+1}\) is an isometry onto its image. Full canonical derivative Gram data with this metric has precisely the original data up to its known normalization and additional zero directions. Choosing different component metrics can select different original tests; it does not add coefficient information.

For a jet including all derivatives up to order \(q\), normalize its multiindex component by \(1/\sqrt{\alpha!}\). Then
\[
\mathcal J_q^\dagger\mathcal J_q
=\sum_{r=0}^{\min(q,d)}\binom dr\,I.
\tag{30}
\]
To prove (30), apply the left side's order-\(r\) summand
\(\sum_{|\alpha|=r}x^\alpha\partial^\alpha/\alpha!\)
to \(x^\beta\), obtaining
\(\sum_{|\alpha|=r}\binom\beta\alpha=\binom dr\).
This is the multivariate Vandermonde identity. The normalization matters; using all ordered derivative entries gives a falling factorial instead.

## 7. An exact cubic critical-value lift that retains the hidden common circuit

Canonical output jets forget the internal witness. The following lift retains it explicitly.

### Proposition M5: triangular cubic generating family

**Assumptions:** (1)–(2). Regard \(z_1,\ldots,z_m\) temporarily as independent auxiliary variables, and introduce \(\lambda_1,\ldots,\lambda_m\). Define
\[
\boxed{\mathcal A(x,z,\lambda)
=c_0+c^x\cdot x+c\cdot z
+\sum_{a=1}^m\lambda_a(u_av_a-z_a).}
\tag{31}
\]
Its degree in \((x,z,\lambda)\) over \(R\) is at most three. Then:

1. The equations \(\partial_z\mathcal A=\partial_\lambda\mathcal A=0\) have a unique solution \((z(x),\lambda(x))\) in \(R[x]^{2m}\), valid for every \(x\) and parameter specialization.
2. At that solution,
   \[
   \mathcal A=p,\qquad \partial_x\mathcal A=\nabla p.
   \tag{32}
   \]
3. The auxiliary Hessian, evaluated on the solution, has block form
   \[
   K=\partial^2_{(z,\lambda)}\mathcal A
   =\begin{bmatrix}R_0&-D^T\\-D&0\end{bmatrix},
   \qquad
   \boxed{\det K=(-1)^m,}
   \tag{33}
   \]
   where \(D=I-M\) and
   \(R_0=\sum_a\lambda_a\partial_z^2(u_av_a)\).
4. The Hessian of the output is the exact Schur complement
   \[
   \boxed{H_p=\mathcal A_{xx}
   -\mathcal A_{xw}K^{-1}\mathcal A_{wx},\qquad w=(z,\lambda).}
   \tag{34}
   \]
   All inverses here are polynomial because \(\det D=1\).
5. The stationary ideal in \(R[x,z,\lambda]\) has quotient canonically isomorphic to \(R[x]\). In particular it is prime when \(R\) is a domain. This does not imply that a subsequently imposed parameter support ideal is radical.

**Proof.** The equations \(\partial_{\lambda_a}\mathcal A=0\) are exactly \(z_a=u_av_a\); solve them in increasing \(a\), without division. The equations \(\partial_z\mathcal A=0\) are
\(D^T\lambda=c\), solved in decreasing \(a\), since \(D\) is unit triangular. This proves uniqueness and polynomiality. At the solution every constraint term in (31) is zero, giving the first part of (32); differentiation of a stationary value gives its second part.

Differentiating the stationary equations produces the blocks in (33). Swap the two block rows; the swap has sign \((-1)^{m^2}=(-1)^m\), and the resulting block triangular matrix has determinant \(\det(-D)\det(-D^T)=1\). This proves the determinant identity. Explicitly,
\[
K^{-1}=\begin{bmatrix}
0&-D^{-1}\\
-D^{-T}&-D^{-T}R_0D^{-1}
\end{bmatrix}.
\tag{35}
\]
Differentiating \(\mathcal A_w(x,w(x))=0\) yields
\(w_x=-K^{-1}\mathcal A_{wx}\). Differentiating (32) and substituting gives (34).

Finally, successively eliminate each monic equation in \(z_a\), then each monic triangular equation in \(\lambda_a\). The quotient is \(R[x]\), proving (5). \(\square\)

**Converse and exact scope.** A generating family of the specific form (31), with exactly \(m\) constraints \(z_a-u_av_a\) and affine operands depending only on earlier \(z\)'s, immediately gives an \(m\)-product circuit for its critical value. Consequently the minimum number of such product constraints equals multiplicative complexity. This is an exact reformulation, not a lower-bound shortcut. Arbitrary cubic actions can have nonpolynomial algebraic branches, so the exact \(m\)-gate converse does not extend to them. Section 11 proves a different, polynomial-cost reconstruction under a regular seed and a finite-degree critical-value promise; Section 15 removes that promise when only a finite jet is requested.

**Why useful, and what is unproved.** The lift gives a concrete, finite hidden object in which common states, reverse sensitivities, integrability, and output all live. It may be a suitable starting point for elimination or operator certificates. Any invariant used against permanent must still distinguish small such lifts while allowing the determinant's small lift; extracting a uniform coefficient obstruction from (31) is precisely an unsolved difficulty here. Constant auxiliary Hessian determinant alone is far too weak: it holds for every circuit lift, and every polynomial admits some lift.

**Novelty status.** The construction is the ordinary Lagrange-multiplier encoding of a straight-line program combined with reverse differentiation. Its precise unit-triangular statement is reconstructed here; the literature search has not established priority or novelty. It is not presented as a new complexity theorem.

## 8. What the branch establishes for the next certificate attempt

The objects with proved polynomial extraction cost are: the output and gradient; any polynomial number of fixed-direction Hessian products; full derivatives of any fixed order; all forward operand gradients and reverse adjoints; and the explicit triangular cubic lift. Choosing apolar generators, kernel bases, syzygies, or a representation-adapted basis is not among these cost theorems.

The canonical jets are a useful coordinate organization but cannot create an output obstruction not already present at the same coefficient degree. The circuit-sensitive data lies in the **existence of a common triangular witness** (6)–(9) or (31), not in the universal derivative compatibility equations. A viable lower bound must exploit that existence condition beyond Hessian rank, and must retain its full budget-dependent quantifiers. No such scalable separating invariant has been proved in this branch.

## 9. Primary literature and exact locations

1. W. Baur and V. Strassen, *The Complexity of Partial Derivatives*, Theoretical Computer Science 22 (1983), 317–330, DOI [10.1016/0304-3975(83)90110-X](https://doi.org/10.1016/0304-3975(83)90110-X). Primary scanned article: <https://web.vu.lt/mif/s.jukna/tropical/Baur-Strassen.pdf>. Theorem 1, Section 2, pp. 318–322: nonscalar cost factor three; Theorem 2, Section 4, pp. 329–330: operation-by-operation refinement. Their original theorem permits rational operations; M1 uses a direct division-free proof and therefore has no specialization denominator.
2. B. A. Pearlmutter, *Fast Exact Multiplication by the Hessian*, Neural Computation 6(1) (1994), 147–160, DOI [10.1162/neco.1994.6.1.147](https://doi.org/10.1162/neco.1994.6.1.147). Author PDF: <https://www.bcl.hamilton.ie/~barak/papers/nc-hessian.pdf>. Section 3, equations (2)–(4): directional differentiation of a gradient program; Section 4.1, equations (8)–(9): forward/reverse realization. The factor in (16) is our conservative arithmetic count, not an optimality statement from that paper.
3. M. Betancourt, *A Geometric Theory of Higher-Order Automatic Differentiation*, arXiv:1812.11592, <https://arxiv.org/abs/1812.11592>. Used only for the broader geometric framing of derivative operators; no numerical bound in this report is imported from it.
4. M. Huot, S. Staton, M. Vákár, *Higher Order Automatic Differentiation of Higher Order Functions*, arXiv:2101.06757, <https://arxiv.org/abs/2101.06757>. Broader semantic justification for Taylor higher-order AD; (17)–(19) are independently proved by the truncated polynomial algebra calculation.

An additional 2026 search result, arXiv:2609.29568, *An \(n^2\log\log n\) Lower Bound for Permanent Circuits with Valid Division*, appeared in primary arXiv search metadata but direct opening failed. No theorem from it is relied upon here; root should verify the actual manuscript before assigning any attribution or consequence.

## 10. Exact checks

`tests/model_exact.py` uses only Python integers and `fractions.Fraction`. It checks reused nonhomogeneous polynomial circuits by comparing formal coefficient dictionaries: reverse gradients, triangular Jacobian transport, the full Hessian sum (10), the block inverse (35), same-degree gradient coefficient ranks, and the Fischer norm identities. It additionally checks two-sided formal Newton precision doubling on a cubic action with nonpolynomial regular branch and polynomial critical value, middle catalecticant ranks for quadratic powers, and sharp parameter degrees of the normalized critical-jet map through degree eight. These computations are finite consistency checks of the displayed identities; proofs do not depend on extrapolating from them.

## 11. The reverse direction: regular critical values admit small exact circuits

This section is the strongest closed model result of this branch. It applies beyond triangular actions. Its underlying method is classical formal Newton iteration; it is not a newly discovered general closure principle.

### Proposition M6: quantitative regular critical-value reconstruction

**Assumptions.** Let \(A(X,Y)\in\mathbb C[X_1,\ldots,X_N,Y_1,\ldots,Y_M]\) have an \(L\)-product division-free circuit. Put
\[
F=A_Y,\qquad J=A_{YY}.
\]
Suppose \(y_0\in\mathbb C^M\) satisfies
\[
F(0,y_0)=0,\qquad \det J(0,y_0)\ne0.
\tag{36}
\]
Let \(Y(X)\) denote the formal critical branch with \(Y(0)=y_0\). Suppose its critical value
\[
p(X)=A(X,Y(X))
\tag{37}
\]
is a polynomial of degree at most \(d\). No degree bound on \(A\), no global uniqueness, and no polynomiality of the branch \(Y(X)\) are needed.

**Conclusion.** A division-free circuit computes \(p\) with
\[
\boxed{\operatorname{MC}(p)
\le\big[(6M+6)L+2M^3+M^2\big]S_K+LT_{d+1},}
\tag{38}
\]
where
\[
h=\left\lceil\frac{d+1}{2}\right\rceil,\quad
K=\text{the smallest power of two at least }h,\quad
T_a=\frac{a(a+1)}2,
\quad
S_K=\frac23(K^2-1)+(K-1).
\tag{39}
\]
For \(d=0\), take \(h=K=1\). In all cases \(K\le d+1\), so in particular
\[
\boxed{\operatorname{MC}(p)
=O\!\left(\big[(M+1)L+M^3\big](d+1)^2\right).}
\tag{40}
\]
The harmless \(+1\) covers \(M=0\). Constants \(y_0\) and entries of \(J(0,y_0)^{-1}\) are admitted as arbitrary complex circuit constants. Thus the statement is **nonuniform arithmetic complexity**, not a bit-complexity or uniform branch-finding result.

**Dependencies:** M1, M3, formal power series arithmetic, and exact Newton–Schulz iteration. The proof supplies every step and the bound; it does not rely on a theorem about a numerical Newton basin.

**Proof.** Introduce one formal variable \(t\), substitute \(X\mapsto tX\), and work in \(\mathbb C[X][[t]]\). Write \(J_0=J(0,y_0)\). Initially
\[
q=1,\quad Z=y_0,\quad B=J_0^{-1}.
\tag{41}
\]
Maintain
\[
F(tX,Z)=O(t^q),\qquad
BJ(tX,Z)=J(tX,Z)B=I+O(t^q).
\tag{42}
\]
All quantities are stored modulo \(t^q\), and any unrecorded coefficient is treated as zero. For a doubling step compute modulo \(t^{2q}\):
\[
\Delta=-B F(tX,Z),\qquad Z'=Z+\Delta,
\tag{43}
\]
and then
\[
J'=J(tX,Z'),\qquad
B'=B(2I-J'B).
\tag{44}
\]
Since \(\Delta=O(t^q)\), Taylor's polynomial identity gives
\[
F(tX,Z')=F(tX,Z)+J(tX,Z)\Delta+O(t^{2q})
=(I-J(tX,Z)B)F(tX,Z)+O(t^{2q})
=O(t^{2q}).
\tag{45}
\]
Also \(J'-J(tX,Z)=O(t^q)\), so \(J'B=BJ'=I+O(t^q)\). Consequently
\[
J'B'=I-(I-J'B)^2=I+O(t^{2q}),
\qquad
B'J'=I-(I-BJ')^2=I+O(t^{2q}).
\tag{46}
\]
This proves the doubled invariant. Updates change \(Z\) only in orders \(q,\ldots,2q-1\), so they define a formal limit \(Y(tX)\) with \(F(tX,Y)=0\).

Uniqueness is equally elementary. If two solutions with constant term \(y_0\) first differ at order \(r\), subtract their equations. Its lowest coefficient is \(J_0\) times that difference, which must be zero. Invertibility of \(J_0\) contradicts a first difference. Thus the limit is the required branch. Every coefficient at order \(r\) is homogeneous of degree \(r\) in \(X\), as follows inductively from the substitution \(tX\) and constant initialization.

**Stationary value error.** If \(Z-Y=O(t^q)\), polynomial Taylor expansion around \(Y\) yields
\[
A(tX,Z)-A(tX,Y)
=F(tX,Y)^T(Z-Y)+\sum_{i,j}(Z_i-Y_i)(Z_j-Y_j)E_{ij}
=O(t^{2q}),
\tag{47}
\]
where \(E_{ij}\in\mathbb C[X][[t]]\). Hence after reaching \(q=K\ge h\), evaluate only
\[
\tilde p(t,X)=A(tX,Z)\bmod t^{d+1}.
\tag{48}
\]
Equation (47) and \(2K\ge d+1\) imply \(\tilde p=p(tX)\). Summing the finitely many coefficients, i.e. substituting \(t=1\) after truncation, gives \(p(X)\) exactly. There is no analytic approximation error.

**Cost.** M1 gives a joint circuit for \(F\) with at most \(3L\) products. M3 using the \(M\) coordinate directions in the \(Y\)-block gives a circuit for \(J\) with at most \((6M+3)L\) products. Evaluate these at \((tX,Z)\) or \((tX,Z')\). One product of series modulo \(t^a\) uses at most \(T_a\) coefficient products. The vector update (43) costs at most \(M^2T_{2q}\), and the two matrix products in (44) cost at most \(2M^3T_{2q}\). One full doubling step therefore costs at most
\[
\big[(6M+6)L+2M^3+M^2\big]T_{2q}.
\tag{49}
\]
For precisions \(2,4,\ldots,K\),
\[
\sum_{j=1}^{\log_2K}T_{2^j}
=\frac23(K^2-1)+(K-1)=S_K.
\tag{50}
\]
The final evaluation (48) costs at most \(LT_{d+1}\). This proves (38)–(40). All variable-dependent operations are additions and products. The only inverse was the initial constant matrix inverse, whose entries are field constants. \(\square\)

**Uniform-family caveat.** If \(A\) depends on formal parameters \(\theta\), \(J_0(\theta)^{-1}\) can have denominators. The reverse proof is valid over the localization where \(\det J_0\ne0\), and separately after every nondegenerate complex specialization. It does not assert polynomial uniformity across degenerate parameters. The forward triangular lift has determinant \(\pm1\) and does have global polynomial uniformity.

**Ordinary circuit size.** Polynomially bounded \(N,M,d,L\) gives polynomial ordinary arithmetic size as well: a circuit with \(m'\) product gates can be normalized so that each operand is affine in \(N+m'\) previous quantities, requiring at most \(O((N+m')m')\) elementary scalar and addition operations. We do not claim this is a uniform algorithm for discovering the initial branch or its constants.

**General implicit output.** The same Newton construction works for an arbitrary small polynomial system \(F(X,Y)=0\) with invertible \(F_Y(0,y_0)\), followed by a small output \(Q(X,Y)\). If \(Q(X,Y(X))\) has degree \(d\), it can be computed in polynomial cost. Without stationarity, one generally needs branch precision \(d+1\); (47) is the specific optimization available for critical values.

## 12. A precise VP characterization by regular cubic critical lifts

Define \(\nu(p)\) to be the smallest number \(M\ge0\) of auxiliary variables for which a polynomial \(A(X,Y)\) of total degree at most three has a critical branch satisfying (36) and (37). Allow arbitrary complex coefficients and branch constants. Empty auxiliary Hessians have determinant one. This is an algebraic witness size; it is not a numerical conditioning parameter.

### Proposition M7: state lift, product lift, and polynomial equivalence

**Assumptions:** \(p\in\mathbb C[X]\), degree \(d\); \(\mu\) is precisely the round-6 homogeneous state count when \(p\) is homogeneous. **Conclusions:**
\[
\boxed{\nu(p)\le2\operatorname{MC}(p),\qquad
\nu(p)\le2(\mu(p)+1),}
\tag{51}
\]
where the second inequality counts the final output slot explicitly. Conversely,
\[
\boxed{\operatorname{MC}(p)
\le\operatorname{poly}(N,d,\nu(p)).}
\tag{52}
\]
Thus for polynomial-degree families in polynomially many variables,
\[
\boxed{(p_n)\in\mathrm{VP}
\quad\Longleftrightarrow\quad
\nu(p_n)\le\operatorname{poly}(n).}
\tag{53}
\]
This is a characterization derived from classical circuit encoding and implicit reconstruction, not a VP/VNP separation or a novelty claim.

**Proof.** M5 gives the first inequality. For the state inequality, number the \(s=\mu(p)\) internal slots and the unique output by a degree-compatible ordering \(a=1,\ldots,s+1\). The recursion has the form
\[
z_a=Q_a(X,z_{<a}),
\tag{54}
\]
where \(Q_a\) has ordinary total degree at most two in the listed independent variables. Set
\[
\mathcal A=z_{s+1}+\sum_{a=1}^{s+1}\lambda_a(Q_a-z_a).
\tag{55}
\]
It is cubic, has \(M=2(s+1)\) auxiliaries, and the same triangular proof as M5 gives a unique polynomial critical branch with
\(\det\mathcal A_{YY}=(-1)^{s+1}\).
Its critical value is exactly the output. The \(+1\) in (51) is necessary in this construction because the unique output is not counted in \(s\).

A dense cubic in \(N+M\) variables has at most \(\binom{N+M+3}{3}\) monomials and can be evaluated with \(L=O((N+M+1)^3)\) products. Apply M6 to obtain (52), for example
\[
\operatorname{MC}(p)
=O\!\left(\left[(M+1)(N+M+1)^3+M^3\right](d+1)^2\right).
\tag{56}
\]
Together with the usual polynomial equivalence of affine-free and ordinary circuit size, (51)–(52) imply (53). \(\square\)

**Meaning for permanent.** A superpolynomial lower bound on \(\nu(\operatorname{per}_n)\) is equivalent, at the family level, to the desired superpolynomial circuit lower bound. A polynomial cubic action with a regular branch realizing permanent would yield \(\mathrm{VP}=\mathrm{VNP}\) over \(\mathbb C\), by (53) and permanent's VNP completeness. We have not bounded \(\nu(\operatorname{per}_n)\) superpolynomially. The equivalence makes a research target precise; it does not reduce its known difficulty.

**Degenerate lifts.** The invertibility requirement is substantive. The theorem does not cover singular critical branches, Puiseux branches, summing exponentially many critical values, or output coefficients extracted through a high-cost projection. A proof of hardness based only on a large canonical gradient or apolar dimension cannot supply a lower bound on \(\nu\), as the next example shows.

## 13. Gaussian calibration: exponential apolar dimension, logarithmic shared lift

Let
\[
q_N(X)=X_1^2+\cdots+X_N^2,\qquad p_{N,m}=q_N(X)^m.
\tag{57}
\]
An addition chain of length \(\ell(m)\) for exponent \(m\) gives one state for \(q_N\), then \(\ell(m)-1\) non-output powers. Consequently
\[
\mu(p_{N,m})\le\ell(m),\qquad
\nu(p_{N,m})\le2(\ell(m)+1)=O(\log m).
\tag{58}
\]
On the other hand its middle catalecticant
\[
\operatorname{Cat}_m(p):\mathbb C[\partial]_m\longrightarrow\mathbb C[X]_m,
\quad P\longmapsto P(\partial)p
\tag{59}
\]
has full rank
\[
\boxed{\operatorname{rank}\operatorname{Cat}_m(q_N^m)
=\binom{N+m-1}{m}.}
\tag{60}
\]

**Gaussian proof.** Let \(g\) be a standard real \(N\)-dimensional Gaussian. Its moment generating function is
\(\mathbb E e^{t\cdot g}=e^{q_N(t)/2}\).
For every multiindex \(\gamma\) with \(|\gamma|=2m\), comparison of homogeneous terms gives
\[
\partial^\gamma q_N^m(0)=2^m m!\,\mathbb E[g^\gamma].
\tag{61}
\]
Hence for every nonzero real homogeneous \(P\) of degree \(m\),
\[
P(\partial)^2q_N^m(0)=2^m m!\,\mathbb E[P(g)^2]>0.
\tag{62}
\]
The strict inequality follows because the zero set of a nonzero real polynomial has Gaussian measure zero. Thus the middle catalecticant's coefficient bilinear form is positive definite over \(\mathbb R\), and its determinant remains nonzero over \(\mathbb C\). Domain and codomain both have dimension \(\binom{N+m-1}{m}\), proving (60). \(\square\)

With \(N=m\), this dimension is
\[
\binom{2m-1}{m}\sim\frac{4^m}{2\sqrt{\pi m}},
\tag{63}
\]
while the physical degree is \(2m\), variable count is \(m\), and the shared lift uses only \(O(\log m)\) auxiliary variables. The total apolar length is at least this middle rank. This is a rigorous example of large derivative/apolar spaces sharing a tiny witness, not evidence that permanent itself has such a witness.

## 14. Implicit-function and Newton literature: attribution and scope

The reverse theorem M6 is independently proved above, but its mechanism belongs to the classical computational implicit-function/Newton/Hensel toolkit. The following primary sources anchor the connection and delimit any novelty claim:

* P. Bürgisser, *The Complexity of Factors of Multivariate Polynomials*, Foundations of Computational Mathematics 4 (2004), 369–396, DOI <https://doi.org/10.1007/s10208-002-0059-5>; author preprint <https://arxiv.org/abs/1812.06828>, full text <https://arxiv.org/html/1812.06828v1>. Section 3.2, equations (6)–(8), gives formal Newton iteration; Proposition 3.4 bounds the complexity of homogeneous truncations in its perturbation setting. Theorem 1.2 is an exact factor bound with multiplicity dependence, while the main multiplicity-independent result is approximative. These broader conclusions are different from M6 and must not be conflated with it.
* M. Jansen, *Extracting Roots of Arithmetic Circuits by Adapting Numerical Methods*, corrected revision 2, 23 January 2011, <https://eccc.weizmann.ac.il/report/2010/118/>. The page expressly attributes general polynomial root-circuit bounds to Kaltofen and Bürgisser and develops a discrete Newton method. Its original ABP statement was corrected, so only the corrected revision should be used.
* P. Dutta, G. Jindal, A. Pandey, A. Sinhababu, *Arithmetic Circuit Complexity of Division and Truncation*, CCC 2021, LIPIcs 200, 25:1–25:36, <https://doi.org/10.4230/LIPIcs.CCC.2021.25>. This studies sharper dependence on truncation order and high-degree circuits. Our elementary \(\operatorname{poly}(d)\) bound does not claim those improvements.
* R. Andrews, A. Garg, É. Schost, *Hilbert’s Nullstellensatz is in the Counting Hierarchy*, ECCC TR26-024, 20 February 2026, <https://eccc.weizmann.ac.il/report/2026/024/>; PDF <https://eccc.weizmann.ac.il/report/2026/024/download/>. Section 1.3.3 explains computationally explicit implicit functions; Section 5.3, Lemma 5.9, gives its explicit implicit-function formula. Their use in resultant computation concerns different uniformity and size parameters, and their headline Nullstellensatz theorem is not needed for M6.
* *A primer on the closure of algebraic complexity classes under factoring*, arXiv:2506.19604v2, <https://arxiv.org/html/2506.19604v2>, surveys Newton/Hensel/Lagrange approaches. It is orientation, not a primary attribution for M6.

No literature search in this round establishes that the notation \(\nu\) or the exact cubic-critical reformulation is new. The result is presented as a useful, fully quantified research interface whose core complexity ingredients are established methods.

## 15. A single global polynomial parameter map, with no circuit topology choice

### Proposition M8: normalized cubic critical-jet map

**Objects.** For fixed \(N,M\ge0\), let \(\mathcal A_{N,M}\) be the affine space of all degree-at-most-three polynomials \(A(X,Y)\) satisfying
\[
A_Y(0,0)=0,\qquad A_{YY}(0,0)=I_M.
\tag{64}
\]
Its free coefficient count is
\[
P=\binom{N+M+3}{3}-M-\frac{M(M+1)}2.
\tag{65}
\]
The first subtraction fixes the pure linear \(Y\) terms; the second fixes all pure quadratic \(Y\) coefficients. Denote the free coefficients by \(\eta\), and write the universal cubic as
\[
A_\eta(X,Y)=a(X)+b(X)^TY+\tfrac12Y^TY
+\tfrac12Y^TH(X)Y+\tfrac16C(Y,Y,Y),
\tag{66}
\]
where \(\deg a\le3\), \(b=b_{[1]}+b_{[2]}\) has no constant term, \(H\) is a symmetric matrix linear in \(X\), and \(C\) is a constant symmetric trilinear form. Coefficients of \(a,b,H,C\) are linear functions of the free coefficient variables. Constants such as \(1/2,1/6\) are fixed field elements.

**Conclusions.** There is a unique formal branch
\(Y_\eta(X)\in(X)\mathbb C[\eta][[X]]^M\) with \(A_{\eta,Y}(X,Y_\eta(X))=0\). Both
\[
\Gamma_{N,M,d}(\eta)=H_d[A_\eta(X,Y_\eta(X))]\in W_d,
\tag{67}
\]
and
\[
\Gamma_{N,M,\le d}(\eta)=H_{\le d}[A_\eta(X,Y_\eta(X))]
\tag{68}
\]
are **globally defined polynomial parameter maps**, including at all parameter values. Every image point has a circuit of size polynomial in \(N,M,d\), uniformly over the whole parameter ring. For \(d\ge2\), each coordinate of \(\Gamma_{N,M,d}\) has coefficient degree at most \(2d-2\) in \(\eta\); this degree bound is attained already for \(N=M=1\). The coefficient degree bound for \(d=0,1\) is one, and for \(\Gamma_{\le d}\) is \(\max(1,2d-2)\).

**Coverage.** Every degree-\(d\) homogeneous polynomial computed by \(m\) product gates lies in \(\operatorname{im}\Gamma_{N,2m,d}\). More strongly, for a polynomially parameterized \(m\)-product circuit family, its homogeneous degree-\(d\) output map factors through \(\Gamma_{N,2m,d}\) by a polynomial map in the original parameters. This factorization is valid at all specializations. The analogous statement with \(H_{\le d}\) holds for inhomogeneous outputs or truncations. Images are nested in \(M\) by adding independent dummy quadratic auxiliaries. These are cost-preserving up to a polynomial blowup, not an assertion of equality at a fixed product budget.

**Proof of polynomiality and parameter degree.** The stationary equation is
\[
Y+b+HY+\tfrac12 C(Y,Y)=0.
\tag{69}
\]
Writing \(Y=\sum_{r\ge1}Y_{[r]}\), its homogeneous terms determine recursively
\[
Y_{[1]}=-b_{[1]},\qquad
Y_{[r]}=-\mathbf1_{r=2}b_{[2]}-H Y_{[r-1]}
-\tfrac12\sum_{u+v=r\atop u,v\ge1}C(Y_{[u]},Y_{[v]})\quad(r\ge2).
\tag{70}
\]
Every right side uses only previous homogeneous terms, over the full polynomial ring \(\mathbb C[\eta]\). This proves global existence, uniqueness, and polynomial coefficient functions without any parameter denominator. Inductively,
\[
\deg_\eta Y_{[r]}\le2r-1:
\]
the \(H\)-term has degree at most \(1+2(r-1)-1\), and each \(C\)-term has degree at most \(1+(2u-1)+(2v-1)=2r-1\). In (66), the order-\(d\) contributions from \(b_{[1]}Y\), \(Y^TY/2\), and \(C(Y,Y,Y)/6\) have degrees at most \(2d-2\); the \(b_{[2]}\) and \(H\) contributions have smaller bounds. The direct \(a(X)\) contribution has parameter degree one. This proves all degree bounds.

For sharpness, take
\[
A=bXY+\tfrac12Y^2+\tfrac c6Y^3.
\tag{71}
\]
The branch of \(Y+bX+(c/2)Y^2=0\) is
\[
Y=-\sum_{r\ge1}\operatorname{Cat}_{r-1}
\frac{b^rc^{r-1}}{2^{r-1}}X^r,
\]
where \(\operatorname{Cat}_j=\binom{2j}{j}/(j+1)\). Since the critical value \(P\) satisfies \(P'(X)=bY\), for every \(d\ge2\),
\[
[X^d]P=-\frac{\operatorname{Cat}_{d-2}}{d\,2^{d-2}}b^dc^{d-2}\ne0,
\tag{72}
\]
whose parameter degree is \(2d-2\).

**Proof of small circuits for every image point.** The Newton proof M6, initialized by \(Z=0,B=I\), now works over \(\mathbb C[\eta]\), globally. It computes the finite critical-value jet even when the full critical value is not a polynomial. Return its degree-\(d\) coefficient for (67), or the sum through degree \(d\) for (68). A universal dense cubic has \(L=O((N+M+1)^3)\), including its coefficient variables if they are charged as inputs. Thus the bounds in (38)–(40) are polynomial in \(N,M,d\) for the universal output polynomial \(\Gamma(\eta)(X)\), not merely after separate specializations.

There is also a simpler direct construction for the normalized cubic, and a sharper specialized multiplicative bound. Compute (70) in increasing physical degree, sharing all products of the following types:
\[
X_iX_j,\qquad X_i(Y_{[r]})_j,\qquad
(Y_{[u]})_i(Y_{[v]})_j\quad(u+v\le d).
\]
Their counts are respectively \(O(N^2)\), \(O(NMd)\), and \(O(M^2d^2)\). All component contractions with the fixed tensors \(b,H,C\) are free linear combinations in the affine-free model. To evaluate the final cubic value's homogeneous component, group \(H(X)YY\) by its \(X_i\), and group \(C(Y,Y,Y)\) by its third component and physical grade. These need at most \(O(N+Md)\) additional products of already constructed quantities. The term \(b_{[2]}(X)Y\) needs at most \(M\) more products using the shared \(XX\) terms; a pure cubic \(a_{[3]}(X)\) is \(\sum_iX_iq_i(X)\) and uses at most \(N\) additional products. Thus, for a fixed coefficient specialization and \(d\ge1\),
\[
\boxed{\operatorname{MC}(\Gamma_{N,M,d}(\eta))
=O\big(N^2+NMd+M^2(d+1)^2\big)
=O\big(N^2+M^2(d+1)^2\big).}
\tag{78}
\]
The same order bound computes all homogeneous components through \(d\), so it applies to \(\Gamma_{\le d}\) too. In ordinary arithmetic size, or if coefficient variables are charged as inputs, explicitly forming all tensor contractions gives the conservative uniform bound
\[
O\big((N+M+1)^3(d+1)^2\big).
\tag{79}
\]
The specialized improvement in (78) relies on free linear operations with fixed complex coefficients; it should not be quoted as the same constant-operation bound for a universal circuit with arbitrary input coefficient variables.

**Normalization and coverage for a fixed regular action.** Shift a regular critical seed to \(Y=0\). Over \(\mathbb C\), an invertible symmetric Hessian \(K_0\) has a congruence \(S^TK_0S=I\). A linear substitution by \(S\) leaves the degree at most three and the critical value unchanged. Every action from M5 is therefore represented in \(\mathcal A_{N,2m}\). This establishes pointwise coverage of all \(m\)-product outputs. Padding by \(\frac12\sum_jY_j^2\) adds arbitrary dummy dimensions, preserves (64), and leaves the critical branch in those dimensions zero.

**Stronger uniform normalization for circuit families.** Pointwise Hessian normalization could in general use square roots of parameter functions. The circuit lift has a special form that avoids this. Its critical seed \(w_0=(z(0),\lambda(0))\) is polynomial in the original parameters. At the seed,
\[
K_0=\begin{bmatrix}R_0&-D_0^T\\-D_0&0\end{bmatrix},\quad
\det D_0=1,
\tag{73}
\]
where \(D_0^{-1}\) is polynomial in the original parameters. For perturbations around that seed, first set
\[
\delta z=D_0^{-1}\xi,\qquad
\delta\lambda=\eta'+\tfrac12D_0^{-T}R_0D_0^{-1}\xi.
\tag{74}
\]
The quadratic auxiliary part becomes exactly
\[
\tfrac12\delta z^TR_0\delta z
-\delta\lambda^TD_0\delta z=-\eta'^T\xi.
\tag{75}
\]
Next use the fixed complex change
\[
\xi=(U+iV)/\sqrt2,\qquad
\eta'=(-U+iV)/\sqrt2.
\tag{76}
\]
Then \(-\eta'^T\xi=(U^TU+V^TV)/2\). All changes (74)–(76) are invertible, and their entries are polynomial in the original parameters, using only fixed complex constants. The normalized cubic coefficients are therefore polynomial functions of those parameters. Its finite critical jet agrees with the original circuit's output jet at every specialization. This proves the stronger factorization statement. \(\square\)

**Actual certificate interface.** Let \(\eta\in\mathbb C^P\). For degree-\(k\) coefficient tests \(L\subseteq\operatorname{Sym}^k(W_d^*)\) and \(d\ge2\), the pullback along this specific map obeys
\[
\operatorname{rank}(\Gamma_{N,M,d}^*|_L)
\le\binom{P+(2d-2)k}{(2d-2)k}.
\tag{77}
\]
The target of the pullback consists of polynomial functions of degree at most \((2d-2)k\) in \(P\) parameters. This supplies a concrete operator to decompose into representations. It does not prove permanent has a component outside that image: the crucial target-side kernel nonvanishing remains unproved. Equation (77) is the same kind of parameter-counting estimate encountered in universal-circuit and elusive-map methods, and inherits their limitations.

**Support conditions.** One can form the ideal generated by every forbidden output coefficient of \(\Gamma_{N,M,d}\) in \(\mathbb C[\eta]\), and then its radical, exactly as in round 6. This defines a single map and a single output-zero ideal without selecting circuit topology. Its image is a polynomial-cost relaxation of the original fixed budget. Showing a certificate vanishes only on one normalized subfamily remains insufficient; the entire \(\mathcal A_{N,M}\) must be controlled before claiming it covers all \(m\)-product circuits.

**Novelty and conclusion.** The global critical-jet map and degree calculation are reconstructed explicitly here; they are not accompanied by a novelty claim. Universal small-circuit parameterizations are classical. M8 gives the present project an exact polynomial map carrying a real shared witness and controlled extraction cost. No superpolynomial lower bound is proved.
