# Round 8 independent mathematical and implementation audit

Date: 2026-11-25.

This review was performed by the certificate branch on the boundary, affine-support and punctured-support branches. It also records the independent review of the certificate branch by the affine-support branch. The review combines direct proofs, source inspection, line-by-line implementation reading and exact finite verification. No proof assistant was used. The finite checks validate implementation and examples; the general statements depend on the proofs recorded in the accompanying notes.

## 1. Audit conclusion and scope

The reviewed claims are consistent and the independent executed checks passed. The useful advance is a collection of effective decision-preserving operations on local supports, together with explicit controls showing why several output-expansion methods are insufficient. These operations do not constitute a polynomial-time algorithm for arbitrary quadratic satisfiability, and no unrestricted lower bound is established.

Three distinctions must remain explicit in the combined report:

- An expanded output-Walsh certificate can require exponentially many coefficients on a system with a short source-aware refutation or support-merging proof.
- The local gadget has three possible labels with source multiplicities 2, 2 and 4. Decision depends only on the support; exact source counting depends on these unequal weights.
- Failure of a supported merge, a dictionary certificate or a state-budget check returns UNKNOWN or a preserved residual problem. It is never a proof of UNSAT.

The root implementation was first reviewed and independently rerun before its three-plane extension. The new extension was then read separately and tested on 1,024 exact decomposition lifts. This audit does not imply a line-by-line review of any later combined report or later code changes.

## 2. Boundary elimination

Reviewed files: `boundary_elimination.md`, `boundary_solver.py`, `boundary_examples.py` and the executed `boundary_verify.py` suite.

### 2.1 Mathematical invariant

For contribution supports C_j, choose anchors a_j and set D_j=C_j+a_j, V_j=span(D_j), and b'=b+sum_j a_j. For a chosen order, let U_i be the span of the first i centered supports and W_i the span of the remaining ones. A reachable prefix state s survives only if b'+s belongs to W_i. All surviving states therefore lie in

