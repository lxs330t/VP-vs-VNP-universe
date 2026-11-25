# Round 7 sources, reading scope and provenance

Date: 2026-11-25. This record distinguishes supplied source text, established mathematics, and new project derivations. The archive and third-party paper PDFs are not redistributed in this repository.

## User-supplied research handoff

Filename: `OGf_Research_Handoff_20261016(5).zip`.

SHA256: `2a0eda662259e3f5f16355f6544a82b524b211ff35f11bf2a5380523aaa402cc`.

Archive size: 32,087,655 bytes. ZIP inventory: 157 entries, with 37,047,977 uncompressed bytes. The extraction root is named `OGf_Research_Handoff_20261016`.

The main synthesis read these components:

- `README_FIRST.zh.md`.
- `00_START/STARTER_CONTEXT.zh.md`.
- `01_FRAMEWORK/FORMAL_STANDARD.zh.md`.
- `01_FRAMEWORK/ALGORITHMIC_GUARANTEE_CHECKLIST.zh.md`.
- `01_FRAMEWORK/GENERATORS_AND_SPECIAL_FUNCTIONS.zh.md`.
- `02_CASE_STUDIES/01_GBS_HAHN_EQUAL_SQUEEZING.zh.md`.
- `02_CASE_STUDIES/02_PAULI_WALSH_AND_NOISE.zh.md`.
- `02_CASE_STUDIES/09_R57_WICK_AND_CONDITIONAL_VARIANCE.zh.md`.
- `02_CASE_STUDIES/12_LOW_ORDER_GENERATORS_AND_BQP.zh.md`.
- `02_CASE_STUDIES/14_NOISY_PROPAGATION_AND_STATE_ADAPTED_METRICS.zh.md`.
- `02_CASE_STUDIES/17_QUERY_POLYNOMIALS_AND_FUNCTION_NORMS.zh.md`.
- `07_HISTORY/CORRECTIONS_AND_BOUNDARIES.zh.md`.
- `07_HISTORY/OPEN_PROBLEMS_AND_NEXT_TARGETS.zh.md`.

The independent branches reread the relevant standard, Gram, Walsh, state-adapted and boundary components. The task did not re-audit all 59 papers in the source registry or read every bundled PDF. In particular, no new GBS theorem or solution of the source's R57 all-order spectral-gap problem is claimed.

The useful imported structure is the exact embedding/projector dictionary, the induced Gram metric, generator compatibility, coefficient access, and task-specific error budget. The source itself distinguishes observable order from propagated closure and physical averages from worst-case computation. Those distinctions are retained in the report.

## Primary literature inspected

