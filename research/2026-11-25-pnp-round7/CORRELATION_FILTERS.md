# Round 7 branch: correlation order, actual energy moments, and a constructible spectral quotient

Date: 2026-11-25. Scope: a rigorous transfer of the uploaded O–G–f framework to Boolean quadratic feasibility. The positive result is an exact algorithm parameterized by the number of attained energies, with a constructive low-correlation interface. The moment, Christoffel, Krawtchouk, and Prony mechanisms are classical. Their explicit assembly here is a project derivation and implementation; global novelty is not claimed. P versus NP remains open.

## 1. What was read and what is actually being transferred

The uploaded archive is `OGf_Research_Handoff_20261016(5).zip`. The following source components were inspected: the formal O–G–f standard, algorithmic guarantee checklist, generators/special-functions dictionary, GBS–Hahn example, Walsh–Pauli example, low-order/BQP warning, state-adapted metrics, query-function distinction, and corrections/boundaries. The previous Round 5 dual-code construction was also read. We do not reproduce its already completed high-order indistinguishability theorem as a new result.

The transferable mechanism is:

1. Specify the function domain and operator embedding exactly.
2. Identify the spectral/representation grade and its Gram metric.
3. Construct retained coordinates from the actual input.
4. Prove a task-specific readout theorem with mode, precision, and normalization costs.

The Haar-average GBS tail estimate is not assumed for SAT inputs. No average over formulas, controls, or encodings is silently introduced. We use the uniform measure on **all assignments**, including violating assignments, so the construction is defined in both SAT and UNSAT cases. We never assume access to the unknown witness-conditioned measure.

## 2. Two different function domains for one SAT task

Let

\[
q_i:\mathbb F_2^N\to\mathbb F_2,\qquad \deg_{\mathbb F_2}q_i\le2,
\qquad i=1,\ldots,m,
\]

be explicitly supplied quadratic equations. Interpret their values as violation bits. Put

\[
Q(x)=(q_1(x),\ldots,q_m(x)),\quad
H(x)=\sum_{i=1}^m q_i(x)\in\{0,\ldots,m\}.
\]

The sum in the definition of H is an ordinary integer sum. Define

\[
\alpha=\Pr_{X\sim U_N}[H(X)=0]
=2^{-N}\#\{x:Q(x)=0\}.
\tag{2.1}
\]

SAT is exactly the assertion \(\alpha>0\). If nonzero, \(\alpha\ge2^{-N}\).

There are two valid interfaces, with different coefficient costs:

- On assignment space, the score is \(f_Q(x)=\mathbf1[Q(x)=0]\) and the reference state is uniform. Its order-zero Fourier coefficient is already \(\alpha\). Projecting an efficiently evaluable score onto the constant mode need not be efficiently computable exactly.
- On violation-label space, the score is the fixed delta function \(f(y)=\mathbf1[y=0]\), while the state is the pushforward law \(\nu_Q\) of \(Q(X)\). Here the score coefficients are known, and state coefficients can be accessed individually for quadratic systems.

Both descriptions are exact; switching between them must not erase the location of the difficult sum.

A reversible circuit can compute Q on uniform assignment bits, so samples from \(\nu_Q\) are easy. The zero-label event can still be exponentially rare. An exponentially small rational accuracy requires only polynomially many bits; it does not by itself prove computational hardness. Monte Carlo sample cost and the number of retained correlation modes are separate issues.

## 3. Exact Walsh–Pauli and Krawtchouk transfer

For \(S\subseteq[m]\), write

\[
\chi_S(y)=(-1)^{\sum_{i\in S}y_i},\qquad
\beta_S=\mathbb E_X\chi_S(Q(X)).
\tag{3.1}
\]

Under the computational PVM on m bits,

\[
\mathcal E f=\sum_y f(y)|y\rangle\langle y|,
\qquad \mathcal E\chi_S=Z_S.
\]

The embedding is an isometry between uniform-cube \(L^2\) and normalized Hilbert–Schmidt inner product. The positive bit-flip analysis generator

\[
\mathcal L f(y)=\frac12\sum_i[f(y)-f(y+e_i)]
\]

has eigenvalue \(|S|\) on \(\chi_S\), and intertwines with

