# Round 8 sources and provenance

Date: 2026-11-25. Only primary research or author/institution-hosted primary material is used for external technical claims. Equations proved in the companion notes are project derivations; they do not acquire global novelty merely from being derived independently.

## Project antecedents reviewed

- Round 2: nonnegative Boolean coefficient/SAT interface and the distinction between a small local factor and expensive global readout.
- Rounds 3--4: independent-set partition functions, decision rather than complete witness representation, positivity-to-Boolean projection, and the fixed-temperature decision reformulation with its stated promises.
- Round 5: local high-order masking and dual-code controls; high order alone is not hardness.
- Round 6: Boolean elimination, exact/outer-hull translation symmetries, common-radical quotient, product-orbit decision, and the easy punctured-cube representation control.
- Round 7: user-supplied O--G--f/correlation-order archive, actual Gram geometry, cheap specified quadratic phases, adaptive full-output algebra, energy-Hankel/Euler closure, supplied operators, and the local three-label constant-energy block.

Current reading and extension were targeted to these interfaces; no claim is made to have reread every historical archive file or rebuilt any earlier Lean project.

## External sources

### Fixed-support classification and hardness source

1. Thomas J. Schaefer, **The complexity of satisfiability problems**, STOC 1978, pp. 216--226. DOI: https://doi.org/10.1145/800133.804350 . Primary PDF: https://www.khoury.northeastern.edu/home/lieber/courses/csg260/f06/materials/papers/max-sat/p216-schaefer.pdf . The affine branch read the original relation/three-corner and constants results. The root retrieved primary indexed text and bibliographic metadata; subsequent direct fetches were blocked/rate-limited. The elementary restriction and reduction used here are fully written out. The fixed-support dichotomy is an instance of this established CSP framework.

2. M. R. Garey, D. S. Johnson and L. Stockmeyer, **Some simplified NP-complete graph problems**, Theoretical Computer Science 1(3), 237--267 (1976). DOI: https://doi.org/10.1016/0304-3975(76)90059-1 . Primary PDF inspected by the root and branch: https://www.acs.uwinnipeg.ca/ychen2/journalpapers/Garey-Johnson-2maxsat.pdf . Graph 3-colorability is the external NP-complete source. The historical graph-hardness proof is not reconstructed here.

### Boundary width and order discovery

3. G. David Forney, **Trellis representations of binary linear block codes**, MIT 6.451, Chapter 10. Primary course chapter: https://ocw.mit.edu/courses/6-451-principles-of-digital-communication-ii-spring-2005/1b67ae9f5c124c3bd56c8649afa5af47_chap10.pdf . The boundary branch inspected the past/future state-space discussion. Used as context; the exact recurrence and proof are included independently.

4. Navin Kashyap, **Matroid Pathwidth and Code Trellis Complexity**, arXiv:0705.1384. https://arxiv.org/abs/0705.1384 . Primary abstract/scope inspected by the boundary branch for the established trellis/matroid connection and unrestricted width optimization. No implementation or independent proof of its hardness result is claimed.

5. Jisu Jeong, Eun Jung Kim and Sang-il Oum, **The “art of trellis decoding” is fixed-parameter tractable**, IEEE Transactions on Information Theory 63(11), 7178--7205 (2017). DOI: https://doi.org/10.1109/TIT.2017.2740283 . Primary full text: https://arxiv.org/pdf/1507.02184 . The root and independent audit personally read Theorem 6.3 for subspace arrangements. For a fixed field, `t` subspaces of `F^M` with `d` input spanning vectors in total, it finds a layout of width at most `k` or certifies none in `O(f(k)t^3 + M d^2)` time. This is the explicit external premise of the theoretical FPT corollary. The full proof and algorithm are not reproduced or implemented by this project.

### Sink-free orientations and partition functions

6. Russ Bubley and Martin Dyer, **Graph orientations with no sink and an approximation for a hard case of #SAT**, SODA 1997, pp. 248--257. Primary publisher record: https://dl.acm.org/citation.cfm?id=314161.314263 . Original full text could not be retrieved in this session. Its exact-counting #P-completeness theorem is explicitly attributed and was checked through the primary research papers below, which state it. The root does not claim to have reconstructed the original reduction.

