# Final independent audit of Round 5 main.tex

Auditor: adversarial5. File audited: `vp_round5/main.tex`, assembled version read on 17 October 2026. I did not edit the main source. This is a mathematical audit of the written statements and dependency scopes, not a Lean build or a novelty certification.

## Required correction

The joint-profile example stating that an even noninput degree support forces
\[
\dim U_2\ge n^2/2
\]
must explicitly assume **even \(n\ge4\)**. The proof uses \(k=n/2\ge2\) in \(\sigma_k(\operatorname{per}_n)=kn\). At \(n=2\), the legal tuple has \(U_2=\mathbb C\operatorname{per}_2\) and \(\dim U_2=1<2\); that grade is the output, not an internal quadratic prefix. The current surrounding discussion suggests the intended range, but the example as written admits this counterexample.

## Clarifications recommended before release

1. State \(D\ge1\) in the gradient-slice theorem and inverse corollary. Every actual application has positive \(D\), but the inverse proof divides by \(D\).
2. State \(n\ge2\) in the determinant generic adjugate-degree example. For \(n=1\) the gradient is constant and not generically finite; the formula is intended for \(n\ge2\).
3. The larger imported constant \(1/10816\) is **not an arithmetic error**, but it is a needlessly weaker choice. If retaining it, replace the unexplained decimal scaling by the exact sequence
   \[
   \kappa_n=\lfloor5n/52\rfloor.
   \]
   Its admissibility follows eventually from
   \[
   11\kappa-2\lfloor(\kappa-1)/3\rfloor
   \le(31/3)\kappa+2
   \le(155/156)n+2\le n,
   \]
   and the dimension limit is
   \[
   \frac{(5/52)^2}{100}=\frac1{10816}.
   \]
   A cleaner and sharper presentation uses the same asymptotically optimal choice as the smaller slice,
   \(\kappa_n=\lfloor3(n-2)/31\rfloor\), and records the conditional larger constant
   \[
   \boxed{\frac9{96100}}.
   \]
   This does not change its conditional status.

## Main quantitative formulas: pass

The following were checked independently, including the indicated constants and parameter losses.

### Cost comparisons and explicit upper conversion

\[
\rho(p)\le E(p)+\mathrm{HMC}(p),\qquad
\mathrm{HMC}(p)\ge\mu(p)+1
\]
are correct. Projecting onto the essential-variable space preserves the target and all homogeneous register identities; spans of degree-sorted product registers give a legal coherent tuple. Replacing the output grade by \(\mathbb Cp\) cannot damage lower grades.

The explicit upper conversion
\[
\mathrm{HMC}(p)\le
\sum_{j=0}^{\mu}\left\lceil\frac{E+j}{2}\right\rceil
=\left\lfloor\frac{(E+\mu+1)^2}{4}\right\rfloor
-\left\lfloor\frac{E^2}{4}\right\rfloor
\]
also passes. For each weighted homogeneous quadratic expression, complementary-grade blocks cost at most the smaller block dimension. There is at most one equal-grade symmetric block; over \(\mathbb C\), two squares can be paired into one product, costing \(\lceil r/2\rceil\) at rank \(r\). This gives the displayed bound in the number of available coordinates. The floor identity is exact for both parities.

### State/adjoint theorem and ordinary multiplication sequences

The lifted forward equations are triangular with unit register derivative, as are the reversed adjoint equations in reverse order. Triangular elimination gives an isomorphism of the full affine fiber schemes. At a simple fiber point the full lifted Jacobian is nonsingular. Grouping variables into \((x,y)\) and \(\lambda\) gives precisely
\[
[S^{D+s}T^s](2S)^s(S+T)^{s+D}
=2^s\binom{s+D}{D}.
\]
The proof correctly uses isolated nonsingular points and a generic perturbation, so it does not assume away projective components at infinity. Origin-only homogeneous maps have finite flat degree \(\delta^D\); characteristic zero supplies a reduced generic fiber. Nilpotents in the zero fiber are not incorrectly discarded.

Absorbing the last active product into the quadratic output leaves \(m-1\) internal registers and is legitimate even for nonhomogeneous intermediate products. Thus the direct ordinary MC statement is correct at its stated scope.

