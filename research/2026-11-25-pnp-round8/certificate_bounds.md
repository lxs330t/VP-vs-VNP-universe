# Round 8: target-specific Gram certificates, punctured images, and the decision invariant

Date: 2026-11-25. This branch audits a possible strengthening of Round 7: search for one relation excluding the target, instead of constructing the full correlation algebra. It gives a complete finite-dictionary certificate interface, an exact and quantitative obstruction on explicit easy quadratic systems, and a decision-only characterization of the minimal energy polynomial. These are restricted certificate statements, not lower bounds for all SAT algorithms. The punctured-cube mechanism has a Round 6 antecedent; the new contribution is its transfer to an actual quadratic output distribution, the Gram/approximation calculation, and the coupled-chain control.

## 1. A target relation can stop before full algebra closure

Let Q=(q_1,...,q_m):F2^N -> F2^m be an explicitly supplied quadratic map. For S subset [m], set

\[
\chi_S(y)=(-1)^{\sum_{i\in S}y_i},\qquad
\beta_S=\mathbb E_X\chi_S(Q(X)),
\]

where X is uniform on all N input bits. Each beta_S is an exact polynomial-time quadratic Gauss sum, as established in Round 6 and used in Round 7.

A sparse output-Walsh certificate is an explicitly listed polynomial with rational coefficients

\[
p(y)=\sum_{S\in B} a_S\chi_S(y)
\]

with distinct listed characters and all nonzero coefficients included. To exclude a requested target b, it suffices that

\[
p(b)\ne0,\qquad
\mathbb E p(Q(X))^2=0.
\tag{1}
\]

The expectation is nonnegative, and every input point has positive mass, so the second condition means p(Q(x))=0 for every x. If Q(x)=b were possible, this would contradict p(b) nonzero.

For K=|B|, this certificate is verifiable using at most K^2 values

\[
\mathbb E p(Q)^2=\sum_{S,T\in B}a_Sa_T\beta_{S\triangle T}.
\tag{2}
\]

Its verification cost is polynomial in N,m,K and the listed coefficient bit length. Repeated characters in the pairwise symmetric differences may be cached. There is no promise that the necessary K is small.

An approximate form is also sound. Since a nonempty target fiber has probability at least 2^-N,

\[
\boxed{\mathbb E p(Q)^2<2^{-N}p(b)^2
\quad\Longrightarrow\quad b\notin\operatorname{im}Q.}
\tag{3}
\]

The strict inequality is essential. All quantities can be computed exactly for a sparse rational p; exponentially small dyadic values do not themselves require exponentially many bits.

### The best certificate in a supplied dictionary

For an explicitly listed dictionary B, let

\[
G_B[S,T]=\beta_{S\triangle T},\qquad
v_B[S]=\chi_S(b),
\]

and define

\[
\lambda_B(b)=\min_{a^{\mathsf T}v_B=1}a^{\mathsf T}G_Ba.
\tag{4}
\]

If some z in ker G_B has z^T v_B nonzero, normalizing z gives lambda_B=0 and an exact refutation. Otherwise v_B lies in the range of the PSD Gram matrix. Solve G_B w=v_B; then

\[
\lambda_B(b)=\frac{1}{v_B^{\mathsf T}w},\qquad
a=\frac{w}{v_B^{\mathsf T}w}
\tag{5}
\]

is an optimizer. The scalar denominator is independent of the chosen solution. This is the same singular-safe Christoffel principle as Round 7, with an arbitrary explicit dictionary and target evaluation vector.

Thus a target-focused Gram algorithm may stop as soon as it finds a kernel relation whose value at the target is nonzero, without constructing all multiplication matrices. A positive lambda_B only supplies an upper bound on the target probability, and failure of (3) means UNKNOWN. The code accompanying this note implements this precise interface.

All rational linear algebra has polynomial bit complexity in the explicit dictionary size: beta entries have denominator dividing 2^N, and determinant bounds give polynomial-size fractions for Gram solves. The dictionary's discovery remains charged.

## 2. A general punctured-support lower bound

Let D=2^m and suppose a probability distribution mu has support exactly F2^m minus {0}. Assume

