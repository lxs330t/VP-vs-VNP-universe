# Round 7: correlation order, actual moment algebras, and certified Boolean readout

Date: 2026-11-25. Continuing the P-versus-NP decision line from Round 6.

**Status.** This round applies the supplied O–G–f/correlation-order framework to quadratic Boolean verification. It proves an exact adaptive correlation-algebra algorithm, a complementary energy-moment algorithm, precise compatibility limits, and a constructive local-to-global operator certificate. General P versus NP remains open. Flat extension, moment reconstruction, orthogonal polynomials and quadratic Gauss sums have established antecedents; the contribution recorded here is their explicit, audited combination with a computable quadratic-verifier interface, plus scoped algorithms and counterexamples. No global priority or Lean verification is claimed.

## 1. What is being transferred from the user's framework

The supplied `OGf_Research_Handoff_20261016(5).zip` emphasizes three exact identities, followed by an algorithmic cost analysis:

\[
\mathcal E Q_\lambda=P_\lambda\mathcal E,
\qquad \mathcal E^\dagger\mathcal E=K_{\mathcal E},
\qquad \mathcal E\mathcal L=\mathcal D\mathcal E.
\tag{1.1}
\]

Its GBS example combines a PNR–Hahn dictionary with a state-specific spectral envelope, Haar averaging, and an actual low-order estimator. Its Pauli example identifies Walsh characters with diagonal Pauli strings. Its R57 and noisy-propagation discussions explicitly distinguish formal order from invariant components, multiplication closure, conditioning and recoverable information. Those qualifications are essential here.

The transfer developed below is primarily through the **Gram matrix and the closure of the retained functions under the operations needed by the final readout**. A universal decay assumption for high-order terms is not made. The actual source-reading scope, archive hash and primary literature are recorded in [SOURCES_AND_PROVENANCE.md](SOURCES_AND_PROVENANCE.md).

### Three domains and several different degrees

Let an explicitly given quadratic Boolean map be

\[
Q=(q_1,\ldots,q_m):\mathbb F_2^N\longrightarrow\mathbb F_2^m,
\qquad \deg_{\mathbb F_2}q_i\le2.
\tag{1.2}
\]

General circuits have polynomial-size quadratic gate encodings; internal gate bits are included in \(N\). For example, AND uses \(z+xy=0\), NOT uses \(z+1+x=0\), and forcing the final output to accept uses \(1+o=0\), all over \(\mathbb F_2\). For each original circuit input, the internal gate values are uniquely determined. Thus satisfiability and satisfying counts are preserved, while the uniform density denominator becomes \(2^N\) on the enlarged encoding cube. Let \(X\) be uniform on this full \(N\)-bit cube and \(Y=Q(X)\). The task is to decide whether \(0\in\operatorname{im}Q\), and recover an assignment if so. A different target can be absorbed into the constants of the equations.

The input variables \(X\), constraint records \(Y\), and the final SAT bit are distinct function domains. In particular:

- \(\deg_{\mathbb F_2}q_i\) is Boolean algebraic degree.
- \(|S|\) in \(\chi_S(Y)=(-1)^{\sum_{i\in S}Y_i}\) is constraint correlation order, equivalently Pauli weight on the constraint-record register.
- Real Walsh degree on the original \(X\)-cube is another quantity. A quadratic \(q=\bigoplus_j x_{2j-1}x_{2j}\) can give a phase \((-1)^q\) of real Walsh degree \(N\).
- The final ground-state indicator is a product of all constraint projectors; a low-weight final physical readout after a computation does not bound its propagated correlation order.

This prevents a false identification of F2 quadratic degree with real two-body correlation order. The real moment/SOS formulations in the supplementary note use local real violation polynomials with their correct degrees.

## 2. An exact correlation interface whose coefficients can actually be computed

Define the constraint-parity correlations

\[
\beta_S=\mathbb E_X\chi_S(Q(X)).
\tag{2.1}
\]

For every explicitly specified subset \(S\), irrespective of its cardinality,

\[
\beta_S=2^{-N}\sum_x(-1)^{q_S(x)},
\qquad q_S=\bigoplus_{i\in S}q_i.
\tag{2.2}
\]

The polynomial \(q_S\) remains quadratic over \(\mathbb F_2\). Symplectic Gaussian elimination therefore computes \(\beta_S\) exactly in polynomial time. If \(r_S\) is its polar rank,

