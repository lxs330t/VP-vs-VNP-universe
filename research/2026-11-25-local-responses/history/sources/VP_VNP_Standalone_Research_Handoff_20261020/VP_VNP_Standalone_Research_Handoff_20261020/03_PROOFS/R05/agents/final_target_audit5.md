# Final integration audit: permanent geometry and affine slices

Auditor: target5. File audited: `vp_round5/main.tex`, geometry and control sections, as read after the forward–adjoint bridge was integrated. I did not edit the main file. The state-graph bridge is taken as proved following the independent root/cost/audit reviews; the earlier conditional notation in my branch report records the chronology rather than a remaining integration objection.

## Verdict

The Xie dimension reconstruction, matching-minor critical-dimension argument, root-of-unity specialization, projective origin-only slice, asymptotic parameters, and all-order ideal-generator calibration are mathematically consistent with the detailed branch reconstruction. No fatal geometric error was found. Three local prooftext clarifications should be incorporated before final delivery; proposed exact replacements appear below.

## 1. Xie dimension argument

Checked:

* Correct hypotheses: work over C; proper subpermanent size `1<=h<=min(u,v)`, `h<max(u,v)`.
* The highest-part dimension comparison is in the correct direction. The scaled component has a nonempty special fiber because a scaling curve from any fixed point supplies a limit at zero. Weight-zero border variables are fixed, so the second specialized use is legitimate.
* The normalized pivot chart is G_m times the normalized variety. Row scaling preserves vanishing of all h-permanents.
* The cubic identity has the coefficient 2 and the correct positive signs. Characteristic two is excluded exactly where needed.
* Inductive parameters `m=n-1`, `r=h-2`, `k=n-h+1=m-r>=2` are consistent. The open base has codimension `mk`; its border fibers have dimension at most `2r+k=2m-k`; total codimension is `nk`. The remaining base has codimension `m(k+1)`, and `m(k+1)-nk=h-2>=0`.
* The h=2 exceptional remainder is explicitly absent, the h=1 base is present, and row support gives the matching lower dimension.
* Appending zero rows proves the rectangular upper bound; the row support lower bound remains valid.
* All first derivatives of per_n give the `(n-1)`-subpermanents, hence critical codimension `2n` for `n>=2`.

There are **no literal accidental `\\nu_i` variables** in the main source. Python `repr` confirmed that tool output `\nu_i` was newline followed by `u_i`. Joining lines can avoid this display ambiguity, but it is not a LaTeX error.

Optional clarity sentence for the highest-part paragraph:

> Scaling any fixed point supplies a point of the special fiber, so the fiber is nonempty; the scaling parameter is nonzero and noninvertible on the irreducible closure.

## 2. Matching recurrence and finite module

All formulas are correct. In particular, the main uses

\[
e_q(u\setminus u_i)=\sum_{j=0}^q(-u_i)^j e_{q-j}(u),
\]

which is the same identity as the branch version after changing the summation index. The coefficient `t-q=t-a+1` is positive and invertible over C. The shared z vector is common to all columns; the critical-locus coordinate ring is a quotient of the relaxed incidence ring, so the dimension direction is correct. The parameter count is exactly at most

\[
R_{t,a}+s(q-1)=R_{t,a}+s(a-2).
\]

**Correction/definition to add:** immediately before the deletion recurrence, or immediately after it, state

\[
u_J:=\prod_{j\in J}u_j,\qquad M_0=1,
\]

and take `M_l=0` when the requested matching size is impossible. The empty product is 1. These conventions are used by the final r=q term but are not currently explicit in the main text.

For a fully explicit finite-module reduction, the proof can include one line. If derivative equations express `E_i=e_q(u\setminus u_i)=P_i` with column-variable degree `P_i<=q-1`, then

\[
e_q(u)=(t-q)^{-1}\sum_iP_i,
\]

and

\[
(-1)^q u_i^q=
P_i-\sum_{j=1}^{q-1}(-u_i)^{q-j}y_{c,j}
-(t-q)^{-1}\sum_lP_l.
\]

Every right-hand term has column-variable degree at most q-1 over the parameter ring. This justifies degree-reducing spanning, not merely a heuristic filtration statement. The existing compressed main proof already describes this reduction correctly.

## 3. Root-of-unity block selector

Checked:

* Column count: `b(t-a)+(b-1)a=bt-a`.
* Matrix order: `bt+s-a=n`.
* Root identity: `prod_{j=0}^{a-1}(Y+2 zeta^j y)=Y^a+theta y^a`, with `theta=(-1)^{a+1}2^a`.
* Nonzero coefficients: `theta` and `1+theta` are nonzero in C.
* Correct coefficient formula:
  \[
  \lambda_1=\theta^{b-1},\qquad
  \lambda_h=\theta^{b-h}(1+\theta)^{h-2}\quad(h\ge2).
  \]
* Complementary permanents of U, not determinants, are obtained from square-zero column products. The main uses the ambiguous phrase “maximal minor”; replacing it by “maximal subpermanent” would avoid confusion.
* Factorial normalization is correct: `(s-a)!(t-a)!(t!)^{b-1}`.
* The affine restriction is homogeneous of degree a despite originating in degree n.

