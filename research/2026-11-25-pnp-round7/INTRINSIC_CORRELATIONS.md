# From correlation order to closed Boolean operator representations

Round 7, 2026-11-25. Independent research branch.

**Status.** This note transfers the supplied O–G–f framework to two concrete interfaces for SAT: exact Boolean moment flatness, and a robust local-to-global rounding certificate for a supplied low-dimensional operator model. Exact flat extension is established moment theory. The compression identities and the explicit rounding estimate below are elementary project derivations, independently checked, without a global novelty claim. No universal construction of the certificates, no general polynomial-time SAT algorithm, and no complexity-class separation is claimed.

The principal new working criterion is **closure under multiplication, with a quantified leakage budget**. A small scalar correlation tail alone does not supply this closure.

## 1. Which correlation order is being discussed?

The uploaded handoff distinguishes detector functions, control functions, latent labels, and input functions. That distinction is essential here.

| Object | Function domain and order | What can be computed |
|---|---|---|
| SAT verifier f(x) | Original assignment bits; real Walsh degree | f(x) at one point is easy; its mean is normalized #SAT |
| F2 equation q_i(x) | Algebraic normal form over F2 | Degree two does not mean real correlation order two |
| Quadratic constraint-output distribution | Labels Y_i=(-1)^{q_i(x)}; order is number of equation labels | Each joint character coefficient is an exact scalar quadratic Gauss sum |
| A candidate satisfying-state moment table | Original assignment moments under an unknown measure | Finding a valid globally supported table is not free |
| A compressed multiplication representation | Operators for multiplying by individual Boolean coordinates | Need Boolean relations, joint consistency, coefficient access, and witness extraction |

For example, on 2h bits,

\[
q(x)=\bigoplus_{j=1}^h x_{2j-1}x_{2j}
\]

has F2 degree two. With z_i=(-1)^{x_i},

\[
(-1)^{q(x)}
=\prod_{j=1}^h\frac{1+z_{2j-1}+z_{2j}-z_{2j-1}z_{2j}}2.
\]

Its top Walsh coefficient is nonzero, so its real Walsh degree is 2h. A dense F2 quadratic cannot be inserted into a degree-two real moment hierarchy without an additional conversion. A local gate constraint z=x y has real violation indicator z+x y−2z x y, of degree three in 0/1 coordinates.

For the quadratic output map Q=(q_1,...,q_m), a separate useful identity is

\[
c(S)=\mathbb E_x\prod_{i\in S}(-1)^{q_i(x)}
=\mathbb E_x(-1)^{\sum_{i\in S}q_i(x)}.
\tag{1.1}
\]

The sum in the exponent is in F2 and remains quadratic. Each c(S) is therefore polynomial-time computable exactly by the Round 6 scalar Gauss algorithm. This gives actual input-computable moments of the output-label distribution. It does not make enumeration of all S polynomial. The root's output-algebra method uses (1.1) and must be distinguished from searching for an unknown satisfying-state pseudoexpectation.

## 2. Exact Boolean flatness gives a complete constructive witness interface

Use Boolean spins z_i in {−1,+1}, and write z_S=prod_{i in S}z_i. Suppose rational numbers y_U are supplied for |U|≤2d+2, with y_empty=1. Let

\[
G_t[S,T]=y_{S\triangle T},\qquad |S|,|T|\le t.
\]

The y_U need not initially be known to come from a probability distribution. Assume

\[
G_{d+1}\succeq0,
\qquad
\operatorname{rank}G_{d+1}=\operatorname{rank}G_d=r.
\tag{2.1}
\]

**Theorem 2.1.** The supplied moments have a representing probability measure on exactly r Boolean points with strictly positive weights. A point in this support can be extracted using polynomially many exact rational linear-algebra operations in the supplied matrix size and bit length. If every local violation polynomial v_c has degree at most 2d+2, takes values in {0,1}, and satisfies y(v_c)=0, every extracted support point satisfies every constraint.