\[
\mathcal D(A)=\frac12\sum_i(A-X_iAX_i)
\]

on diagonal operators. This is precisely the uploaded Walsh–Pauli dictionary, now on **constraint labels** rather than on input bits.

The distinction is material: degree at most two over \(\mathbb F_2\) does not imply small real input-Walsh degree. For example, the phase of \(q(x)=\sum_j x_{2j-1}x_{2j}\) over \(\mathbb F_2\) has real Fourier support reaching the full input weight. Our coefficient oracle below uses quadratic Gauss sums, not a false real-degree bound.

### Radialization by energy

For a radial score \(f(y)=h(|y|)\), the reference measure is \(\operatorname{Bin}(m,1/2)\), and the radial generator is

\[
\mathcal L_{\rm rad}h(r)
=\frac{m-r}{2}[h(r)-h(r+1)]
+\frac r2[h(r)-h(r-1)].
\tag{3.2}
\]

Its degree-j eigenfunctions are the unnormalized Krawtchouk polynomials

\[
K_j(r)=\sum_{a=0}^j(-1)^a\binom ra\binom{m-r}{j-a},
\]

with out-of-range binomial coefficients understood as zero. Equivalently,

\[
(1-z)^r(1+z)^{m-r}=\sum_{j=0}^m K_j(r)z^j.
\tag{3.3}
\]

Pointwise on the cube,

\[
K_j(|y|)=\sum_{|S|=j}\chi_S(y).
\]

Consequently the level sums

\[
C_j:=\sum_{|S|=j}\beta_S
=\mathbb E[K_j(H)]
\tag{3.4}
\]

are exactly the radial correlation coordinates of the actual energy law.

The zero-energy atom has the exact expansion

\[
\alpha=2^{-m}\sum_{j=0}^m C_j.
\tag{3.5}
\]

Partial sums need not be positive or constitute certified upper/lower bounds. The next sections replace an unsupported truncation by a positive Gram construction.

The Krawtchouk generating-function normalization is checked against DLMF §18.23.3: the DLMF polynomial is normalized by a factor \(\binom mj\) relative to (3.3). This is a classical association-scheme dictionary, not a new special-function identity.

## 4. Every retained coefficient is constructible, but radial dimension is not the cost

For any S,

\[
\beta_S=2^{-N}\sum_x(-1)^{\sum_{i\in S}q_i(x)}.
\]

The sum in the exponent is over \(\mathbb F_2\); it remains quadratic. Symplectic Gaussian elimination computes the exact integer character sum in polynomial time. Its normalized value is zero or \(\pm2^{-r/2}\), where r is the even polar rank. This uses the already verified Round 6 mechanism.

Therefore all \(C_j\) through degree d are constructible using

\[
\mathcal N(m,d)=\sum_{j=0}^{\min(d,m)}\binom mj
\tag{4.1}
\]

quadratic Gauss sums, plus polynomial overhead. A radial space of dimension d+1 does **not** imply only d+1 input computations: its aggregate coefficients are sums over (4.1) modes unless additional structure is proved.

The exact bridge to ordinary moments is

\[
\mathbb E\binom Ha
=2^{-a}\sum_{j=0}^a(-1)^j\binom{m-j}{a-j}C_j,
\qquad a\le m.
\tag{4.2}
\]

To prove it, expand each product \(\prod_{i\in A}y_i\) using \(y_i=(1-\chi_{\{i\}})/2\), then count how many size-a supersets contain a fixed S. Ordinary powers follow from

\[
H^r=\sum_{a=0}^{\min(r,m)}\left\{\begin{matrix}r\\a\end{matrix}\right\}a!\binom Ha.
\tag{4.3}
\]

All raw moments are rational with denominator dividing \(2^N\); their numerators have at most \(O(N+r\log(m+1))\) bits. Finite sums, rational Gaussian elimination, and the basis conversions have polynomial bit complexity in their explicit dimensions. The implementation uses exact integers and fractions.

## 5. A positive state-adapted hierarchy: Christoffel mass bounds

Let \(\mu_Q\) be the actual law of H under uniform X, and write \(u_j=\mathbb E H^j\), with \(u_0=1\). Define

