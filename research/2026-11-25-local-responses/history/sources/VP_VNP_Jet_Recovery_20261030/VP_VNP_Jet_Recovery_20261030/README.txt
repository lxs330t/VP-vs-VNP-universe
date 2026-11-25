VP/VNP Joint Taylor Recovery Research Report
Date: 2026-10-30

Main source: report.tex

Files:
  report.pdf          19-page typeset report with proofs and references
  report.tex          complete reproducible LaTeX source
  START_HERE_ZH.txt    Chinese research handoff and scope summary
  STATUS.txt          closed results and the remaining separation gap
  checks.py           exact finite consistency checks (standard library only)
  checks_output.txt   output from the checks executed for this report

Run finite checks with:
  python3 checks.py
These checks do not replace the general mathematical proofs.

The report is self-contained. It includes the original local regular cubic
model, finite-algebra and Hermite lifting, joint source constructions,
external substitution and singular-jet recovery, Boolean descent
classification, universal recovery equivalences, and explicit controls.

It does not prove VP=VNP or VP!=VNP, and no novelty priority is claimed.
All local regularity and bounded-degree assumptions are stated.
No theorem prover was run for the new mathematical derivations.

Compile with a standard pdfLaTeX distribution, twice:
  pdflatex -interaction=nonstopmode -halt-on-error report.tex

Standard article/AMS/geometry/hyperref/booktabs/fancyhdr packages are used.
There are no CJK font dependencies.

Bibliographic URLs and research status are included. Later work should
retain the universal-versus-restricted recovery distinction and always
charge the actual finite-algebra dimension.
