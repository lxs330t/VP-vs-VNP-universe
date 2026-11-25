# Round 7 independent audit: correlation order, actual moment algebras, and decision access

Date: 2026-11-25. Status: analytic checks and explicitly scoped finite validation. This note audits the proposed transfer of the user's O–G–f/correlation-order framework to P versus NP. It does not claim a complexity-class separation or global priority for the mechanisms used here.

## 1. Source alignment

The uploaded archive was read at the following exact components: `01_FRAMEWORK/FORMAL_STANDARD.zh.md`, `01_FRAMEWORK/ALGORITHMIC_GUARANTEE_CHECKLIST.zh.md`, the GBS/Hahn and Pauli/Walsh case studies, and the low-order-generator, state-adapted-metric, and query-polynomial boundary notes. Those source files explicitly distinguish:

- an exact dictionary from an algorithm for its coefficients;
- the reference metric from the actual state distribution;
- observable weight from dynamically preserved correlation order;
- inverse-polynomial additive expectation estimation from rare-event decision;
- a state-adapted quotient from a state-independent orthogonal decomposition.

The transfer developed in this round is consistent with those distinctions when the Gram matrix and its access algorithm are retained. A literal transfer of the uniform Walsh grading generally fails, as Section 2 proves. The more useful transfer is the constructive, state-adapted finite correlation algebra in Section 3.

Round 5 already contains dual-code/high-temperature identities and easy affine examples with linearly delayed correlations. Recasting them in Walsh terminology is explanatory, but should not be recorded as a new obstruction theorem. The actual-moment closure and its effective Gauss-sum access are the main additional computational interface in this round.

## 2. Exact pullback Gram and a sharp orthogonal-grading test

Let `Q:F_2^N -> F_2^m` be any map and let `p` be its output distribution under uniform input. Write

\[
\chi_S(y)=(-1)^{\sum_{i\in S}y_i},\qquad
\beta_S=\mathbb E_x\chi_S(Q(x)).
\]

The pullback `C_Q f=f o Q` has, in uniform output Walsh coordinates, Gram matrix

\[
K_{S,T}=\langle C_Q\chi_S,C_Q\chi_T\rangle
=\beta_{S\triangle T}.
\tag{A1}
\]

This formula includes the constant row `K_{empty,S}=beta_S`, which must not be discarded during whitening.

**Proposition 2.1.** Suppose the standard output Walsh-degree projections `E_k` admit pairwise orthogonal input-space projections `P_k` satisfying

\[
C_QE_k=P_kC_Q\quad\text{for every }k=0,\ldots,m.
\]

Then `p` is uniform on the entire output cube. Conversely, uniform output makes `C_Q` an isometry and supplies such a grading on its image.

**Proof.** The constant pullback is one and lies in the zero-order image. For every nonempty `S`, the pullback character lies in a positive-order orthogonal image. Hence `beta_S=<1,C_Q chi_S>=0`. Walsh inversion gives `p(y)=2^{-m}`. Conversely, all off-diagonal entries of (A1) vanish under uniform output, so the pullback characters are orthonormal. The images of the degree sectors define the required orthogonal projections. This argument already uses only orthogonality between the constant sector and all positive sectors.

The same necessity applies to a self-adjoint input generator intertwining the standard Walsh degree operator: distinct eigenvalues must have orthogonal eigenspaces. It does not prohibit another grading, a nonorthogonal basis, or a metric adapted to `p`.

In the adapted space `L^2(p)`, modulo functions vanishing on `im Q`, the pullback is exactly isometric. Its dimension is

\[
r=|\operatorname{im}Q|.
\]

The point of the next section is that this metric quotient can be constructed from an accessible correlation oracle; it need not be supplied as a truth table.

### The independent-output noise generator need not descend at all

There is a stronger algebraic obstruction than loss of self-adjointness. Let `Omega=im Q` be a nonempty proper subset of the output cube and let

\[
L_m=\frac12\sum_{i=1}^m(I-F_i),
\]

where `F_i` flips the i-th output coordinate. No linear operator D on `im C_Q` satisfies `D C_Q=C_Q L_m`.