\[
U_i\cap(b'+W_i),
\]

an empty set or an affine coset of U_i intersect W_i. Thus their number is at most 2^{kappa_i}, where

\[
\kappa_i=\dim U_i+\dim W_i-\dim(U_i+W_i).
\]

This invariant justifies the exact state bound. Keeping weighted transitions preserves the partition sum; keeping a predecessor for a positive state recovers an explicit source witness. Duplicate local contributions must first have their weights aggregated, as the implementation does. No assumption of uniform local labels is made.

The local support extraction routine from the Round 7 actual correlation algebra was also checked: it branches only through nonzero joint-projector prefix vectors and therefore retains at most r prefixes per depth when the algebra dimension is r. It does not enumerate the entire output cube before applying the rank bound.

The implementation correctly raises `BoundaryBudgetExceeded` instead of treating an unfinished search as infeasibility. Its `optimal_order_small` is explicitly an exponential subset dynamic program, not an implementation of a parameterized layout theorem.

### 2.2 External ordering theorem checked at its source

I independently opened the primary paper by Jisu Jeong, Eun Jung Kim and Sang-il Oum, *The “art of trellis decoding” is fixed-parameter tractable*, arXiv:1507.02184v4, and read the statement of Theorem 6.3 on page 5:

https://arxiv.org/pdf/1507.02184

For a fixed finite field, t subspaces of F^M supplied by d spanning vectors in total, and parameter k, it gives an O(f(k)t^3+M d^2) algorithm which finds an order of cut-intersection dimension at most k or confirms that none exists. This is exactly the external theorem needed for the stated theoretical FPT result. The reference code does not implement this construction, and the paper's full proof was not independently reconstructed here.

### 2.3 Executed independent rerun

`python boundary_verify.py` passed:

- 120 random support instances;
- 466 weighted target counts and 211 explicit witnesses;
- 12 exhaustive order comparisons;
- 44 triangle-strip checks;
- 8 path and dense-output-mixing checks;
- 30 local actual-moment cases, yielding 57 support atoms and witnesses;
- the safe state-budget failure case.

The large strip controls have 189 blocks, 558 source bits and 250 equations at length 64, with cut width 4 and at most 3 retained states in the recorded run. The positive instance used 1,110 transitions and the negative instance 1,106. Their large image and energy-support estimates are proved in the branch note; these sizes are not computed by exhaustive enumeration.

## 3. Fixed-support dichotomy and period quotient

Reviewed files: `affine_dichotomy.md`, `affine_dichotomy.py` and the executed `verify_affine_dichotomy.py` suite.

### 3.1 Fixed-support classification

The model is explicit affine wiring of copies of a fixed nonempty support S. If S is affine, substituting affine coordinates gives a linear system. If S is non-affine, fixing an anchor x produces y,z in S for which x+y+z is absent. The affine plane through these three points intersects S in exactly three points. Its membership restrictions and its two affine coordinates are expressible using the allowed affine equations, giving the support F2^2 minus zero.

The graph equations c_u+c_v+e_uv=0 with all three labels nonzero encode graph 3-colorability exactly. Every coloring uniquely determines its edge labels, and the three-corner encoding is injective. This proves the stated classification from graph 3-colorability. The note correctly credits it as an elementary specialization of established CSP theory rather than a new global dichotomy. Arbitrary affine targets are essential for the theorem on general S; if zero belongs to S and only target zero is allowed, the all-zero labeling trivializes that different problem.

The source gadget phi(x,y,z)=(1+xy,1+(x+y)z) realizes the three nonzero labels with multiplicities 2,2,4. Its normalized characters are 1,-1/2,-1/2,0. The factored correlation formula and weighted coloring sum in the note use these values correctly.

### 3.2 Local-period quotient and witness lift

For a contribution support C_j, its translation stabilizer T_j={u:C_j+u=C_j} is a subspace. The explicit algorithm searches all candidate periods among C_j+c for a fixed c in C_j, which contains every actual period. Therefore no semantic oracle is hidden in period discovery.

If a projected solution modulo T_j is lifted arbitrarily, its discrepancy from the original target lies in T_j. Correcting the owner block j by this discrepancy preserves its membership and fixes the total sum. The code records enough information to repeat this correction in reverse through all quotients and singleton removals.

Each quotient lowers ambient dimension and each singleton removal lowers block count, while support tables never grow. The operation is polynomial in the explicit input. It preserves decision and a witness; arbitrary nonuniform counts need additional information.

For every cut, the quotient period lies in the span on the side containing its owner. The formula

\[
\kappa'=\kappa-\dim(W\cap T_j)\le\kappa
\]

with W the opposite span proves that the preprocessing cannot increase the boundary width of the inherited order. The implementation and tests agree with this argument.

### 3.3 Executed independent rerun

`python verify_affine_dichotomy.py` passed:

- all 274 nonempty supports in dimensions 0 through 3, with 66 affine supports and 208 three-corner restrictions;
- 160 period-quotient instances and 247 residual witness lifts;
- 244 cut-width nonincrease checks;
- 40 entirely affine families and the two-step period cascade;
- all 76 simple graphs through four vertices, with 1,777 coloring lifts;
- 3 fully enumerated source histograms and 84 factored correlation checks.

## 4. Symbolic affine and punctured-support merging

Reviewed implementation: `punctured_support_solver.py`, including its later three-plane extension. The original `verify_punctured_support.py` suite was rerun independently before that extension.

### 4.1 Binary merge law and recursive lifting

Let P,Q be affine carriers with direction intersection T. Every target in P+Q has exactly |T| decompositions. Deleting one point from each carrier forbids at most two of them. This gives the verified rules:

- Two full affine carriers sum to their affine span.
- A singleton translates the other support and its possible hole.
- A full carrier and a punctured carrier have full sum if the direction intersection is nonzero.
- Two punctured carriers have full sum if dim T is at least 2.
- If T={0,w}, their sum has the unique hole p+q+w, where p,q are the two original holes.

For zero intersection and two genuine punctured carriers, the missing set generally consists of slices, so the one-hole representation is not closed. Returning no supported merge in that case is correct.

The code's carrier decomposition, affine-hole canonicalization, intersection calculation and backtracking were read directly. Trying shifts 0,w_1,w_2,w_1+w_2 is sufficient: at most two choices can hit the two forbidden points. On a one-dimensional intersection, the two possible shifts suffice whenever the target is in the certified support. Leaf labels are then lifted through explicit constant-size preimages of phi and the final original equation is checked.

### 4.2 Connected arrangements of rank-two planes

Suppose the graph of pairwise nonzero intersections among t planes is connected. In a connected insertion order, every new plane meets the previous span in dimension d_j equal to 1 or 2. If R is total rank, then

\[
R=t+1-\#\{j:d_j=2\}.
\]

If R=t+1, every insertion transfers a single hole. If R<=t, the first two-dimensional overlap fills all holes; further positive overlaps preserve a full carrier. The binary merge rules therefore give the claimed sharp support classification and a polynomial witness construction.

This sufficient condition is preserved by invertible output mixing. A disconnected pairwise-overlap graph does not imply that the spans of its components are independent, so no such inference is used. The greedy implementation remains sound when its supported sequence stops, and reports UNKNOWN.

### 4.3 A three-plane rule genuinely beyond binary merging

Let V_1,V_2,V_3 be pairwise transverse two-dimensional subspaces whose total span W has dimension 4. Then W=V_1 direct-sum V_2, and both coordinate projections of V_3 onto these two planes are isomorphisms. For b=u+v, select a nonzero c in V_3. Of its three possible values, at most one makes u+pi_1(c)=0 and at most one makes v+pi_2(c)=0. At least one choice survives. Therefore

\[
(V_1\setminus\{0\})+(V_2\setminus\{0\})+(V_3\setminus\{0\})=W.
\]

Translating the three holes proves the affine version implemented by `merge_three`. Its dimension and pairwise-intersection guards match these hypotheses. The third-child lift enumerates the three permitted points, solves the unique decomposition into the first two carriers, and checks their holes. The coefficient mask for the first carrier is valid because its dimension is explicitly guarded to be two.

After reading the extension, I ran an independent targeted check with nonzero affine offsets, all 64 choices of the three holes, and all 16 targets. Exhaustive sums of the 27 permitted local triples always filled the 16-point carrier, and all 1,024 backtracking lifts were valid. The complete earlier suite was not unnecessarily repeated after this isolated extension.

### 4.4 Executed independent original-suite rerun

`python verify_punctured_support.py` passed:

- 287 supported random affine/punctured merges;
- 2,113 recursive decompositions;
- 90 connected plane arrangements;
- all 76 simple graphs through four vertices;
- 1,099 exact graph fibers compared with both partition identities;
- exhaustive minimum-width calculations for K3 and K4;
- positive and negative targets on the 80-vertex path;
- 8 source witnesses on the 80-cycle and 8 on K20;
- the unsupported-coupling UNKNOWN case.

The later author-run suite additionally tests invertible changes of coordinates for the three-plane extension. Its results are separate from the 1,024 independent lifts recorded above.

## 5. Graph partition identities and high-width easy controls

The easy graph family uses one phi block per edge, with its two outputs added to the endpoint syndrome coordinates. It differs from the hard coloring family, which uses blocks on both vertices and edges and equations on edges.

For a loopless graph G and output frequency indexed by I subset V, the local character table makes the correlation zero unless I is independent. On an independent set it equals (-1/2) raised to sum_{v in I} deg(v). Fourier inversion gives exactly

\[
\#Q_G^{-1}(b)=2^{3|E|-|V|}
\sum_{I\text{ independent}}\prod_{v\in I}
(-1)^{b_v+\deg v}2^{-\deg v}.
\]

Under independent uniform edge orientations, the probability that all vertices in I are sinks is 2^{-sum_{v in I}deg(v)} for independent I and zero otherwise. Expanding the product of sink indicators proves

\[
\#Q_G^{-1}(b)=2^{2|E|-|V|}
\sum_{\omega\text{ orientation}}
\prod_{v\text{ sink in }\omega}
\left(1+(-1)^{b_v+\deg v}\right).
\]

Both normalizations were independently derived before the finite checks. Isolated vertices are allowed; a negative exponent in the common prefactor is not an error because the remaining sum compensates it.

For h_v=deg(v)-1 modulo two, the last sum counts sink-free orientations. A tree can orient every edge toward any specified allowed sink, so its sole forbidden target is h. A connected cyclic graph admits a sink-free orientation: orient a cycle cyclically and the attached trees toward it, then orient other edges arbitrarily. Hence it reaches every target. The same support statements follow independently from the subspace merge law.

For the easy edge-block family on K_n, n>=3, the minimum boundary width is n-1. At the cut immediately before the first vertex v becomes finished, let vw be its final edge. Each u other than v,w already has the processed edge vu and has some unprocessed edge because no vertex has finished yet. Vertex v also has edges on both sides. Thus at least n-1 vertices belong to the boundary. A vertex-star elimination order achieves the matching upper bound. The n=2 width is zero and is excluded from this formula. This yields a family handled by the support merger despite unbounded optimal boundary width.

The primary 2025 paper *Sink-Free Orientations: A Local Sampler with Applications* explicitly recalls the earlier exact-counting hardness and cites Bubley--Dyer 1997:

https://drops.dagstuhl.de/storage/00lipics/lipics-vol353-approx-random2025/html/LIPIcs.APPROX-RANDOM.2025.60/LIPIcs.APPROX-RANDOM.2025.60.html

The original 1997 exact-counting hardness proof was not reconstructed in this audit. None of the new support identities or decision algorithms relies on that counting hardness theorem.

## 6. The transverse residual class is still NP-complete

The graph-coloring wiring has a useful precise residual restriction. In the two-coordinate syndrome slot of each edge, an edge block occupies only that slot. A nonzero vector from a vertex block occupies the same nonzero two-bit color in every incident edge slot. In a simple graph of minimum degree at least two, each vertex plane therefore has zero intersection with every other individual block plane. The edge planes are mutually disjoint as well. All contributions have rank two and support equal to a plane minus zero, with no nonzero translation periods.

Graph 3-colorability remains NP-complete on the class obtained by repeatedly deleting vertices of degree at most two and retaining the nonempty core. Each deletion preserves colorability, since a coloring of the remainder extends back greedily using three colors. The nonempty core has minimum degree at least three. If the core is empty, the original graph is colorable and a fixed positive minimum-degree-three graph, such as K3,3, supplies a valid reduction output. Thus the pairwise-transverse rank-two contribution class is NP-complete.

This is a statement about the complexity of a class. It does not declare every transverse instance hard. Section 4.3 gives an explicitly easy transverse three-plane instance that the added rule now handles.

The later fixed-k refinement in Sections 3.3--3.4 of `affine_dichotomy.md` was also independently audited. Replace each nonisolated graph vertex by k independent clones, with complete bipartite connections between neighboring groups. The resulting minimum degree is at least k, and colorability is preserved in both directions, even if a clone group happens to use more than one color. If a nontrivial relation uses r nonzero vertex-block coefficients and f nonzero edge-block coefficients with r+f<=k, a selected vertex has at least k-r+1 neighbors outside the selected vertices. Their incident edge slots require distinct nonzero edge coefficients, giving f>=k-r+1, a contradiction. Thus every subfamily of at most k original planes is in direct sum while the global decision class remains NP-complete.

Such a subfamily of j planes has a product support of size 3^j and full affine hull of dimension 2j. Its translation stabilizer is zero, and for j>=2 it is neither a full affine carrier nor a one-hole carrier. This rules out those specific initial small-group simplifications. It does not apply to arbitrary adaptive aggregates or to all algorithms of bounded local arity. The added `three_color_core`, `extend_core_coloring` and `clone_graph` functions were read and agree with these reductions. The branch author's targeted extension suite reports 93 core-equivalence cases, 9,807 pairwise-intersection checks, 22,066 direct-sum checks and 162 clone-color projections; these new tests were not independently rerun here.

## 7. Certificate branch cross-audit and qualifications

The certificate branch proves its own statements in `certificate_bounds.md` and implements exact verification and optimization in `certificate_solver.py`. The affine-support branch independently read the full note and code and confirmed the formulas and implementation. It identified one useful scope qualification, now added explicitly: the near-full dictionary bound for the coupled chain uses the generic fiber threshold 2^-N. If the stronger minimum mass 2^-2t has already been certified, a sound test may use that larger threshold; the Parseval bound then forces K>D/2 rather than K>=D-1. Both bounds are exponential, but they describe different acceptance rules.

The certificate branch's own exact suite passed 70 random systems, 120 dictionary optima, 124 punctured correlations, 28 closed-form Gram optima, 5 source identities, 4 coupled-chain image/fiber checks, 22 sparse lower-bound checks and 70 energy-support polynomials. The affine-support branch independently reran this complete suite with the same passing results. It additionally checked 208 target/dictionary optima across 30 random systems, covering every target in each system with seed 2026112509: target normalization, direct norm, the target-fiber lower bound, and exact/approximate certificate soundness all passed. That independently executed command is recorded in `affine_cross_audit.md`.

The punctured-cube singleton Fourier identity is elementary and already related to Round 6's representation controls. The new transfer concerns an actual quadratic pushforward, exact target-Gram costs, source-aware coupling and decision thresholds. It must not be presented as a new general punctured-cube theorem or as an information-theoretic oracle lower bound.

The minimum attained-energy polynomial has polynomial output length and is computable for all quadratic systems in deterministic polynomial time if and only if P=NP. The reverse direction asks whether each energy is attained, which is an NP question; it does not count the energy's multiplicity. Exact counting does not follow from this equivalence. Minimality is indispensable because the universal polynomial with every possible energy as a root is short but does not decide satisfiability.

## 8. Remaining mathematical gap

The new compressors are effective on specified representations and preserve explicit witnesses. The hard coloring construction survives elementary affine and local-period reductions; the transverse motif shows that this remaining description can still contain further easy structure. A general next step needs either additional sound composition rules with controlled discovery cost, or a lower bound for a precisely stated stronger model. The present work neither supplies a complete compressor for arbitrary coupling nor rules out one. That is the exact unresolved connection to P versus NP.

## 9. Final integrated-report review

The certificate auditor subsequently read the packaged `ROUND8_REPORT.md`, `CLAIMS.md` and `SOURCES_AND_PROVENANCE.md` against the already reviewed proofs. Two edge-case wording corrections were made: the edge-plane rank statement now explicitly requires a connected tree with at least one edge, and the three-plane affine claim now says that the supports fill their affine sum carrier, which may be translated from its direction space. The isolated-vertex support formula and the affine merger implementation were already correct. The canonical DOI for the 2025 orientation paper was also corrected.

This pass identified and repaired an additional graph-class dependency in the counting claim. The inspected primary papers state the imported SFO hardness result while allowing multigraphs and self-loops; that premise alone did not explicitly expose the restriction to the simple loopless graphs of this project's source family. The new subsection in `PUNCTURED_SUPPORT_AND_ORIENTATIONS.md` proves a polynomial-time Turing bridge by replacing edges with internally disjoint length-L paths and interpolating the resulting polynomial P(L-1). Its constant term is 2^ell times the original SFO count under the one-orientation-per-loop convention. The root independently read and approved the complete path-state proof, simple-graph construction, loop factor, interpolation nodes and bit bounds. The primary general-graph hardness theorem remains an imported result; this simple-graph bridge is proved explicitly here.

The added independent standalone verifier passed 8 exhaustive local path tables, 13 multigraph cases, 39 exhaustive subdivided simple-graph orientation counts and 13 exact rational constant-term interpolations. It imports no support-solver routines and writes `sfo_subdivision_results.json`. It is an auxiliary check alongside the four main suites, rather than a repeated run of those suites.

After these corrections, the integrated thresholds, graph-count normalizations, fixed-k original-plane restriction, external FPT status and supplied-decomposition assumption agree with the detailed proofs. The generic and improved fiber thresholds remain explicitly distinguished. The minimum-energy invariant is support-only, and no counting consequence from P=NP or universal Boolean lower bound is inferred. No further consistency or scope issue was found in this final review.
