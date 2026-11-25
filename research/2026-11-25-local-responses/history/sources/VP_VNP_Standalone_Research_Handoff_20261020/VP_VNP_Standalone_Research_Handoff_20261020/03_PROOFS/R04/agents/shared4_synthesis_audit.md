# Independent audit of the all-type Gaussian moment synthesis

**Verdict.** The proposed moment construction is correct after one essential quantifier correction: at a **fixed** coefficient degree \(D\), nonzero coherent projection means separation by a degree-\(D\) equation. A target outside the closure has a nonzero projection for **some sufficiently large finite \(D\)**, not necessarily for the chosen \(D\). The equivariance and duality conventions also require the explicit choices below.

## A. Model, Hilbert conventions, and the finite source spaces

Let \(V=\mathbb C^N\), \(W=W_d=\operatorname{Sym}^dV\), and
\[
 H_D=\operatorname{Sym}^D W,
 \qquad \mathscr F_D=\operatorname{Sym}^D(W^*).
\]
Use Hermitian inner products **antilinear in the first argument and linear in the second**. Equip \(W\) with a \(U(N)\)-invariant inner product and \(H_D\) with the induced symmetric-tensor inner product. The coordinate-polynomial space \(\mathscr F_D\) will be equipped with the normalized degree-\(D\) Fischer inner product described in Section B.

Let \(\mathcal T_m\) be the finite set of legal degree types using at most \(m\) multiplication gates. Each type has arbitrary linear-form coefficients at every degree-one operand, arbitrary scalar coefficients at every higher-degree operand, and arbitrary degree-\(d\) output coefficients. All DAG connections are encoded by the scalar coefficients, including zeros. For each type,
\[
 \Psi_\tau:\Theta_\tau\to W
\]
is the actual common-parameter output map. Write
\[
 C_m^{\rm hom}=\bigcup_{\tau\in\mathcal T_m}\operatorname{im}\Psi_\tau.
\]
The output coefficients make this a cone containing zero. Its closure means Zariski closure in \(W\).

Partition parameters into (i) coefficients of degree-one operand linear forms, (ii) scalar coefficients of higher-degree operands, and (iii) output coefficients. Every coefficient of \(\Psi_\tau\) has tridegree
\[
 \boxed{(d,d-2,1).}
\tag{A1}
\]
One proof follows a binary parse tree: it has \(d\) leaves, \(d-1\) multiplication nodes, and \(d-2\) edges whose child is a multiplication node. Equivalently, induction on gate degree gives linear-form degree \(e\) and higher-edge degree \(e-2\) for a degree-\(e\) gate; the final output adds degree one. Repeated subcircuits duplicate occurrences in the parse tree and hence duplicate the same parameter labels, without changing the count.

Therefore \(F\circ\Psi_\tau\), for \(F\in\mathscr F_D\), lies in the complete finite polynomial source space
\[
 \mathscr P_{\tau,D}
 =\mathbb C[\Theta_\tau]_{(dD,(d-2)D,D)}.
\tag{A2}
\]
Unused or structurally absent coefficients can be zero. The whole tridegree space may be retained; dropping arbitrary source monomials risks changing the kernel or losing invariance.

## B. Riesz identification is antiunitary, with a factorial normalization

Choose an orthonormal basis \(e_1,\ldots,e_M\) of \(W\). For \(|\alpha|=D\), choose the normalized symmetric-tensor basis \(e_\alpha\). Then
\[
 p^{\otimes D}=\sum_{|\alpha|=D}
 \sqrt{\frac{D!}{\alpha!}}\,p^\alpha e_\alpha.
\]
For a polynomial coefficient function \(F(p)=\sum f_\alpha p^\alpha\), define
\[
 \rho(F)=h_F
 =\sum_{|\alpha|=D}\overline{f_\alpha}
 \sqrt{\frac{\alpha!}{D!}}\,e_\alpha.
\tag{B1}
\]
Then
\[
 \boxed{F(p)=\langle h_F,p^{\otimes D}\rangle.}
\tag{B2}
\]
The map \(\rho:\mathscr F_D\to H_D\) is **antilinear**. It is antiunitary if
\[
 \langle F,G\rangle_{\mathscr F_D}
 =\sum_{|\alpha|=D}\frac{\alpha!}{D!}\,
 \overline{f_\alpha}g_\alpha.
\tag{B3}
\]
The usual unnormalized Gaussian Fischer norm has \(\alpha!\), so differs by the common factor \(D!\). With that convention, insert \(\sqrt{D!}\) in the Riesz vector, or the inverse factor in (B2). Kernels and orthogonal subspaces are unchanged by this common normalization; matrices should not silently mix the two conventions.