This is the Boolean specialization of positive flat-extension theory, not a new flat-extension theorem. The direct proof is particularly transparent in the Walsh realization of the user's O–G–f framework.

### Proof: construct the coordinate operators

Realize G_{d+1} as a Gram matrix of abstract vectors e_S. By flatness, all |S|≤d+1 vectors lie in

\[
\mathcal H=\operatorname{span}\{e_S:|S|\le d\},\qquad\dim\mathcal H=r.
\]

Define

\[
X_i e_S=e_{S\triangle\{i\}},\qquad |S|\le d.
\tag{2.2}
\]

This is well-defined. Indeed, if sum_S a_S e_S=0, then

\[
\left\|\sum_S a_S e_{S\triangle\{i\}}\right\|^2
=\sum_{S,T}a_Sa_Ty_{(S\triangle\{i\})\triangle(T\triangle\{i\})}
=\sum_{S,T}a_Sa_T y_{S\triangle T}=0.
\]

The same identity proves that X_i is an isometry. Moreover,

\[
\langle X_i e_S,e_T\rangle
=y_{S\triangle T\triangle\{i\}}
=\langle e_S,X_i e_T\rangle,
\]

so X_i is self-adjoint and X_i²=I. Finally,

\[
\langle X_iX_j e_S,e_T\rangle
=\langle X_j e_S,X_i e_T\rangle
=y_{S\triangle T\triangle\{i,j\}},
\]

which is symmetric in i,j. Thus the X_i commute.

The vector e_empty is cyclic: products of the X_i applied to it generate every e_S with |S|≤d. Simultaneous eigenspaces are labelled by Boolean points z in {−1,+1}^n. Cyclicity implies that every nonzero joint eigenspace is one-dimensional and has nonzero projection of e_empty. Its squared projection norm gives a strictly positive weight w_z, with sum_z w_z=1. Products of at most 2d+2 coordinates reproduce every supplied moment, since such a product can be split into two sets of size at most d+1. Therefore

\[
y_U=\sum_z w_z z_U\qquad(|U|\le2d+2).
\]

For a violation indicator, 0=y(v_c)=sum_z w_z v_c(z), and each summand is nonnegative. Thus every support point is a satisfying assignment.

### Exact arithmetic and extraction

Choose r independent Gram columns among degree-at-most-d monomials. Their Gram matrix K is positive definite and rational. Formula (2.2) is represented in this basis by solving linear systems with K. The coordinate matrices are rational, K-self-adjoint, commuting involutions. No square-root whitening or generic algebraic-root oracle is required.

To extract one point, begin with the coordinate vector of e_empty. For each i, apply one of

\[
P_i^{\pm}=(I\pm X_i)/2
\]

which does not annihilate the current vector. At least one works. Commutation preserves the earlier choices, and after n steps one has a nonzero joint eigenspace. All zero tests and matrix products are rational. Rational elimination and products of polynomially many supplied matrices have polynomial bit complexity in the explicit input length.

### What flatness does not solve

Every satisfiable formula has a rank-one flat certificate: take the point mass at one satisfying assignment. Its existence therefore does not supply an algorithm for finding it. A generic low-degree pseudoexpectation search may produce a nonflat table, and low-level positivity alone need not detect unsatisfiability. The source of the moments must be stated:

- **Unknown satisfying-state moments:** discovery is a semantic search problem, and a fixed small-degree relaxation need not be complete.
- **Actual uniform-input output moments (1.1):** coefficients are efficiently computable, but the generated correlation algebra can have exponentially many independent modes.

Neither setting turns matrix dimension into a free input resource. The root's adaptive output-character construction is a separate, constructive algorithm precisely because its Gram entries come from (1.1).

## 3. Multiplication leakage is the exact obstruction to a closed truncated model

Let Z_1,...,Z_n be commuting self-adjoint involutions on a finite-dimensional Hilbert space, and P an orthogonal projection onto retained features. Write

\[
X_i=PZ_iP\big|_{P\mathcal H},
\qquad
L_i=(I-P)Z_iP.
\]