Indeed, the connected output cube has neighboring points `a in Omega` and `b not in Omega`. The point indicator `f=1_b` lies in `ker C_Q`, while `(L_m f)(a)=-1/2`, so `C_Q L_m f` is nonzero. A descended operator would send the zero vector `C_Q f` to zero, a contradiction. Equivalently, the ideal of functions vanishing on the actual output relation is not invariant under the unrestricted output-coordinate flips.

If the output support is full, the pullback is injective and a unique transported operator exists on its image. It is self-adjoint under the actual input inner product exactly when the weights p are uniform: weighted symmetry along each cube edge requires `p(a)=p(b)`, and connectedness propagates equality. This statement concerns the specified independent-coordinate noise generator. It leaves open relation-adapted generators, whose construction and coefficient access must be charged separately.

## 3. Audit of adaptive correlation-algebra construction

Assume exact access to every `beta_S`. Start with the basis character set `B={empty}`. Its Gram matrix `G_B` is positive definite. For each basis character `chi_T` and each generator `chi_{i}`, consider the candidate `chi_{T triangle {i}}`.

For candidate `chi_U`, form

\[
b_A=\beta_{A\triangle U},\quad A\in B,
\qquad c=G_B^{-1}b,
\qquad \delta=1-b^{\mathsf T}G_B^{-1}b.
\tag{A2}
\]

The diagonal term is exactly one because every character has squared value one. Since these are actual moments, `delta` is the squared norm of the orthogonal residual. Therefore:

- `delta=0` certifies an exact equality `chi_U=sum_A c_A chi_A` on the whole support of `p`;
- `delta>0` certifies independence and permits adding `U` to the basis;
- a negative exact value would indicate an inconsistent oracle or implementation error.

Process every generator product of every newly added basis character. No more than `r` characters can become independent. At most `m r` generator products are processed. A dependence established at an earlier stage remains valid after the basis grows; its coordinate vector can be padded with zeros.

**Closure proof.** At termination the span contains one and is invariant under multiplication by every coordinate character. Repeated multiplication therefore puts every Walsh character in the span. Restricted characters span every function on the finite support. Hence the final space is exactly `L^2(p)`, and its dimension is exactly `r`.

Let `X_i` be the resulting multiplication matrix. In the rational Gram basis it satisfies

\[
X_i^2=I,\qquad X_iX_j=X_jX_i,\qquad
X_i^{\mathsf T}G_B=G_BX_i.
\tag{A3}
\]

For a requested output `a`, set

\[
v_a=\prod_i\frac{I+(-1)^{a_i}X_i}{2}\,e_{\varnothing}.
\]

Then

\[
\boxed{p(a)=v_a^{\mathsf T}G_Bv_a.}
\tag{A4}
\]

The product is an orthogonal projector in the Gram inner product. It represents the indicator of the output point `a`; all equality and positivity statements therefore follow directly from actual functions on the support.

### Oracle and bit costs

For Boolean quadratic coordinates `q_i`, the correlation oracle is

\[
\beta_S=2^{-N}\sum_x(-1)^{\sum_{i\in S}q_i(x)},
\]

an exact scalar quadratic Gauss sum. The order `|S|` does not increase the degree over `F_2`, so a query has polynomial cost in the original input size even when `S` is large. This is the critical access property; it is false for an arbitrary succinct Boolean verifier used as a single output bit.

At most `O(m r^2)` oracle values are sufficient to form all candidate Gram columns. A conservative implementation using a fresh dense solve for each candidate uses `O(m r^4)` rational arithmetic operations; incremental inverses can improve this, but are unnecessary for the polynomial-in-r claim.

Every correlation has denominator dividing `2^N` and magnitude at most one. Thus `2^N G_B` is an integer matrix with entries of magnitude at most `2^N`. Hadamard bounds give determinants and inverse entries with `O(r(N+log r))` bits. Cramer's rule gives the same polynomial bound for dependence coordinates. Products of `m` rational matrices and their input-pinning repeats have polynomial bit length in `N,m,r` and the original coefficients. Exact zero and sign decisions do not rely on floating-point tolerances.

Consequently, the construction, exact output masses, and zero-syndrome decision have runtime polynomial in `N,m,r`. The parameter `r` can be exponential, so this is an output-support-sensitive algorithm, not a general polynomial-time SAT theorem.