\[
M_k=(u_{a+b})_{0\le a,b\le k}.
\tag{5.1}
\]

This is the state-adapted Gram matrix of \(1,H,\ldots,H^k\). It is positive semidefinite because

\[
a^{\mathsf T}M_ka=\mathbb E\left[\sum_{j=0}^k a_jH^j\right]^2\ge0.
\]

Define the endpoint Christoffel quantity

\[
\lambda_k(0)=\min\{\mathbb E p(H)^2:\deg p\le k,\ p(0)=1\}.
\tag{5.2}
\]

It obeys

\[
0\le\alpha\le\lambda_{k+1}(0)\le\lambda_k(0)\le1.
\tag{5.3}
\]

The first bound follows by retaining the atom H=0 in the nonnegative expectation. Inclusion of polynomial spaces gives monotonicity, and p=1 gives the last bound.

### Exact singular-matrix rule

If \(\ker M_k\) contains a vector z with \(z_0\ne0\), then the polynomial with coefficients z/z_0 has zero squared norm and value one at zero, so \(\lambda_k(0)=0\). Otherwise \(e_0\in\operatorname{range}M_k\). Solve \(M_kv=e_0\); then

\[
\lambda_k(0)=\frac1{e_0^{\mathsf T}v},\qquad
p_*\text{ has coefficient vector }\frac v{e_0^{\mathsf T}v}.
\tag{5.4}
\]

Nullspace choices do not change the denominator. This avoids assuming every moment matrix is invertible and avoids numerical pseudoinversion. It is the finite singular version of the classical Christoffel variational formula.

In particular,

\[
\boxed{\lambda_k(0)<2^{-N}\ \Longrightarrow\ Q(x)=0\text{ is UNSAT}.}
\tag{5.5}
\]

This is a sound early refutation rule because a nonempty solution set has uniform mass at least \(2^{-N}\). Conversely, **\(\lambda_k(0)>0\) is not a SAT certificate**: low-degree filters can have positive minimum norm even when the zero-energy atom is absent. A separate closure or promise is needed for a two-sided decision.

### What this transfers from O–G–f

Rather than imposing a fixed trace-orthogonal truncation, we adapt the Gram metric to the actual output energy distribution. The adaptation is not a free semantic oracle: its entries are explicitly computed using correlations through order 2k and cost (4.1). The measure used here is defined on all assignments, so it does not presume a satisfying assignment or the unknown partition-function normalization at zero temperature.

## 6. Constructive closure: few attained energies give an exact algorithm

Let

\[
s=\bigl|\{H(x):x\in\mathbb F_2^N\}\bigr|.
\]

There is always at least one attained energy, including when N=0 or m=0, and always \(1\le s\le m+1\). Let the distinct energies be \(e_1,\ldots,e_s\), with strictly positive probabilities \(w_1,\ldots,w_s\). This polynomial bound on the formal algebra dimension does not bound the cost of discovering it: the correlation enumeration in (6.3) can still require \(2^m\) terms.

**Theorem 6.1.** The first singular matrix in the sequence \(M_0,M_1,\ldots\) is \(M_s\). Its nullspace is one-dimensional and generated by the coefficient vector of

\[
g(t)=\prod_{i=1}^s(t-e_i).
\tag{6.1}
\]

Thus

\[
\boxed{Q(x)=0\text{ is satisfiable}\iff g(0)=0.}
\tag{6.2}
\]

**Proof.** A polynomial lies in the Gram kernel exactly when its squared norm is zero. Since every support weight is positive, this is equivalent to vanishing at every attained energy. A nonzero polynomial of degree less than s cannot vanish at s distinct points. At degree s, all annihilators are scalar multiples of (6.1). Therefore \(M_{s-1}\) is positive definite, \(M_s\) has rank s, and its one-dimensional nullspace has a nonzero leading coefficient. The constant term of its monic generator vanishes exactly when zero belongs to the actual support.

Minimality is essential for the SAT direction. Multiplying an arbitrary annihilator by t would otherwise introduce a false zero root. The first-singularity/rank test prevents this mistake.

**Theorem 6.2 (effective quadratic interface).** For a supplied quadratic Boolean system, its full energy distribution, exact zero count, and a witness when one exists can be obtained in