The inverse
\[
\nu(D,\delta)\ge
D\,[\log\delta-\log(1+\log\delta)-\log\mathrm e]_+
\]
and its uniform leading asymptotic are correct. The asymptotic upper choice \(s=\lceil D\log\delta\rceil\) works without the binomial factor.

### Valid division and generic gradient-graph sections

The rational graph proof passes the main potential failure modes:

- The equations for divisions are genuine quadrics. On a common pole-free input open set, their forward Jacobian is triangular with nonzero diagonal denominator values.
- The adjoint equation \(C_y^{\mathsf T}\lambda=o_y\) has a unique solution, and implicit differentiation gives \(\nabla p=o_z-C_z^{\mathsf T}\lambda\) with the correct sign.
- The graph over bad inputs has dimension at most \(N-1\), because the **polynomial** graph is isomorphic to \(\mathbb A^N\). Its projective boundary also has dimension at most \(N-1\).
- Generic codimension-\(N\) affine linear sections can avoid both loci while cutting the smooth affine graph transversely in its degree many points.
- Each such point lifts to an isolated nonsingular point. Unwanted pole components elsewhere do not pass through these valid-domain points and do not affect the isolated-point Bézout bound.

Consequently
\[
\boxed{\deg\Gamma_p\le2^m\binom{m+N}{N}}
\]
is supported by the given proof. The lower-bound section from an affine gradient slice is taken on this closed graph, so it may pass through pole inputs. The argument correctly retains ambient \(N\) rather than substituting slice dimension \(D\) in the rational upper bound.

## Permanent geometry, block construction and constants: pass

The Xie dimension reconstruction has the right direction of highest-part comparison, the correct pivot dimensions, and the correct exceptional-base inequality
\[
m(k+1)-nk=h-2\ge0.
\]
It proves only the needed set-theoretic dimension branch. The square critical ideal is not declared radical.

The matching-minor coefficient-space budget
\[
R_{t,a}=\sum_{h=1}^{a-1}\min\{\binom th,\binom t{a-h}\}
\]
is a valid relaxation dimension: actual deletion vectors are linear images of shared row-set matching weights. No independence is imposed on the actual vectors. The finite-module recurrence makes each column coordinate satisfy a monic relation of degree \(q=a-1\) with lower filtered degree over the adjoined coefficient/elementary-symmetric parameter ring. Thus the claimed critical-dimension upper bound is justified.

The selector identity has the correct sign
\(\theta=(-1)^{a+1}2^a\), since
\(\prod_j(Y+2\zeta^jy)=Y^a+\theta y^a\). The deficiency coefficients
\[
\lambda_1=\theta^{b-1},\qquad
\lambda_h=\theta^{b-h}(1+\theta)^{h-2}
\]
and factorial factor
\((s-a)!(t-a)!(t!)^{b-1}\) agree with the square-zero coefficient/permanent expansion. Here \(1+\theta\ne0\) in the stated range.

The block slice dimension
\[
D=b\{s(t-a+2)-R_{t,a}\}
\]
is exactly ambient block dimension minus the critical-dimension bound. The chain-rule projection \(QT^{\mathsf T}\nabla\operatorname{per}_n(B+TWx)\) is correctly a full physical-gradient slice.

For the displayed asymptotic parameter choice,
\[
D=(1/4-o(1))n^2,
\quad\log\delta=\log\log n-\log\log\log n+o(1)
\]
passes. The inverse loses only a lower-order logarithm. For rational cost, the binomial logarithm is \(O(n^2\log\log\log n)\) in the nontrivial case \(m\le n^2\log\log n\). Thus both leading \(1/4\) constants follow from the preceding bridge and reconstructed block input. The report correctly identifies the order of growth as existing and makes no priority claim for the constant refinement.

The smaller imported slice constants are correct:
\[
D\sim\kappa^2/324,
\quad \kappa/n\to3/31,
\quad D/n^2\to1/34596,
\quad (r-1)/n\to1/31.
\]
Its status is adequately conditional on the imported theorem: inspecting source types and proof terms is distinguished from rebuilding Lean and auditing the entire proof closure. The larger printed proposition stays a separate hypothesis.

## Jet generator counts and local reducedness: pass