For witness recovery, pin input bits and repeat the same procedure on the restricted quadratic map. Restriction only removes possible output patterns, so `r` never increases. At each step choose a value with positive zero-syndrome mass. At most `N` calls give an original input witness. This part of the algorithm is also polynomial in the original `r`.

## 4. A support-sensitive bound on the required correlation degree

There is an additional quantitative connection between correlation order and finite support.

**Lemma 4.1 (null-design support bound).** A nonzero real signed measure on a Boolean cube that annihilates every monomial of degree at most `d` has at least `2^{d+1}` support points.

**Elementary proof.** At `d=0`, zero total mass requires at least two support points. For `d>=1`, choose a coordinate for which both support slices are nonempty; such a coordinate exists because zero total mass prevents a singleton support. Each slice annihilates all monomials of degree at most `d-1`: multiply those monomials by the chosen coordinate or by one minus that coordinate. By induction, both nonzero slices have at least `2^d` points. This proves the bound. Boolean monomials and Walsh polynomials span the same degree filtration over the reals.

**Corollary 4.2.** On any support of size `r`, degree-at-most `floor(log_2 r)` functions already span all real functions on that support. Therefore its actual Boolean moment matrix is flat by that degree.

If the evaluation matrix at degree `d` failed to have row rank `r`, a nonzero vector of row coefficients would give a signed measure on at most `r` points annihilating all such polynomials. For `d=floor(log_2 r)`, this contradicts `r<2^{d+1}`.

The numerical null-design bound is established prior work, not a new theorem of this round. Chang–Fang, arXiv:2510.13705v3, Corollary 4.3, proves the stronger support-shattering statement and explicitly identifies the usual Frankl–Pach support bound. Our application is the resulting log-support upper bound on actual-moment closure. The adaptive algorithm in Section 3 is stronger computationally because it avoids enumerating all low-degree modes.

## 5. Hankel/Christoffel route: exact scope and precision

Let `H=sum_i q_i`, interpreting each bit value as the integer zero or one, and let its distribution have `s` distinct energy values. If `mu_j=E H^j`, then

\[
M_d=(\mu_{a+b})_{a,b=0}^d
\]

is positive definite for `d<s` and first becomes singular at `d=s`. At that point its kernel is one-dimensional and generated by the monic polynomial

\[
g(t)=\prod_{e\in\operatorname{supp}H}(t-e).
\]

Indeed, `c^T M_d c=E p_c(H)^2`, and a nonzero degree-d polynomial vanishes on all s distinct points exactly when its degree permits it. Thus `g(0)=0` iff the original system has a zero-energy assignment. Exact support weights are recovered by a Vandermonde solve.

The Christoffel quantity

\[
\lambda_d(0)=\min_{p(0)=1,\deg p\le d}\mathbb E p(H)^2
\]

always obeys `lambda_d(0)>=alpha=Pr(H=0)`. Since a nonempty zero fiber has `alpha>=2^{-N}`, the strict certificate `lambda_d(0)<2^{-N}` proves unsatisfiability. A positive value before closure does not prove satisfiability. When zero is in the support, equality with `alpha` holds by degree `s-1`; when it is absent, degree `s` achieves zero.

In a singular Gram matrix, the algorithm must first check whether a kernel polynomial has nonzero constant coefficient. If so, normalize it to obtain `lambda=0`. Otherwise `e_0` lies in the range of the PSD matrix and solving `M v=e_0` gives `lambda=1/v_0`; the relevant scalar is independent of the chosen solution. The inspected `moment_energy_solver.py` handles this case correctly.

Moments through order `2s` can be obtained from constraint-parity correlations of order at most `min(2s,m)`. This gives a cost involving `sum_{j<=min(2s,m)} binom(m,j)`, not merely a matrix of dimension s. Exact moment numerators have `O(N+2s log(m+1))` bits, and the Hankel solves have polynomial bit cost.

**Precision correction that must be retained.** An additive tolerance such as `2^{-N}` is exponentially small, but specifying it needs only `O(N)` bits. It forces exponential samples for a naive uniform Monte Carlo estimator in rare-witness cases; it does not force exponential exact arithmetic or an exponential runtime for an algebraic coefficient oracle. The quadratic Gauss oracle is an explicit example where exact high precision is inexpensive per queried correlation. The remaining cost is the number of correlations or the dimension of the closed algebra.