\[
\operatorname{poly}(N,m,s)\,
\sum_{j=0}^{\min(2s,m)}\binom mj
\tag{6.3}
\]

bit operations, with an additional polynomial factor for witness self-reduction. In particular this is an XP algorithm in the attained-energy count s. No FPT or universal polynomial bound is asserted.

**Algorithm and cost.** Increment k, computing only new correlation levels through \(\min(2k,m)\). Form M_k by (4.2)–(4.3). At its first singularity, normalize the kernel vector to a monic polynomial. Since all energies lie in \(0,\ldots,m\), evaluate g on this grid to list its roots. There are exactly s roots. Solve the s-by-s Vandermonde system

\[
u_j=\sum_i w_ie_i^j,\qquad j=0,\ldots,s-1,
\]

for the support probabilities. This recovers \(\alpha\) and hence the exact integer count \(2^N\alpha\). Finite rational linear algebra is polynomial in the already stated bit lengths. Correlation levels are cached, so the total number of scalar Gauss evaluations is (4.1) with d=2s, not the sum of fresh enumerations at every stage.

For a witness, pin one original input variable to zero and run the decision procedure on the restricted polynomials; choose that branch if satisfiable, otherwise pin it to one. Restriction preserves degree at most two. More importantly, the attained energies of a restricted H form a subset of the original attained-energy set, so the parameter never increases. After at most N stages, reconstruct and directly verify a witness.

### A finite observable algebra

This theorem has an operator interpretation useful for the user's framework. The algebra generated by H on the actual assignment space is

\[
\mathbb R[H]\cong\mathbb R[t]/(g),\qquad\dim\mathbb R[H]=s.
\]

Once closure is certified, multiplication by H is an s-dimensional self-adjoint operator in the actual Gram metric. In the basis \(1,H,\ldots,H^{s-1}\), let

\[
G=(u_{a+b})_{a,b<s},\qquad
B=(u_{a+b+1})_{a,b<s}.
\]

Then its multiplication matrix is \(C=G^{-1}B\); it satisfies \(GC=C^{\mathsf T}G\), has eigenvalues exactly the attained energies, and has characteristic polynomial g. A zero eigenvalue is then an exact existence readout. The closure certificate is what justifies replacing the original space by this small operator.

This is standard finite moment/Prony reconstruction applied through a new project interface. The dimension of the quotient is useful only together with the cost of constructing its Gram entries. We do not infer a cheap algorithm solely from a small matrix displayed after the fact.

### Partition-function differential closure

Define the unnormalized partition polynomial and the Euler differential operator by

\[
Z(z)=\sum_{x\in\mathbb F_2^N}z^{H(x)}
    =\sum_{e\in\operatorname{supp}(H)}N_e z^e,
\qquad D=z\frac{d}{dz},\qquad N_e=2^N\Pr(H=e)>0.
\]

**Corollary 6.3.** The monic attained-energy polynomial g of Theorem 6.1 satisfies

\[
\boxed{g(D)Z=0,\qquad 2^{-N}(D^jZ)(1)=u_j\quad(j\ge0).}
\]

Moreover, g is the unique monic polynomial of least degree whose corresponding polynomial in D annihilates Z.

**Proof.** The monomials satisfy \(D^jz^e=e^jz^e\). Consequently, for any polynomial p,

\[
p(D)Z=\sum_e N_e p(e)z^e.
\]

Distinct monomials are linearly independent and every displayed coefficient \(N_e\) is nonzero. Thus \(p(D)Z=0\) if and only if p vanishes at every attained energy, equivalently if and only if g divides p. Evaluating the identity for \(D^jZ\) at z=1 proves the moment formula. Positivity supplies the nonzero support coefficients and the same actual measure as in the Gram proof.

This minimality is within the class of operators p(D) with constant real polynomial coefficients. No minimal-order claim is made for more general differential operators with variable coefficients. Every such Z already has the input-independent annihilator \(\prod_{e=0}^m(D-e)\), of order m+1. That formal closure alone gives no SAT algorithm: discovering the minimal factor g and its zero root remains the substantive task, with the correlation costs stated above. The Gram construction identifies a task-specific differential closure from the accessible derivatives at z=1, and can then decide whether \(Z(0)>0\).

