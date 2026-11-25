# Round 4 — Thermodynamic masking, finite-temperature SAT, and analytic continuation

Date: 2026-11-25. Continuation of Round 3's SWAP_PURITY_AND_CANCELLATION.md. Status: analytic proofs and small exact checks; P versus NP remains open. All logarithms are natural unless indicated. The intended distinction is between the input Hamiltonian, a universal truncated thermodynamic summary, and unrestricted computation on the input.

## 1. Decision interface and one-dimensional masking

For a 3-CNF with n variables and m clauses, write h_i(x)=1-C_i(x) in {0,1}, H=sum_i h_i, Z(t)=sum_x t^H, t=exp(-beta). SAT iff Z(0)>0 (0^0=1). The free energy obeys E_min-n log(2)/beta <= -log Z/beta <= E_min. This is standard.

For any L>=2 split a residual h into r_1=y_1, r_j=y_{j-1} XOR y_j (2<=j<L), r_L=y_{L-1} XOR h. Given h, the map y -> r is bijective onto length-L strings with XOR h, by prefix sums. Thus with u=(1-t)/(1+t), the local partition function is ((1+t)^L/2)(1+(-1)^h u^L). The whole normalized partition polynomial is
P_{Phi,L}(u)=2^{-n} sum_x prod_i [1+(-1)^{h_i(x)}u^L].
It is congruent to 1 modulo u^L, and P(1)=2^{m-n} #SAT. For equal n,m and 0<=u<1,
(1-u^L)^m <= P <= (1+u^L)^m,
|log(P_Phi/P_Psi)| <= m log[(1+u^L)/(1-u^L)].
This explains exact Taylor indistinguishability and exponentially small finite-temperature signals, but the effective penalty ratio (1-u^L)/(1+u^L) tends to 1 at every fixed finite beta. The series/parity identity is elementary and not a priority claim.

## 2. Two-dimensional masking with a size-independent low-temperature penalty

For each residual introduce a disjoint square grid B_L=[-L,L]^2, L>=1, nearest-neighbor edges, boundary fixed to spin +1, K=(2L-1)^2 free spins. Let o be the center. Define
H_{h,L}(sigma)=sum_{vw in E(B_L)} (1-sigma_v sigma_w)/2 + (1-(-1)^h sigma_o)/2.
Boundary-boundary terms are identically zero but retained as uniform formal slots. All interactions are unit 0/1 energies; a 3-CNF residual gives at most 4-local interactions. Auxiliary occurrence degree <=5, original variable occurrence degree unchanged. Total size O(n+mL^2), explicit construction polynomial for polynomial L. Each zero-energy original assignment has exactly one auxiliary extension (all spins +1); no other zero-energy assignments occur. Thus the reduction is parsimonious at zero temperature.

### 2.1 High-temperature jet theorem

Normalize the partition polynomial by removing 2^K ((1+t)/2)^{|E|+1} from each gadget:
P_{h,L}(u)=2^{-K} sum_sigma prod_e(1+u sigma_v sigma_w)(1+u(-1)^h sigma_o)
=A_L(u)+(-1)^h u B_L(u).
The coefficient expansion of B_L inserts sigma_o; a contributing edge subset has odd incidence at o, even incidence at every other free vertex. Its component containing o must contain a boundary vertex (handshake lemma). Hence it contains a path of length >=L. Consequently B_L is divisible by u^L. The global normalized polynomial is
Ptilde_{Phi,L}(u)=2^{-n} sum_x prod_i [A_L(u)+(-1)^h_i(x) u B_L(u)].
For any two inputs with the same n,m,L, their difference and the difference of their local analytic logarithms are O(u^{L+1}) at 0. The proof also holds with independent formal coupling parameters for every edge and center term, in total degree <=L. The original-energy moments/cumulants of order <=L agree at beta=0, because the normalization factors are common and u(beta)=tanh(beta/2) is analytic at 0. This is not a claim about arbitrary local observable measurements, arbitrary couplings replacing the specified model, or access to the Hamiltonian itself.

### 2.2 Uniform Peierls estimate

