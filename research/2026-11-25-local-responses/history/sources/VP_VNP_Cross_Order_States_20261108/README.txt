VP vs VNP: Exact cross-order state structure
Date: 2026-11-08

Main deliverable: VP_VNP_Cross_Order_States_20261108.pdf
Source: report.tex, preamble.tex, sections/*.tex, references.tex
Checks: checks/verify_structures.py and checks/results.json

This package does not claim VP != VNP or an unrestricted superpolynomial lower bound.
It contains complete proofs of: the weighted legal-lift path-cost formula; faithful
centering with two additional labels; exact invariant centered-lift state cost;
shared forward/backward order-defect flow; and calibration counterexamples.

Build using XeLaTeX twice from this directory:
  xelatex -interaction=nonstopmode report.tex
  xelatex -interaction=nonstopmode report.tex

Run finite exact-arithmetic checks:
  python3 checks/verify_structures.py

The checks require SymPy. They are index/formula checks and not proofs of the
general asymptotic claims. Literature is cited by primary-source URL and theorem.