### Euler differential-operator form of energy closure

Set

\[
Z(z)=\sum_x z^{H(x)}=\sum_{h\in\operatorname{supp}H}c_h z^h,
\qquad D=z\frac{d}{dz},\qquad c_h=|\{x:H(x)=h\}|>0.
\]

Because `D z^h=h z^h`, the minimal energy annihilator satisfies

\[
g(D)Z=0,\qquad
\frac{(D^jZ)(1)}{2^N}=\mathbb E H^j\quad(j\ge0).
\]

Conversely, `p(D)Z=0` implies `c_h p(h)=0` at every distinct monomial and hence `p(h)=0` on the complete energy support. Thus `g(t)=product_{h in supp H}(t-h)` is the unique monic polynomial of minimum degree among polynomials in the Euler operator annihilating Z. The Hankel annihilator and this Euler annihilator encode exactly the same finite energy measure.

The bound `s<=m+1` is formal dimension control, not a polynomial-time construction theorem. In fact the universal operator `product_{h=0}^m(D-h)` annihilates every such partition polynomial, independently of its degeneracies and satisfiability. It supplies neither the missing coefficient `c_0=Z(0)` nor the initial moments needed to select the actual solution. Computing the minimal annihilator by the moment route still costs the required correlation queries; merely displaying a differential equation of polynomial order does not make those data accessible.

### A strict comparison with the previous restricted preprocessing

Consider one Boolean block

\[
q_1=1+xy,\qquad q_2=1+xz+yz,\qquad q_3=q_1+q_2.
\]

The equations `q_1=q_2=0` are inconsistent: the first forces `x=y=1`, and then `q_2=1`. For any two bits u,v that are not both zero, the integer sum `u+v+(u xor v)` is two. Therefore `H=q_1+q_2+q_3`, with the outer sum over the integers, is identically two. For r disjoint blocks, `H=2r` identically. The moment algorithm certifies the annihilator `t-2r` using only moments through order two and hence constraint-parity correlations through order two.

The two independent polar forms are `xy` and `(x+y)z`. Their radicals are respectively `span(z)` and `span(x+y)`, with zero intersection. Their quadratic parts are independent, and the sole within-block equation relation is the zero polynomial `q_1+q_2+q_3=0`. Consequently there is no nonzero affine polynomial in the equation span. For r blocks, the equation span has nonlinear dimension `2r` and common polar radical zero. The Round 6 procedure consisting of affine equation-span consequences, affine substitutions, and common-radical elimination therefore does not reduce these parameters; its specified terminal Fourier sum has `2^(2r)` terms.

An invertible affine change of the input coordinates preserves the constant energy, the absence of a nonzero affine equation-span consequence, and the common-radical dimension. This is a valid separation between the two specified algorithms in this repository. It does not imply hardness for general algorithms: the unscrambled blocks are tiny contradictions, and stronger polynomial consequence searches or other SAT methods may exploit them. The term ElimLin here must mean the explicitly defined affine-consequence/substitution procedure, not an unrestricted polynomial proof system.

## 6. Flat Boolean pseudomoments and exact extraction

For real moments `y_U`, `|U|<=2d+2`, define

\[
G_d[S,T]=y_{S\triangle T},\qquad |S|,|T|\le d,
\qquad y_\varnothing=1.
\]

Assume `G_{d+1}` is PSD and `rank G_{d+1}=rank G_d=r`. Choose Gram vectors `v_S`; flatness makes all `|S|<=d+1` vectors lie in the span of the lower-degree vectors. Define `X_i v_S=v_{S triangle {i}}` for `|S|<=d`.

Shifted linear relations have the same squared norm as the original relations, because symmetric differences cancel the repeated index. Hence the map is well defined and isometric. Moment symmetry gives self-adjointness; consequently `X_i^2=I`. Moreover,

\[
\langle X_jv_S,X_iv_T\rangle
=y_{S\triangle T\triangle\{i\}\triangle\{j\}}
=\langle X_iv_S,X_jv_T\rangle,
\]