In the standalone plus-boundary grid let p_L=Pr_beta(sigma_o=-1). Extend boundary spins by +1 outside the box. Disagreement edges on the dual square lattice form a finite even subgraph. A path from o to the exterior has odd intersection parity when sigma_o=-1. Decompose the dual subgraph into edge-disjoint simple cycles; at least one cycle encloses o by parity/Jordan separation. A specified such cycle gamma occurs with probability <=t^{|gamma|}: flip all primal spins inside it. No fixed boundary spins are inside, since each fixed boundary spin has a path of fixed spins to infinity and cannot cross a disagreeing edge. The flip is injective and lowers the energy by exactly |gamma|. A length-l cycle enclosing o crosses a horizontal ray from o within distance l, and a marked crossing plus orientation and non-backtracking walk gives at most 4 l 3^l possibilities. Union bound:
p_L <= sum_{l>=4}4 l (3t)^l.
For t<1/3 this is finite and tends to zero uniformly in L as t->0.

Let Z_B be the standalone grid partition function. Conditional on h=0 or 1 the full gadget partition functions are Z_B a and Z_B b, respectively,
a=1-p_L+t p_L, b=p_L+t(1-p_L), lambda_L=b/a.
The estimate proves sup_L lambda_L(beta)->0 as beta->infinity. Exact elimination yields
Ztilde_{Phi,L}(beta)=(Z_B a)^m sum_x lambda_L(beta)^{H_Phi(x)}.
Thus the effective penalty does not vanish at fixed sufficiently low temperature as distance L grows, unlike the chain. This is the key combination of delay and ordered-phase response.

## 3. Fixed-temperature NP-hardness despite a common high-order jet

Use the standard bounded-occurrence perfect-completeness Gap-3SAT theorem: constants delta>0 and occurrence bound B0 exist such that distinguishing SAT from min H>=delta m is NP-hard. Remove unused variables so n<=3m. Fix a sufficiently small positive dyadic t_*=2^{-B} (B an absolute integer) and beta_*=-log t_* such that -delta log lambda_L(beta_*) >=3 log 2+2 for all L. This follows from the uniform Peierls estimate. No exact evaluation of the grid magnetization is needed to choose a sufficiently large constant B.

Let Top denote m identically zero residuals with the same n,m,L. It is an allowed reference input (constant/unary local terms are allowed). Exact ratio:
R=Ztilde_Phi/Ztilde_Top=2^{-n} sum_x lambda_L^{H_Phi(x)}.
YES: log R>=-n log 2>=-3m log 2.
NO: log R<=delta m log lambda_L<=-(3 log 2+2)m.
An estimator of each absolute log partition function with additive error <=m/4 gives the log ratio within m/2, distinguishing at threshold -(3 log 2+1)m. Two oracle queries suffice. For any polynomially constructible polynomial L=L(m), this proves deterministic NP-hardness of such estimation at a single constant rational Boltzmann weight, on bounded-degree at-most-4-local Hamiltonians with identical jets through degree L at fixed n,m,L. The tolerance in log Z per physical variable is Theta(1/L^2) for L>=1 and n<=3m. For L=m, this is an explicit cubic-size family with linear-in-m jet indistinguishability. Randomized estimators give a randomized reduction, not an unconditional deterministic lower bound.

## 4. General analytic propagation lemma and Fisher-zero implication

Let P_L,Q_L be polynomials of degree <=D_L=poly(L) with P_L(0)=Q_L(0)=1, P_L-Q_L divisible by z^{L+1}. Suppose both are positive on [0,u_*], with u_*>0 fixed, and |log(P_L(u_*)/Q_L(u_*))|>=c0>0. Then the distance of some zero of P_L or Q_L to [0,u_*] is O(1/log L).