### A strict control against the previous restricted algorithm

For one triple x,y,z, define over \(\mathbb F_2\)

\[
q_1=1+xy,\qquad q_2=1+xz+yz,\qquad q_3=q_1+q_2.
\tag{6.4}
\]

The pair \((q_1,q_2)\) can never be 00: if \(q_1=0\), then x=y=1 and \(q_2=1+z+z=1\). Since \(q_3=q_1\mathbin{\oplus}q_2\), every output has exactly two one bits. Therefore

\[
H=q_1+q_2+q_3=2
\]

as an integer-valued function. For r disjoint triples, H=2r identically, and M_1 has kernel generated by t−2r. The new algorithm refutes the system using only order-two correlations, with

\[
1+3r+\binom{3r}{2}
\]

Gauss sums.

In contrast, the Round 6 ElimLin/radical preprocessing does not reduce it. The two independent polar forms in each block are xy and (x+y)z. Their radicals are respectively span(z) and span(x+y), with zero intersection. Their quadratic parts are independent, and the third equation is exactly their sum, so there are no nonzero affine combinations. Across r blocks the terminal nonlinear dimension remains 2r and the common radical is zero. The specified Fourier fallback therefore enumerates \(2^{2r}\) combinations.

An invertible affine change of the input variables preserves these facts and the constant energy. The moment algorithm does not need that change to be supplied: it computes the same actual energy law directly from the scrambled quadratic coefficients. More generally the law of H and its Gram matrices are invariant under every input bijection; affine bijections also preserve the efficient quadratic-phase coefficient oracle. Invertible equation mixing can change the integer-valued H, so no invariance under arbitrary logical rewriting is claimed. This gives an explicit strict comparison of **two restricted algorithms in the project**. The unscrambled instance is a product of tiny contradictions, so the example does not establish difficulty for general SAT solvers. Its role is to show that an actual-energy, state-adapted closure can detect a feature missed by pure equation-span and polar-radical preprocessing.

The example also separates radial closure from full output-algebra closure. Each block attains all three violation strings 110, 101, and 011, with probabilities 1/2, 1/4, and 1/4 respectively. Independent blocks therefore give 3^r distinct outputs, all of positive probability. The algebra of all output characters, restricted to this support, has dimension 3^r: the characters span every function on the Boolean output cube and hence on its support. By contrast, the algebra generated by the energy H has dimension one. Thus an algorithm that constructs the complete output algebra may need exponentially more dimensions than the radial algorithm, even though both start from the same tractable character coefficients. The latter can certify the required existential readout without constructing all joint output relations.

### Why the two-valued indicator shortcut is invalid