so all multiplication operators commute. Their joint spectral measure against `v_empty` gives an actual probability measure on the Boolean cube, with at most r positive atoms, reproducing all supplied moments. Positivity and zero expectations of clause-failure indicators force every positive atom to satisfy the clauses.

With rational moments, a rational Gram basis and Gram-self-adjoint multiplication matrices are sufficient. Sequential projectors `(I+/-X_i)/2` and exact Gram-norm tests extract an atom without computing an irrational orthonormal basis or numerical eigenvectors. The moment matrix's listed size and bit length are part of the input cost.

This is a conditional extraction result. Discovering such a feasible flat pseudomoment sequence remains nontrivial; rank-one feasible data already encode a satisfying assignment. It must be distinguished from Section 3, where the moment sequence is not searched for: it is the actual uniform-input output distribution and is computed by exact quadratic sums.

## 7. Approximate commutation and a supplied finite operator model

I independently checked the local-to-global statement proposed by the intrinsic-correlations branch. Let `rho` be a PSD trace-one matrix, and `X_1,...,X_n` real symmetric involutions of size r. Measuring them sequentially in a fixed variable order defines an actual classical distribution on assignments. For a clause c, let `epsilon_c` be its failure probability when only its variables are measured, in that order. Then

\[
\left|\Pr_{\rm global}(c\text{ fails})-\epsilon_c\right|
\le\frac12\sum_{\substack{i\in c,\ j\notin c\\j<i}}
\|[X_i,X_j]\|.
\tag{A5}
\]

**Proof with the constant.** For a clause variable, its failed-outcome Heisenberg map is `E -> P_i E P_i`, with `P_i=(I+sigma_i X_i)/2`. For an outside variable, the unconditioned map is `D_j(E)=(E+X_j E X_j)/2`. Delete the outside-variable maps from latest to earliest. In the comparison at j, the future effect contains only later clause projectors, each appearing at most twice. The commutator Leibniz rule gives

\[
\|[E,X_j]\|\le2\sum_{i\in c,i>j}\|[P_i,X_j]\|
=\sum_{i\in c,i>j}\|[X_i,X_j]\|.
\]

Also `||D_j(E)-E||=||[E,X_j]||/2`. Earlier maps are positive subunital contractions in operator norm, and taking the state expectation has norm at most one. Telescoping proves (A5). No almost-commuting-to-commuting approximation theorem is used.

If the sum of local failures plus these disturbances is strictly below one, the sequential distribution has expected number of violated clauses below one. An actual satisfying assignment can then be obtained deterministically by conditional expectations.

### Stronger algorithmic fact and explicit cost

Once the finite matrices themselves are supplied, the **actual global** expected violation count can be computed directly, without using the commutator estimate. For each clause, propagate failed-outcome maps at its variables and unconditioned dephasings elsewhere. This takes `O(m n r^3)` dense arithmetic for m clauses; it does not enumerate `2^n` outcomes.

Under a prefix, keep the unnormalized branch state. For each of the two next outcomes with positive mass, compute its conditional future violation expectation using the same per-clause propagation. Their weighted average equals the current conditional expectation, so one branch has no larger value. Iterating costs conservatively `O(m n^2 r^3)` arithmetic. At the final assignment the violation count is an integer below one, hence zero.

Rational inputs keep exact polynomial bit cost: denominators and numerators grow through only polynomially many matrix products; unnormalized states avoid unnecessary repeated division. A rational strict margin is compared exactly. If floating-point data are used instead, an explicit error budget relative to the strict margin is required; that variant is not established by the exact code.

Operator-norm bounds can be certified without a hidden oracle: verify `eta_ij^2 I-C_ij^T C_ij` is PSD, where `C_ij=[X_i,X_j]`, or use the rational maximum absolute row-sum bound because the commutator is skew symmetric. The implemented code uses the latter. A failed `<1` test means UNKNOWN, not UNSAT.

The model is supplied rather than efficiently discovered. A rank-one commuting model exists for any satisfying assignment, so existence alone is not an algorithmic breakthrough. The useful result is a sound conversion from a compact, dynamically controlled correlation model to an actual witness.

### The state can also be found inside the supplied operator family