## C. Moment positivity identifies exactly the degree-D equations

Put standard full-support complex-Gaussian measure \(\gamma_\tau\) on every \(\Theta_\tau\), and take positive real weights \(w_\tau>0\). Define
\[
 v_\tau(\theta)=\Psi_\tau(\theta)^{\otimes D},\qquad
 M_D=\sum_{\tau\in\mathcal T_m}w_\tau
 \int |v_\tau(\theta)\rangle\langle v_\tau(\theta)|\,
 d\gamma_\tau(\theta).
\tag{C1}
\]
All integrals are finite by (A2). For any coefficient equation candidate \(F\),
\[
 \boxed{\langle h_F,M_Dh_F\rangle
 =\sum_\tau w_\tau\int |F(\Psi_\tau(\theta))|^2d\gamma_\tau(\theta).}
\tag{C2}
\]
Each summand is nonnegative, and every weight is positive. The right side is zero exactly when every pullback is identically zero: if a polynomial pullback is nonzero at a parameter point, continuity gives a nonempty open neighborhood on which its absolute value is bounded below, and a full-support Gaussian assigns that neighborhood positive mass. Thus
\[
 \boxed{\ker M_D=\rho\bigl(I(\overline{C_m^{\rm hom}})_D\bigr).}
\tag{C3}
\]
Also,
\[
 \operatorname{im}M_D
 =\operatorname{span}\{p^{\otimes D}:p\in C_m^{\rm hom}\}.
\tag{C4}
\]
Indeed, both sides have the same orthogonal complement by (C2). The actual Gaussian density and weights affect positive eigenvalues but not the kernel, provided full support and positive weights are preserved.

## D. Exact linear pullback and antiholomorphic synthesis conventions

The holomorphic polynomial pullback
\[
 \Phi_D:\mathscr F_D\longrightarrow
 \mathscr P_D=\bigoplus_\tau\mathscr P_{\tau,D},\qquad
 F\longmapsto(\sqrt{w_\tau}F\circ\Psi_\tau)_\tau
\tag{D1}
\]
is complex-linear. With (B3),
\[
 \boxed{M_D=\rho(\Phi_D^\dagger\Phi_D)\rho^{-1}.}
\tag{D2}
\]
This is conjugation by an antiunitary map, not an unexplained equality of matrices on \(H_D\) and \(\mathscr F_D\).

To obtain a **complex-linear** synthesis map into \(H_D\), use the conjugate source space \(\overline{\mathscr P_D}\), consisting of antiholomorphic parameter polynomials. Let \(J:\mathscr P_D\to\overline{\mathscr P_D}\) be complex conjugation, an antiunitary map. Define
\[
 \mathcal E_D=\rho\Phi_D^\dagger J^{-1}.
\tag{D3}
\]
Equivalently,
\[
 \mathcal E_Df
 =\sum_\tau\sqrt{w_\tau}
 \int v_\tau(\theta)f_\tau(\bar\theta)d\gamma_\tau(\theta).
\tag{D4}
\]
Then \(\mathcal E_D\) is complex-linear and
\[
 \boxed{\mathcal E_D\mathcal E_D^\dagger=M_D.}
\tag{D5}
\]
Using a holomorphic source in (D4) without conjugating it generally gives zero integrals and is incorrect. Likewise, \(\rho\Phi_D^\dagger\) alone is antilinear, so it cannot be called a complex-linear embedding without changing the source convention.

## E. U(N) equivariance and actual multiplicity images

For a fully free legal type, act on every degree-one operand coefficient vector by \(g\in U(N)\), keeping all scalar edge and output coefficients fixed. This action is unitary on parameter space and preserves standard Gaussian measure. Homogeneous multiplication gives
\[
 \Psi_\tau(g\theta)=R_W(g)\Psi_\tau(\theta).
\tag{E1}
\]
Therefore every type moment and hence their positive mixture commute with the action on \(H_D\):
\[
 [M_D,R_{H_D}(g)]=0.
\]
Under an orthogonal isotypic decomposition
\[
 H_D=\bigoplus_\lambda V_\lambda\otimes\mathcal M_\lambda,
\]
Schur's lemma yields
\[
 \boxed{M_D=\bigoplus_\lambda I_{V_\lambda}\otimes\sigma_\lambda,
 \qquad\sigma_\lambda\succeq0.}
\tag{E2}
\]
The supports \(\operatorname{im}\sigma_\lambda\) are the actual multiplicity images. Their ranks do not follow from the dimensions of the source isotypes.

