# Round 5 — Primary-source audit of the smooth permanent slice

**Status.** The smaller slice used by Guo, Section 6.1, is supported by the actual types and proof terms of the twelve named declarations at the frozen OpenAI commit. Their composition into an affine smooth homogeneous permanent slice has been reconstructed below. The geometric source theorem is **an imported theorem**, not an independently re-proved result of Round 5. No Lean executable or `#print axioms` check was run in this environment. The larger slice in printed Proposition 7.3 is a separate, unaudited dependency and is not needed for the smaller-slice corollary.

## 1. Sources and verification level

- Guo, `arXiv:2609.29568v2`, Sections 6.1–6.2:
  <https://arxiv.org/html/2609.29568v2#S6>.
- Frozen upstream commit:
  `adc7f1241b42e322a6451854ab7e4b4c146bf78a`.
- Formal source root:
  <https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Algebra/Determinantal>.
- Manuscript:
  <https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026.pdf>.
- Upstream scope documentation:
  <https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/108.md>.
- Upstream status notice:
  <https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/README.md>.

Raw files were fetched by `urllib.request` from `raw.githubusercontent.com`; browser retrieval of some source URLs failed, but direct retrieval succeeded. All 57 Lean files in the frozen Determinantal directory, totaling 21,183 lines, were retrieved for local inspection. A text scan found no `sorry`, `admit`, or `axiom` tokens in them. Their direct imports stay within this directory, except Mathlib imports. This is a surface scan, **not** a verification of the proof closure or of Lean's accepted axiom list. Only relevant declaration bodies and the main composition were read in detail.

`lean`, `lake`, `elan`, and `leanc` are absent from PATH; standard local toolchain locations are absent; no existing Lean project was found under `/workspace`. Rebuilding would require a new toolchain and Mathlib download. Guo reports rebuilding the frozen development using Lean 4.34.1 and Mathlib commit `d13f23b723b8a846827a245b89c10fc7d3f11612`, with `#print axioms` yielding only the standard classical axioms; this round has not reproduced that report.

Do not inspect `lean/ComparatorChallenges/PermanentCubic.lean` as if it were the proof: that comparator is an expected-statement stub with `sorry`. The actual proof is `lean/OAI/Algebra/Determinantal/Main.lean` and its imports.

Hashes of every downloaded Lean source and the exact parameter checks are in `results/smooth_slice5.json`. `code/smooth_slice5_fetch.py` fetches the key files, or all files with `--all`, and verifies their frozen hashes. Both upstream LICENSE files were fetched and specify Apache License 2.0; their hashes are recorded. Source downloads in scratch are audit inputs; the final archive can retain the fetch script and hashes rather than bundling the full third-party proof development.

## 2. Exact imported slice statement

For an integer \(\kappa\ge128\), set
\[
q=\left\lfloor\frac{\kappa-1}{3}\right\rfloor,
\qquad r=\kappa-2q,
\qquad D=\left\lfloor\frac1{18}\binom{q+2}{2}\right\rfloor.
\]
Then, for every \(n\ge11\kappa-2q\), there is an affine map
\[
\Phi:\mathbb C^D\longrightarrow\operatorname{Mat}_n(\mathbb C)
\]
such that
\[
G=\operatorname{per}_n\circ\Phi\ne0,
\qquad G\text{ is homogeneous of degree }r,
\qquad \operatorname{Crit}(G)=\{0\}.
\tag{S}
\]
The parameters satisfy
\[
2\le D\le\kappa^2,
\qquad D-1\ge\kappa^2/330,
\qquad r-1\ge\kappa/4.
\tag{P}
\]

These are the **smaller formal-source parameters**. They have
\(D\sim\kappa^2/324\), not \(\kappa^2/100\).

## 3. The twelve declarations and their mathematical role

All names below have prefix `OAI.PermanentBorder.`. File links use the frozen source root above; line numbers refer to the downloaded frozen files.