\[
\beta_S\in\{0,\pm2^{-r_S/2}\}.
\]

The sign and possible zero are also efficiently determined. These are classical quadratic Gauss sums, implemented and verified in Round 6. Thus this round has more than a formal spectral dictionary: it has a polynomial-cost oracle for **any one** constraint correlation. It does not follow that a sum over exponentially many subsets can be evaluated cheaply.

The normalized number of satisfying inputs is

\[
\alpha=\Pr[Q(X)=0]
=2^{-m}\sum_{S\subseteq[m]}\beta_S.
\tag{2.3}
\]

Equation (2.3) alone is the previous equation-space Fourier algorithm. The new question is how to avoid enumerating all its terms by recognizing relations among correlation functions, or by retaining only the algebra needed for the zero-energy readout.

## 3. The actual Gram matrix reveals the correct quotient

Let \(\mu_Q\) be the law of \(Y\), and define the pullback

\[
C_Qf(x)=f(Q(x)).
\]

Equivalently, \(\mathcal E_Qf=\sum_x f(Q(x))|x\rangle\langle x|\) is the measurement map for the degenerate syndrome PVM on the original input space. With normalized input trace and uniform reference measure on the output cube,

\[
\langle C_Qf,C_Qg\rangle
=\sum_y\mu_Q(y)\overline{f(y)}g(y).
\]

In the Walsh basis its Gram matrix is

\[
\boxed{G_{S,T}=\beta_{S\triangle T}.}
\tag{3.1}
\]

The matrix is positive semidefinite because these are actual moments, not a guessed pseudomoment sequence. Its kernel consists of functions vanishing on the attainable syndrome set

\[
\Omega_Q=\operatorname{im}Q.
\]

The quotient algebra is exactly the real function algebra on \(\Omega_Q\), with dimension

\[
r=|\Omega_Q|.
\tag{3.2}
\]

This directly realizes the framework's instruction to preserve the induced Gram and quotient by the invisible kernel. A high-order character can be identical, in this metric, to a low-order character. For duplicate constraints, for example, \(Y_1=Y_2\) implies \(\chi_{\{1,2\}}(Y)=1\): an order-two function is literally the constant function on the attained records.

### Exact limitation of a naive orthogonal-order transfer

Suppose the ordinary output Walsh order projectors \(Q_k\), including the constant sector, could be intertwined by \(C_Q\) with mutually orthogonal projectors on its image. Then the constant function would be orthogonal, after pullback, to every nonconstant character. Consequently

\[
\beta_S=0\quad(S\ne\varnothing),
\]

which is equivalent by Fourier inversion to \(\mu_Q\) being uniform on the entire output cube. Conversely, uniform output makes \(C_Q\) an isometry and permits this grading on its image. Hence

\[
\boxed{\text{Orthogonal standard-Walsh-order pullback grading}
\iff \mu_Q\text{ is uniform}.}
\tag{3.3}
\]

This does not contradict the ordinary Walsh–Pauli isometry on a full output-register Hilbert space. It concerns the **state-induced pullback metric** relevant to the actual verifier. Retaining the larger register leaves the state spectrum and its access cost to be analyzed instead.

### A separate generator obstruction

Let \(\mathcal L_m=\frac12\sum_i(I-\mathrm{flip}_i)\) be the standard output-cube noise generator. If \(\varnothing\ne\Omega_Q\ne\mathbb F_2^m\), there is no linear operator \(\mathcal D\) on the pullback image satisfying

\[
\mathcal D C_Q=C_Q\mathcal L_m.
\tag{3.4}
\]

Indeed, a hypercube edge joins some \(a\in\Omega_Q\) to \(b\notin\Omega_Q\). For \(f=\mathbf1_{\{b\}}\), \(C_Qf=0\), but \((\mathcal L_mf)(a)=-1/2\), contradicting (3.4). The ambient noise generator fails to preserve the invisible kernel. When the image is full, it can be transported algebraically, but its selfadjointness in the actual output metric forces uniform weights by detailed balance on the connected cube.

Other relation-adapted generators are not excluded. Their construction, compatibility and cost require a proof. Applying ordinary output noise as an auxiliary analytical operation remains possible, but it generally changes support and cannot be silently identified with a support-preserving reduction of SAT.

## 4. Constructive theorem: build the actual algebra by exact residual tests

