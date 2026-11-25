# Independent review of drafted report.tex

Reviewed the complete 551-line draft, with particular attention to the official OpenAI proof synopsis (§2), the order of parameter choices, and the generalized projected-grid interpolation proof (§7). Compared the synopsis with the official 773-line TeX source already audited.

## Result

No substantive mathematical error was found in the original-proof synopsis, determinant-preserving correction lemmas, parameter order, or generalized projected-grid proof. The report explicitly says it did not rebuild Lean (line 28) and did not prove general equation (22) or VP != VNP (lines 20, 235–237, 504, 518). Scope boundaries are preserved.

## Small corrections / precision issues

1. **Definite formula typo:** line 491 has `R<n^{c(\log k)^2}quad` rather than `R<n^{c(\log k)^2}\quad`. In math mode the present form prints the letters q,u,a,d as factors. Repair the missing backslash.

2. **Specify the coefficient field for the specialization proof as written:** lines 376–385 claim preservation of finitely many nonzero polynomial conditions, then append `z product Delta_i - 1=0` and apply weak Nullstellensatz over Qbar. That proof directly applies when the Delta_i have algebraic coefficients (the intended determinant/rank conditions in circuit parameters have rational coefficients). Add “代数系数” or “有理系数” to the condition. The intended circuit application is valid. The unrestricted formulation may also follow by a separate density argument, but the printed proof does not supply that argument.

3. **Minor domain precision:** specify `m>=2` in the GHZ example (lines 90–103), and specify integers `m>=1, B>=1` in the projected-grid theorem (lines 440–449). The proof already handles B=1. The deletion-projection counterexample at line 481 should take B>=2 so the two distinct grid points exist.

4. **Minor proof-scope clarification:** the original synopsis assumes [Q(sqrt d,sqrt2):Q]=4 (line 151) without mentioning d=2. This is harmless in the stated contradiction sequence q->infinity, because d=2 gives the fixed conductor 8 and is absent eventually. A brief parenthetical would make the synopsis self-contained on this point.

5. **Minor variable scope:** lines 83–85 use lambda(u) after the preceding paragraph allows u to have an illegal component. Introduce that paragraph with “对合法 u” (or use the residual legal vector from lines 77–80). The valid legal-target lifting argument is otherwise exact.

## Specific verification

- The two norm bounds preserve the correct signs, factors of 1/4, and the 3/4 scale ratio.
- H is fixed before gamma, and both are fixed before q->infinity and delta->0. This is the needed order.
- The synopsis correctly allows unbounded/nonintegral correction coefficients while requiring divisibility of the native replacement rows. It does not wrongly impose a height bound on triangular elimination.
- In the generalized interpolation proof, (m+1)P, the m-dimensional supporting face, Carathéodory's m+1 vertices, y-u in mP, the strict nearest-point decrease, and m(B-1) Lagrange degree reserve all match exactly.
- The sparse minor certificate is conditional on nonmembership and is not misrepresented as a lower-bound proof.
- The polynomial determinant multiplicity lemma permits rational-function triangular transformations only when their resulting rows are polynomial with the stated divisibility; this necessary condition is explicit.
- The report correctly distinguishes exact source-budget consequences from low-height, low-numeric-label-degree, and high-order ideal assumptions that have not been established.

No report content was changed during this review.