Proof: assume no zero within distance delta of that segment. On the convex delta-tube choose f=log P_L-log Q_L with f(0)=0. In the half-width tube the root expansion gives |f'|<=4D_L/delta. Integrating along straight segments gives |f|<=M=4D_L(u_*+delta/2)/delta. At 0, f has vanishing order at least L+1. With r=delta/4, maximum modulus applied to f(z)/z^{L+1} gives sup on radius r <=M 2^{-(L+1)}. Move centers along [0,u_*] in steps of length <=r/2. The new radius-r/2 disk lies in the preceding radius-r disk, while the new radius-2r disk lies in the half-width tube. Hadamard three-circle at radii r/2,r,2r therefore replaces an estimate M exp(-a) by M exp(-a/2). After J=ceil(8u_*/delta) steps,
|f(u_*)| <= M exp[-(L+1) log(2)/2^J].
For delta=C/log L and C>16u_* log 2, 2^J=O(sqrt L), M=poly(L) times O(log L), contradicting the constant signal for large L. The argument also rules out every fixed-width common tube. Apply to P_{0,L}, P_{1,L} from Section 2, whose degree is O(L^2), with ratio lambda_L at fixed u_*=(1-t_*)/(1+t_*). For NO instances relative to Top with m polynomial in L the same logic applies to the global polynomials. This is an abstract upper bound on zero distance, not an optimal Fisher-zero scaling result or a lower bound against all analytic continuation algorithms.

## 5. Deterministic equivalence to P=NP (upper direction)

The NP-hardness above has a converse under P=NP, which can be proved with a self-contained coarse approximate counting lemma (standard hashing ideas, not a new approximate counting classification). At dyadic t=2^{-B}, let R0 be the number of unit energy terms and N the number of physical free bits. The set S of pairs (x,y), y in {0,1}^{B R0}, for which the first B H(x) bits of y are zero, is polynomial-time recognizable and nonempty. Its cardinality is M=2^{B R0}Z(t). The input length d=N+B R0 is polynomial.

For any nonempty P-recognizable set S subset {0,1}^d and k in [0,d], ask if there exist ell=d+2 affine binary maps h_j:{0,1}^d->{0,1}^k whose images of S cover the codomain. This is the Sigma_3 predicate exists maps, forall target b, exists j and x in S with h_j(x)=b. If M>=2^k, pairwise independence of a random affine map gives, for each b, mean mu=M/2^k>=1 of the bucket size X and E X^2<=mu^2+mu. Cauchy-Schwarz gives Pr[X>0]>=1/2. For ell independent maps a fixed b is missed with probability <=2^{-ell}; union bound over all targets shows the cover exists. Conversely a cover implies 2^k<=ell M. For the largest passing k, floor(log_2 M)<=k<=log_2 M+log_2 ell. Apply to the Cartesian power S^p with p=100(d+2)^2, dimension pd, count M^p. Dividing the resulting k by p yields constant-error (<1/10 in log_2) approximation to log_2 M, in deterministic polynomial time with a Sigma_3 oracle. P=NP collapses the polynomial hierarchy, so under that assumption the algorithm is deterministic polynomial time. Subtract B R0 and convert to natural logs with polynomial precision. In particular P=NP iff the fixed-temperature estimator in Section 3 exists in deterministic polynomial time. This equivalence is a reformulation, not a proof of either side.

## 6. Return to the original rank-two positive coefficient reader

For any bounded-arity weighted Boolean CSP with r local factors w_i(tau)>=0 (all variables covered; otherwise include the known factor 2 per unused variable), build a conflict graph G. A vertex (i,tau) is one possible assignment to the scope of factor i. Make all vertices for the same i a clique, and join inconsistent assignments to overlapping scopes. Give (i,tau) the activity z w_i(tau). Independent sets have size <=r. Independent sets of size r correspond bijectively to complete assignments. Consequently
[z^r] Z_G(z w) = sum_x prod_i w_i(x|scope_i).
For t^h_i this is exactly the thermal partition function, including the masked Hamiltonian. Number of vertices <=r 2^arity, bounded degree if occurrence and arity are bounded. Exact coefficient extraction can be done by r+1 evaluations at nonnegative integer z and rational interpolation with polynomial bit costs for rational weights of polynomial bit length. Round 3's identity Lambda_G=M_G! 2^{|E(G)|} Z_G with M_G=|E(G)|+|V(G)| turns these into rank-at-most-two nonnegative coefficient-reader queries. This is a polynomial-time Turing reduction using exact queries; approximate interpolation is not asserted. Alternative single large-activity positive approximation: if all weights t^{h_i} are in [t,1], top coefficient >=t^r, and at z>=2^{|V(G)|+2}t^{-r}, lower-degree contribution after division by z^r is <=2^{|V(G)|}/z <=t^r/4. Thus a relative approximation to the large-activity graph partition function transfers to the original positive partition function with controlled additive log error (activity has polynomial bit length for fixed dyadic t). At t=0, allow zero-weight vertices; SAT iff a positive-weight size-r independent set exists, and sufficiently large z distinguishes max size r versus at most r-1. This is not a reduction of ordinary unweighted independent-set existence.