The retained X_i are self-adjoint contractions. Direct multiplication gives

\[
\boxed{I_{P\mathcal H}-X_i^2=L_i^*L_i,}
\tag{3.1}
\]

and

\[
\boxed{[X_i,X_j]=L_j^*L_i-L_i^*L_j.}
\tag{3.2}
\]

Thus leakage out of the retained correlation space measures exactly the failures of the Boolean identities and pairwise commutation. Flatness is the zero-leakage case. These identities do not follow from a bound on one scalar expectation tail; they involve the action of multiplication on the entire retained space.

If ||L_i||≤epsilon_i<1, then X_i has no zero eigenvalues. Let Y_i=sign(X_i), a self-adjoint involution. With

\[
\delta_i=1-\sqrt{1-\epsilon_i^2}\le\epsilon_i^2,
\]

the spectral theorem and (3.1) imply

\[
\|Y_i-X_i\|\le\delta_i.
\tag{3.3}
\]

Equation (3.2) and the decomposition

\[
[Y_i,Y_j]-[X_i,X_j]
=[Y_i-X_i,Y_j]+[X_i,Y_j-X_j]
\]

give

\[
\boxed{\|[Y_i,Y_j]\|
\le2\epsilon_i\epsilon_j+2\delta_i+2\delta_j.}
\tag{3.4}
\]

For a common epsilon this is at most 6 epsilon².

This is a useful transfer target for correlation-order methods: control the boundary leakage of coordinate multiplication, not only the mass of discarded coefficient sectors. In a Gram realization the required metric is induced by the actual measure; whitening and any inverse Gram matrix must be charged, including their conditioning and precision costs. Formulae (3.1)–(3.4) do not claim that a small leakage subspace can always be discovered efficiently.

## 4. A robust local-to-global theorem for small operator models

The next theorem permits noncommuting retained operators and supplies an actual witness extraction algorithm.

Let rho be a density matrix on an r-dimensional real space. Suppose Y_1,...,Y_n are real symmetric involutions. Define the two outcome projectors

\[
P_i^b=\frac{I+(-1)^bY_i}{2},\qquad b\in\{0,1\}.
\]

Fix the order 1,...,n. Sequential projective measurement of these operators defines an ordinary probability distribution p_global on n-bit assignments. For a clause c with support I_c and unique forbidden bit pattern a_c, let epsilon_c be its failure probability when only the variables in I_c are measured, in the induced increasing order.

Suppose verified numbers kappa_ij satisfy

\[
\|[Y_i,Y_j]\|\le\kappa_{ij}.
\]

**Theorem 4.1 (local-to-global disturbance bound).**

\[
\boxed{
\left|\Pr_{p_{\mathrm{global}}}[c\text{ fails}]-\epsilon_c\right|
\le\frac12
\sum_{\substack{j\notin I_c,\ i\in I_c\\j<i}}\kappa_{ij}.
}
\tag{4.1}
\]

Consequently, if H counts violated clauses,

\[
\mathbb E_{p_{\mathrm{global}}}H
\le\sum_c\epsilon_c+
\frac12\sum_c\sum_{\substack{j\notin I_c,\ i\in I_c\\j<i}}\kappa_{ij}.
\tag{4.2}
\]

If there are m clauses of width at most k and all kappa_ij≤kappa, the final disturbance term is at most m k n kappa/2.

### Proof

In the Heisenberg picture, summing the outcome of an outside variable j applies the dephasing map

\[
\mathcal D_j(A)=\frac{A+Y_jAY_j}{2}.
\]

Fixing the forbidden outcome at a clause variable i applies

\[
\mathcal K_i(A)=P_i^{a_i} A P_i^{a_i}.
\]

The full clause effect is the composition of these maps in variable order, applied to I. The local effect is the same composition with every outside dephasing replaced by the identity map. Telescope the difference so that, at the term for outside variable j, all later outside maps have already been replaced by identities. The later effect A is a palindrome of the remaining clause projectors. Each clause variable i>j occurs at most twice.

