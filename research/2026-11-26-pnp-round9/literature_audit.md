# Independent literature and proof audit

Date: 2026-11-26. This note separates retrieved primary results, independently
checked arguments, and remaining research questions. It does not claim a
solution of P versus NP or a comprehensive global priority search.

## 1. A directly relevant preprint changes the novelty assessment

OpenAI Codex and Yichuan Wang, *Solving affine-clause satisfiability by
maximum rank deficiency*, dated November 23, 2026, airaxiv 2611.0031 v1.

Primary PDF:
https://airaxiv.com/papers/pdf/2611.0031/?t=1795383815&v=1

Entry:
https://airaxiv.com/papers/view/2611.0031/?next=/papers/

The four-page paper claims randomized 2^k poly(L) time and polynomial space
for arbitrary-width affine clauses, where k is exactly our maximum rank
deficiency. Returned witnesses are checked; failure is not an UNSAT
certificate. Its Lemma 2 already gives the matched full-rank core and
extension theorem. Consequently neither that core nor the parameter should
be presented as new here.

Independent reading found the mathematical steps coherent: same-clause
weight specializations preserve the witness criterion; square-zero
translation permits the regular-pivot identity; subset specialization is
performed before reduction modulo squares; singular numerical weights are
handled by interpolation. These checks are not an endorsement of its AI
review. No linked formalization was available for kernel replay, so its
Lean claims remain author-reported. No deterministic general deficiency-one
algorithm is asserted by this source.

### Retrieval record

Direct opening of the short view URL initially failed. Opening the indexed
URL with `?next=/papers/`, then following its PDF link, succeeded. An actual
HTTP download also returned status 200, MIME application/pdf, 334863 bytes,
and a valid PDF signature. The SHA256 was

`1b5f89a379d1303bb46fa92e2eee0c7daa356c9936867b10f95e6df1758559e3`.

The PDF and extracted text were cached outside the repository under
`/workspace/scratch/b7c2d683a170/round9_sources/` for independent reading.
They are not part of the published research package.

## 2. The established ordinary-CNF antecedents

Oliver Kullmann, *An application of matroid theory to the SAT problem*,
ECCC TR00-018 (2000):
https://eccc.weizmann.ac.il/eccc-reports/2000/TR00-018/index.html

This develops bounded maximum deficiency for ordinary CNF through matching,
matroids, autarkies and resolution, with polynomial algorithms for every
fixed deficiency bound. Ordinary variable support is the relevant rank
there. Replacing it by the rank of arbitrary parity forms requires an
additional argument; the ordinary theorem cannot simply be quoted as an
affine-clause algorithm.

Stefan Szeider, *Minimal unsatisfiable formulas with bounded clause-variable
difference are fixed-parameter tractable*, JCSS 69 (2004), 656-674:
https://doi.org/10.1016/j.jcss.2004.04.009
https://eccc.weizmann.ac.il/report/2003/002/

The SAT consequence has O(2^k n^3) time for ordinary CNF maximum deficiency
k; minimal-unsatisfiability recognition has a separate O(2^k n^4) bound.
Those are different tasks. Its deterministic certificate guarantees do
not automatically transfer to the newer randomized affine-clause method.

## 3. The subspace-CNF and affine-cover antecedents

Vikraman Arvind and Venkatesan Guruswami, *CNF Satisfiability in a Subspace
and Related Problems*, IPEC 2021:
https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.IPEC.2021.5
https://eccc.weizmann.ac.il/report/2021/112/download/

This establishes the subspace-CNF / affine-product / subspace-avoidance
equivalences, NP-hardness already at clause width two, and exact exponential
algorithms. Its dimension-based bounds differ from maximum rank deficiency.

A. E. Brouwer, *An inequality in binary vector spaces*, Discrete Math.
59 (1986), 315-317:
https://ir.cwi.nl/pub/2507/2507D.pdf

The primary PDF proves that an irredundant cover of a binary space by k
affine subspaces has total normal rank at most k-1. Thus an irredundant
UNSAT affine-clause family has positive rank deficiency. Some publisher
and institutional metadata invert the inequality in their abstracts
(displaying n>k); the primary PDF has the correct n<k statement.

The paper's bound alone is not an effective classification of every
equality-case affine codimension-two cover. No complete classification
usable for all current deficiency-one instances was established in this
search. Absence from these searches is not a proof that no such theorem
exists.

## 4. Classical binary spikes supply growing exact controls

The doubled-normal family in `spike_geometry.md` uses the classical binary
spike Z_r. Its critical exponent is three for odd r and two for even r.
The odd/even distinction is covered by Section 4, Theorem 4.2 of:

James G. Oxley, *The binary matroids with no 4-wheel minor*, Trans. Amer.
Math. Soc. 301(1) (1987), 63-75.
https://www.math.lsu.edu/~oxley/bin_no_4_wheel.pdf
https://repository.lsu.edu/mathematics_pubs/1286/
https://doi.org/10.1090/S0002-9947-1987-0879563-6