**Prooftext correction recommended:** the current sentence “Filling that block contributes 1 if it is first and 1+theta otherwise” does not accurately state the coefficient recurrence by itself. The displayed formula is correct, but replace that explanation by:

> At step h, the theta y_h^a term fills the new block and multiplies every previous coefficient by theta. The Y_{h-1}^a term can fill only the unique previously deficient block, so it creates the new deficient block with coefficient equal to the sum of the old coefficients. That sum is `(1+theta)^{h-2}`. Thus the displayed lambda formula follows by induction.

This is exact because receiving any positive additional power in an already full block gives zero in the square-zero algebra. No omitted multinomial coefficient occurs: the only surviving monomial of Y_{h-1}^a assigns all a factors to the unique deficient block, with coefficient 1.

The selector lemma and block theorem inherit `b>=1`, `3<=a<=min(t,s)` from their section. Repeating these integer hypotheses in their statements would make them independently readable.

## 4. Origin-only slice and asymptotic constants

Checked:

\[
D=b\{s(t-a+2)-R_{t,a}\}>0,
\qquad\delta=a-1,
\qquad n=bt+s-a.
\]

The critical cone of the block polynomial has dimension at most `b[R+s(a-2)]`; all weights are nonzero and the variable blocks are disjoint, so critical loci multiply. Projective avoidance first chooses a D-dimensional linear section avoiding the critical cone away from zero, then chooses a D-coordinate projection avoiding the projective gradient image. Both are legitimate, and the endpoint `D=ambient dimension` is harmless.

The chain-rule formula

\[
Q\nabla P(Wx)=QT^{\mathsf T}\nabla\operatorname{per}_n(B+TWx)
\]

is correct; it differentiates the ambient permanent before restriction and does not assume affine monotonicity of rho.

The asymptotic parameter choice uses base-two logarithms, as defined at the start:

\[
t=\lfloor\ell-4\lambda\rfloor,
\quad a=\lfloor t/\lambda\rfloor,
\quad b=\lfloor n/(2t)\rfloor,
\quad s=n-bt+a,
\quad\ell=\log_2n,\quad\lambda=\log_2\ell.
\]

It gives

\[
D=(1/4-o(1))n^2,
\qquad\log_2\delta=(1-o(1))\log_2\log_2n.
\]

Thus the integrated bridge yields leading constant 1/4 for mu. The rational graph binomial error has `N=n^2` rather than `D`; the main correctly handles it as `O(N log log log n)=o(N log log n)` after restricting to `m<=N log log n`. This still gives leading 1/4. This is an attributed order-of-growth result with a constant refinement and no priority claim.

For the imported small smooth slice, I also checked the **arithmetic only**, without certifying its external proof closure. If `kappa=floor(3(n-2)/31)` and `q=floor((kappa-1)/3)`, then `11 kappa-2q<=31kappa/3+2<=n`, and

\[
D/n^2\to1/34596,\qquad (r-1)/n\to1/31.
\]

The constants `1/34596` and the separate larger-slice `9/96100` are numerically consistent with their stated assumptions.

## 5. All-order generator count and localization proof

The exact count

\[
\sigma_k(\operatorname{per}_n)=kn\quad(2\le k\le n)
\]

is correct. From `p in J^k`, every order-(k-1) derivative belongs to J. These derivatives include every `(n-k+1)`-subpermanent, and Xie gives their common zero codimension kn. Conversely, entries of k chosen rows give kn homogeneous generators and permanent lies in the kth power of that ideal. The k=1 exception is correctly excluded.

**Recommended stronger localization text:** the current reference to a “linear part” is weaker than what is actually available. Let u denote the k chosen rows and let Y consist of the other n-k rows. After differentiating once in each of the other k-1 chosen rows, with distinct columns S, the result is **exactly**

\[
Q_{i,S}(u,Y)=\sum_{j\notin S}u_{ij}
\operatorname{per}Y_{[n]\setminus(S\cup\{j\})}.
\]

It is linear in row i, independent of the other chosen rows, and has coefficients depending only on Y. At the all-ones Y point these coefficients are `(n-k)!`, so the coefficient vectors are complement-incidence vectors. Their differences span the zero-sum subspace, and any one has coordinate sum `n-k+1!=0`. Choose n independent vectors for each i. The determinant of each coefficient matrix is nonzero at this Y point, so it is invertible after localizing at a polynomial in Y alone. The selected derivatives then generate all kn row variables exactly. All order-(k-1) derivatives already lie in the row ideal because permanent belongs to its kth power. Hence the localized derivative ideal equals the row ideal.

This argument proves equality on a nonempty Y-open chart directly, with no nonlinear implicit-function or unproved Nakayama step. It establishes a generically reduced component at every jet order. For k=2 its transverse Hessian is exactly the stated rank-2n block matrix.

The text correctly does not infer global radicality. The per_3 nilpotent example is compatible with these locally reduced top-dimensional components.

## 6. Proof and finite-check boundary

The exact script `code/target5.py` remains passing. It supplies finite identity/rank regressions; the arbitrary-size claims rest on the proofs above. No strengthening of permanent-specific degree-band strength beyond n, no classification of all critical components, and no VP versus VNP separation are claimed.