The Gram structure gives an adaptive algorithm stronger than enumerating a predetermined correlation-order cutoff.

Maintain a linearly independent set of characters

\[
B=\{\chi_{S_1},\ldots,\chi_{S_d}\},\qquad S_1=\varnothing,
\]

in \(L^2(\mu_Q)\), with positive definite Gram matrix \(G_B\). For a candidate character \(\chi_U\), compute

\[
b_a=\beta_{S_a\triangle U},\qquad
\Delta_U=1-b^{\mathsf T}G_B^{-1}b.
\tag{4.1}
\]

Since every character has norm one, \(\Delta_U\) is exactly its squared distance to the retained span. Thus:

- If \(\Delta_U=0\), the candidate is already represented, with coordinates \(G_B^{-1}b\).
- If \(\Delta_U>0\), append it as a new independent direction.

Starting from the constant, test every product of a retained basis character with every singleton character \(Y_i\), that is \(U=S_a\triangle\{i\}\). Newly added basis elements are processed in the same way. A zero residual is a pointwise equality on \(\Omega_Q\), because every attainable syndrome has strictly positive mass.

**Theorem 4.1 (adaptive actual-correlation algebra).** For the explicit quadratic input (1.2), this procedure terminates with exactly \(r=|\operatorname{im}Q|\) basis elements. It constructs the multiplication matrices \(M_i\) for the output signs in time polynomial in \(N,m,r\), including exact rational bit cost. The target-fiber count and one original input witness are then computable within the same parameter dependence.

**Closure proof.** The retained space contains one and, at termination, is closed under every singleton character. It therefore contains every character product and hence every function on \(\Omega_Q\). Independence implies its dimension is exactly \(r\). There are at most \(r\) basis elements and \(mr\) generator products to process. At most \(O(mr^2)\) distinct correlation queries are needed. Each query is the polynomial Gauss computation (2.2). Exact Schur-complement updates or rational linear solves compute the residuals and multiplication matrices in polynomial time.

**Bit cost.** Every Gram entry is dyadic with denominator dividing \(2^N\). Multiplying a \(d\times d\) Gram matrix by \(2^N\) gives an integer matrix with entries bounded by \(2^N\). Hadamard bounds on its minors give \(O(d(N+\log d))\)-bit numerators and denominators for the relevant inverses and residual tests. Exact zero testing does not require exponentially many bits. The number of basis elements, not tiny dyadic denominators by themselves, is the potentially exponential resource.

The matrices satisfy

\[
M_i^2=I,\qquad M_iM_j=M_jM_i,\qquad
M_i^{\mathsf T}G_B=G_BM_i.
\tag{4.2}
\]

Let \(e_0\) be the constant-function coordinate vector. For a target \(b\in\mathbb F_2^m\), form

\[
v_b=\prod_{i=1}^m\frac{I+(-1)^{b_i}M_i}{2}\,e_0.
\]

It represents the target indicator, so