All earlier maps are operator-norm contractions. Also

\[
\mathcal D_j(A)-A=\tfrac12Y_j[A,Y_j],
\qquad
\|[P_i^{a_i},Y_j]\|\le\kappa_{ij}/2.
\]

The product commutator rule therefore bounds this telescoping term by

\[
\tfrac12\sum_{i\in I_c,\ i>j}\kappa_{ij}.
\]

Summing outside j gives an operator-norm bound on the difference of effects. Taking expectation in the trace-one positive state rho proves (4.1). Summing clauses proves (4.2).

### A deterministic witness algorithm

The actual global expectation can be computed directly from the supplied matrices: for each clause, apply its selected-outcome maps at clause positions and dephasing maps elsewhere. This costs O(m n r³) straightforward arithmetic operations. It does not enumerate the 2^n outcome strings and does not require commutators to be small.

**Theorem 4.2 (direct operator-model certificate).** If the supplied rational model satisfies

\[
\boxed{\mathbb E_{p_{\mathrm{global}}}H<1,}
\tag{4.3}
\]

a satisfying assignment can be extracted deterministically in time polynomial in n,m,r and the rational input length.

Maintain an unnormalized prefix density matrix tau. For each next bit b, form tau_b=P_i^b tau P_i^b, discard zero-trace branches, and compute the conditional expected final violation count using the remaining matrix maps. The parent's conditional expectation is the probability-weighted average of the two children, so one child is no larger. Choose such a child. After all n steps the conditional cost is an integer strictly smaller than one, hence zero.

All probabilities, unnormalized costs and matrix entries are rational. Comparisons can use cross multiplication; there is no minimum-probability assumption and no numerical sampling step. With explicit rational matrices, polynomially many matrix products have polynomial bit length. For example, common denominators of the supplied matrices can be raised only to polynomial powers along this computation.

The inequalities rho≥0, Tr rho=1, Y_i^T=Y_i and Y_i²=I are exactly checkable. A rational kappa_ij can be verified by testing

\[
\kappa_{ij}^2 I-[Y_i,Y_j]^T[Y_i,Y_j]\succeq0.
\]

The implementation uses a simpler rational bound: for a real skew-symmetric commutator, its maximum absolute row sum upper-bounds its operator norm. Rational PSD can be tested by Schur complements. General SDP search or an exact SDP-feasibility oracle is not invoked.

The criterion (4.2)<1 is a useful sufficient condition obtained from local low-order data. The direct check (4.3)<1 can succeed even when that sufficient bound fails. A failed certificate test means UNKNOWN, not UNSAT.

### State threshold search within a supplied operator family is also exact

The state need not be supplied if the rational involutions themselves are available. Construct the global failure-effect matrix

\[
K=\sum_c E_c^{\mathrm{global}},\qquad
\operatorname{Tr}(\rho K)=\mathbb E_{p_{\mathrm{global}},\rho}H.
\]

There exists a density matrix with cost strictly below one exactly when K−I is not positive semidefinite. This strict threshold can be tested using rational linear algebra. If a symmetric rational matrix A is not PSD, Schur-complement elimination produces a rational vector u with u^T A u<0:

- A negative diagonal entry supplies a unit-vector direction.
- If all diagonal entries are zero but an off-diagonal entry is nonzero, an appropriate sum or difference of two unit vectors has negative quadratic form.
- Otherwise pivot on a positive diagonal entry d. If S is the Schur complement and w^T S w<0, lift w by setting the pivot coordinate to minus the corresponding off-diagonal row applied to w, divided by d.

The lifted quadratic form equals w^T S w. Recursion terminates in polynomial time and polynomial rational bit complexity. Apply this to A=K−I and set

\[
\rho=uu^{\mathsf T}/(u^{\mathsf T}u).
\]

Then Tr(rho K)<1 and Theorem 4.2 extracts a satisfying assignment. This procedure decides the threshold condition; it does not compute the exact minimum eigenvalue or claim that its chosen state is a global minimizer. It is implemented as `extract_from_operators`.