For \(2\le k\le n\), \(p\in J^k\) implies every order-\((k-1)\) derivative lies in \(J\). For permanent these derivatives generate all \((n-k+1)\)-permanents. The external dimension theorem gives height \(kn\), so any homogeneous generating list of \(J\) has at least \(kn\) elements. The chosen-\(k\)-row ideal attains the count and contains each permanent monomial in its \(k\)-th power. Thus
\[
\sigma_k(\operatorname{per}_n)=kn
\]
has the correct exact range and product-count convention.

For the row component, the derivative ideal is contained in the row ideal globally. Derivatives deleting the other \(k-1\) zero rows are exactly linear in entries of the remaining zero row, with coefficients depending only on the nonzero rows. At the all-ones remaining-row point, the coefficient forms are
\((n-k)!\sum_{j\notin S}u_{ij}\). Complement-incidence vectors span \(\mathbb C^n\) for \(1\le n-k+1\le n-1\). Choosing an invertible subset gives equality with the row ideal on a localization. Hence the row component is generically reduced; no conclusion about global radicalness follows. The \(k=2\) transverse Hessian block and its rank \(2n\) are correct.

The full-support valuation relaxation and its polynomial-width numerical profile are correctly labeled as necessary-condition feasibility, not an actual permanent realization. The ideal-square bound \(\mu\ge\kappa\) for \(d\ge4\) is valid.

## Controls and ceilings: pass

The Fermat upper/lower estimates, complex isotropic obstruction for reused quadratic powers, ambient-normal-gradient control, cancelled-pole example, and nonmultiplicativity examples all pass. In particular, the quadratic-power slice argument is over \(\mathbb C\); the report does not substitute real positivity.

The single-gradient scalar certificate ceiling is correctly a ceiling on the proof's lower-bound value, not on actual complexity. The block-specific ceiling uses \(s,t\le n\) and
\(R_{t,a}\ge\binom{t}{\lfloor a/2\rfloor}\ge2^a/(a+1)\), hence \(a=O(\log n)\). This is compatible with its \(n^2\log\log n\) order and distinct from the imported \(n^2\log n\) route.

## Optional representation5 border-closure lemma

The optional lemma passes with the following complete scope/proof clarification. Fix \(N\) and a finite physical degree bound. Let \(A=\mathbb C[[t]]\), \(K=\mathbb C((t))\), and let \(f_t\in A[z]\). Its affine gradient graph has coordinate algebra
\[
R=A[z,w]/(w-\nabla f_t)\simeq A[z].
\]
Filter \(R\) by degree in the embedding coordinates \((z,w)\). The Rees algebra
\[
\mathcal R_F(R)=\bigoplus_{j\ge0}F_jR\,s^j\subset R[s]
\]
is \(A\)-torsion-free. Over the DVR it is flat, as are its localized degree-zero chart rings. Its Proj is the projective closure of the affine graph. On the chart \(s\ne0\), it is exactly the affine graph over \(A\); thus its special fiber contains the graph of \(\nabla f_0\), and consequently its projective closure, as an \(N\)-dimensional component with positive multiplicity. Flat projectivity fixes the Hilbert polynomial and top degree. Therefore
\[
\deg\Gamma_{f_0}\le\deg\Gamma_{f_K}.
\]

To extend this to an entire bounded-cost output class, additionally state:

1. The target coefficient space is fixed and finite-dimensional.
2. The class is constructible: there are finitely many charged-operation patterns; clearing symbolic rational identities and retaining nonzero denominator conditions gives finite constructible parameter conditions at a fixed physical degree bound.
3. Algebraic curve selection reduces closure membership to an arc whose output coefficients are regular, even if register/circuit parameters have poles after a finite field extension.
4. The output class is a cone under free scalar multiplication. Thus an annihilating coefficient polynomial may be chosen homogeneous by taking a nonvanishing homogeneous component.

Under these conditions a target exceeding the graph-degree capacity lies outside the bounded-cost closure and has an existential common coefficient witness. The lemma gives neither a witness degree bound nor an explicit operator/multiplicity kernel. It is sound to keep this in a separately audited appendix; it is not needed for the main report's exact-circuit bounds.

## Overall release assessment

After the explicit even-\(n\ge4\) correction, no counterexample was found to the main quantitative theorems or the reconstructed permanent block consequence. The optional parameter-range clarifications improve precision. The conditional imported theorem status and the non-novelty boundary should remain prominent. None of these results closes VP versus VNP; the scalar gradient-degree mechanism has the proven polynomial ceiling stated in the report.
