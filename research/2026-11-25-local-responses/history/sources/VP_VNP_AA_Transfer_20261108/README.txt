AA proof transfer to the fixed VP vs VNP compatible-flow problem
Research date: 2026-11-08

Main deliverable: VP_VNP_AA_Transfer_20261108.pdf
The report is in Chinese. Its central objects remain (29) and (30).

Contents
- report.tex, preamble.tex, sections/*.tex, references.tex: complete report source.
- checks/verify_transfer.py: finite exact SymPy checks.
- checks/results.json: actual output of those checks.
- SOURCES.txt: primary literature and pinned AA repository version.

Mathematical scope
The report proves a complex-subspace analogue of the AA agreement-determinant
mechanism and a target-specific cost-two symmetrization obstruction to using
its unrestricted lowest degree as a lower-bound potential. It also records
the full multi-source kernel in a classical PSD source polynomial.
It does not prove VP != VNP or the target numerical lower bound.

Verification
Run: python3 checks/verify_transfer.py
Requires Python 3 and SymPy. No network access is used by this script.
These finite checks do not replace the general proofs in the report.

Compilation
Compile report.tex with XeLaTeX, using Noto Serif CJK SC, Noto Sans CJK SC,
and DejaVu Sans Mono fonts. Run twice or until references stabilize.

Third-party material
The external AA repository is not included in this archive. It was read at
commit 2a6ceaef872ae993708950f951989134084b851a. The authors' Lean verification
records were inspected; this report does not claim an independent kernel replay.