The local sufficient condition also admits the form lambda_min(K_local)+eta<1, where K_local is the sum of local failure effects and eta is the commutator budget. The directly computed K gives the stronger usable test. In both versions, discovering a useful operator family from the SAT instance remains charged.

## 5. A complete leakage-to-rounding corollary

Return to the true commuting Z_i and retained projection P of Section 3. Suppose the initial density matrix rho is supported in P H, and let the true clause energy expectation be e=Tr[rho H(Z)]. For clause c, compare the product of its true forbidden projectors with the product of the Y_i forbidden projectors.

For a retained vector,

\[
\|(P_i^{\mathrm{true}}-P_i^Y)P\|
\le(\epsilon_i+\delta_i)/2.
\]

Telescope the product, keeping all earlier comparison projectors in the retained space. Each factor is a contraction, so the norm difference of the two amplitude operators is at most half the sum of epsilon_i+delta_i. Squared-norm probabilities differ by at most twice this bound. Hence

\[
\epsilon_c^{Y}
\le\operatorname{Tr}[\rho v_c(Z)]
+\sum_{i\in I_c}(\epsilon_i+\delta_i).
\tag{5.1}
\]

Combining (3.4), (4.2), and (5.1) gives an explicit global rounding bound. With epsilon_i≤epsilon<1, width at most k, and m clauses,

\[
\boxed{
\mathbb E_{p_{\mathrm{global}},Y}H
\le e+m k(\epsilon+\epsilon^2)+3m k n\epsilon^2.
}
\tag{5.2}
\]

Whenever the right side is strictly less than one, a small explicit operator realization yields a satisfying assignment by Theorem 4.2.

This is a sufficient transfer condition with the relevant quantitative resources exposed. If a true commuting realization and an actual state already have e<1, SAT existence follows immediately by averaging. The role of leakage is to transfer that information to an explicit small surrogate and enable extraction without access to the full source state; it does not strengthen the original existence implication. A different representation may permit direct conditional probabilities without any leakage analysis, so leakage is not claimed necessary for all algorithms.

No efficient construction of rho or P from a SAT formula is asserted. The sign functional calculus in Section 3 is a mathematical construction; an implementation must either supply exact matrices in an appropriate arithmetic representation or supply certified approximating involutions with all extra errors charged. The executed reference implementation below accepts rational involutions directly and does not silently implement an arbitrary exact matrix-sign oracle.

## 6. Boundaries: low-degree pseudoexpectations and approximate rank

Schoenebeck's primary paper proves linear-level Lasserre gaps for suitable random k-XOR and k-SAT families (k≥3). In particular, low-degree positive, locally satisfying moment data can persist for unsatisfiable instances. This is a lower bound for the specified hierarchy. XOR feasibility itself is decided by Gaussian elimination, so the result cannot be treated as an unrestricted decision lower bound. The old Round 5 dual-code jet construction already supplies a related easy control and is not claimed as a new result here.

Exact flatness is a stopping certificate which rules out such spurious locally consistent data. Small numerical eigenvalues are not exact zero eigenvalues: a tiny-probability support point can change whether a target fiber is present while producing a tiny perturbation of all bounded moments. Therefore approximate spectral compression requires a decision-specific gap, a probability lower bound, or a rounding inequality such as (4.3), rather than an unqualified rank threshold.

In the operator-model certificate, r=1 already allows the ordinary satisfying assignment as a scalar model. Thus universal existence of short YES certificates is unsurprising. The unresolved problem is to discover a usable model from the formula, or to derive it from actual efficiently accessible moments while keeping dimension, leakage, coefficient cost, and precision polynomial. No universal completeness or efficient discovery theorem is supplied in this note.

## 7. Executed exact checks and reusable code

`certified_operator_rounding.py` implements the rational operator-model validation, local-to-global bound, actual global violation expectation, state-threshold search within supplied operators, and deterministic witness extraction. `verify_operator_rounding.py` uses only Python's standard library and exact Fraction arithmetic, with seed 2026112509. Its saved output is `operator_rounding_results.json`.

