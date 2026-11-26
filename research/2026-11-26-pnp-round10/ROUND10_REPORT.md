# Binary complementarity: a complete randomized interface and new deterministic structure

Date: 2026-11-26. Input: an explicitly encoded binary n-by-n matrix A and a
binary target e. All products in the target below are over F2:

\[
\exists x\in\mathbb F_2^n:\qquad
x_i(Ax)_i=0\ (i=1,\ldots,n),\qquad e^Tx=1.
\tag{1}
\]

The user asked for a sustained independent research round focused on this
algebraic target. This report describes completed proofs, implementations,
counterexamples and primary-source checks. General deterministic polynomial-time
solvability of (1), and P versus NP, remain unresolved in this project.

## 1. What advanced

Three concrete advances are now available.

First, the project has a general one-sided randomized polynomial search
implementation for every A,e, including a singular-safe cubic evaluator and
deterministic original-witness extraction after a nonzero evaluation. This is
not a priority claim for randomized tractability: the November 23 preprint by
OpenAI Codex and Yichuan Wang already states a more general rank-deficiency
algorithm. The present work independently proves the specialized interface,
handles singular numerical weights directly by explicit rank formulas,
implements it and checks it against an independently written evaluator. The
preprint already handles singular weights by interpolation; no error in that
method is being alleged.

Second, a closed eight-entry module interface gives exact deterministic
counting and witnesses with charged decomposition width. A stronger twin-span
formula handles arbitrary nonuniform target coefficients. A further direct
construction completely solves the growing nonsymmetric family I+P+P^2 even
when it has no nontrivial module at all.

Third, the remaining gap is sharper. An unbounded strongly connected family
and its transpose have identical principal minors but opposite target answers.
Ordinary matroid-intersection rank comparisons cannot detect the required
distinguished rainbow circuit. A direct reduction shows exactly where multiple
joint parity conditions restore NP-completeness, even on a trivial symmetric
block matrix.

The source and novelty audit is in literature_audit.md. Full proofs are in
general_algebra.md, structure_quotients.md, audit_structural_obstructions.md and
DECISION_BOUNDARY.md. All general algorithm claims below include input
construction, numerical evaluation, readout and source recovery.

## 2. A formal nonzero polynomial exactly detects the target

Write K(A) for the complementary set. For e!=0, parameterize its odd affine
hyperplane as x=x_0+Tz with z in F2^(n-1). Introduce two independent occurrence
weights per coordinate and define

\[
\mathcal Z_{A,e}(\lambda,\mu)
=\sum_{e^Tx=1}\prod_{i=1}^n
 \bigl(\lambda_i(1+x_i)+\mu_i(1+(Ax)_i)\bigr).
\tag{2}
\]

The sum is taken in characteristic two. Its input points remain binary even
when weights are evaluated in an extension field. This is a formal polynomial
of total degree n, homogeneous of degree one in each pair (lambda_i,mu_i).

We proved directly that

\[
\boxed{\mathcal Z_{A,e}\not\equiv0\iff K(A)\cap\{e^Tx=1\}\ne\varnothing.}
\tag{3}
\]

If no solution exists, every summand has a zero factor. Conversely choose an
odd complementary point with inclusion-minimal support S. Its principal kernel
has dimension one: an additional kernel direction with even target parity
would cancel a nonempty part of the support and preserve the odd target.
Now select the second literal on S and the first literal outside S. The
corresponding monomial coefficient counts, modulo two, solutions of

\[
x_{S^c}=0,\qquad A[S]x_S=0,\qquad e_S^Tx_S=1.
\]

There is exactly one, so that coefficient equals one. This completeness proof
does not assume symmetry, a critical core, a nonzero numerical pivot, or a
supplied decomposition.

Formal nonzeroness is essential. A particular numerical value can vanish on
a YES instance because of characteristic-two cancellation. The proof of (3)
is what makes this fingerprint usable despite that cancellation.

## 3. Why the exponentially long sum can be evaluated in cubic time

After the affine parameterization, a numerical instance of (2) has the form

\[
Z(B,c)=\sum_{z\in\mathbb F_2^r}\prod_{i=0}^{r}(c_i+B_i z),
\qquad r=n-1.
\tag{4}
\]

Binary-cube summation kills every monomial missing a variable. There are only
r+1 affine factors, so a surviving monomial must either use every variable
once and one constant, or use every variable once and repeat one variable.
In characteristic two permanent equals determinant, giving

\[
Z(B,c)=\sum_i c_i\det B_{-i}
 +\sum_j\sum_{i<k}B_{ij}B_{kj}\det B_{-i,-k;-j}.
\tag{5}
\]

This identity can be evaluated without enumerating its many minors.

If rank B=r, choose an invertible row block D, and write the omitted row as
alpha^T D. Then