The elementary parity calculation in our note is therefore a reconstruction,
not a new critical-exponent theorem. What the calculation contributes to
this project is an explicit family whose affine-clause maximum deficiency
is exactly one, whose unique core has unbounded rank, and whose exact
decision remains cheap. Every single-clause deletion has a direct witness.

The standard spike representation is also discussed in:
V. Ghorbani, G. Azadi and H. Azanchiler, *On the structure of spikes*:
https://arxiv.org/abs/1810.08416

For the critical-number interpretation through simultaneous linear
functionals, see Geelen and Nelson:
https://www.math.uwaterloo.ca/~apnelson/oddcycles.pdf

The recognized arbitrary-affine common-tip class in `spike_geometry.md`
is broader than the homogeneous parity example. The stronger quotient-center
algorithm groups equal projected normal spaces, and uses Gaussian elimination
and bounded-syndrome DP without a matching dependency. Global novelty has
not been established for these explicitly derived algorithms.

## 5. Matroid parity is a real tool, but no reduction has been proved

Satoru Iwata and Yusuke Kobayashi, *A Weighted Linear Matroid Parity
Algorithm*, SIAM J. Comput.:
https://epubs.siam.org/doi/10.1137/17M1141709

This provides a deterministic polynomial-time algorithm for weighted
linearly represented matroid parity. A resemblance to parity formulas or
to a determinant witness is insufficient to invoke it. We did not produce
a valid reduction from arbitrary deficiency-one affine-clause SAT to that
problem. In particular, simultaneously requiring a colorful basis and an
affine consistency condition introduces an additional constraint that must
be represented, not assumed free.

## 6. Audit conclusions for the next lift

* The maximum-deficient core extension is sound, constructive, and already
  present in the directly relevant November 2026 preprint.
* General randomized FPT should be treated with that attribution and with
  independent checking of the evaluator, witness recovery and bit costs.
* An unbounded core at deficiency one is not evidence of inherent hardness:
  the odd/even spike controls have short decisions and refutations.
* The quotient-center recognizer gives deterministic growing families,
  including arbitrary affine common-tip shifts and exponentially sparse
  unique-solution controls. Its proved cost is 2^(h+q) poly(L), with
  q=h+s-R. The small-center structural promise is checked, not universal.
* General deterministic deficiency-one SAT remains unclosed in this project.
  Any future universal claim needs an effective decomposition or a new
  deterministic witness-polynomial procedure.
* The rank-duality identity quantitatively keeps the Round 8 coloring hard
  family outside a bounded-deficiency guarantee: its deficiency grows at
  least linearly with the number of vertices after the minimum-degree
  reduction.

## 7. Isotropic matroids do not include arbitrary paired representations

Robert Brijder and Lorenzo Traldi, *Isotropic matroids I: Multimatroids and
neighborhoods*, Electronic Journal of Combinatorics 23(4) (2016), P4.1:
https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i4p1/pdf/

The actual 41-page PDF was read. Theorem 21 characterizes tight binary
3-matroids using representations (I,A,A+I) with A symmetric. Theorem 22
characterizes isotropic matroids among strictly binary 3-sheltering
matroids whose triples are cycles. Lemma 16 states that a zero-diagonal
representation (I,A) is 2-sheltering exactly when A is symmetric.

These results support the project's use of symmetry as a substantive
hypothesis. An arbitrary paired matrix is not automatically an isotropic
system or binary delta-matroid. This source was not found to contain the
exact span-K or SCC recursion proved in `deficiency_one.md`; no global
novelty conclusion follows from that limited search.

## 8. A cyclic-cover source supplies a compact nonsymmetric obstruction

James Aaronson, Carla Groenland and Tom Johnston, *Cyclically covering
subspaces in F2^n*, J. Combin. Theory Ser. A 181 (2021), 105436:
https://doi.org/10.1016/j.jcta.2021.105436
https://arxiv.org/abs/1903.10613
https://tomjohnston.co.uk/papers/cyclically-covering-subspaces.pdf

Proposition 4.1 equates a particular cyclic-cover condition with the
absence of an odd-size induced subdigraph having all outdegrees odd.
Observation 3.10 supplies the nonsymmetric seven-coordinate exception
v=(0,1,1,0,0,0,0). The paper leaves a related symmetry classification
conjecture open outside lengths divisible by seven; this report does not
assert its current status from that historical statement alone.

Section 8 of `spike_geometry.md` reconstructs this example as a critical
deficiency-one affine UNSAT formula, gives a short cyclic-word proof, and
checks its failure of the current low-occurrence/isotropic/small-center
criteria. A supplied seven-group blowup retains a constant parity quotient
despite a growing nonsymmetric strongly connected block. This separates a
failed structural shortcut from an inherent computational lower bound.
