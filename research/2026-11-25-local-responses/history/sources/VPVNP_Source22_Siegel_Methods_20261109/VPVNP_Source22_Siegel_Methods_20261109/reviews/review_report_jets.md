# Independent review: jets, theorem scope, final parameters

Reviewer: `/root/siegel_formal_followups`.
File reviewed: `deliverable/report.tex`, as read on 2026-11-09.
Scope requested: Green ordinary jets versus Taylor scaling, rectangular Gram caveat, official theorem / Banks constants / Lean scope, and final parameter statement. No edits made to the draft; no new research.

## Concrete corrections required

### 1. Integrality hypothesis missing from the ordinary-derivative lemma

The lemma headed “整段普通导数保持整除阶” specifies `psi,f in O[z,w]` and that a point P has every ordinary derivative of psi in pO. It does not specify that P belongs to O².

The claim is false with this omission. Let O=Z, let p be prime, psi=p be constant, f=z, and P=(1/p,0). Then all derivatives of psi at P lie in pZ (the zero-th derivative is p, all higher derivatives are zero), but for h=1,j=0,

    (psi f)(P)=1 not in pZ.

Fix: state `P in O²`. The proof then works exactly as written because all derivatives of f at P are in O. This hypothesis holds for the intended Green sampling points.

### 2. Missing TeX backslash in the final boxed implication

In `eq:remaining`, the source contains

    R<n^{c(\log k)^2}quad\Longrightarrow\quad

Replace the literal `quad` after the exponent by `\quad`.

## Reviewed portions with no further concrete error found

- The ordinary versus Taylor/Hasse counterexample is correct: order p gives 1 for z^p-w, and order ph gives 1 for its h-th power.
- The determinant scaling of a fixed square jet submatrix is correct; the factor is the product of the factorials of the selected column orders.
- The rectangular-Gram warning is correct: one generally cannot extract that same global product from the rectangular Gram determinant, and the selected minors in Cauchy–Binet must be handled individually.
- The formalized statement is accurately limited to a uniform logarithmic gap for primitive nonprincipal real characters and real zeros in (0,1), rather than absence of every real zero.
- The prose distinguishes the challenge placeholders from the actual proof modules and does not claim a local Lean rebuild.
- Banks's 0.003 constant is accurately stated for large conductors, with the extra finite-conductor computation acknowledged for the same constant at all q>=3.
- Given the inherited compilation inequalities, g(k)=c(log k)^2 with k=Theta(log n) indeed implies s>=n^{Omega(log log n)}. The report does not claim that it has established the all-source premise.