| Declaration | File : line | Exact role in the composition |
|---|---:|---|
| `exists_effective_critical_bound` | `Main.lean:344` | Over every infinite perfect field of characteristic 2, for \(\kappa\ge128\), some diagonal parameters make the coefficient polynomial's gradient quotient have Krull dimension at most \(\kappa^2-D\). |
| `EffectiveParameters.sectionSize_bounds` | `Main.lean:261` | Proves the bounds on \(D\) in (P), including the crucial \(D-1\ge\kappa^2/330\). |
| `Selector.integralCoefficientFamily_homogeneous` | `HomogeneousPadding.lean:241` | The universal integral coefficient family is homogeneous of matrix-variable degree \(\kappa-2q\). |
| `Selector.integralCoefficientFamily_specialize` | `HomogeneousPadding.lean:246` | Specializing the integral parameter variables over any commutative ring gives the intended diagonal coefficient polynomial. |
| `Selector.integralCoefficientFamily_complex` | `HomogeneousPadding.lean:256` | Identifies its complex specialization with `coefficientPolynomial`. |
| `SliceParameters.nonzero_of_gradientDimension` | `ConditionalBound.lean:207` | A gradient quotient of dimension strictly smaller than the ambient number of variables cannot come from the zero polynomial. |
| `SliceParameters.exists_complex_smooth_section_finite` | `ConditionalBound.lean:225` | From a nonzero integral family specialization with gradient quotient dimension \(\le B\), and \(B+s<\kappa^2\), produces a complex homogeneous section in \(s+1\) variables with no nonzero simultaneous zero of the polynomial and its derivatives. |
| `SliceParameters.linearSection_eq_affineSubstitution` | `ConditionalBound.lean:386` | The linear-section homomorphism is the affine-substitution homomorphism with zero translation. |
| `selectorScalar_ne_zero` | `AffineSelectors.lean:377` | \(a_\kappa=(-2)^{2\kappa}((\kappa-q)!)^4\ne0\) over \(\mathbb C\). |
| `exists_selector_affine_projection` | `AffineSelectors.lean:382` | If \(q\le\kappa\) and \(n\ge11\kappa-2q\), an affine substitution of \(\operatorname{per}_n\) equals \(a_\kappa\) times the coefficient polynomial. |
| `Parameters.index_bounds` | `ConditionalBound.lean:286` | Proves \(q\le\kappa/2\), \(r\ge2\), and \(r-1\ge\kappa/4\). |
| `affineSubstitution_permanent` | `AffineSelectors.lean:318` | Identifies abstract polynomial substitution with the permanent of an affine matrix. |

The critical-dimension theorem is the substantial external geometric input. Its proof in `Main.lean` invokes normalization defect, spectral-curve parameter counts, matrix-field bounds, and Krull-dimension bounds. This audit does not replace that proof by a new short argument.

## 4. Written reconstruction of the small slice

### 4.1 Integral coefficient family

Let \(X=(X_{ij})\) be a \(\kappa\times\kappa\) matrix of variables. Define
\[
F_\kappa(\theta;X)
=[u^qv^q]\operatorname{per}_\kappa
\bigl(X+uI+v\operatorname{diag}(\theta)\bigr).
\tag{4.1}
\]
Its coefficients are in \(\mathbb Z[\theta_1,\ldots,\theta_\kappa]\). Each permanent monomial has total degree \(\kappa\) in \(X,u,v\); selecting the coefficient \(u^qv^q\) leaves degree \(r=\kappa-2q\) in \(X\). This is precisely the universal integral family in `HomogeneousPadding.lean`.

### 4.2 Characteristic-2 gradient estimate

Take \(K=\overline{\mathbb F}_2\). The external theorem supplies \(\bar\theta\) with
\[
\dim K[X]/(\partial_{ij}F_\kappa(\bar\theta;X))
\le\kappa^2-D.
\tag{4.2}
\]
This polynomial is nonzero: otherwise its gradient ideal would be zero and the quotient dimension would equal \(\kappa^2\), contradicting \(D\ge2\).

The use of characteristic 2 precedes the permanent projection. The projection scalar is zero in characteristic 2, so it would be invalid to apply the affine permanent projection there. The integral coefficient family is transferred to characteristic zero first.