## 7. Finite exact checks

Executed independent-from-the-derivation enumeration in Python in the current round: both parity values for L=2,...,8 (14 chain cases); both h values at L=1 and L=2 grid (2 and 512 free-spin configurations respectively). Computed energy histograms and normalized coefficients by exact integer binomial substitution:
P_h(u)=2^{-K} sum_e histogram_h[e] (1-u)^e (1+u)^{M-e}, M=|E|+1.
Confirmed first differing coefficient exactly L+1, and zero-energy multiplicities 1 and 0. L=1: M=13,K=1, coefficients at orders 0,1,2,3 for h=0: [1,8,38,136]; h=1: [1,8,30,72].
L=2: M=41,K=9, orders 0,...,4 h=0: [1,16,124,644,2672]; h=1: [1,16,124,636,2512].
These checks are not a formal proof or independent-agent audit.

## 8. Attribution, limitations, and continuation

Established inputs and close precedents:
- Standard high-temperature graphical expansion; Peierls contour argument, e.g. Ron Peled lecture 12, https://www.math.tau.ac.il/~peledron/Teaching/Selected%20Topics%20in%20Probability/Lectures/Lecture%2012.pdf .
- Bounded occurrence Gap-3SAT: Haviv, Regev, Ta-Shma, https://theoryofcomputing.org/articles/v003a003/ (discusses the earlier Papadimitriou-Yannakakis reduction); Arora-Barak PCP chapter https://theory.cs.princeton.edu/complexity/pcpchap.pdf .
- Existing phase transition gadgets and hardness of spin-system partition functions: Sly-Sun https://arxiv.org/abs/1203.2602 ; Goldberg-Jerrum-McQuillan, https://doi.org/10.1016/j.jcss.2014.08.004 (verify bibliographic DOI separately before citation; title: Approximating the partition function of planar two-state spin systems).
- Zero-free algorithms: Yao-Yin-Zhang https://arxiv.org/abs/2201.12772 ; A. and N. Barvinok https://arxiv.org/abs/2005.11232 .
- Classical approximate counting via hashing: Stockmeyer; the simple covering proof in Section 5 only needs PH and is not claimed optimal.
The sources were reviewed at accessible abstract/proceedings/excerpt level; global priority for the exact combination of jet masking, bounded-degree fixed-temperature hardness and the analytic tube lemma is not established. The grid terms themselves are ordinary ferromagnetic interactions, but the center terms depend on non-affine SAT clauses: do not claim hardness of pure homogeneous planar ferromagnetic Ising. The full interaction graph need not be planar.

Most important no-go: a common truncated jet discards information, whereas an algorithm receives the explicit Hamiltonian and may decode or remove the padding. The construction itself is easy to recognize and eliminate; zero proximity alone is not an algorithm-independent resource lower bound. No P!=NP inference. Likewise no proof of P=NP, no unrestricted partition-rank bound, no claim that phase transitions characterize all computational hardness.

Next target: decision-specific, instance-dependent elimination, retaining residual existential constraints rather than the universal partition function. Use the exact renormalization identity to separate removable artificial geometry from intrinsic conflict. An actual advance must either construct a uniform polynomial-time decision algorithm or prove an invariant applicable to arbitrary deterministic Boolean computation, not merely rule out a fixed jet, fixed representation, local update, or restricted statistical model. A concrete test is to compare low-energy Gibbs information after optimal elimination of the grid scaffolds with the original Gap-3SAT factor graph and characterize the cost of preserving the threshold in adaptive contractions. The old signed balanced partition rank gap remains open.
