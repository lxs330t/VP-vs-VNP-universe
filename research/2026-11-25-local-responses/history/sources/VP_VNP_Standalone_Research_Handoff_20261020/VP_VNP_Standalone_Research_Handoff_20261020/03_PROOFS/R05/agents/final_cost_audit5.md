# Final cost audit of Round-5 main.tex

Audited file: `vp_round5/main.tex`, especially Sections 1–4, 8–9 and the imported smooth-slice corollary. This is a mathematical audit of the displayed arguments and constants, not a claim of formal verification or external priority.

## Verdict

The stated cost comparisons, quadratic realization, forward–adjoint bidegrees and isolated-point lifting, ordinary-MC last-gate absorption, valid-division full-graph treatment, and reconstructed permanent leading constant 1/4 pass this independent audit. The small imported constant 1/34596 is correct under its explicitly stated imported geometric theorem. The larger conditional constant 1/10816 is valid but conservative; `agents/smooth_slice5.md` records the sharper constant 9/96100 using the same optimized parameter choice. Standardizing that optional larger constant would avoid a discrepancy in presentation. No blocking mathematical correction was found in the audited proofs.

## 1. HMC lower conversion

The claim rho(p)<=E(p)+HMC(p) is valid for homogeneous nonzero degree>=2 targets. Projecting onto the essential linear space cannot increase products. Product-register spans by degree satisfy the coherent inclusions, including after replacing the final degree span by Cp. All discarded same-degree combinations are free. Deleting products above target degree is valid because homogeneous positive-degree multiplication never descends in degree. Thus mu=rho−E−1<=HMC−1. This does not assert the same inequality with ordinary MC and no homogenization, and main.tex does not silently make that substitution.

## 2. Refined HMC upper conversion and its exact integer formula

At a fixed weighted output degree e, write the formal quadratic expression as a sum of bilinear forms coupling grades a and e−a, a<e/2, and one symmetric quadratic form on grade e/2 when e is even. Rank factorization of the opposite-grade block costs at most min(r_a,r_(e−a)), hence at most (r_a+r_(e−a))/2. The central symmetric block has rank at most r_(e/2) and costs ceil(r_(e/2)/2) products over C by pairing diagonal squares. These factors remain homogeneous because factorization is performed within each complementary-grade block. One should not factor the complete quadratic matrix while mixing arbitrary grades; main.tex's weighted-block argument correctly avoids that mistake.

The participating grade blocks are disjoint and there is at most one central symmetric block. Consequently the total cost of one state is at most ceil(q/2) for q available state/input coordinates. With E essential inputs and mu internal coordinates, adding the final output gives

\[
\mathrm{HMC}(p)\le\sum_{j=0}^{\mu}\left\lceil\frac{E+j}{2}\right\rceil.
\]

Let F(t)=sum_(k=1)^t ceil(k/2)=floor((t+1)^2/4). Subtracting F(E−1) from F(E+mu) gives exactly

\[
\left\lfloor\frac{(E+\mu+1)^2}{4}\right\rfloor
-\left\lfloor\frac{E^2}{4}\right\rfloor.
\]

The integer identity was checked for 1<=E<=100 and 0<=mu<=100 (10,100 exact cases). The general proof is the displayed telescoping identity.

## 3. Forward–adjoint count

The formal partial derivatives in independent physical z and state y are taken before z=B+Vx, as required when R is not V^T. The reverse equations are triangular with coefficient one on each lambda_j. Forward triangular elimination and reverse triangular elimination are polynomial scheme isomorphisms on the affine chart. The Jacobian of the complete lifted square system is block triangular after elimination, and has identity blocks in the eliminated variables plus the original fiber Jacobian. Thus every isolated nonsingular input-fiber solution lifts to exactly one isolated nonsingular point.

The groups X=(x,y), Lambda=lambda have dimensions D+s and s. Forward equations have bidegree <=(2,0); reverse/output equations have bidegree <=(1,1). Padding lower-degree terms in the two projective homogenizing variables is legitimate. The isolated nonsingular version of multihomogeneous Bezout stated in main.tex is sufficient: a general perturbation in globally generated O(a,b) bundles bounds the persistent isolated affine solutions even if the actual compactification has additional components at infinity.

The intersection coefficient is

\[
[S^{D+s}T^s](2S)^s(S+T)^{s+D}
=2^s\binom{s+D}{D}.
\]

Origin-only homogeneous zero fiber makes the coordinates a homogeneous system of parameters, giving quotient length delta^D and a finite free map of that degree. Characteristic-zero generic etaleness supplies the delta^D distinct nonsingular points needed by the lemma. Main.tex correctly distinguishes this assumption from generic finiteness alone.

## 4. Exact inverse and uniform asymptotic

For tau=s/D, binom(s+D,D)<=[exp(1)(1+tau)]^D gives

\[
\log_2\delta\le\tau+\log_2(1+\tau)+\log_2\exp(1).
\]

Splitting tau>=L and tau<L justifies the displayed nonnegative lower bound. The constructive numerical upper s=ceil(D log2 delta) satisfies capacity since 2^s>=delta^D. For delta->infinity its rounding error divided by D log2 delta is <=1/log2 delta uniformly D>=1. Hence the uniform asymptotic for nu is correct. All logs in main.tex have been declared base two.

## 5. Ordinary MC and last-gate absorption

With m active product registers, the last register appears in the free affine output with a nonzero scalar coefficient after trailing unused gates are removed. Replacing that register by its product of two affine expressions in physical inputs and earlier registers leaves m−1 triangular quadratic registers and a quadratic output. This retains arbitrary nonhomogeneous intermediates, cancellations, repeated uses and affine operands. It proves MC>=1+nu directly without the HMC-to-MC degree loss. Nonaffine output ensures m>=1.