The intrinsic-correlations branch subsequently strengthened the extraction interface. The exact global failure-effect matrix `K=sum_c E_c` satisfies `Tr(rho K)=E_rho H` for the sequential measurement distribution. A state of cost below one exists if and only if `K-I` is not PSD. This threshold condition is decidable by exact rational elimination and does not require an eigensolver.

For a symmetric rational matrix A, a negative diagonal provides a negative unit-vector direction. If every diagonal is zero and some off-diagonal is nonzero, a sum or difference of the corresponding unit vectors has negative quadratic form. Otherwise pivot on a positive diagonal d and recur on the Schur complement S. A negative direction w for S lifts by giving the pivot coordinate minus the off-diagonal pivot row applied to w, divided by d; the resulting quadratic form equals `w^T S w`. If S is PSD, so is A by the exact Schur identity. Thus the procedure either certifies PSD or returns a rational u with `u^T A u<0`.

Schur entries are ratios of minors of the original rational matrix, and the lifted direction has polynomial bit length by the same determinant bounds. The returned `rho=uu^T/(u^T u)` has exact cost below one and can be passed to conditional expectation extraction. This finds a state meeting the strict threshold. It neither computes the minimum eigenvalue nor promises a globally minimizing state. Discovering a useful small operator family remains unproved.

## 8. Exact affine twirling: small tails do not compute the invariant scalar

Let `D=2^N`, `N>=1`, and let `T` be uniformly random in `AGL(N,2)`. For fixed real functions f and g, use the uniform inner product. The group is two-transitive: any ordered pair of distinct inputs is mapped uniformly to an ordered pair of distinct outputs. Direct summation therefore gives

\[
\mathbb E_T\langle g,f\circ T\rangle=\mathbb E f\,\mathbb E g,
\qquad
\operatorname{Var}_T\langle g,f\circ T\rangle
=\frac{\operatorname{Var}(f)\operatorname{Var}(g)}{D-1}.
\tag{A6}
\]

For the second identity, center both functions. Equal-point image products average to `Var(f)`, while distinct-point products average to `-Var(f)/(D-1)`. The centered g coefficients sum to zero, leaving exactly (A6). This is the elementary two-transitive version of Schur-orthogonality suppression, with all normalization factors explicit.

Affine coordinate changes uniformly permute nonzero Fourier frequencies, up to phases. Hence

\[
\mathbb E_T W_k(f\circ T)
=\frac{\binom Nk}{D-1}\operatorname{Var}(f),\quad k\ge1,
\qquad \widehat{f\circ T}(0)=\mathbb E f.
\tag{A7}
\]

For a SAT indicator `f`, the invariant scalar is `alpha=#SAT/D`. Every affine scrambling preserves it. Projecting onto the constant representation does not supply an algorithm to compute that scalar from a succinct formula. The averaging theorem is true, but the coefficient-access obligation remains.

If there is just one satisfying assignment, `||f||_2=sqrt(alpha)=D^{-1/2}`. Thus even the zero function is an exponentially accurate L2 approximation while giving the wrong satisfiability decision. For the conditional classical witness density `f/alpha`, instead,

\[
\|f/\alpha\|_2^2=1/\alpha.
\]

Normalization restores a constant signal by introducing the reciprocal rare-event factor. This density is undefined on UNSAT inputs. Preparing a conditional witness state through verifier postselection has success probability alpha; its preparation or normalization cannot be assumed free. A coherent reversible verifier can be prepared efficiently, but its all-accepting output event has probability alpha.

For independent uniform samples, detecting a unique satisfying assignment by seeing one requires order D samples: the no-hit probability after L draws is `(1-1/D)^L`. This is a sampling-model statement, not a lower bound on algorithms using formula structure.

More generally, for a proposal q positive on the satisfying set S, the usual importance estimator `Z=f(X)/(D q(X))`, `X~q`, obeys

\[
\frac{\mathbb E_q Z^2}{\alpha^2}\ge\frac1{q(S)}.
\tag{A8}
\]