**Metric caveats.** An arbitrary full-support Gaussian keeps (C3) but need not satisfy (E1)–(E2). Invariance of the source measure, not merely full support, is essential for equivariance. A fixed architecture with hardcoded coordinate-specific linear forms also need not be equivariant; either free all relevant linear-form coefficients or Haar-average its moment. With the all-type model specified above, each type is already equivariant and no Haar average is necessary.

On the coefficient-function side the \(U(N)\) action is contragredient:
\((gF)(p)=F(R_W(g)^{-1}p)\). The antiunitary Riesz map converts this dual action to the action on \(H_D\). Highest-weight labels on coefficient functions therefore should not be silently equated with positive polynomial labels on \(H_D\) without this dual convention.

## F. Correct target-separation quantifiers

Let \(K_D=\ker M_D\), and let \(\Pi_{K_D}\) be its orthogonal projector. For a fixed \(D\),
\[
 \boxed{\Pi_{K_D}p^{\otimes D}\ne0
 \iff\exists F\in I(\overline{C_m^{\rm hom}})_D
 \text{ with }F(p)\ne0.}
\tag{F1}
\]
In particular, nonzero projection implies \(p\notin\overline{C_m^{\rm hom}}\). The converse at that same fixed \(D\) can fail.

Since the closure is a cone,
\[
 \boxed{p\notin\overline{C_m^{\rm hom}}
 \iff\exists D\ge1:\ \Pi_{K_D}p^{\otimes D}\ne0.}
\tag{F2}
\]
**Proof.** If \(p\) is outside the closed set, there is a polynomial equation \(F\) of the closed set with \(F(p)\ne0\). Because the set is a cone, every homogeneous component of \(F\) is also an equation: substitute \(tq\) and compare powers of \(t\). Some positive-degree homogeneous component is nonzero at \(p\), proving (F2) via (F1). For (F1), use (B2), (C3), and the elementary equivalence between a nonzero orthogonal projection and a nonzero pairing with some vector in the projected subspace. \(\square\)

Moreover, once separation occurs at degree \(D_0\), it occurs at every \(D\ge D_0\): multiply the separating equation by \(\ell^{D-D_0}\), choosing a linear coefficient function \(\ell\) with \(\ell(p)\ne0\). This gives no useful upper bound on \(D_0\); finding a controlled separating degree remains a real proof obligation.

For example, \(M_1\) may be positive definite even when the circuit closure is proper, since cheap pure powers already span \(W_d\). Thus (F2) cannot be replaced by a fixed-degree statement.

## G. Rechecks of the two shared-branch examples