\[
\boxed{\Pr[Q(X)=b]=v_b^{\mathsf T}G_Bv_b,
\qquad \#Q^{-1}(b)=2^N v_b^{\mathsf T}G_Bv_b.}
\tag{4.3}
\]

No enumeration of the output points or irrational simultaneous diagonalization is required. The computation is a product of small rational projectors.

**Witness recovery.** Pin one original input bit at a time and count the zero branch. A pinning preserves quadratic degree and can only shrink the attainable syndrome set, so its support size never exceeds the original \(r\). Choose a branch with nonzero count, repeat, and verify the final assignment in the original equations. This adds a polynomial factor in \(N\).

The reference implementation is `actual_gram_solver.py`. An optional basis budget raises an explicit unfinished-computation exception; exceeding it never produces an UNSAT answer. This is an output-support-sensitive algorithm. The support may have size \(2^{\Theta(N)}\), so the theorem is not a polynomial-time SAT result in unrestricted input size.

### Relation to flat extension and prior algorithms

The mechanism belongs to the established moment/Hankel/border-basis tradition. Laurent–Mourrain prove sparse flat-extension theorems, and Mourrain's border-basis algorithms reconstruct quotient algebras from moment functionals. This round supplies a concrete exact moment oracle from quadratic Gauss sums, a Boolean involution readout, and input-witness self-reduction. The standard theory is not claimed as new.

If all characters of degree at most \(d\) are used instead, the familiar stopping condition is

\[
\operatorname{rank}G_{d+1}=\operatorname{rank}G_d.
\]

It certifies the same closure. A support of size \(r\) is interpolated by degree at most \(\lfloor\log_2r\rfloor\): a nonzero signed measure annihilating all degree-at-most-\(d\) functions has at least \(2^{d+1}\) support points. A short splitting proof and attribution to established null-design bounds are in the audit. The adaptive algorithm avoids enumerating an entire layer even when its characters have high raw order.

## 5. Smaller task algebra: reconstruct only the attained energies

Full syndrome recovery can retain more information than the decision needs. Define the integer-valued violation energy

\[
H(x)=\sum_{i=1}^m q_i(x)\in\{0,1,\ldots,m\},
\qquad s=|\{H(x):x\in\mathbb F_2^N\}|.
\tag{5.1}
\]

SAT asks whether zero is in this energy support. Let \(\nu_H\) be its distribution under uniform original input and form

\[
\mathsf H_k[a,b]=\mathbb E H^{a+b},\qquad 0\le a,b\le k.
\tag{5.2}
\]

This is another actual Gram matrix, now for the task-specific functions \(1,H,\ldots,H^k\). Its rank is \(\min\{k+1,s\}\). The first singular matrix is \(\mathsf H_s\), and its one-dimensional kernel gives the unique monic polynomial

\[
g(t)=\prod_{e\in\operatorname{supp}\nu_H}(t-e).
\tag{5.3}
\]

Consequently

\[
\boxed{\text{SAT}\iff g(0)=0.}
\tag{5.4}
\]

This is classical finite moment/Prony reconstruction with a specific computable correlation interface. Roots are found by testing the known integer range \(0,\ldots,m\); a rational Vandermonde solve recovers their exact masses. Input pinning only removes possible energies, so witness self-reduction preserves the parameter \(s\).

### The exact Krawtchouk bridge

For \(h=|y|\), define

\[
K_j(h;m)=\sum_{a=0}^j(-1)^a\binom ha\binom{m-h}{j-a}.
\]

The pointwise identity

\[
\sum_{|S|=j}\chi_S(y)=K_j(|y|;m)
\]

gives

\[
\boxed{C_j:=\sum_{|S|=j}\beta_S=\mathbb E K_j(H;m).}
\tag{5.5}
\]

Since these polynomials form a triangular degree basis, correlations through order \(2k\) determine (5.2). The explicit cost is

\[
\operatorname{poly}(N,m,s)
\sum_{j=0}^{\min(2s,m)}\binom mj.
\tag{5.6}
\]

The \((k+1)\)-dimensional radial Gram matrix does not by itself make its coefficients cheap: the combinatorial sum in (5.6) must be charged. This is an XP algorithm in the number of attained energies, not a general FPT or polynomial-time guarantee. A retained degree-one scalar sector and an exponentially expensive coefficient computation must never be conflated.

In fact, \(s\le m+1\) for every input. The full energy algebra therefore always has polynomial dimension, even on arbitrary encoded SAT instances. Its effective discovery and moment access, rather than an abstract dimension bound, are the unresolved resources. The fixed-\(s\) guarantee is meaningful because it bounds the number of correlation levels whose entries must be constructed.

### Return to the partition function

The same closure has an exact partition-function interpretation. Write

\[
Z_Q(z)=\sum_x z^{H(x)}=\sum_{e=0}^m c_e z^e,
\qquad D=z\frac{d}{dz},\qquad c_e=\#\{x:H(x)=e\}.
\]

Since \(Dz^e=ez^e\), the minimal energy polynomial in (5.3) satisfies

\[
\boxed{g(D)Z_Q=0,\qquad
2^{-N}(D^jZ_Q)(1)=\mathbb E H^j.}
\tag{5.6a}
\]

Conversely, a polynomial \(a\) satisfies \(a(D)Z_Q=0\) exactly when \(a(e)=0\) at every attained energy: distinct powers of \(z\) are independent and every attained coefficient \(c_e\) is positive. Hence \(g\) is the unique monic polynomial of minimum degree with this property. The zero-temperature coefficient is \(c_0\), so the minimal operator detects its presence by \(g(0)=0\). The universal operator \(\prod_{e=0}^m(D-e)\) annihilates every such partition function and gives no decision by itself. Minimality and the charged moment construction are essential. This is the same finite spectral reconstruction expressed in the partition-function language of earlier rounds.

### A concrete improvement over the preceding restricted solver

On each triple \((x,y,z)\), set

\[
q_1=1+xy,\qquad q_2=1+xz+yz,\qquad q_3=q_1+q_2.
\tag{5.7}
\]

The pair \((q_1,q_2)\) never equals \(00\): \(q_1=0\) forces \(x=y=1\), giving \(q_2=1\). Hence the triple is always one of the three weight-two words, and

\[
H=q_1+q_2+q_3=2
\quad\text{as an integer-valued function}.
\]

For \(t\) disjoint blocks, the energy is identically \(2t\). The first nontrivial energy Gram matrix is singular, and order-two correlations certify UNSAT. Each block attains all three weight-two syndromes, so the full syndrome support has size \(3^t\); the energy support has size one. The complete character-algebra algorithm therefore constructs a \(3^t\)-dimensional space, while the energy algebra closes in dimension one. The independent quadratic parts have dimension \(2t\), ElimLin finds no nonzero affine consequence, and the common polar radical is zero. Thus the Round 6 ElimLin/radical/Fourier fallback retains \(d_*=2t\) and sums \(4^t\) phases, while the energy-moment method uses only \(1+3t+\binom{3t}{2}\) Gauss queries.

An invertible affine input scrambling preserves these facts and the energy distribution. The moment algorithm does not require that scrambling or the block decomposition to be supplied: it computes the same moments directly from the scrambled quadratic coefficients. Arbitrary equation mixing can change the integer-valued energy, so this invariance claim concerns input changes only. The two current algorithms are complementary: small full syndrome support gives polynomial-in-\(r\) construction without enumerating all low-order modes, while the radial algorithm can avoid an exponentially large full support.

This compares two specified algorithms on a structured family. The original blocks are simple contradictions; their difficulty for one fallback is not a lower bound for other classical algorithms. It nevertheless supplies an exact, tested use of the new correlation-moment transfer rather than only a proposed analogy.

## 6. Stable readout: a Gram bound is not automatically a SAT certificate

The Christoffel quantity

\[
\lambda_k(0)=
\min_{p(0)=1,\ \deg p\le k}\mathbb E p(H)^2
\tag{6.1}
\]

obeys \(\lambda_k(0)\ge\alpha\), since the zero-energy atom contributes exactly \(\alpha\). It is an upper bound on satisfying density, not a positive witness certificate. When the moment matrix is invertible,

\[
\lambda_k(0)=\frac{1}{e_0^{\mathsf T}\mathsf H_k^{-1}e_0};
\]

the supplementary note and implementation handle singular matrices and the zero-value case explicitly.

Since a nonempty fiber has mass at least \(2^{-N}\),

\[
\boxed{\lambda_k(0)<2^{-N}\ \Longrightarrow\ \text{UNSAT}.}
\tag{6.2}
\]

Exact support reconstruction in Section 5 provides both YES and NO readouts. A positive nonsingular Christoffel value alone does not.

Chebyshev filters give a useful promise version: if YES instances have density at least \(\alpha_0\) and NO instances have energy at least \(\delta m\), a degree \(O(\delta^{-1/2}\log(1/\alpha_0))\) filter separates their Christoffel values, with endpoints and constants stated in [CORRELATION_FILTERS.md](CORRELATION_FILTERS.md). The number of required correlation modes and numerical margins remain part of the algorithm. For general SAT, the only automatic density guarantee is \(2^{-N}\), so this does not give a uniform low-order cutoff.

For the binomial reference measure, the exact Krawtchouk endpoint formula is

\[
\lambda_k(0)=\left(\sum_{j=0}^k\binom mj\right)^{-1},\qquad0\le k\le m.
\tag{6.3}
\]

It makes the normalization cost visible. The parity/code examples from Round 5 already show that extensive orders can agree while global consistency differs. They are reused as controls, not claimed again as a new discovery.

### Precision, sampling, and averaging are separate costs

An error tolerance \(2^{-N}\) needs only \(O(N)\) bits to represent. It can force exponentially many naive samples, but it does not by itself force exponentially many arithmetic operations. The exact Gauss interface is an example of a polynomial-cost way to obtain a single exponentially fine correlation.

If \(f\) is the SAT indicator under uniform input, \(\|f\|_2^2=\alpha\). For a unique witness, even the zero approximation has exponentially small \(L^2\) error while giving the wrong existential conclusion. A bound adequate for an inverse-polynomial additive expectation is not automatically adequate for distinguishing zero from \(2^{-N}\).

The audit also proves the exact affine-twirl formula, for \(D=2^N\) and uniform \(T\in\operatorname{AGL}(N,2)\):

\[
\mathbb E_T\langle g,f\circ T\rangle=(\mathbb Ef)(\mathbb Eg),
\quad
\operatorname{Var}_T\langle g,f\circ T\rangle
=\frac{\operatorname{Var}(f)\operatorname{Var}(g)}{D-1}.
\tag{6.4}
\]

Symmetry suppresses the nonconstant part but leaves the invariant scalar \(\mathbb Ef\), already the normalized SAT count. Its computation requires its own access argument. No worst-case SAT algorithm follows by importing a Haar-average tail estimate without that step.

## 7. What a useful approximate correlation compression must preserve

The independent intrinsic-correlation branch derives a precise algebraic leakage identity. Let \(Z_i\) be true commuting selfadjoint involutions (multiplication by original Boolean signs), and let \(P\) project onto a retained feature space. Put

\[
X_i=PZ_iP|_{P\mathcal H},\qquad L_i=(I-P)Z_iP.
\]

Then

\[
\boxed{I-X_i^2=L_i^*L_i,\qquad
[X_i,X_j]=L_j^*L_i-L_i^*L_j.}
\tag{7.1}
\]

These follow by inserting \(I=P+(I-P)\) in the true relations \(Z_i^2=I\) and \(Z_iZ_j=Z_jZ_i\). Exact multiplication closure is \(L_i=0\); it recovers commuting Boolean multiplication matrices. A small scalar tail for one observable does not imply these operator leakage bounds.

If \(\|L_i\|\le\varepsilon_i<1\), spectral rounding \(Y_i=\operatorname{sign}(X_i)\) yields involutions with

\[
\|Y_i-X_i\|\le\delta_i:=1-\sqrt{1-\varepsilon_i^2},
\quad
\|[Y_i,Y_j]\|\le2\varepsilon_i\varepsilon_j+2(\delta_i+\delta_j).
\tag{7.2}
\]

The matrices after spectral rounding are not automatically rational. The executable certificate theorem below takes explicit exact rational involutions, or requires separately controlled approximation margins; it does not claim arbitrary exact signs can be encoded by small rational matrices.

### A constructive local-to-global witness criterion

Suppose explicit small real symmetric involutions \(Y_i\) and a PSD trace-one state \(\rho\) are supplied. Measure variables sequentially in a fixed order using projectors \((I\pm Y_i)/2\). For each clause \(c\), let \(\epsilon_c\) be its failure probability when measuring only its variables in that order. Then

\[
\Pr_{\rm global}[c\text{ fails}]
\le\epsilon_c+
\frac12\sum_{\substack{j\notin c,\ i\in c\\j<i}}
\|[Y_i,Y_j]\|.
\tag{7.3}
\]

The proof deletes irrelevant dephasing channels in reverse order and bounds their disturbance to the future clause effect. Full details and an independent constant check are in the supplementary proof and audit.

If the sum of the right sides over all clauses is strictly below one, the global sequential distribution has expected integer violation count below one. A deterministic conditional-expectation procedure then constructs a satisfying assignment. Crucially, all global clause probabilities can be computed directly with the supplied matrices: fix the clause's failing outcomes and sum the other outcomes by their dephasing channels. This takes polynomially many matrix operations without enumerating all assignments. Conditional expectations under a prefix give a deterministic witness in polynomial time.

Commutators are a sufficient analytic certificate, not a necessary step in the extractor: the exact global expected violation count can be computed and used directly. Unnormalized rational branch states avoid division by exponentially small probabilities during the recurrence; the supplied bit lengths are charged. An exact rational implementation and tests are included.

The state can also be found inside a supplied rational operator family. Construct the global clause-failure effect matrix \(K=\sum_c E_c\), so \(\operatorname{Tr}(\rho K)\) is its actual sequential expected violation count. Then

\[
\exists\rho:\operatorname{Tr}(\rho K)<1
\quad\Longleftrightarrow\quad K-I\not\succeq0.
\tag{7.4}
\]

Exact rational Schur-complement elimination either verifies PSD or returns a rational vector \(u\) with \(u^{\mathsf T}(K-I)u<0\). The pure state \(uu^{\mathsf T}/(u^{\mathsf T}u)\) then meets the threshold and supplies a witness by conditional expectations. This is strict-threshold search, not exact minimum-eigenvalue computation. The straightforward costs are \(O(mnr^3)\) arithmetic to form the clause-cost matrix and \(O(mn^2r^3)\) for witness extraction; rational bit costs are polynomial in the explicit input. A failed threshold test returns UNKNOWN. The supplementary note proves and implements this refinement.

With access to true commuting operators and a true state whose energy is already below one, existence is immediate. Leakage bounds help justify and use an explicit small surrogate; they do not strengthen that elementary existence implication. Constructing the surrogate from an arbitrary SAT input, proving its size and obtaining its certificate remain unsolved. Dimension-one choices already encode ordinary satisfying assignments, so searching over all valid small surrogates cannot be assumed easy.

## 8. Relation to low-degree proof systems and remaining universal gap

Actual moments under uniform input, moments of an unknown satisfying distribution, and pseudoexpectations satisfying a finite set of consistency tests are different inputs. The first have the exact Gauss access used in this round. The second can hide the desired witness. The third define familiar moment/SOS relaxations and can remain feasible on unsatisfiable inputs until high degree.

Boolean flat extension reconstructs genuine assignments from a PSD moment matrix when the rank stops growing. The supplementary note proves this through commuting selfadjoint involutions, with rational coordinates and explicit joint-projector extraction. It is established moment theory. Finding a flat feasible matrix is an additional problem; rank-one search already contains SAT. Known linear-degree lower bounds for appropriate XOR/moment hierarchies delimit those proof systems, while XOR itself remains easy by Gaussian elimination. Such bounds do not prove P differs from NP.

The exact adaptive algorithm here is not making that rank-constrained search assumption: its Gram entries are the actual correlations of the given quadratic verifier. Its potentially large parameter \(r\) is paid in full. The energy version instead pays for the number of radial moments and their construction. Neither parameter is asserted to be a necessary measure of general decision difficulty. Round 6's easy product-orbit family can have exponentially many attainable syndromes and many energy values while still admitting a linear decision quotient.

## 9. Completed work, verification and next target

This round completed the following transfer chain:

\[
\text{quadratic verifier}
\longrightarrow \text{exact constraint correlations}
\longrightarrow \text{actual Gram/quotient}
\longrightarrow \text{multiplication or energy closure}
\longrightarrow \text{exact Boolean readout and witness}.
\]

It also identified a separate robust certificate chain:

\[
\text{controlled multiplication leakage}
\longrightarrow \text{small Boolean/commutation defects}
\longrightarrow \text{local-to-global sequential bounds}
\longrightarrow \text{deterministic witness extraction}.
\]

The implementation checks and independent audits are recorded in [README.md](README.md), [VERIFICATION.json](VERIFICATION.json) and [INDEPENDENT_AUDIT.md](INDEPENDENT_AUDIT.md). Finite exact tests support the implementations; the asymptotic statements rely on the proofs. The source attachment's unrelated open R57 all-order spectral-gap claim is neither assumed nor resolved here.

The next research target is a **task-specific, effectively constructed correlation module** that is smaller than the full syndrome algebra, more general than the few-energy case, and permits a certified zero-energy readout. It must include a way to compute the necessary coefficients and control closure/readout error at the actual decision margin. The leakage identities suggest what to measure; they do not furnish a universal bound.

One concrete intermediate question is whether a coupled family reached from circuit encodings admits a polynomial-size list of retained observables with low multiplication leakage on a computable low-energy state, or an exact compressed algebra for the ground-state indicator even when the full image and energy support are large. The construction cannot assume a satisfying state, a general semantic-equivalence oracle, or unverified sparse identities. A positive result on a specified nontrivial family, or a counterexample to its proposed closure, would be an appropriate next advance.

Proving a uniform polynomial construction for arbitrary SAT would establish P=NP. Establishing limitations of these particular algebras or certificates would describe their scope; an unrestricted P-versus-NP lower bound still needs an argument about all polynomial-time Boolean algorithms. This round establishes neither universal conclusion.