Executed checks:

- 80 random rational two-dimensional measurement models, compared with full outcome enumeration for n≤5.
- 240 individual clause local-to-global bounds.
- 39 random models satisfying (4.3), with the extracted assignment checked directly against every clause.
- 56 of the same 80 supplied operator families certified after the exact state-threshold search; every recovered state's positivity, expectation and witness were checked. This count overlaps the preceding 39 and must not be added to it as disjoint instances.
- 204 exact identities of the forms (3.1) and (3.2), using explicitly computed rational orthogonal feature projections.
- A contradictory pair of unit clauses with global cost exactly one; the routine correctly returns UNKNOWN.
- Two explicit noncommuting models. With rho=|0><0|, Y_1=Y_3=Z and
  \[
  Y_2=\begin{pmatrix}(1-t^2)/(1+t^2)&2t/(1+t^2)\\2t/(1+t^2)&-(1-t^2)/(1+t^2)\end{pmatrix},
  \]
  require all three bits to be zero. At t=1/20, the local-plus-commutator upper bound is 81/401<1, while the actual global cost is 1201/160801. At t=3/5, the sufficient bound is 69/34≥1 but the actual global cost is 189/289<1. Both cases extract 000, illustrating why the direct criterion is stronger.

These finite checks test constants, ordering, positivity, normalization, and witness recovery. They do not replace the analytic proofs, establish novelty, or resolve the certificate-discovery problem. The independent audit branch checked the local-to-global constant, unnormalized conditional expectations, and the exact state-threshold search with its rational bit complexity; it also independently reran the finite checks. A separate research branch checked the Boolean flatness proof, leakage transfer, negative-direction state search, and conditional-expectation extraction. Neither review found a mathematical correction necessary.

## 8. Sources and reading scope

1. User-supplied `OGf_Research_Handoff_20261016(5).zip`, especially `01_FRAMEWORK/FORMAL_STANDARD.zh.md`, `01_FRAMEWORK/ALGORITHMIC_GUARANTEE_CHECKLIST.zh.md`, `02_CASE_STUDIES/02_PAULI_WALSH_AND_NOISE.zh.md`, and `02_CASE_STUDIES/14_NOISY_PROPAGATION_AND_STATE_ADAPTED_METRICS.zh.md`. This note uses the distinction between scalar tails, the induced Gram metric, multiplication/representation compatibility, and coefficient/precision costs. It does not treat the package's entire literature registry as independently audited.
2. J. B. Lasserre, M. Laurent and P. Rostalski, *Semidefinite Characterization and Computation of Real Radical Ideals*, arXiv:math/0609528, later Foundations of Computational Mathematics. Primary metadata and abstract: https://arxiv.org/abs/math/0609528 ; DOI https://doi.org/10.1007/s10208-007-9004-y . The positive flat-extension and multiplication-matrix approach is established prior art. Section 2 above supplies the complete Boolean proof used in this project.
3. J. B. Lasserre, M. Laurent and P. Rostalski, *A prolongation-projection algorithm for computing the finite real variety of an ideal*, arXiv:0806.3874. Primary institute record: https://ir.cwi.nl/pub/12810/ . This is additional background on moment kernels and stopping criteria; no general polynomial complexity claim is imported.
4. G. Schoenebeck, *Linear Level Lasserre Lower Bounds for Certain k-CSPs*, FOCS 2008, updated full version: https://schoeneb.people.si.umich.edu/papers/LasserreNew.pdf . The primary abstract and hierarchy scope were inspected. The full random-instance lower-bound proof is not reproduced here.

The sequential conditional-expectation extraction and finite-dimensional measurement simulation are standard mechanisms. The explicit clause-disturbance estimate, its assembly with compression leakage, and the source-access distinctions are recorded as project derivations. A comprehensive novelty search for these exact formulations has not been completed.