For every SAT verifier one can write a Boolean function \(H'=1-f_Q\) taking only two values. This does not put arbitrary SAT in the above tractable class: H' is generally not an explicitly given quadratic phase, and even its first moment already contains \(\alpha\). Re-encoding its circuit with quadratic auxiliary equations changes the total violation energy and can make its support large. The tractable coefficient interface and the small support parameter must hold for the **same explicitly supplied system**.

## 7. A quantitative promise theorem from Chebyshev filtering

There is also a useful bounded-order conclusion before exact closure. Suppose the input satisfies one of the promises:

- YES: \(\alpha\ge a\), where a known rational \(a\in(0,1]\) is supplied.
- NO: \(H(x)\ge\Delta\) for every x, with \(1\le\Delta\le m\).

For \(\Delta<m\), put

\[
c=\frac{m+\Delta}{m-\Delta},\quad
\theta=\operatorname{arcosh}c
=2\operatorname{artanh}\sqrt{\Delta/m},
\]

and define

\[
p_k(h)=\frac{T_k\bigl((m+\Delta-2h)/(m-\Delta)\bigr)}{T_k(c)}.
\tag{7.1}
\]

Then \(p_k(0)=1\), while for \(h\in[\Delta,m]\),

\[
|p_k(h)|\le T_k(c)^{-1}=\cosh(k\theta)^{-1}.
\]

Hence in NO,

\[
\lambda_k(0)\le T_k(c)^{-2},
\]

whereas in YES, \(\lambda_k(0)\ge a\). Any k satisfying \(T_k(c)^2\ge4/a\) therefore permits the exact test

\[
\lambda_k(0)>a/2\ \Rightarrow\ \mathrm{YES},\qquad
\lambda_k(0)\le a/2\ \Rightarrow\ \mathrm{NO}
\]

under the stated promise. One sufficient bound is

\[
k\ge\frac{\log(16/a)}{2\theta}.
\tag{7.2}
\]

The choice can be made without numerical arcosh: iterate the rational Chebyshev recurrence until the squared threshold holds. For \(\Delta=m\), use the degree-one filter \(1-h/m\), giving zero NO mass exactly.

For a constant gap fraction \(\Delta/m\), the order is \(O(\log(1/a))\). Fixed a therefore gives a polynomial algorithm via a constant number of correlation levels; inverse-polynomial a gives a quasipolynomial enumeration in the direct interface. For arbitrary SAT, the only universal density guarantee is \(a=2^{-N}\), and the cutoff can grow linearly with N even at a constant gap fraction. A promised inverse-polynomial density is not automatically available after circuit-to-quadratic encoding; unique internal gate values can introduce many auxiliary bits and exponentially reduce density under uniform extended assignments.

The bound is a constructive continuous-interval Chebyshev bound, not a claim of optimal approximate degree on the finite Boolean grid. Small-error OR approximation has a substantial prior literature; none of its optimality statements is needed for this theorem.

### Precision and sampling

The algorithm above uses exact quadratic Gauss sums, so exponentially small dyadic values can be handled with polynomial bit length. If moments are instead estimated with errors \(\varepsilon_j\), then for \(p(h)=\sum a_i h^i\),

\[
|\widehat{\mathbb E p(H)^2}-\mathbb E p(H)^2|
\le\sum_{i,j}|a_i a_j|\varepsilon_{i+j}.
\]

With uniform moment error \(\varepsilon\), this is at most \(\varepsilon\|a\|_1^2\). Whitening or changing polynomial coordinates does not remove this conditioning requirement. Uniform sampling detects a zero atom of mass a with sample cost of order 1/a, so an inverse-polynomial additive expectation guarantee alone does not decide exponentially rare satisfiability.

## 8. Two exact controls against universal low-order conclusions

### Binomial law

For independent uniform violation bits, H has the binomial law \(\operatorname{Bin}(m,1/2)\). The unnormalized Krawtchouk polynomials satisfy

\[
\mathbb E[K_i(H)K_j(H)]=\binom mj\mathbf1_{i=j},\qquad
K_j(0)=\binom mj.
\]

Thus the orthonormal endpoint kernel gives

\[
\boxed{\lambda_k(0)=\left(\sum_{j=0}^k\binom mj\right)^{-1},\qquad 0\le k\le m.}
\tag{8.1}
\]

The actual zero mass is \(2^{-m}\). At fixed k, the Christoffel bound is much larger, despite this being an elementary affine problem. A large required radial cutoff is not a lower bound on general decision complexity.

### Parity-conditioned cycle law and the Round 5 antecedent

Take cycle equations \(q_i=x_i+x_{i+1}+b_i\), with indices modulo m. Their violation distribution is uniform on the even or odd parity subspace according to \(\sum_i b_i\). All characters except the empty and full sets have zero expectation; the full-set coefficient is +1 or −1. Hence the two actual energy laws have identical moments through degree m−1, although the even case has two satisfying assignments and the odd case has none.

Consequently their actual Gram matrices M_k, Christoffel values, and any deterministic whitening based only on these matrices agree whenever \(2k<m\). This is a direct small control of the already established Round 5 dual-code mechanism. That earlier round also supplies bounded-degree linear-code controls with linear-order indistinguishability and an extensive NO energy gap; the same Gram implication applies whenever the matched correlation order exceeds 2k.

The conclusion is about methods whose instance-dependent information is restricted to the stated moments. The input equations themselves contain additional algebraic information; Gaussian elimination solves these affine systems. It is not a lower bound for all algorithms given the original formula.

## 9. Implementation and actual finite checks

The accompanying standard-library files are:

- `moment_energy_solver.py`: exact quadratic character sums, radial moment construction, singular-safe Christoffel minimization, adaptive first-singular energy reconstruction, exact count, and witness self-reduction.
- `test_moment_energy_solver.py`: fixed-seed independent truth-table comparisons and structural controls.
- `moment_energy_results.json`: executed output.

The implementation imports the packed-polynomial and scalar Gauss backend from the sibling `../2026-11-25-pnp-round6/quadratic_fourier_solver.py`, resolved relative to its own file. It has no external Python package dependency or scratch-directory dependency. From this Round 7 directory, run `python test_moment_energy_solver.py`; the test writes the exact JSON report alongside itself.

With seed 2026112509, the tests passed:

- 100 random quadratic systems;
- 1,060 exact power-moment checks;
- 480 Krawtchouk level identities;
- 580 Christoffel minimizers, monotonicity, and atom bounds;
- 25 witness self-reductions;
- 54 binomial endpoint formulas;
- 18 parity-Gram coincidences;
- 23 pointwise Chebyshev grid checks.

A two-energy example on 6 variables and 7 equations has support {0,4}, exactly 27 satisfying assignments, and closes after correlation order 4 using 99 Gauss sums. The 8-block constant-energy contradiction family has 24 variables and equations, H=16, and closes at order 2 using 301 Gauss sums. The previous restricted fallback has residual nonlinear dimension 16 on that family by the analytic argument above; it was not wastefully run through its 65,536 phase combinations for this comparison.

These tests validate finite algebra and code behavior. The general results rest on the proofs, and none establishes a complexity-class separation.

## 10. Attribution and primary sources

- User-provided O–G–f archive: especially `01_FRAMEWORK/FORMAL_STANDARD.zh.md`, `ALGORITHMIC_GUARANTEE_CHECKLIST.zh.md`, `GENERATORS_AND_SPECIAL_FUNCTIONS.zh.md`, `02_CASE_STUDIES/01_GBS_HAHN_EQUAL_SQUEEZING.zh.md`, `02_PAULI_WALSH_AND_NOISE.zh.md`, and `14_NOISY_PROPAGATION_AND_STATE_ADAPTED_METRICS.zh.md`. Its exact dictionary, norm, and access-cost distinctions are retained. This branch did not independently reprove every GBS theorem in the archive.
- NIST DLMF §18.23.3, Krawtchouk generating function: https://dlmf.nist.gov/18.23.E3 . The normalization difference is explicit above.
- Jean B. Lasserre, *A disintegration of the Christoffel function*, Comptes Rendus Mathématique 360 (2022), 1071–1079: https://www.numdam.org/item/10.5802/crmath.380.pdf . Equations (4)–(5) give the inverse-moment and variational descriptions. The finite singular case used here is proved directly.
- Stefan Kunis, Thomas Peter, Tim Römer, Ulrich von der Ohe, *A multivariate generalization of Prony's method*, Linear Algebra and its Applications, DOI 10.1016/j.laa.2015.10.023; author PDF https://www.mathematik.uni-osnabrueck.de/fileadmin/mathematik/documents/AG_Analysis/kunis/KuPeRoOh15.pdf ; arXiv:1506.00450. The annihilating-polynomial/moment mechanism is classical Prony theory. Our univariate positivity proof is self-contained.
- H. Buhrman, R. Cleve, R. de Wolf, Ch. Zalka, *Bounds for Small-Error and Zero-Error Quantum Algorithms*, https://arxiv.org/abs/cs/9904019 . This is contextual primary literature for small-error search/approximation; its sharper bounds are not premises of the Chebyshev theorem proved here.
- Previous project Round 5, Section 2, dual-code controls; Round 6, scalar Gauss evaluation and the affine/radical solver. Their existing results are used as antecedents and comparison algorithms, not relabeled as new.

The strongest completed lift is a **constructible state-adapted spectral quotient** under small attained-energy support, together with a fully charged correlation interface and a strict control against the previous restricted preprocessing. The unresolved general step is whether a useful low-dimensional quotient or task-specific atom certificate can be found for arbitrary SAT instances at polynomial total cost. A small radial dimension, an average-case physical tail bound, or a convenient change of metric does not supply that step by itself.