\[
Z=\det D\left[
c_a+\alpha^Tc_D+
\sum_i\alpha_i\bigl(D^{(2)}D^{-1}\bigr)_{ii}\right],
\tag{6}
\]

where D^(2) is entrywise field squaring. If rank B=r-1, choose a nonsingular
(r-1)-minor M and normalized left-kernel vectors p,q and right-kernel vector v.
The maximal-minor factorization yields

\[
Z=\det M\sum_i p_iq_i\sum_j v_jB_{ij}^{2}.
\tag{7}
\]

If rank B<=r-2, all relevant minors vanish. The r=0 case is simply c_0.
These cases give an O(n^3) field-operation evaluator for every numerical input.

The singular case matters. Over F4, with omega^2+omega+1=0, three equal rows
(1,omega) have rank one, but their r=2 fingerprint with zero constants equals
omega+omega^2=1. Discarding all rank-deficient weighted matrices would introduce
incorrect zero answers. Our evaluator retains this contribution directly.

## 4. General randomized search, exact witness recovery, and its limit

Choose q=2^ceil(log2(2n)) and independent uniform weights in F_q. If (2) is
nonzero, a trial returns zero with probability at most n/q<=1/2. After s
independent trials, the miss probability is at most 2^-s.

Once one value is nonzero, no further randomness is needed. Fix the weights
one pair at a time. Since

\[
\mathcal Z(\lambda_i,\mu_i)
=\lambda_i\mathcal Z(1,0)+\mu_i\mathcal Z(0,1),
\]

at least one endpoint preserves a nonzero value. After at most 2n endpoint
evaluations, each factor is an original binary truth literal. The resulting
value is one, so the selected binary affine system has exactly one solution.
Gaussian elimination recovers it, and the program verifies (1) on the original
coordinates before returning SAT.

The total cost is O(n^3 s+n^4) field operations, plus polynomial construction
and binary algebra. Field elements use O(log n) bits. The included irreducible
polynomial search is polynomial for this q=O(n) choice; it is not advertised
as polynomial in an arbitrary externally supplied field degree.

The production result after all failed trials is NOT_FOUND, explicitly not a
deterministic UNSAT certificate. Fixed random seeds are supported for repeatable
verification and do not constitute worst-case derandomization. The e=0 input
has the separate immediate deterministic NO certificate.

The remaining general deterministic task is to find a nonzero evaluation or
certify formal zero without random sampling. Uniform weights do not solve it:
for A=[[0,1],[1,0]], e=(1,1), the nonzero fingerprint is
mu_0 lambda_1+lambda_0 mu_1, but setting every pair to (1,t) annihilates it
identically. An asymmetric hitting construction or a different complete
decision mechanism would be required.

## 5. A deterministic eight-entry interface that composes

For a directed module M, outside vertices influence every coordinate in M
through the same bit h. The exact table is

\[
T_M(h,p,t)=
\#\{x\in K(A[M]+hI):\mathbf1_M^Tx=p,\ e_M^Tx=t\}.
\tag{8}
\]

It has eight entries and retains nonuniform target coefficients, exact counts
and one witness for every nonzero entry. For children M_a with quotient C,
enumerate their support parities z_a. Their fields are

\[
h_a=h+\sum_{b\ne a}C_{ab}z_b.
\]

Child counts multiply; a two-state convolution enforces the requested total
target parity. This gives 2^w poly(n) bit complexity, where w is the largest
arity of the verified substitution tree actually used.

The code discovers modules by polynomial splitter closure and verifies the
saved tree by reconstructing the input matrix. There is no free module oracle
and no claim that the greedy decomposition minimizes w. A width cap returns
UNKNOWN. Directed modular decomposition itself is classical.

For uniform twin cells A=D+PCP^T, a sharper theorem identifies precisely which
internal even-parity directions are active. It yields

\[
\operatorname{span}K(A)
=L\operatorname{span}K(C+\operatorname{diag}d)
\oplus\bigoplus_{a\text{ active}}E_a,
\tag{9}
\]

with actual complementary generators and original-source witness lifts.
Computing the quotient span is still charged; the standalone implementation
uses a bounded exhaustive quotient when no other solved structure is supplied.

For unequal seven-cycle blowups with cell sizes m_a and N=sum m_a, the result
specializes to span K(A)=ker(1^T), so the target is YES exactly when e is neither
zero nor the all-ones vector. The exact total count is

\[
\#K(A)=1+\sum_{a=0}^{6}2^{N-m_a-6}.
\tag{10}
\]

## 6. A growing prime nonsymmetric family is solved directly

Let P be the directed cyclic shift and A_n=I+P+P^2, n>=3. Nonzero solutions
are precisely cyclic words tiled by 10 and 110. Swapping adjacent tiles

\[
110\,10\,R\longleftrightarrow10\,110\,R
\]

