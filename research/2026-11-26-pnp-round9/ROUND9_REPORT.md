# Rank-deficiency research: first active checkpoint

Date: 2026-11-26. This report records the first substantive checkpoint in a
six-hour research window requested by the user. Actual execution timestamps
are in `EXECUTION_LOG.md`; scheduled continuations are not counted as continuous
reasoning. P versus NP is unresolved in this project.

## 1. Outcome and change of direction

The planned rank-deficiency route has produced a deterministic structural lift:
a critical deficiency-one core admits a polynomially constructed collection of
affine witness sections covering every target except a single computable
candidate. This is an algorithmic construction, including discovery and source
recovery. It does not determine whether the exceptional candidate is reachable.

Two additional mechanisms solve growing classes of exceptional instances:
finite-field complementarity with controlled strong components, and quotienting
by a small center so that many local constraints share the same coordinates.
Both are implemented with exact witnesses. We also established precise
limitations of naive deficiency branching and constructed counterexamples to
several proposed structural shortcuts.

A directly relevant primary preprint changed the novelty assessment during the
round. OpenAI Codex and Yichuan Wang, *Solving affine-clause satisfiability by
maximum rank deficiency*, airaxiv 2611.0031 (2026-11-23), already states the basic
core reduction and a randomized 2^k poly(L) algorithm for general affine clause
width. Its key arguments were independently read and checked; its claimed Lean
formalizations were not available for replay here. The current core reduction
is therefore treated as a reconstruction and implementation of an existing
mechanism. We concentrate on deterministic structural extensions and concrete
obstructions. See `literature_audit.md` for primary links and the audit scope.

## 2. Exact relation to the original NP-complete wiring

The input problem remains

\[
\exists s_j\in\mathbb F_2^2\setminus\{0\}:\quad
\sum_j A_js_j=b.
\]

First solve As=b. If consistent, write s=s0+Kz. Each two-bit block gives an
affine clause (ell_j1(z) OR ell_j2(z)). Let L_j be the span of its linear
parts and define

\[
k=\max_{J\subseteq[t]}\left(|J|-\dim\sum_{j\in J}L_j\right).
\]

Rado's independent-representative theorem supplies a YES witness at k=0.
Matroid intersection finds the canonical smallest maximum-deficiency core.
Every assignment of its effective coordinates has an affine extension that
satisfies every outside clause; satisfying core assignments thus lift to
original witnesses. This is a genuine affine section on all core points,
not an oracle for deciding whether the core is nonempty.

There is also an exact formula in the original coordinates. If R=rank A, then

\[
k=R-t+\max_I\bigl(|I|-\operatorname{rank}A_I\bigr).
\]

For the Round 8 coloring wiring, t=|V|+|E| and R=2|E|, hence
k>=|E|-|V|. The minimum-degree-three hard family has k>=|V|/2. Thus even
a 2^k algorithm does not provide a polynomial bound on the retained NP-complete
controls. This is a quantitative scope calculation, not a complexity lower bound.

## 3. A deterministic all-but-one theorem

For a minimal core at k=1, there are t=r+1 clauses of total normal rank r,
and every proper subfamily J has rank at least |J|. Let

\[
B:\mathbb F_2^r\longrightarrow\mathbb F_2^{2t}
\]

be the stacked normal map. Choose N so that [B N] is invertible. Its t+1
columns parametrize the constant cosets c=Bz0+Nb.

For any nonzero target direction a, [B Na] satisfies the full rank-Hall
condition. Select one original row per clause to obtain an invertible
t-by-t augmented transversal. Its unaugmented matrix W has rank t-1 and a
unique nonzero left relation v. With N_* the selected rows of N, put

\[
g=v^TN_*,\qquad f=1+\sum_i v_i.
\]

The equations making every selected literal true have a unique solution exactly
when gb+f=1. Moreover ga=1. Choosing each next a in the nullspace of previous
g rows produces t+1 independent rows. Solve Gh=f.

Every b distinct from h violates one exclusion equation and is covered by that
row's stored affine witness section. Therefore the complete support is either
the whole target space or the space with h removed. The algorithm deliberately
returns UNKNOWN at h. It never infers nonreachability from failure of its own
sections.

This extends the earlier connected-overlap theorem to arbitrary collective
relations satisfying the critical rank inequalities; no pairwise overlap is
needed. In the original contribution-plane formulation the assumptions are
rank A=t+1 and rank A_I>=|I|+1 for every nonempty I.

The proof and an alternative fingerprint argument are in `deficiency_one.md`.
`candidate_hole.py` implements the construction. Exact checks include every
critical normal arrangement through rank two (2,332 arrangements), 83 further
seeded arrangements, every target in those quotients, and the Fano control.
Every witness and every affine-chart singleton identity was checked against
independent exhaustive enumeration.

For arbitrary maximum-deficiency-one inputs, core preprocessing reduces all
constant dependence to this one critical core. Hence all potentially infeasible
constants lie in one explicitly located affine coset of the core-constant
space. Whether that coset is actually infeasible is the remaining question.

## 4. A precise residual normal form and a deterministic subclass

A target instance of the critical core can be normalized to

\[
\exists w\in\mathbb F_2^t:\quad e^Tw=1,
\qquad w_i(Aw)_i=0\quad\text{for every }i.
\]

The normalization uses an independent transversal of the original augmented
literal equation vectors. Its inverse reconstructs the original source point.
Conversely, arbitrary binary A and nonzero e reduce to affine clauses of maximum
deficiency at most one. This is an exact finite-field complementarity target,
not an assertion that the ordinary real linear-complementarity algorithms apply.

Write K(A) for the complementary vectors. If A is symmetric, let d=diag A
and form its undirected off-diagonal graph. On every connected component C,