It follows from Cauchy–Schwarz on `sum_{x in S}1=D alpha`. A uniformly efficient proposal sampler with inverse-polynomial hit probability for every satisfiable formula would already give an RP SAT algorithm. The algebraic exact-moment algorithms above can evade this sampling limitation because they exploit the quadratic character structure rather than estimate each rare quantity by uniform sampling.

The earlier constant-gap local Gibbs readout does not contradict these observations. It moves the work into obtaining the Gibbs state or its local marginal. Observable support one alone does not imply accessible low-order dynamics or a cheap source distribution.

## 9. Primary sources and attribution scope

1. Ryan O'Donnell, *Analysis of Boolean Functions*, May 2021 author edition: https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf . Chapter 1 supplies Parseval, variance, and probability-density conventions; the noise-operator framework is also standard there. The twirling formulas above are proved directly, not quoted as a new group-theoretic theorem.
2. Fan Chang and Yijia Fang, *VC-Dimension vs Degree: An uncertainty principle for Boolean functions*, arXiv:2510.13705v3, 11 August 2026: https://arxiv.org/abs/2510.13705 ; accessible primary-paper PDF https://borowiecki.dev/pdf/2510.13705 . Corollary 4.3 and its following remark were inspected. They explicitly attribute the numerical null-design support bound to the Frankl–Pach tradition and prove the stronger shattering statement.
3. The supplied O–G–f archive is the source of the transfer question and the distinction among dictionary, metric, coefficient access, normalization, and tail estimates. Its broader collection of 59 papers was not independently re-audited in this task.

The adaptive Gram/multiplication construction is a finite moment-algebra realization using classical linear algebra; global novelty is not claimed. The Boolean flat-extension construction is a specialized form of established moment-problem machinery. Hankel/Prony and Christoffel methods, conditional expectations, and quadratic Gauss sums likewise have established antecedents. The contribution being audited is their precise assembly with the accessible quadratic-correlation oracle, complete readout, and charged costs.

## 10. Audit status

The main constructive claims in Sections 2–7 are mathematically sound under their explicit access, exactness, positivity, and size assumptions. The meaningful positive step is not a universal low-order truncation theorem: it is a fully constructed actual-moment quotient, together with exact support-sensitive readout and witness recovery. No bound making the resulting dimension polynomial for every SAT encoding has been proved.

The accompanying `audit_correlation_algebra.py` checks actual-moment closure, multiplication identities, exact output masses, the log-support degree bound, and affine-twirl identities on finite examples. Its results are sanity checks, while the preceding arguments prove the general statements. Any code-specific audit additions are recorded separately below.

### Executed independent checks

The independent audit script passed 40 arbitrary finite output distributions, 251 exact fiber probabilities, all multiplication identities, and the log-support degree bound. These distributions need not be quadratic, so they isolate the correlation-algebra logic from the Gauss backend. It also exhaustively averaged the full affine groups on one, two, and three input bits (2, 24, and 1,344 transformations respectively), verifying both the inner-product mean/variance identity and the Fourier-degree energy redistribution formula exactly. The machine-readable record is `audit_correlation_algebra_results.json`.

I also read `actual_gram_solver.py` and its tests in the Round 7 repository directory and independently reran the supplied suite: 47 finite algebras, 284 target fiber counts, 24 witness self-reductions, a 40-input-variable two-output-support example, and the safe basis-budget exception all passed. The inverse Schur update has the correct signs and denominator. Caching an exact dependence is valid after basis growth. The final multiplication matrices are rebuilt in the final basis, so cached earlier coordinates are not incorrectly reused. Input pinning preserves the original target syndrome and never enlarges the image. A budget exhaustion raises an exception and is never converted into UNSAT. No code defect requiring a correction was found in this cross-audit.

The supplied-operator implementation, including `negative_direction` and `extract_from_operators`, was read and its suite independently rerun. All 80 random rational models, 240 individual local-to-global bounds, 39 supplied-state witness extractions, 56 operator-family state-threshold witness extractions, 204 exact compression-leakage identities, and the contradictory-unit-clause control passed. The two explicit noncommuting examples also passed, including the example where direct global cost succeeds although the commutator sufficient bound exceeds one.

The energy/Hankel implementation was read for correspondence with the stated algorithm; its executed test record belongs to that research branch. The analytic audits above identify the important access and precision boundaries even when finite examples pass.