gives two actual solutions whose difference is an adjacent two-point vector.
For n=5 or n>=7, rotations generate the whole even-parity subspace. For n=5
or n>=8, an odd-weight tiling also exists. Hence

\[
\boxed{\operatorname{span}K(A_n)=\mathbb F_2^n
\quad(n=5\text{ or }n\ge8).}
\tag{11}
\]

Every nonzero target has a direct polynomially constructed witness. At n=7
the span is exactly even parity, explaining why the earlier control was a
genuine exception rather than a representative hard family. The n=3,4,6
exceptions have span dimensions 2,2,4 and are handled exactly.

These directed matrices have no nontrivial proper module for every n>=4,
so their module-tree arity is n. The direct tiling algorithm therefore proves
that maximal module width can coexist with very easy target decision.

Exact target counts also admit a fixed three-state transfer formula. With

\[
T=\begin{pmatrix}0&1&0\\1&0&1\\1&0&0\end{pmatrix},
\qquad D_i=\operatorname{diag}(1,(-1)^{e_i},(-1)^{e_i}),
\]

the number of odd-target complementary points is

\[
N_e(A_n)=\frac{\operatorname{tr}(T^n)
-\operatorname{tr}(D_0T\cdots D_{n-1}T)}2.
\tag{12}
\]

This uses O(n) fixed-size integer matrix multiplications and O(n)-bit integers.
It preserves the complete target-specific parity correlation, even for a
dense e, in a three-state representation. The transfer-matrix method is an
established tool; the concrete classification and witness construction are
the project derivation here.

## 7. Stronger obstructions to proposed general shortcuts

For every n>=4, define U_n by (U_n x)_i=x_i+x_(i+1) for i<n-1 and
(U_n x)_(n-1)=sum_i x_i. Its complementary points are zero and even-length
suffix indicators. Thus e=1 has answer NO. But U_n^T has an odd weight-three
witness on coordinates 0,n-2,n-1. Both matrices have unit diagonal and a
strongly connected off-diagonal graph, and all their principal minors agree.

Therefore the original matrix's principal-minor data alone cannot determine
the target even in the intrinsic strong-component case. A target-aware
auxiliary construction is not ruled out. A separate strong three-by-three
example violates the delta-matroid symmetric-exchange axiom, preventing an
automatic appeal to that framework for arbitrary nonsymmetric matrices.

The odd-rainbow-circuit reformulation is exact: group columns (A_i,unit_i)
of [A I] into pairs, labeling the first by e_i and the second by zero.
The target is an odd-labeled rainbow dependence, equivalently an odd rainbow
circuit. In a lifted matrix it is a rainbow circuit through a distinguished
column u. Ordinary maximum-size matroid-intersection tests all give the same
rank on every input because of the identity transversal. The known unpointed
rainbow-circuit theorem and deterministic linear matroid parity algorithms
therefore still require a new, constraint-preserving reduction.

## 8. The precise return to P versus NP

All single-functional answers for a fixed A determine exactly span K(A).
They do not enforce several parity conditions on the same witness. The
generalized problem

\[
\exists x\in K(A): Cx=b
\tag{13}
\]

is NP-complete even when A is a direct sum of [[0,1],[1,0]]. Its local blocks
are {00,01,10}; after the shift by (1,1), they become the three nonzero binary
colors. For a graph, give each vertex and edge a block and impose
y_u+y_v+y_(uv)=(1,1). This is exactly proper three-coloring, with a unique
edge extension. For the same A, every nonzero single target has a trivial
unit-vector witness.

Thus completing deterministic single-target decision would settle the present
deficiency-one target. It would not automatically supply the joint-syndrome
construction needed for unrestricted SAT. Conversely, the NP-hardness of
(13) is not a separation and is not a hardness result for (1).

## 9. Verification and continuation

The independently written algebra suite made 330,054 production-evaluator
comparisons, including 44,156 corank-one cases, plus direct minor-expansion,
original-coordinate and witness checks. The production pipeline also checked
all binary matrices through order three with all targets, seeded cases through
order eight, and checked witnesses on dense matrices of orders 16,32,48.

The structural suite checked module tables, minimal closures, full twin spans,
arbitrary target counts, relabelings, a 161-variable unequal blowup and a
1,001-variable prime cyclic family. The obstruction suite checked the transpose
family and delta-matroid failures. The coloring reduction received an independent
read-only rerun. Exact counts and scope are in VERIFICATION.json; finite tests
supplement the asymptotic proofs, and no Lean kernel replay is claimed.

The next general step is precise: close deterministic nonzero evaluation or
find a genuine distinguished-rainbow reduction. The next P-versus-NP step is
stronger: preserve joint existential constraints with a uniform resource bound.
The completed random evaluator, modules and cyclic controls should remain
reusable subroutines and adversarial tests, not be proposed again as unfinished
work. See NEXT_TARGETS.md for the concrete continuation map.
