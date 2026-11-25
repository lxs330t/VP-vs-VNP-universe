# Round 6 claims, attribution, and exact scope

Read [the integrated report](ROUND6_REPORT.md) for proofs and [the audits](INDEPENDENT_AUDIT.md) with [their addendum](AUDIT_ADDENDUM.md) for independent checks. "Project derivation" means derived and checked in this research session; it does not establish global novelty.

| Claim | Status and provenance | Limitation |
|---|---|---|
| Exact one-bit Boolean projection by resultants and coefficient constraints | Established: Greve–Raddum–Fløystad–Ytrehus; reconstructed with witness recovery and exact identities | Degree and equation count may grow under repetition |
| Sharp one-step degree growth from D to 2D−1 | Elementary project derivation; independently checked | Fixed visible coordinates, conjunction of Boolean equations |
| Degree/hidden-bit/branch inequality k ≤ Σ[1+(d−1)2^s] | Project consequence of exact elimination plus a classical singleton/product mechanism; independent audit passed | Total Boolean degree d≥1; no lower bound for unrestricted circuits; no optimality claim for s≥2 |
| Full zero-fiber translation stabilizer from its exact affine hull | Project formulation using classical linear structures; proof and polynomial implementation independently audited | Discovering the exact hull is not free; nonempty set required for completeness |
| Certified outer-hull subgroup | Proven sound incremental version | Can miss semantic periods |
| Exact affine-hull certificates with expanded ideal multipliers | Proven polynomial verification in total explicit length; complete without size bound | Universal polynomial size would imply NP=coNP; no converse for this specific certificate system claimed |
| Common-radical/output-image quotient, count factor, and nonlinear witness lift | Exact quadratic-map linear-algebra mechanism; implemented and independently audited | Only common-radical directions; arbitrary isotropic blocks require an outer consistency search |
| ElimLin and affine-coordinate invariance | Established: Courtois–Sepehrdad–Sušil–Vaudenay; direct proof included | Affine changes alone do not strengthen its terminal consequences |
| Exact scalar quadratic Gauss sums and 2^d equation-space enumeration | Classical quadratic/Fourier identities; implemented and checked | Exponential in residual equation dimension d |
| Alternating ElimLin/radical quotient plus Fourier fallback | Implemented project synthesis with polynomial preprocessing and exact witness lifts | No universal small residual d_* theorem |
| Supplied A(x⊙y)=b orbit quotient and affine scrambling certificate | Explicit tractable-class construction and decision implementation; invariant/orbit proofs checked | No general recognition algorithm; counting retains nonuniform orbit weights |
| Universal polar-rank ≥2m certificate test is coNP-complete on easy surjective maps | Project threshold padding and reduction, independently checked; depends on Vardy minimum-distance theorem | Hardness of a sufficient certificate, not hardness of inverting these maps |
| Boolean matrix completion obstruction for variable derivative blocks | Established hardness (Harvey–Karger–Yekhanin) plus direct circuit/determinant bridge and a Boolean-point counterexample | Generic rank over an extension field does not solve Boolean feasibility |
| Full equality/coNP, projected equality/Π₂P, feasibility-bit equality/coDP, transport soundness/coNP | Explicit standard-style reductions in the audit | Completeness statements do not prove class separations |
| Earlier approximate-log-counting and local-spin/derivative dependencies | Targeted independent recheck found no fatal error under original hypotheses | Not a complete audit of all archived files |

## Claims explicitly not made

- No proof of P=NP, P≠NP, or unrestricted VP≠VNP.
- No assertion that these formulas or algorithms are globally new.
- No universal polynomial bound on nonlinear residual dimension, certificate length, number of normalization domains, or orbit-recognition cost.
- No inference that exact counting becomes polynomial under P=NP.
- No inference that preserving zero sets preserves every finite-temperature partition function.
- No use of finite random checks as a proof of a universal theorem.
- No new Lean formalization or full kernel rebuild.
- No conversion of a bound in one representation language into a bound for all Boolean computations.

## Strong controls retained

1. A punctured cube is easy despite its large required Boolean degree in a conjunction on the original visible variables.
2. A translated singleton can have exponentially many expanded ANF monomials but a linear-size factored circuit.
3. Quadratic graph equations z_i+x_i y_i=0 have no nonzero solution-set period and no affine consequences, yet a quadratic shear removes them.
4. Globally coupled product labels A(x⊙y)=b can have zero common polar radical and large quadratic equation dimension, yet their existential problem is linear on orbit labels.
5. Checking a universal high-rank sufficient condition is coNP-complete even on the preceding easy-to-invert family.
6. A huge explicitly known isotropic inner block can coexist with NP-complete Boolean outer search.

These controls determine what the results actually measure. They are not evidence for a general complexity separation.