### 4.3 Finite Macaulay certificate and transfer to \(\mathbb C\)

Apply `exists_complex_smooth_section_finite` with ambient variable count \(\kappa^2\), dimension bound \(B=\kappa^2-D\), and section binder \(s=D-1\). The strict inequality is
\[
B+s=\kappa^2-1<\kappa^2.
\]
It produces complex \(\theta'\) and a linear map \(H:\mathbb C^D\to\operatorname{Mat}_\kappa(\mathbb C)\) such that
\[
g(x)=F_\kappa(\theta';Hx)\ne0,
\quad g\text{ is homogeneous of degree }r,
\quad g(x)=0,\ \nabla g(x)=0\Longrightarrow x=0.
\tag{4.3}
\]

The transfer mechanism can be read from `ConditionalBound.lean` and `RankTransfer.lean`. For the universal section, a sufficiently high homogeneous Macaulay matrix for \((g,\partial_1g,\ldots,\partial_Dg)\) is surjective at a characteristic-2 specialization. Consequently some maximal minor is a nonzero integral polynomial in the section and diagonal parameters. That integral polynomial remains nonzero over \(\mathbb C\); an infinite-field specialization makes the complex matrix surjective. Its homogeneous ideal then contains all monomials in some fixed degree, so its common zero locus is only the origin. Thus the argument transfers a **finite rank certificate**; it does not assume an arbitrary characteristic-2 dimension bound automatically remains true for the same parameter values in characteristic zero.

Over \(\mathbb C\), Euler's identity gives
\[
r g(x)=\sum_{j=1}^D x_j\partial_jg(x).
\]
Hence \(\nabla g(x)=0\) implies \(g(x)=0\), and (4.3) yields
\(\operatorname{Crit}(g)=\{0\}\).

### 4.4 Selector projection and composition

The affine-selector theorem supplies an affine map \(A(X)=b+BX\) into \(n\times n\) matrices for which
\[
\operatorname{per}_n(A(X))=a_\kappa F_\kappa(\theta';X),
\quad a_\kappa=(-2)^{2\kappa}((\kappa-q)!)^4\ne0.
\]
Putting \(\Phi(x)=b+BHx\) gives
\[
\operatorname{per}_n(\Phi(x))=a_\kappa g(x).
\]
Nonzero scalar multiplication preserves degree and the gradient zero locus, proving (S). Alternatively one may scale one row of the affine matrix by \(a_\kappa^{-1}\) to represent \(g\) itself.

This is an **affine** slice based at \(b\), not a homogeneous linear section at the original permanent's origin. Its existence therefore does not imply that the original permanent's critical locus has codimension \(\Omega(n^2)\).

## 5. Symbolic parameter checks

Writing \(T=\binom{q+2}{2}\), one has
\[
q+1\ge\kappa/3,
\qquad q+2\ge(\kappa+3)/3,
\qquad T\ge\kappa(\kappa+3)/18.
\]
Therefore
\[
D-1\ge\frac{\kappa(\kappa+3)}{324}-2
\ge\frac{\kappa^2}{330}\qquad(\kappa\ge128).
\]
The last difference is
\(\kappa^2/17820+\kappa/108-2>0\) for \(\kappa\ge128\). The remaining bounds follow from \(q\le(\kappa-1)/3\), \(q\le\kappa/2\), and the positive formula for \(D\).

For \(n\ge1936\), choose
\[
\kappa=\left\lfloor\frac{3(n-2)}{31}\right\rfloor.
\]
Then
\[
11\kappa-2q\le\frac{31\kappa}{3}+2\le n,
\quad
\kappa\ge\frac{3n-37}{31}\ge n/11>128.
\]
Thus the slice satisfies
\[
D\ge\frac{n^2}{39930},
\qquad \delta:=r-1\ge n/44.
\tag{5.1}
\]
The asymptotic constants are sharper:
\[
\frac{D}{n^2}\longrightarrow\frac1{34596},
\qquad\frac\delta n\longrightarrow\frac1{31}.
\tag{5.2}
\]

The script `smooth_slice5.py` supplements these symbolic inequalities by exact integer checks for \(128\le\kappa\le10^6\) and \(1936\le n\le200000\). These checks do not prove the source geometry and do not execute Lean.

## 6. Consequences conditional only on the imported small-slice theorem and the Round-5 bridges

Assume the independently audited Round-5 coherent-state bridge
\[
\delta^D\le 2^\mu\binom{\mu+D}{D}.
\tag{6.1}
\]
Since \(\binom{\mu+D}{D}\le[e(1+\mu/D)]^D\), with \(c=\log_2\delta\), (6.1) implies
\[
\boxed{\mu\ge D\{c-\log_2(e(1+c))\}.}
\tag{6.2}
\]
Indeed, if \(\mu/D\ge c\) there is nothing to prove; otherwise replace \(\mu/D\) inside the logarithm by \(c\). For the small slice (5.2), this yields the external-input corollary
\[
\boxed{\liminf_{n\to\infty}
\frac{\mu(\operatorname{per}_n)}{n^2\log_2n}\ge\frac1{34596}.}
\tag{6.3}
\]
This is not a new proof of the imported source theorem and is not a VP/VNP separation.

For the general/rational multiplicative-cost bridge
\[
\delta^D\le2^m\binom{m+N}{N},\qquad N=n^2,
\tag{6.4}
\]
use \(\binom{m+N}{N}\le[e(1+m/N)]^N\). By the same case split,
\[
m\ge D\log_2\delta
-N\log_2\left(e\left[1+\frac DN\log_2\delta\right]\right).
\tag{6.5}
\]
The second term is \(O(n^2\log\log n)\), and (5.2) gives
\[
\boxed{\liminf_{n\to\infty}
\frac{m(\operatorname{per}_n)}{n^2\log_2n}\ge\frac1{34596}.}
\tag{6.6}
\]
The validity of (6.4) for rational computations must remain a separately proved dependency. Guo instead uses Baur–Strassen plus Strassen's graph-degree bound to obtain \(m\ge(D/3)\log_2\delta\), with asymptotic constant \(1/103788\). No claim about the stronger constant should be made before the new bridge's rational graph treatment is audited.

## 7. The larger printed proposition is separate

Printed Proposition 7.3 of the frozen manuscript (pages 25–26) uses
\[
\nu=\lfloor\kappa^2/100\rfloor
\]
instead of \(D\sim\kappa^2/324\). Its proof invokes a stronger printed critical-codimension estimate. The twelve named formal declarations only give the smaller effective bound and do not supply \(\nu\). Guo explicitly treats the printed proposition as an assumption. This round has read the printed proposition and its dependency chain, but has not independently audited its stronger geometric core; it therefore remains conditional.

If one assumes that larger proposition, the new bridges would replace \(1/34596\) by \(9/96100\) in (6.3) and (6.6), whereas Guo's factor-three criterion gives \(3/96100\). These larger constants should not enter the unconditional/reconstructed main theorem.

## 8. Claim card

- **Assumptions:** frozen external source theorem `exists_effective_critical_bound`, the remaining named source declarations, and the separately proved relevant Round-5 cost bridge.
- **Conclusion:** exact affine smooth homogeneous slice (S), then the displayed \(n^2\log n\) external-input corollaries.
- **Scope:** \(\mathbb C\) for the slice; characteristic-zero circuit fields after a common overfield extension if needed; \(\kappa\ge128\), \(n\ge11\kappa-2q\).
- **Verified here:** exact declaration types/proof terms; relevant rank-transfer and composition mechanism; symbolic constants; finite integer checks; frozen hashes.
- **Not verified here:** Lean executable build, `#print axioms`, line-by-line audit of the full geometric imported proof; larger printed Proposition 7.3.
- **Lower-bound consequence:** a polynomial \(n^2\log n\) lower bound under the stated imported input; no superpolynomial lower bound and no VP/VNP separation.
