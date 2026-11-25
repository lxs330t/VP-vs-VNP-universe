# Independent cross-audit from the affine-support branch

Date: 2026-11-25. This audit checked the other Round 8 branches' mathematical interfaces and exact finite controls. It is not a formal proof-assistant certificate.

## Certificate branch

I read `certificate_bounds.md`, `certificate_solver.py` and `certificate_verify.py` in full. The following statements check independently:

- Nonnegative actual Gram norm gives a sound target refutation; the approximate test requires a strict comparison with a certified lower bound on every nonempty target fiber.
- The singular Gram optimization correctly separates a kernel vector nonzero at the target from the range case. The implementation normalizes the resulting coefficient list and returns UNKNOWN when the test fails.
- A punctured-cube support forces every exact output-only vanishing function nonzero at the hole to be a scalar multiple of its point indicator. This has all 2^m real Walsh coefficients, while its factored circuit can be short.
- The Parseval/Cauchy--Schwarz bound is w_min(2^m/K-1) for a K-term polynomial normalized at the hole.
- For Q=(x,1+x dot y), the output law, character formula and exact dictionary optimum agree with direct derivation. The degree-two source identity 1=Q_m+sum y_i Q_i exposes the restricted nature of the output-Walsh obstruction.
- The coupled chain has the claimed one-hole support and minimum nonzero fiber size 2^t. Its output equation span has no nonzero affine consequence, and its common polar radical is zero.
- Constructing the exact minimal energy-support polynomial for every supplied quadratic system is equivalent to P=NP by polynomially many NP energy-attainment queries in one direction and Circuit-SAT in the other. No exact-counting implication is used.

One scope qualification was communicated and accepted: the near-full approximate bound K>=D-1 for the chain is specific to the generic 2^{-N} acceptance threshold. If the stronger certified minimum mass 2^{-2t} is used, the same lower bound forces K>D/2. This is still exponential; the exact zero-norm certificate still needs every character. A statement about the number of sparse coefficients is not an oracle-query or unrestricted decision lower bound.

I independently reran the existing verifier: PASS, with 70 random systems, 120 dictionary minima, 124 punctured correlations, 28 closed-form Gram checks, five source identities, four chain image/minimum-mass checks, 22 chain dictionary bounds and 70 support-polynomial checks. A separate exact test used seed 2026112509 and checked every output target on 30 small random systems: 208 target/dictionary optimizations and both exact and approximate soundness checks passed. The latter was an audit command, not a new committed solver interface.

## Root punctured-support branch

The corrected two-hole fiber count is essential. Intersection dimension one gives one surviving missing point; dimension at least two gives full support. The earlier proposed rule that any nonzero intersection gives full support is false and is explicitly retained as a failed strengthening in `affine_dichotomy.md`.

For a connected intersection graph of rank-two planes, the total-rank criterion checks: rank t+1 gives one recursively located hole, and rank at most t gives full span. Once a merge becomes full, subsequent positive intersections preserve fullness. Linear algebra plus inspection of at most four local decompositions supports the claimed constructive witness lift.

The edge-block graph support formula and Fourier independent-set identity agree with a separate orientation calculation. The special target deg(v)-1 yields the sink-free-orientation count with the prefactor 2^{2|E|-|V|}. More generally, allowed sinks have weight two and forbidden sinks have weight zero. Isolated vertices and tree components satisfy the identities.

## Boundary-width compatibility

For a local period space T_j, quotienting the contribution supports preserves target existence and has an explicit reverse owner-correction lift. At any boundary cut one side contains T_j; if the opposite span is W, the boundary dimension decreases by dim(W intersect T_j). Thus period elimination cannot increase the boundary width. The boundary branch independently checked the same formula and the complete affine-support note/code.

These audits support the restricted algorithms and their exact mathematical boundaries. They do not establish P=NP or P different from NP.
