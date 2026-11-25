# Joint Taylor constraints for the VP versus VNP program

Research report dated 30 October 2026. The complete English mathematical report is **report.pdf**, with editable source in **report.tex**. **START_HERE_ZH.txt** gives the Chinese reading guide, and **SOURCE_READING_LOG.txt** records the literature-reading scope.

## Main results

1. **A joint structural inequality.** For a degree-\(R\) origin-preserving linear deformation, every Taylor node and order shares a quadratic generator space:
   \[
   \rho_2(\text{response family})\le (2R+1)\nu(p).
   \]
   The same statistic always satisfies \(\rho_2\le\binom{N+1}{2}\), so this inequality alone cannot certify a superpolynomial lower bound.

2. **Exact quartic calibration.** If \(p=a_{\le3}+f_4\), then \(\nu(p)\) equals the minimum symmetric rank in the Gram fiber of \(f_4\). A one-auxiliary square of a nondegenerate quadric can nevertheless have a full-rank middle catalecticant.

3. **A simultaneous VP completion.** For polynomially many fixed bounded-dimensional row-image spaces and fixed Taylor length, one VP polynomial reproduces permanent's jets along every permitted row curve. This includes noncommuting projection degenerations and arbitrary higher curve coefficients.

4. **A stronger rank-one completion.** One sparse, nonnegatively weighted sum of permutation monomials matches every derivative below a fixed order on the entire rank-at-most-one variety. It consequently matches all short matrix-curve jets through that variety. The report gives the support construction, actual circuit costs, and an explicit cyclic example.

5. **An exact high-window boundary.** Within doubly set-multilinear outputs, matching all derivatives through order \(n-2\) gives exactly \(\operatorname{per}_n+c\det_n\); matching through order \(n-1\) gives permanent itself. The intermediate completion cost is a precise research interface, not a proved lower-bound invariant.

6. **Model and resource controls.** The report includes row-collision endpoint recovery, the one-auxiliary classification, exponential-rank and syzygy counterexamples, and an ODE recovery theorem charging both equation coefficients and resonant polynomial seeds. Fermat polynomials prevent a direct transfer of the recent determinantal geometric lower bound to general cubic auxiliary complexity.

## Scope

The report proves neither VP ≠ VNP nor VP = VNP. It gives no superpolynomial lower bound for general permanent circuits or for their regular cubic auxiliary realizations. The elementary reconstructions carry no claim of literature priority.

Arithmetic costs are nonuniform, with field constants at unit cost. The sparse weighted-permutation support exists by a finite rational linear-algebra argument; a polynomial-time support-finding algorithm is not claimed. The high-window classification explicitly requires doubly set-multilinear **outputs**. The rank-two support lower bound applies to sparse permutation-monomial sums, not to general VP circuits.

## Files and verification

- **report.pdf** and **report.tex**: complete proofs and bibliography.
- **checks_output.txt**: actual exact-arithmetic verification output.
- **STATUS.txt**: result status, limitations, and verification record.
- **checks.py**: exact finite-case checks maintained by the integration pass.
- **START_HERE_ZH.txt**: Chinese entry point.
- **SOURCE_READING_LOG.txt**: primary-source reading scope.

The mathematical proofs are the basis of the conclusions. Finite checks are supplementary and do not replace the quantified arguments.

## Rebuild

Run `python3 checks.py` for exact finite checks. Run `pdflatex -interaction=nonstopmode -halt-on-error report.tex` twice to rebuild the PDF and its cross-references. The supplied PDF has 28 pages.