\[
\mu(y)\ge w_{\min}>0\qquad(y\ne0).
\]

**Theorem 2.1.** Any nonzero p with p(0) nonzero and p=0 on supp mu is a scalar multiple of the point indicator delta_0. Consequently its real Walsh expansion contains all D characters, each with nonzero coefficient, and has real output-Walsh degree m.

**Proof.** There is only one unconstrained value, at zero. Hence p(y)=p(0)delta_0(y). Fourier inversion gives

\[
\delta_0(y)=D^{-1}\sum_{S\subseteq[m]}\chi_S(y)
=\prod_{i=1}^m\frac{1+\chi_{\{i\}}(y)}2.
\tag{6}
\]

Every coefficient is 1/D. The factored expression on the right has linear circuit size; the theorem concerns an expanded Walsh list. It does not lower-bound arithmetic circuits, general feature representations or decision time.

**Theorem 2.2 (quantitative sparse approximation).** If p uses K distinct nonzero Walsh coefficients and p(0)=1, then

\[
\boxed{\mathbb E_\mu p^2\ge w_{\min}\left(\frac{D}{K}-1\right).}
\tag{7}
\]

**Proof.** Parseval on the uniform output cube and Cauchy--Schwarz give

\[
\sum_y p(y)^2=D\sum_{S\in B}a_S^2,
\qquad
1=\left(\sum_{S\in B}a_S\right)^2
\le K\sum_{S\in B}a_S^2.
\]

Subtract the contribution p(0)^2=1 and use the lower bound on all remaining masses. This proves (7). The argument also applies to arbitrary dictionaries of K distinct characters, because an optimizer may use fewer than K terms, only strengthening the bound.

Every proper character subdictionary has positive definite actual Gram: any zero-norm vector would give a nonzero vanishing function with fewer than D characters, contradicting Theorem 2.1. In particular, exact target-focused stopping cannot occur before all D characters have become available.

The support statement survives a common bijective Boolean reencoding of the output: a punctured cube remains punctured, and a point indicator has all D Walsh coefficients at any target point. Invertible affine output changes additionally preserve the quadratic-phase access interface. Input bijections preserve the output law; affine input bijections preserve quadraticity. No recognition algorithm for arbitrary reencodings is assumed.

## 3. An explicit quadratic source with a linear-size source certificate

For m>=2, write d=m-1, N=2d, and use input bits x_1,...,x_d,y_1,...,y_d. Define

\[
Q_i=x_i\quad(1\le i\le d),\qquad
Q_m=1+\sum_{i=1}^d x_i y_i,
\tag{8}
\]

where the displayed polynomial operations are over F2.

If x=0, the last output is one. If x is nonzero, x dot y takes both values as y ranges over the cube. Therefore

\[
\operatorname{im}Q=\mathbb F_2^m\setminus\{0\}.
\tag{9}
\]

The original zero system is immediately inconsistent: the first d equations force x=0, while the last becomes 1=0. In fact there is a formal polynomial identity over F2,

\[
\boxed{1=Q_m+\sum_{i=1}^d y_iQ_i.}
\tag{10}
\]

This is a degree-two Nullstellensatz refutation with O(m) written monomials. No Boolean field equations are needed for this identity. It contrasts with the unavoidable 2^m terms in an expanded output-Walsh refutation of the same target. The two systems retain different information: (10) uses source variables as multipliers; an output-only vanishing function must distinguish a single missing output point.

### Exact actual law and optimal finite-dictionary value

Let a=e_m be the last-coordinate unit vector. The output law is

\[
\mu(0)=0,\quad\mu(a)=2/D,\quad
\mu(y)=1/D\quad(y\ne0,a).
\tag{11}
\]

Thus, as measures, mu=uniform-D^-1 delta_0+D^-1 delta_a. Its correlations are

\[
\beta_\varnothing=1,\qquad
\beta_S=\begin{cases}-2/D&m\in S,\\0&m\notin S,\ S\ne\varnothing.\end{cases}
\tag{12}
\]

For a dictionary B of size K, let k_0 count its characters not containing m, and k_1 count those containing m. Then k_0+k_1=K and

