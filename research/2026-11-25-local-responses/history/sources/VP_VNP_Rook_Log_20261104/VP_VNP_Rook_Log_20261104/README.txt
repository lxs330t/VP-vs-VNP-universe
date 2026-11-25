The logarithmic matching polynomial — research package, 4 November 2026

Start with START_HERE_ZH.txt (Chinese) or the PDF overview (English).
The main mathematical proofs are in the PDF and LaTeX sources.

Files:
  VP_VNP_Rook_Log_Report.pdf    Full report
  report.tex                    Main LaTeX entry point
  report_standalone.tex          Complete expanded LaTeX source
  sections/                     Editable section sources
  checks/                       Exact finite validation scripts and outputs
  SOURCE_READING_LOG.txt         Reading scopes and external theorem inputs
  STATUS.txt                    Proven/restricted/open status
  SHA256SUMS.txt                 Integrity hashes for package files

Build in an ordinary LaTeX installation:
  pdflatex report.tex
  pdflatex report.tex
  pdflatex report.tex

No bibliography processor is needed. All bibliographic entries are embedded.
The standalone source can be compiled in the same way and has no section-file
dependencies. It requires standard LaTeX packages listed in its preamble.

Checks use Python 3. Some apolar/robust checks additionally use SymPy.
Run a script from the package root, for example:
  python3 checks/check_quadrature.py
  python3 checks/check_hom_reduction.py
  python3 checks/check_jucys_completion.py
  python3 checks/check_apolar.py
  python3 checks/check_sparse_apolar.py
  python3 checks/check_robust_rectangles.py

The sparse apolar check regenerates its adjacent JSON certificate and prints a summary.
The exact theorems are not inferred from finite checks. See the proofs.

No downloaded third-party paper PDFs are bundled; primary-source URLs and
reading scopes are provided. No unrestricted superpolynomial state/circuit
lower bound and no VP versus VNP separation are claimed. No claim of
literature priority is made for derivations reconstructed in this report.