1. **Monique Laurent and Bernard Mourrain, A Sparse Flat Extension Theorem for Moment Matrices.** [Primary institute PDF](https://ir.cwi.nl/pub/13265/13265B.pdf). The abstract and flat-extension statements were inspected. The paper supplies established finite-moment and sparse-basis context. This round proves the required Boolean closure directly and adds the exact quadratic character-access interface; it does not claim a new general flat-extension theorem.

2. **Bernard Mourrain, Fast algorithm for border bases of Artinian Gorenstein algebras.** [arXiv:1705.01328](https://arxiv.org/abs/1705.01328). Primary metadata and abstract were inspected for the moment-functional/quotient-algebra reconstruction antecedent. No runtime theorem from this paper is required: the report gives a direct polynomial-in-r arithmetic and bit bound.

3. **J. B. Lasserre, M. Laurent and P. Rostalski, Semidefinite Characterization and Computation of Real Radical Ideals.** [arXiv:math/0609528](https://arxiv.org/abs/math/0609528), [journal DOI](https://doi.org/10.1007/s10208-007-9004-y). Primary metadata and abstract were inspected. This is an established source for positive moments and multiplication matrices. The complete specialized Boolean proof is in `INTRINSIC_CORRELATIONS.md`.

4. **J. B. Lasserre, M. Laurent and P. Rostalski, A prolongation-projection algorithm for computing the finite real variety of an ideal.** [CWI primary record](https://ir.cwi.nl/pub/12810/), arXiv:0806.3874. The intrinsic branch inspected the institute record for context on kernels and stopping criteria. No general polynomial-time feasibility claim is imported.

5. **NIST Digital Library of Mathematical Functions, §18.23.3.** [Krawtchouk generating function](https://dlmf.nist.gov/18.23.E3). The displayed identity was checked at p=1/2. The project uses the unnormalized polynomial equal to the DLMF polynomial times binomial(m,j).

6. **Jean B. Lasserre, A disintegration of the Christoffel function.** Comptes Rendus Mathématique 360 (2022), 1071–1079. [Primary PDF](https://www.numdam.org/item/10.5802/crmath.380.pdf), [DOI](https://doi.org/10.5802/crmath.380). The inverse-moment and variational formulae in equations (4)–(5) were inspected. The finite singular-matrix version used in this project is proved directly.

7. **Stefan Kunis, Thomas Peter, Tim Römer and Ulrich von der Ohe, A multivariate generalization of Prony's method.** [arXiv:1506.00450](https://arxiv.org/abs/1506.00450), [author PDF](https://www.mathematik.uni-osnabrueck.de/fileadmin/mathematik/documents/AG_Analysis/kunis/KuPeRoOh15.pdf). Primary abstract and the annihilating-polynomial reconstruction mechanism were inspected. Finite atomic reconstruction is classical; the univariate positivity proof and SAT interface here are self-contained.

8. **Fan Chang and Yijia Fang, VC-Dimension vs Degree: An uncertainty principle for Boolean functions.** [arXiv:2510.13705v3](https://arxiv.org/abs/2510.13705v3), version dated 11 August 2026. [Accessible paper PDF](https://borowiecki.dev/pdf/2510.13705). Corollary 4.3 and the following attribution remark were inspected. The numerical support lower bound for nonzero null designs belongs to the established Frankl–Pach tradition. This paper gives a stronger shattering statement. The project only uses the support bound, with an elementary splitting proof, to obtain degree-at-most-floor(log2 r) interpolation on r Boolean points.

9. **Grant Schoenebeck, Linear Level Lasserre Lower Bounds for Certain k-CSPs.** FOCS 2008; [author's full version](https://schoeneb.people.si.umich.edu/papers/LasserreNew.pdf). The primary abstract and stated hierarchy scope were inspected. It gives linear-level Lasserre obstructions for suitable k-CSPs, including k-XOR and k-SAT for k>=3. These results restrict the stated hierarchy; easy XOR feasibility is the control against a general P-versus-NP inference. The full probabilistic lower-bound proof was not reproduced.

10. **Ryan O'Donnell, Analysis of Boolean Functions.** [Author's edition](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf). The audit branch used the standard Parseval, variance and density conventions. The affine-twirl identities in this round are proved directly by two-transitivity.

11. **H. Buhrman, R. Cleve, R. de Wolf and Ch. Zalka, Bounds for Small-Error and Zero-Error Quantum Algorithms.** [arXiv:cs/9904019](https://arxiv.org/abs/cs/9904019). Contextual primary literature for small-error search and polynomial approximation. Its sharper bounds are not premises of the elementary Chebyshev promise theorem, and optimality is not claimed for that filter.

## Project antecedents

The starting repository checkpoint was commit `ff0f6ed3f25f1a8b72b356469b1617a367c5960a`, the completed Round 6 publication. The remote head is rechecked before the new publication.

- Round 3: the coefficient/partition-function interface and restricted representation bounds.
- Round 4: fixed-temperature thermodynamic decision constructions and normalization obligations.
- Round 5: designated local readout, dual-code/high-order indistinguishability controls and quadratic derivative fibers.
- Round 6: certified quadratic elimination, exact scalar Gauss sums, ElimLin/radical preprocessing and the supplied product-orbit decision control.

The Round 6 backend is reused without changing the historical file. The new block comparison is specifically against its stated affine-consequence/common-radical/Fourier routine. It does not exclude stronger polynomial consequence algorithms or other SAT methods.

## Contribution and verification scope

The integrated contribution is a constructive use of exact quadratic correlations to build actual Gram quotients, recover the zero-energy readout, and extract input witnesses, with full mode and bit costs. The energy-versus-full-algebra example and the explicit leakage/local-to-global operator interface are independently derived and audited project results. Their formulations are not accompanied by a comprehensive global priority claim.

All implemented checks are exact rational finite computations. The supplied archive's literature registry, all historical code, and all external theorem proofs were not rerun. New theorems are supported by the written derivations and independent analytical review; implementation checks have the finite scope recorded in `VERIFICATION.json`.