7. Henry Cohn, Robin Pemantle and James Propp, **Generating a random sink-free orientation in quadratic time**, Electronic Journal of Combinatorics 9 (2002), R10. DOI: https://doi.org/10.37236/1627 . Primary PDF inspected by the root: https://arxiv.org/pdf/math/0103189 . The introduction states the Bubley--Dyer exact-counting result; the definition section gives the tree-component existence criterion; Theorem 1.1 gives sink-popping correctness and its expected complexity. Only the stated counting theorem is an external hardness dependency of this round. Sink-popping is not reimplemented.

8. Konrad Anand, Graham Freifeld, Heng Guo, Chunyang Wang and Jiaheng Wang, **Sink-Free Orientations: A Local Sampler with Applications**, APPROX/RANDOM 2025, LIPIcs 353, Article 60. DOI: https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2025.60 . Primary full text inspected: https://drops.dagstuhl.de/storage/00lipics/lipics-vol353-approx-random2025/html/LIPIcs.APPROX-RANDOM.2025.60/LIPIcs.APPROX-RANDOM.2025.60.html . Section 4.2 explicitly gives the negative-activity independence-polynomial identity. The introduction states exact-counting hardness and a deterministic approximation result for minimum degree at least three. Its approximation theorem transfers to the particular quadratic fiber through our exact scaling identity; it is not implemented here, is not asserted to be the latest best runtime, and is not a general SAT algorithm.

The project derives the precise fixed-quadratic-source fiber identity, including its `2^(2E-V)` factor, arbitrary-target positive orientation formula, and original-source witnesses. The independence-polynomial/SFO connection itself is established literature. The inspected hardness statements allow multigraphs and loops. A separate subdivision/interpolation lemma in the main proof note explicitly transfers that premise to simple loopless graphs under polynomial-time Turing reductions; the restricted graph-class step is proved here rather than silently inferred from the cited general statement.

### Certificates and proof systems

9. Stephen A. Cook and Robert A. Reckhow, **The Relative Efficiency of Propositional Proof Systems**, Journal of Symbolic Logic 44 (1979), 36--50. Primary author-hosted text inspected by the certificate branch and root: https://www.cs.utoronto.ca/~sacook/homepage/cook_reckhow.pdf . Used for the distinction between verification, polynomial proof length and proof search. No unrestricted lower bound is imported.

10. Samuel R. Buss, Russell Impagliazzo, Jan Krajicek, Pavel Pudlak, Alexander Razborov and Jiri Sgall, **Proof Complexity in Algebraic Systems and Constant Depth Frege Systems with Modular Counting**, Computational Complexity 6 (1995/1996), 256--298. Primary author page and abstract inspected by the certificate branch: https://mathweb.ucsd.edu/~sbuss/ResearchWeb/nullstellensatz/index.html . Context for the standard Nullstellensatz/polynomial-calculus terminology. No lower-bound theorem from it is a premise here.

The sparse singleton lower bound and quantitative inequality are elementary Fourier inversion, Parseval and Cauchy--Schwarz. The exact quadratic output law and Gram optimum are derived in the note. The polynomial-energy support equivalence is an elementary consequence of NP energy-existence queries, not a claimed novel characterization of P=NP.

## Research method and independent review

The `riemann-proof-universe`, `lift-proof-structure` and `discover-physical-insight` skills were read and applied. Their concrete uses were: choose a minimal coupled lift of the existing local block; test the tempting closure rule with a counterexample; retain the true Gram measure and coefficient costs; identify support versus multiplicity as the relevant physical distinction; and assign independent proof/code reviews.

The root developed the symbolic support/orientation branch. Three parallel branches developed the fixed-support/period results, boundary algorithm, and certificate audit. Each branch reviewed other branches; the root inspected the central formulas, code interfaces and external ordering theorem before integration. The audit records distinguish code reruns from analytical proof checks and later additions. No formal proof assistant was used. Search, derivation, empirical validation and established attribution are distinct forms of evidence throughout the record.