\[
\boxed{
\lambda_B(0)=
\frac{D^2-4k_0k_1}{D(KD+4k_0k_1)}.
}
\tag{13}
\]

To prove it, let v be the all-ones vector and w_S=chi_S(a). The Gram is

\[
G_B=I-D^{-1}vv^{\mathsf T}+D^{-1}ww^{\mathsf T}.
\]

Under v^T c=1, its quadratic form is c^T(I+ww^T/D)c-1/D. Sherman--Morrison inversion gives

\[
v^{\mathsf T}(I+ww^{\mathsf T}/D)^{-1}v
=K-\frac{(k_0-k_1)^2}{D+K},
\]

whose reciprocal minus 1/D is (13). This argument also covers the full dictionary, where the result is zero. It implies

\[
\lambda_B(0)\ge\frac1K-\frac1D,
\]

with equality for a balanced dictionary k_0=k_1. To pass the universal certificate threshold 2^-N=4/D^2, a dictionary must satisfy

\[
K>\frac{D^2}{D+4}=D-4+\frac{16}{D+4}.
\tag{14}
\]

Thus even approximate sparse Gram refutation at the required existential scale needs almost the entire character set. This is not an oracle-query lower bound: the source formula exposes the short identity (10), and its correlations themselves obey the easily derived aggregate formula (12). An algorithm exploiting those source relations can succeed immediately.

### Relation to the existing punctured-cube result

Round 6 already used a punctured cube to separate expanded ANF elimination from short circuits, and explicitly warned that the predicate is easy. The singleton-indicator mechanism here is the same established elementary mechanism. New for this branch are the explicit quadratic pushforward law (8)--(12), its target-Gram optimum (13), and the exact decision-margin bound (14). In a real Walsh expansion, a translated singleton still has all D coefficients, unlike the real/Boolean monomial sparsity change under translation discussed in Round 6.

## 4. A coupled chain that also defeats the preceding affine/radical preprocessing

The root branch proposed a stronger control using the Round 7 local generator

\[
\phi(x,y,z)=(1+xy,\ 1+xz+yz)\in\mathbb F_2^2\setminus\{0\}.
\]

Its labels 10,01,11 have respectively 2,2,4 source preimages. On t independent triples, denote the two outputs by a_i,b_i and form the coupled output

\[
Q=(a_1,\ b_1+a_2,\ b_2+a_3,\ldots,b_{t-1}+a_t,\ b_t)
\in\mathbb F_2^{t+1}.
\tag{15}
\]

Let e_1,...,e_{t+1} be the output basis and

\[
h_t=e_2+\cdots+e_t,
\]

with h_1=0. Then

\[
\boxed{\operatorname{im}Q=\mathbb F_2^{t+1}\setminus\{h_t\}.}
\tag{16}
\]

This identity has a short source-aware merging proof. Suppose U and a two-dimensional V intersect in W={0,w}, and a lies in U. Then

\[
(U\setminus\{a\})+(V\setminus\{0\})
=(U+V)\setminus\{a+w\}.
\tag{17}
\]

For an output z whose V/W component is zero, the only surviving choice in V intersect (z+U) is w; precisely z=a+w would require the forbidden first summand a. For the other V/W component, there are two nonzero V choices, and at most one makes the U summand equal a. Hence every other z is attainable. Apply (17) successively to V_i=span(e_i,e_{i+1}), whose intersection with the preceding span is span(e_i), to obtain (16).

Translate the final output by h_t, obtaining Q'=Q+h_t. Its image is the punctured cube at zero. It has N=3t input bits and m=t+1 output bits.

### Fiber lower bound and nearly-full approximate certificates

Every local label has at least two preimages. Every attainable global label has at least one label decomposition, so every nonempty Q' fiber has size at least 2^t:

\[
\mu_{Q'}(y)\ge2^{-2t}\qquad(y\ne0).
\tag{18}
\]

The minimum is attained. At the last output coordinate equal to zero, the last local label must be 10, which has exactly two preimages. Starting from a smallest fiber of the preceding chain and adjusting its last shared coordinate gives a smallest fiber of the next chain. Induction from t=1 gives exactly 2^t preimages.

Theorem 2.2 therefore yields, for D=2^{t+1},

\[
\lambda_B(0)\ge2^{-2t}\left(\frac{D}{K}-1\right).
\tag{19}
\]

For the generic nonempty-fiber threshold 2^-N=2^-3t, any successful approximate certificate must have

\[
K>\frac{D}{1+2^{-t}}
=D-2+\frac{2}{2^t+1},
\]

and hence

\[
\boxed{K\ge2^{t+1}-1.}
\tag{20}
\]

An exact vanishing certificate requires all 2^{t+1} characters. The target-focused early-stopping idea therefore remains exponential on this coupled family in the stated expanded dictionary model.

The nearly-full requirement in (20) uses the generic threshold 2^-N. Once the stronger minimum-mass statement (18) has itself been established, a sound certificate may instead test whether E[p(Q')^2] < 2^-2t p(0)^2. For this improved test, (19) requires only K>D/2. That is still exponential in t, but (20) must not be transferred to the improved threshold. The support-merging argument proving (18) already also identifies the missing target directly.

### Why the preceding restricted preprocessing does not explain away this control

The two local quadratic parts xy and (x+y)z are independent. All 2t local quadratic parts remain independent across blocks. Every nonzero combination of the t+1 output rows of (15) therefore has a nonzero quadratic part: the wiring rows are independent. Consequently the output equation span contains no nonzero affine consequence.

For the common polar radical, the first output forces the first block into the radical of xy, the last output forces the last block into the radical of (x+y)z, and each internal output forces its two separate blocks into their respective radicals. Together, every block lies in the intersection of the two local radicals. These are span(z) and span(x+y), whose intersection is zero. Thus the full common radical is zero. Adding h_t only changes constants. Invertible affine input changes preserve these facts.

The specified Round 6 affine-consequence/common-radical/Fourier routine thus retains t+1 nonlinear equation directions and its fallback enumerates 2^{t+1} phases. The full Round 7 output algebra has dimension 2^{t+1}-1. The integer energy of Q' attains every value 1,...,t+1, so its minimum energy polynomial is product_{e=1}^{t+1}(u-e). The generic Round 7 moment construction reaches correlation order m and enumerates the full level set. Meanwhile the source-aware relation (17) describes the support and a witness section succinctly. The root branch develops that constructive merging algorithm separately.

These are comparisons of specified methods. The short support-merging proof prevents their exponential costs from being interpreted as intrinsic decision hardness.

## 5. The minimum energy polynomial is a decision-complete target

For any supplied quadratic system, define the integer energy H_Q=sum_i q_i and the monic polynomial

\[
g_Q(u)=\prod_{e\in\operatorname{im}H_Q}(u-e).
\tag{21}
\]

Its degree is at most m+1. Each coefficient is bounded in magnitude by product_{e=0}^m(1+e)=(m+1)!, so its entire coefficient list has polynomial bit length in m. This is an output-size statement, not a construction algorithm.

**Theorem 5.1.** The following assertions are equivalent:

1. P=NP.
2. There is a deterministic polynomial-time algorithm returning g_Q, as an exact coefficient list, for every explicitly supplied quadratic Boolean system Q.

**Proof, 2 implies 1.** Encode a Boolean circuit by quadratic gate equations, including an accepting-output equation, as in Round 7. This has polynomial size and preserves satisfiability. It is satisfiable exactly when zero is an attained energy, equivalently g_Q(0)=0. Thus the assumed algorithm decides Circuit-SAT in polynomial time.

**Proof, 1 implies 2.** For each e=0,...,m, the language

\[
L=\{(Q,e):\exists x\ H_Q(x)=e\}
\]

belongs to NP: the assignment x is a polynomial witness, and every q_i and their integer sum are evaluated in polynomial time. Under P=NP, test these m+1 energies deterministically in polynomial time. Multiply the corresponding linear factors to return g_Q. Its coefficient bound above keeps exact integer arithmetic polynomial. The procedure computes energy support, without computing any energy multiplicity.

This equivalence is an elementary decision-support reformulation, not a new characterization claimed by priority and not an algorithm for P=NP. Its value for this project is that it identifies a precise target which need not recover the full distribution. The Round 7 moment method does recover weights after support reconstruction; that extra ability is not required in Theorem 5.1. No implication from P=NP to exact polynomial-time #SAT is used.

The Euler identity from Round 7,

\[
g_Q\left(z\frac{d}{dz}\right)Z_Q(z)=0,
\]

therefore provides an exact decision-complete object when minimality is preserved. The universal annihilator product_{e=0}^m(D-e) has short description but includes zero whether or not it is attained; it does not meet the requirement.

### Certifying a proposed minimum relation

Witnesses for each listed root show that the proposed roots are attained. There are only m+1 possible roots, so these witnesses have polynomial total size. Proving that no additional energy is attained is a separate universal statement. A bare short polynomial g, or a factored ground-state indicator, does not certify that statement. A source-derived algebraic identity, a complete support-merging algorithm, or another sound certificate is needed.

This is the same distinction between proof size, proof checking and proof search emphasized by Cook--Reckhow. Polynomially checkable certificate systems for all UNSAT instances would require their own size/completeness theorem. The sparse output-Walsh system here is already shown not to be polynomially bounded, while other systems may exploit (10) or (17).

## 6. Relation to algebraic proof systems and sources

The source identity (10) is a standard Nullstellensatz certificate: a polynomial combination of the input equations equals one. It is not the same representation as a real polynomial in the output signs. Source multipliers retain information which is erased by passing to the output relation alone. The factored formula in (6) exists on every target, but checking that it vanishes after composition with an arbitrary Q is precisely the original UNSAT question; its short syntax does not give a general free identity test.

Primary literature inspected:

- S. A. Cook and R. A. Reckhow, *The Relative Efficiency of Propositional Proof Systems*, Journal of Symbolic Logic 44 (1979), 36--50. Author-hosted paper: https://www.cs.utoronto.ca/~sacook/homepage/cook_reckhow.pdf . Definitions 1.3 and Proposition 1.4 distinguish polynomial verification, polynomial proof bounds and NP membership. These source statements were read; no general lower bound is imported.
- S. R. Buss, R. Impagliazzo, J. Krajicek, P. Pudlak, A. Razborov and J. Sgall, *Proof Complexity in Algebraic Systems and Constant Depth Frege Systems with Modular Counting*, Computational Complexity 6 (1995/1996), 256--298. Author page: https://mathweb.ucsd.edu/~sbuss/ResearchWeb/nullstellensatz/index.html . The primary bibliographic record and abstract were inspected for the Nullstellensatz/polynomial-calculus setting. Its lower-bound theorems are not premises of the elementary identities proved here.
- Project Round 6, `PROJECTION_TRADEOFF.md`, Section 6, and the independent audit: punctured-cube degree/expanded-ANF versus short-circuit controls.
- Project Round 7, `ROUND7_REPORT.md` and `CORRELATION_FILTERS.md`: actual quadratic correlations, singular-safe Christoffel optimization, minimum energy polynomial and exact input-pinning algorithms.

Theorem 2.1 is the elementary singleton Fourier identity. Theorem 2.2 follows from Parseval and Cauchy--Schwarz. The explicit distributions, target-Gram formula, coupled-chain transfer and decision-support characterization are self-contained project derivations; a comprehensive global novelty search for these formulations was not completed.

## 7. Verification and interpretation

`certificate_solver.py` provides exact rational certificate verification and dictionary-constrained optimization. `certificate_verify.py` compares these against finite input enumeration, checks the punctured pushforward law, the explicit Gram formula, the coupled chain image and minimum fibers, the sparse approximation bound, and the root set of the support polynomial. Exact results are recorded in `certificate_results.json`.

The implementation only accepts explicit dictionaries; it does not search arbitrary factored functions or all proof systems. A failed certificate returns UNKNOWN. The general conclusions are supplied by the proofs, while finite checks validate the formulas and code behavior.

The useful research constraint is now sharp: preserving only a small expanded list of output correlations cannot cover even these easy coupled systems. A successful next representation should retain the composition of local support relations, exploit algebraic source identities, or construct task-specific aggregate observables with their coefficient access certified. The boundary-message and punctured-subspace algorithms developed in the other Round 8 branches are concrete ways to retain that composition.