\[
\operatorname{span}K(A_C)=\ker(d_C^T).
\]

One inclusion follows by summing the local equations: off-diagonal terms cancel.
The reverse inclusion has actual complementary generators: unlooped singleton
vertices and induced paths with looped endpoints and unlooped interiors.
An odd-e witness exists precisely when some e_C is neither 0 nor d_C.

The paired representation is symmetric exactly when its original augmented
vectors satisfy sum_i(p_i q_i^T+q_i p_i^T)=0, a checkable Lagrangian condition.
It is invariant under swapping the two literals within a pair. This supplies
a concrete symplectic connection, with explicit mathematical content and scope.

The production solver also processes a directed acyclic arrangement of strong
components, carrying bases consisting of actual complementary solutions.
Symmetric strong components are solved exactly. A further constructive
diagonal-perturbation lemma states that for strongly connected A and h!=0,

\[
\operatorname{span}K(A)+\operatorname{span}K(A+\operatorname{diag}h)
=\mathbb F_2^n.
\]

The all-but-one theorem proves this and supplies an odd-functional witness in
at least one member of the pair. This paired oracle is implemented in
`paired_diagonal.py`. It activates even a nonsymmetric strong component when
an actual downstream solution supplies a nonzero external field: at most one
paired query per upper dimension constructs a full upper solution span, with
every stored generator an actual global solution. An isolated general
nonsymmetric component with zero external field remains a separate problem.

## 5. Discoverable quotient centers

For a candidate normal subspace U of dimension h, group clauses whose projected
normal spaces modulo U agree. Each group uses at most two local coordinates.
Let s be the sum of these group dimensions and R the total normal rank.
The joint map consisting of center and local coordinates has h+s output bits
and rank R. Its image is specified by

\[
q=h+s-R
\]

linear relations. For each center value, enumerate at most four labels per
group and run an additive dynamic program on q syndrome bits. Gaussian
elimination lifts accepted labels back to the original variables.

The exact running time is 2^(h+q) poly(L), with discovery charged. The reference
implementation searches U=0 and every line or plane inside an input normal
plane, at most 1+4t candidates. It returns UNKNOWN if a requested state cap is
exceeded. A small center alone is insufficient: the residual relation dimension
q must also be controlled.

This construction contains a common-tip class modeled on binary spikes. After
normalization, arbitrary affine shifts of that family reduce to a four-state
syndrome recurrence at deficiency one. The elementary odd/even spike parity
calculation is classical (Oxley, 1987); the discoverable affine normalization
and its use here are recorded separately from that antecedent.

The same center mechanism solves a family with a unique satisfying assignment
in arbitrarily large dimension. Thus its success is structural, not a claim
that uniform random assignments hit a solution with inverse-polynomial chance.

## 6. Rejected shortcuts and resource bounds

1. Small deficiency does not bound core dimension. Classical implication chains
   and binary-spike controls have k=1 and growing full cores.
2. Setting one nonconstant literal of a canonical-core clause to true and
   deleting only that clause preserves maximum deficiency exactly. More
   generally, imposing h independent affine equations inside the core span
   and deleting q core clauses leaves deficiency at least k+h-q. Progress
   needs additional deleted constraints or a more collective operation.
3. Deficiency one does not force a sparse affine coordinate. A proved random
   construction has every nonzero direction affect a linear fraction of the
   clauses, while the zero assignment is a known witness.
4. The conjecture that every NO core is isotropic or has a direction affecting
   at most two clauses is false. An exact five-clause, rank-four example is
   saved in `critical_geometry_search.json`. The quotient-center solver handles
   it, demonstrating why these mechanisms should be combined.
5. Finite tests of a proposed union of easy classes do not establish universal
   coverage. Later source-backed controls and their precise failures are kept
   in `spike_geometry.md` and the associated verification records.

## 7. The principal-minor lead and its remaining gap

Complementarity has the exact description

\[
K(A)=\bigcup_S\iota_S\ker A[S].
\]

A minimum-support odd-e witness has principal nullity one. Some principal
cofactor is nonsingular, so a principal-pivot transform sends it to a unit
vector at a zero diagonal whose transformed e coordinate is one. This yields
an exact pivot-orbit search formulation with preserved witnesses.

An equivalent obstruction asks whether every zero principal minor of A remains
zero after each rank-one update A+e_i e^T. This is inclusion of principal-minor
nonzero supports. Chatterjee, Ghosh, Gurjar and Raj's STOC 2025 theorem decides
principal-minor equality in deterministic polynomial time, but no valid reduction
from this support-inclusion condition to their input problem has been proved
here. The missing singularity mask is explicit in `principal_kernel.md`.

Indeed, two matrices can have all the same principal minors while their
odd-functional complementary feasibility differs. A target-aware auxiliary
construction would be needed; using A's principal minors alone is insufficient.

## 8. What the remaining work should try

The most focused deterministic target is an isolated nonsymmetric complementary
component, or equivalently the exceptional target of a critical deficiency-one
core. The next iteration should try a valid identity reduction, a complete
effective decomposition, or a stronger constructive closure informed by the
saved controls. It should not repeat the completed k=0/core theorem or treat a
candidate missing point as automatically absent.

Even a complete deterministic k=1 algorithm would be a restricted advance.
The general P-versus-NP task still requires a uniform polynomial bound for
arbitrary coupled inputs, where k can grow linearly. On the negative side,
restricted representation or pivot-family costs still need a separate
universality argument before they could yield an unrestricted lower bound.

Full proofs, code, exact claim statuses, source attribution and verification
records accompany this report. The six-hour continuations should advance
from this checkpoint and preserve all corrections and counterexamples.
