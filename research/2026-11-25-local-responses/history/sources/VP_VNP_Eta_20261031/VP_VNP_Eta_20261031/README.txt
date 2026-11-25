VP/VNP research handoff: completion costs eta(n,k)
Date: 2026-10-31 (Asia/Shanghai)

START WITH
  START_HERE_ZH.txt  - Chinese handoff and the precise conclusions.
  report.pdf        - Complete proof report, with all model assumptions.

MAIN CONCLUSION
  There exists f(k) and a constant C independent of k such that
      eta(n,k) <= f(k) n^C for every n,k
  if and only if VFPT = VW[1], in the characteristic-zero, nonuniform
  arithmetic model of Blaser and Engels.

  The report proves both directions. It does not prove either side of this
  equivalence, an unconditional superpolynomial lower bound in the
  logarithmic window, or VP != VNP.

MATHEMATICAL CONTENT
  - Exact forced bipartite-matching Taylor responses.
  - nu(R_{n,h}) <= (h+1) eta(n,k), h <= k, with a regular cubic proof.
  - One highest matching response generates the entire lower prefix.
  - Homogeneous affine specialization preserves nu over C.
  - nu(per_k) <= eta(n,k) and recovery of per_n with 2^(n-k-1) copies.
  - An explicit signed spectral completion with O(k^3) moved support.
  - Exact cycle-type-to-clique reduction and polynomial division removal.
  - Exact Fourier kernel, response spectrum, and sparse-design bounds.
  - Sharp higher-rank response propagation, calibrated by determinants.
  - The exact scope of diagonal-query optimality and a determinant-twist test.

FILES
  report.tex                 Main LaTeX source.
  sections/*.tex             Complete included sections and bibliography.
  report_standalone.tex      Flattened, single-file LaTeX version.
  report.pdf                 Rendered and visually checked proof report.
  START_HERE_ZH.txt          Chinese continuity and conclusions.
  SOURCE_READING_LOG.txt     Primary sources and exact reading scope.
  STATUS.txt                Proved statements, limitations, verification.
  checks.py                 Main exact finite checks, standard library only.
  checks_spectral_classes.py Independent cut/join versus group-algebra check.
  checks_output.txt          Actual successful output of both scripts.
  SHA256SUMS.json            Hashes of the packaged deliverables.

REPRODUCE
  Python 3.10 or newer, no third-party packages:
      python3 checks.py
      python3 checks_spectral_classes.py

  LaTeX: run pdflatex on report.tex at least twice, until references settle.
  The source uses standard TeX Live packages and has no external bibliography
  database, external images, or network dependency. In Overleaf, upload the
  whole package and choose report.tex as the main document. Alternatively,
  upload only report_standalone.tex and compile that file.

SCOPE
  Field constants have unit cost. Coefficient bit complexity and uniform
  construction are separate questions. Signed weights are allowed in eta.
  The matching polynomial sums over all selected rows and columns; it is
  not the fixed-row rectangular permanent. An existential slowly growing
  window in the nonuniform classification need not be computable.

  The exact parameterized matching hardness theorem is a literature input.
  The report supplies full derivations of the response reductions,
  spectral construction, conditional converse and quantitative consequences.
  No publication-priority claim is made for independently reconstructed
  consequences or standard spectral/polarization techniques.

CONTINUITY
  This is a self-contained continuation of the 2026-10-30 joint-structure
  report. It recalls the relevant cubic model and previous endpoint facts.
  The earlier report is not required to read or compile this package.
  Source research papers are linked, not redistributed.