1. **S2 graph family.** For \(k\ge2\) and \(R<k\), equality \(i+kj=i'+kj'\), with \(i+j,i'+j'\le R\), forces \(j=j'\) and \(i=i'\), since otherwise \(|i-i'|\ge k>R\). At \(R=k\), the only distinct pair is \((i,j)=(k,0)\) and \((i',j')=(0,1)\). The stated first nullity one is correct. The two-register scope guard is essential: retaining all addition-chain intermediates introduces lower-degree relations, and allowing an independent last edge scalar makes the two-coordinate map dominant.

2. **S4 tail projection.** In \(P_s\), set \(z_{i,j,s+i}=y_{ij}\) for \(j\le s\), all others zero. A surviving permutation must have \(\sigma(2i)=s+i\); the unused columns are exactly \(1,\ldots,s\), which the odd slots use bijectively. Each smaller permutation occurs once. The projection is homogeneous linear and the HMC transfer is correct. The prefix has \(s(2s)^2=4s^3\) products. It is legitimate to call this an upper-bound cost; no claim that this prefix itself is globally minimum is needed.

## H. Independent audit of the Wick–OU–Laguerre bridge

The root's Section 6 formulas are correct. The following proof fixes the Lie-algebra, metric, and product conventions without relying on finite checks.

Put \(q=\sum_i x_i^2\), let \(Q\) be multiplication by \(q\), and let \(\mathsf E=\sum_i x_i\partial_i\). Direct product differentiation gives
\[
 [\Delta,Q]=4\mathsf E+2N,
 \qquad[\mathsf E,Q]=2Q,
 \qquad[\mathsf E,\Delta]=-2\Delta.
\]
Thus, for \(K_+=Q/2,K_-=\Delta/2,K_0=(\mathsf E+N/2)/2\), the exact normalization is
\[
 [K_0,K_\pm]=\pm K_\pm,\qquad[K_-,K_+]=2K_0.
\]
This is the conventional oscillator \(\mathfrak{su}(1,1)\) normalization. Standard complex \(\mathfrak{sl}_2\) generators are \(e=K_+,f=-K_-,h=2K_0\); they satisfy \([h,e]=2e,[h,f]=-2f,[e,f]=h\). All commute with real orthogonal substitutions. This need not be called \(U(N)\) equivariance.

Define \(\mathcal W=e^{-\Delta/2}\) on finite polynomials. Since \([\mathsf E,-\Delta/2]=\Delta\) and this commutator commutes with \(\Delta\),
\[
 \mathsf E\mathcal W=\mathcal W(\mathsf E+\Delta),
 \qquad(-\Delta+\mathsf E)\mathcal W=\mathcal W\mathsf E.
\]
The inverse is \(e^{\Delta/2}\), also finite on every polynomial. This proves the OU intertwiner on the full polynomial domain.

For harmonic homogeneous \(h_l\), repeated differentiation gives
\[
 \Delta^r(q^jh_l)
 =4^r\frac{j!}{(j-r)!}
 (l+N/2+j-r)_r\,q^{j-r}h_l\qquad(0\le r\le j).
\]
Substitution into the finite exponential, followed by the standard series
\[
 L_j^\alpha(t)=\sum_{k=0}^j\frac{(-1)^k}{k!}
 \binom{j+\alpha}{j-k}t^k,
\]
proves exactly
\[
 \boxed{\mathcal W(q^jh_l)=(-2)^j j!h_l
 L_j^{l+N/2-1}(q/2).}
\]
For \(t=q/2\), direct differentiation gives
\[
 (-\Delta+\mathsf E)(h_lR(t))
 =h_l[-2tR''+(2t-2l-N)R'+lR].
\]
The Laguerre equation then gives eigenvalue \(l+2j\), as claimed.

**Exact orthogonality convention.** With the **unnormalized** monomial Fischer norm \(\|x^\alpha\|_F^2=\alpha!\), \(\mathcal W\) is an isometry from homogeneous degree-\(a\) polynomials onto Gaussian chaos \(a\). Indeed,
\[
 e^{t\cdot x-(\sum_i t_i^2)/2}
 =\sum_\alpha \operatorname{He}_\alpha(x)t^\alpha/\alpha!,
 \qquad\operatorname{He}_\alpha=\mathcal W x^\alpha.
\]
For real standard Gaussian \(G\), expectation of the product of two such generating functions is \(e^{s\cdot t}\). Comparing coefficients yields
\[
 \mathbb E[\operatorname{He}_\alpha(G)\operatorname{He}_\beta(G)]
 =\alpha!\,\delta_{\alpha\beta}.
\]
Complex coefficients are handled by conjugating the first polynomial. Thus different total chaos degrees are Gaussian-orthogonal. Raw homogeneous polynomials evaluated on the Gaussian are **not** already chaos eigenfunctions: for example \(q\) has mean \(N\), while \(\mathcal Wq=q-N\) belongs to chaos two. The target4 positive catalecticant factorization uses **raw Gaussian evaluation**, not this Wick isometry, so its nontrivial eigenvalues are consistent with the isometry statement.

The radial orthogonality has the same normalization: Gaussian polar coordinates give \(t=q/2\) density proportional to \(t^{N/2-1}e^{-t}\), and \(|h_l|^2\) adds \(t^l\). Hence the Laguerre parameter is precisely \(\alpha=l+N/2-1>-1\) for every nonzero harmonic sector. Angular orthogonality and Laguerre radial orthogonality give the claimed Gaussian chaos orthogonality. No identification of homogeneous Fischer orthogonality with raw Gaussian orthogonality is justified before \(\mathcal W\) is applied.

**Product direction needs explicit wording.** The Wick map is not an algebra homomorphism for ordinary pointwise multiplication. In fact,
\[
 \boxed{(\mathcal Wf)(\mathcal Wg)
 =\mathcal W\left(\sum_\alpha
 \frac{(\partial^\alpha f)(\partial^\alpha g)}{\alpha!}\right).}
\]
This follows from the product Laplacian identity \(\Delta m=m(\Delta_x+\Delta_y+2\sum_i\partial_{x_i}\partial_{y_i})\). For monomials it gives exactly the root's ordinary Hermite product formula with contraction terms. By contrast, the **transported source ordinary product**, often called the Wick product \(\diamond\), is
\[
 F\diamond G=\mathcal W((\mathcal W^{-1}F)(\mathcal W^{-1}G)),
 \qquad\operatorname{He}_\alpha\diamond\operatorname{He}_\beta
 =\operatorname{He}_{\alpha+\beta}.
\]
Thus the phrase “induced product has contraction terms” should specify which direction of transport is intended. The displayed ordinary Hermite product formula itself is correct.