Minor wording suggestion only: the corollary says 'under the gradient-slice hypotheses of Theorem...' although that theorem also has a more general finite-fiber part. It would be slightly clearer to explicitly say H is homogeneous of degree delta and H^(-1)(0)={0}; this is already the intended context, and delta otherwise would be undefined. No change to the proof is needed.

## 6. Valid division and generic graph sections

Each charged rational gate has a quadratic implicit equation y_j−A_jB_j=0 or y_jB_j−A_j=0, with affine A_j,B_j in earlier registers. Validity gives a nonempty principal open Omega in physical input space where all forward registers are defined and all divisor values are nonzero. On that open set, C_y is triangular invertible. The adjoint system C_y^T lambda=o_y and w=o_z−C_z^T lambda follows by the implicit chain rule with the displayed sign, and has a unique solution at every valid forward point.

The polynomial output assumption is essential: it makes the full graph Gamma={(z,grad p(z))} closed, smooth, irreducible and isomorphic to A^N. Its bad portion over A^N\Omega has dimension <=N−1. The boundary of its projective closure likewise has dimension <=N−1. A general codimension-N projective linear section avoids both and is transverse to Gamma, so its affine part consists of deg Gamma distinct points, all in the valid computation domain. Each has a unique isolated nonsingular forward/adjoint lift; possible pole or infinity components elsewhere do not change that isolated count.

After substituting w, the N generic graph-section equations have bidegree <=(1,1). The coefficient

\[
[S^{N+m}T^m](2S)^m(S+T)^{m+N}
=2^m\binom{m+N}{N}
\]

therefore bounds deg Gamma. Main.tex correctly retains ambient N in this binomial. Arbitrary substitution of the original rational program into a special slice would be invalid, and that unsafe route is not used.

For the subsequent special slice, finite origin-only homogeneous H forces V injective and R surjective, so z in B+im V and Rw=c impose exactly N affine linear conditions on the graph. The generic H fiber is finite of delta^D distinct points. The finite affine linear-section degree inequality delta^D<=deg Gamma remains valid even if the corresponding rational program has poles at those inputs, since the section is taken on the closed polynomial graph. Thus the two halves of the argument are compatible and do not assume away poles.

## 7. Reconstructed matching-minor asymptotic constant

With ell=log2 n, lambda=log2 ell, t=floor(ell−4lambda), a=floor(t/lambda), b=floor(n/(2t)), s=n−bt+a:

\[
bts=(1/4+o(1))n^2,
\quad
\frac{b(R_{t,a}+s(a-2))}{bts}=o(1),
\]
\[
D=(1/4-o(1))n^2,
\qquad
\log_2(a-1)=(1-o(1))\log_2\log_2n.
\]

The direct nu inverse gives the stated mu and ordinary-MC coefficient 1/4. For valid division, if m>n^2 loglog n the desired weaker bound is immediate. Otherwise the binomial logarithm is O(n^2 logloglog n), lower order than n^2 loglog n. Thus the valid-division coefficient 1/4 follows. Main.tex attributes the existing order of growth and does not call this a VP/VNP separation or claim an established priority improvement over all literature constants.

## 8. Imported small-slice constant 1/34596

For q=floor((kappa−1)/3), r=kappa−2q and D=floor(binom(q+2,2)/18), choose kappa=floor(3(n−2)/31). Because q>=(kappa−3)/3,

\[
11\kappa-2q\le31\kappa/3+2\le n.
\]

Thus the imported slice is applicable once kappa>=128. Also

\[
\frac\kappa n\to\frac3{31},\quad
\frac qn\to\frac1{31},\quad
\frac D{n^2}\to\frac1{36\cdot31^2}=\frac1{34596},
\quad
\frac{r-1}{n}\to\frac1{31}.
\]

The direct state and rational graph bounds therefore give the two stated n^2 log n liminf bounds with coefficient 1/34596. In the rational count the binomial term is O(n^2 loglog n), lower order than n^2 log n. These parameter facts were additionally checked exactly for 1936<=n<=200000 (198,065 cases), including D>=n^2/39930 and r−1>=n/44. These finite checks do not audit the imported geometric core. Main.tex correctly leaves that theorem as a separate imported dependency and does not claim a reproduced Lean build.

## 9. Larger printed slice: optional constant normalization

The frozen printed Proposition7.3 and Guo Section6.2 both use the same q=floor((kappa−1)/3) and size condition n>=11kappa−2q, but dimension floor(kappa^2/100). Therefore the same optimized kappa=floor(3(n−2)/31) gives

\[
\frac{D_{\rm large}}{n^2}\to
\frac1{100}\left(\frac3{31}\right)^2
=\frac9{96100}.
\]

Main.tex's 1/10816 is also correct if deliberately choosing the slightly smaller kappa~n/10.4=(5/52)n:

\[
\frac1{100}\left(\frac5{52}\right)^2=\frac1{10816}.
\]

For example kappa=floor(5n/52) satisfies the size condition for all sufficiently large n, since 11kappa−2q<=(155/156)n+2<=n when n>=312. Consequently there is no false conditional lower bound here. Nevertheless `agents/smooth_slice5.md` displays the sharper 9/96100, so recommend either use that value throughout or label 1/10816 explicitly a convenient weaker parameter choice. Both remain conditional on the unaudited larger geometric proposition; neither enters the reconstructed main result.

## 10. Boundary of this audit

This audit checks cost and incidence arguments plus parameter arithmetic. It does not independently establish Xie's full dimension theorem, the imported characteristic-2 geometric theorem, actual representation-kernel certificates over all budget profiles, border stability of mu, or a superpolynomial lower bound. The central direct and rational counts are exact-output results with all legal programs covered by their explicit graph constructions.
