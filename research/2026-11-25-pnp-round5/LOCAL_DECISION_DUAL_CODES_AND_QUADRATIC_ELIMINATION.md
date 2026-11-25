# Round 5 — Local decision, dual codes, and quadratic elimination

Status: original derivations within this project, finite exact checks, and targeted literature audit. P vs NP is OPEN. Neither the Boolean question nor the historical unrestricted VP vs VNP balanced-partition rank problem is solved. Write in English; report in Chinese.

This round builds on Round 4 (THERMODYNAMIC_MASKING_AND_DECISION.md), but deliberately changes mathematical coordinates. Main outcomes: (i) deterministic constant-error single-site Gibbs inference is P=NP-equivalent for an explicit bounded-degree, mixed-coupling 2-local family at fixed dyadic temperature; (ii) asymptotically good dual codes supply an intrinsically high-order yet polynomial-time decidable control; (iii) affine elimination closes exactly despite large Schmidt rank; (iv) a degree-preserving quadratic elimination rule has an adaptive derivative-rank budget, with rigorous obstructions to using it alone.

## 1. Localizing decision in a single selector spin

Import the standard bounded-occurrence Gap-3SAT theorem (PCP plus occurrence reduction): for some fixed rational delta in (0,1) and occurrence bound, distinguishing m satisfiable clauses from at most (1-delta)m simultaneously satisfiable clauses is NP-hard. Use exactly three literal occurrences per clause (padding repeats if necessary; occurrence remains bounded). Restrict to m>=4/delta; finitely many smaller formula sizes can be solved by enumeration after deleting unused variables.

Build G with N=3m literal-occurrence vertices, cliques within each clause, edges between contradictory literals. Its maximum degree is bounded. Independence number alpha(G) is the maximum number of simultaneously satisfiable clauses: a satisfying assignment selects one true literal per satisfied clause; an independent set is a compatible partial assignment selecting at most one literal per clause. Extend to a complete assignment.

For occupancy x in {0,1}^N, let H_G=sum_v(1-x_v)+2 sum_{uv in E(G)} x_u x_v. Removing an occupied vertex involved in a conflict lowers H_G by at least 1; hence min H_G=N-alpha(G).

Take an explicit constant-degree expander F on M vertices, N<=M<=4N, with degree at most D and |partial U|>=h|U| for |U|<=M/2, h>0 constant. For example Margulis–Gabber–Galil on Z_l^2 with l=ceil(sqrt(N)); the uniform spectral gap yields uniform edge expansion. Parallel edges may be retained with multiplicity, loops discarded; bounded degree remains. Introduce selector bits s in {0,1}^M, pairing each of the first N with one occupancy variable. Set b=N-m+floor(delta m/2) and choose b_v in {0,1} summing to b. For fixed integer K with a=Kh-2>=1, define

H(x,s)=sum_{v<=N}(s_v XOR x_v)+2 sum_{uv in E(G)} x_u x_v
       +sum_{v<=N} b_v(1-s_v)+K sum_{ij in E(F)}(s_i XOR s_j).

All terms are nonnegative, integer, at most 2-local. Repeat a term K or 2 times if an explicit unit-energy term list is desired. The physical number of bits and local terms are O(m), weighted degree and coupling strengths fixed constants. This is a mixed ferromagnetic/antiferromagnetic Ising family with fields, not a homogeneous Ising model and not necessarily planar. Every finite-temperature configuration has positive weight.

Homogeneous selector sector ground energies are E_0=b and E_1=N-alpha(G). In YES, E_0-E_1>=delta m/4; in NO, E_1-E_0>=delta m/4. Thus the desired bit tau_* is 1 in YES, 0 in NO.

### Majority rounding

Let tau(s) be majority selector value, ties 0, U its minority set. At fixed x, rounding all of U to tau changes local occupancy and unary terms by at most 2 per vertex, and removes K|partial U| disagreements. Therefore H(x,s)-H(x,tau 1)>=a|U|. Each majority sector has minimum E_tau, and its partition function obeys e^(-beta E_tau)<=Z_tau<=2^(N+M)e^(-beta E_tau). Consequently
Pr(tau != tau_*) <= exp(m[15 log 2-beta delta/4]).
Choose beta sufficiently large that this is <=16^(-m).

### Single-site defect estimate

Fix any selector i. Conditional on tau, if i is a defect, let U be its connected component within the minority set. Then |U|<=M/2 and every boundary edge meets a majority spin. Flip exactly U while keeping x. The map for a specified U is injective, stays in the same majority sector, and decreases H by at least a|U|. Therefore Pr(U is this component | tau)<=e^(-beta a|U|). At most D^(2(k-1)) connected subsets of size k contain i: use a canonical spanning tree and encode its depth-first traversal as a walk of length 2k-2. Thus
Pr(s_i!=tau | tau)<=e^(-beta a)/(1-D^2 e^(-beta a))
when D^2 e^(-beta a)<1. Pick beta_*=B log 2, B a sufficiently large fixed positive integer, so this bound is <=1/16 and the majority estimate above holds. Then for every designated selector vertex, Pr(s_i!=tau_*)<=1/8. Hence p_i=E[s_i] >=7/8 in YES and <=1/8 in NO. Additive error 1/4 suffices using threshold 1/2. No exact count, no exponentially precise estimator, no external clamping query, and no adaptive oracle queries are required for the lower direction. The construction is uniform polynomial time (linear size in the Gap-3SAT instance, not necessarily in the original SAT before PCP).

### Converse and computational scope

At fixed t=2^(-B), write H as r unit 0/1 terms. For b=0,1, 2^(Br) Z_{i,b}, where Z_{i,b}=sum_{x,s:s_i=b}t^H, counts (x,s,y) with s_i=b and first BH bits of y in {0,1}^{Br} zero. These sets are nonempty and polynomial-time recognizable.

Round 4 Section 5 proves a deterministic approximate-log-counting lemma under P=NP via affine hash covers (a Sigma_3 predicate) and Cartesian powers: for a nonempty P-recognizable subset of {0,1}^d one can approximate its log count to constant additive error in polynomial time if P=NP. Apply twice, subtract Br log 2, and use p_i=logistic(log Z_{i,1}-log Z_{i,0}); the logistic derivative is <=1/4. Estimating each log to 1/4 additive error gives p error <=1/8, leaving room for rational numerical evaluation. Hence P=NP iff the explicit family admits deterministic polynomial-time single-site approximation to 1/4 additive error. More broadly under P=NP this applies to all fixed-temperature finite-integer-coupling bounded-degree 2-local inputs of the stated type. Randomized constant-accuracy inference would yield a randomized SAT algorithm; with amplification and SAT self-reduction followed by witness verification it implies NP=RP. A free supply of independent Gibbs samples would trivially estimate the local observable; obtaining the sample is not free.

Relevant prior art: Galanis–Stefankovic–Vigoda, The complexity of approximating averages on bounded-degree graphs, https://arxiv.org/abs/2004.09238 ; Approximating observables is as hard as counting, https://arxiv.org/abs/2206.11606 . These establish strong hardness for averages/observables in important spin-system classes. Dagum–Luby, Approximating probabilistic inference in Bayesian belief networks is NP-hard, https://doi.org/10.1016/0004-3702(93)90036-B . Our explicit majority/defect proof and one-designated-bit constant-additive-error formulation are recorded as a project derivation; global novelty relative to all inference hardness reductions is NOT established.

## 2. A dual-code control: exact jet order equals minimum contradiction size

For A in F_2^{m x n}, b in F_2^m, H_{A,b}(x)=wt(Ax+b). With t=e^(-beta), u=(1-t)/(1+t), character orthogonality gives
Z_{A,b}(t)=2^n ((1+t)/2)^m P_b(u),
P_b(u)=sum_{y in C} (-1)^(b^T y) u^wt(y), C=ker A^T.
Proof: expand each factor t^{(Ax+b)_i}=((1+t)/2)(1+u(-1)^{(Ax+b)_i}); the average over uniform x removes every character except A^T y=0. This is a coset weight-enumerator/MacWilliams-type duality, not a new duality theorem.

P_0-P_b=2 sum_{y in C:b^T y=1} u^wt(y). No coefficient cancellation occurs. Its vanishing order at 0 is exactly
d_b=min{wt(y): A^T y=0, b^T y=1},
with infinity for the zero polynomial. This equals the minimum number of equations in an inconsistent subsystem: summing the equations supported by y gives 0=1; conversely Gaussian elimination of any inconsistent subsystem supplies such a y supported there. This is a support-size certificate, NOT a lower bound on general proof length or computation time.

Take an asymptotically good binary LDPC code C_m=ker A_m^T of rate >=R>0, distance >=eta m, with bounded row and column weight (e.g. explicit expander codes of Sipser–Spielman). Then P_b=1+O(u^ceil(eta m)) for every b. For any subset S of size below the distance, rows of A indexed by S are linearly independent, hence the projected residual A_S x+b_S for uniform x is exactly uniform on F_2^S. All such subsystems are consistent. Both univariate and multivariate high-temperature jets of degree below the dual distance coincide, and the corresponding original energy cumulants at beta=0 coincide.

Choose 0<epsilon<1/2 with binary entropy h_2(epsilon)<R. Since im A=C^perp has dimension <=(1-R)m, the union of Hamming balls of radius floor(epsilon m) around it has size <=2^((1-R)m+m h_2(epsilon))<2^m. Therefore some b has dist(b,im A)>epsilon m. This is an existence proof, not an efficient deterministic construction of a far b. For that b, min H_{A,b}>epsilon m, while H_{A,0} has zero ground energy. Also Z_{A,b}<=2^n e^(-beta epsilon m) and Z_{A,0}>=2^(n-rank A), so at fixed beta>=(log 2+1)/epsilon,
Z_{A,b}/Z_{A,0}<=e^(-m).
The two instances have the same local scopes, bounded locality and degree, no artificial chain or grid ancillas, linear-order indistinguishability and a macroscopic low-temperature free-energy gap. Nevertheless zero-energy feasibility of every input is in P by Gaussian elimination. This does not claim easy exact or approximate partition functions or minimum-distance decoding for arbitrary b. It disproves using these physical properties alone as a sufficient condition for decision hardness. It also illustrates why restricted proof systems can struggle with easy affine instances (cf. Tseitin resolution lower bounds).

References: Sipser–Spielman, Expander Codes, IEEE TIT 42 (1996), https://cs-www.cs.yale.edu/homes/spielman/PAPERS/expandersIT.pdf ; Tight Bounds for Tseitin Formulas, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SAT.2022.6 . PDF screenshot retrieval was attempted but failed (cache miss); accessible text and proceedings metadata were used.

## 3. Exact Schmidt spectrum and affine semiring closure

For a consistent Ax=b, normalize the uniform coherent witness state. Translate by a fixed solution (local bit flips) to reduce to b=0. For a cut S|T let J=im A_S intersect im A_T, q=dim J. The condition A_S x_S=A_T x_T decomposes the witness set into disjoint blocks indexed by z in J. Every nonempty fiber on each side has the same size, and normalized uniform fiber states for distinct syndromes are orthogonal. Consequently
psi=2^(-q/2) sum_{z in J} phi_{S,z} tensor phi_{T,z}.
Schmidt rank=2^q, reduced density spectrum uniform on 2^q dimensions, purity=2^(-q), entropy q bits. This is a standard stabilizer/linear relation calculation in a form adapted to the project's swap-purity invariant.

There exist polynomial-description affine examples with exponential Schmidt rank simultaneously on every balanced cut. Take n a large multiple of 12, A uniformly random (n/2) x n over F_2, b=0. For a p x s binary matrix with independent uniform columns, Pr(rank<=r)<=2^{r(p-r)+r} 2^{-(p-r)s}=2^{-(p-r)(s-r)+r}; the first factor upper bounds the number of r-subspaces (count ordered bases, each r-space has at least 2^{r^2-r} bases). For every cut with n/3<=s<=2n/3, set r=min(p,s)-n/12. Failure probability is 2^{-Omega(n^2)}. Union bound over all subsets: for sufficiently large n there is A with both ranks >=min(p,s)-n/12 and min(p,n-s)-n/12 on every balanced cut. Then q=rank A_S+rank A_T-rank A>=n/3-n/6=n/6. Thus all balanced flattenings may be exponentially large even though feasibility is a linear solve. This is an existence example, not an explicit sparse code construction. The old graph equality tensor for alphabet size 2^k is also an affine equality relation, when edge labels are treated as binary strings. These controls rule out an unconditional transfer from Schmidt/balanced rank to arbitrary Boolean decision lower bounds.

Actual compressed representation: F_{A,b,c}(x)=c 1[Ax=b] with nonnegative rational c. Multiplication stacks systems and multiplies scalars. Eliminating coordinates E, keep R, choose L with ker L=im A_E (rows basis of the left nullspace). For any x_R,
sum_{x_E} F(x)=c 2^{dim ker A_E} 1[L A_R x_R=L b].
Proof: the fiber is empty unless the residual lies in im A_E; otherwise it is a coset of ker A_E. Existential elimination is the same update dropping the multiplicity (for positive c; zero factor is separately represented as false). Gaussian elimination constructs L and compresses rows. This is a fully constructive polynomial-time closure for affine factors, for unweighted counts with a common scalar, not arbitrary independently weighted variables. Integer multiplicities from disjoint eliminations have polynomial bit lengths, and rational factor scalars have polynomial total input bit costs.

## 4. Degree-preserving adaptive quadratic elimination

General SAT reduces uniformly to systems q_i(x)=0 of Boolean degree <=2 over F_2 by circuit encoding, e.g. z+xy=0 for AND, z+x+1=0 for NOT and output pinned to 1. Use the multilinear Boolean polynomial representative, x_i^2=x_i.

For any nonzero direction v choose complement W, x=z+t v, z in W, t in F_2. The polar form B_i(v,z)=q_i(v+z)+q_i(v)+q_i(z)+q_i(0) is alternating bilinear. Therefore
q_i(z+t v)=q_i(z)+t d_i(z),
d_i(z)=q_i(v)+q_i(0)+B_i(v,z).
The joint derivative d:W -> F_2^m is affine with linear rank r. Enumerate its 2^r image values c and solve affine fibers d(z)=c of dimension n-1-r; Gaussian elimination gives explicit parametrizations.
- c=0: t is free, keep q_i(z)=0.
- c!=0: choose j with c_j=1; t=q_j(z), replace equations by q_i(z)+c_i q_j(z)=0 for i!=j.
All new equations on the fiber parameters remain degree <=2, because restriction is affine and c_i are constants. This preserves existential truth exactly and reconstructs all witnesses. It avoids the degree increase caused by unrestricted substitution.

Constructing each child and each derivative rank is polynomial in n,m (quadratic coefficient list size). Per-node branching cost <=2^r poly(n,m). For adaptive recursion define B_* as max root-to-leaf sum of ranks. Each node reduces dimension by at least one. If choose an outgoing child uniformly at each branching, each leaf has probability 2^(-sum r) >=2^(-B_*); hence <=2^B_* leaves, O(n 2^B_*) nodes. Running time <=2^B_* poly(n,m), provided the direction-choice rule itself is polynomial time. The same bound applies if empty branches or early satisfiability checks prune the tree. This is a precise parameterized algorithm, not a polynomial-time SAT algorithm.

A fixed common totally isotropic subspace U for all B_i makes every q_i affine on every coset of U. Given a basis, enumerating all 2^{n-dim U} cosets and solving the linear equations gives another elementary parameterized solver.

### Obstruction and attribution

For a graph G, q_e=x_u x_v for edges, B_e(v,w)=v_u w_v+v_v w_u (indices are endpoints; use distinct names for vector arguments if needed). The maximum dimension of a common isotropic U equals alpha(G). Lower bound: coordinate subspace of an independent set. Upper bound: choose dim U linearly independent coordinate restrictions on U; adjacent coordinates would be dependent, since their alternating wedge vanishes on U. Thus selected coordinates are an independent set. This equality is already established over general fields by Bei, Chen, Guan, Qiao and Sun, ITCS 2020, Theorem 3, https://doi.org/10.4230/LIPIcs.ITCS.2020.8 . Do not claim priority. Their matrix-space and noncommutative-rank connections provide useful tools for special cases. The application here: optimizing the linearizing coordinate system is NP-hard even on trivially satisfiable q_e=0 instances.

For complete G, any nonzero v has joint derivative rank n-1 on W: B_e(v,z)=0 for all pairs forces z=z_k v where v_k=1. Hence exhaustive derivative-fiber branching has exponential first-step cost in every linear coordinate system, though x=0 solves the instance immediately. This example only refutes a uniform small-rank budget for the raw presentation and obligatory exhaustive branching. It does not refute preprocessing, semantic simplification, short-circuit SAT search, nonlinear coordinate changes, or other algorithms.

Related local-affinity MQ work: Logachev, Sukayev, Fedorov (2019), https://doi.org/10.14357/19922264190206 . The derivative-fiber rule is an elementary derivation recorded here with an explicit rank budget; global priority not established.

## 5. Finite verification in this round

Executed Python exact enumeration (integer weights or rational arithmetic, seed 20261125):
- 358 small selector Hamiltonians: all simple conflict graphs on N=2,3,4, all b=0,...,N, complete selector graph on M=N, K=3, t=2^-12. Checked every x,s rounding inequality H(x,s)-H(x,tau 1)>=|U| and sector minima [b,N-alpha(G)].
- 1,104 individual selector-site checks among those cases where sector ground energies differ: exact Gibbs probability of the incorrect lower-energy bit <=1/8.
- 1,600 dual weight-enumerator checks for 100 random 4x5 binary matrices and all 16 right-hand sides, t=1/4. Exact rational equality and contradiction-certificate existence.
- 3,000 Schmidt purity checks for a random consistent right-hand side for each matrix and all 30 nontrivial variable cuts. Counted squared row overlaps of the support matrix and compared to 2^-q.
- 3,100 quadratic derivative elimination checks for 100 random systems of five quadratic Boolean equations on five bits, every nonzero direction; enumerated a coordinate complement, applied the two c cases, and recovered exactly the original solution set.

These checks are small finite sanity checks, not independent-agent audit or Lean verification. The general results use the analytic arguments above. PCP, expander, LDPC and prior results were checked in accessible abstracts, theorem statements or excerpts, not re-proved from scratch.

## 6. Which route reaches P vs NP?

The distinction between hard decision and hard representation is now sharper:
- Full partition function, all-cut Schmidt rank, high-order thermodynamic information, minimum inconsistent subsystem size, and optimal coordinate choice can be large even for easy decision problems.
- A fixed-temperature single-site marginal with robust constant gap is a legitimate P=NP-equivalent computational target, but its reformulation does not solve it. Mixed interactions are essential to this construction; no claim about pure homogeneous ferro-Ising.
- The affine algebra closes under elimination; the quadratic algebra closes under derivative-fiber branching but can have exponential rank budget. Need semantic compression or another computational invariant, not just another norm or rank.
- P=NP implies NP=coNP, so NP!=coNP would suffice for separation. Superpolynomial lower bounds for one particular proof system (even Extended Frege) do not by themselves establish NP!=coNP or P!=NP. A bridge must simulate arbitrary decision algorithms with an appropriate proof system or otherwise address uniform computation. See Pich–Santhanam, Towards P!=NP from Extended Frege lower bounds, https://eccc.weizmann.ac.il/report/2023/199/ (additional self-provability/witnessing hypotheses); Williams, Algorithms for Circuits and Circuits for Algorithms, https://people.csail.mit.edu/rrw/ICM-survey.pdf . Circuit lower bounds for unrestricted polynomial-size circuits computing an NP-complete language suffice but are stronger than uniform P!=NP.
- Next experiment: combine exact derivative-fiber elimination with semantic simplification and proof search, track a certificate of why every merged branch is equivalent for existential decision, and establish a uniform complexity bound or rigorously refute a precise proposed invariant. Do not make low-cost representation assumptions, do not count a high-order jet obstruction as a circuit lower bound, and do not overlook cheap affine/zero-solution controls. Also test direct inference algorithms for the single-site formulation, but only if their resource analysis covers mixed couplings and arbitrary instances.

Current core gap: no polynomial-time algorithm for arbitrary SAT, and no superpolynomial lower bound for arbitrary deterministic algorithms. No global novelty claim, Lean certification, or multi-agent audit for this round.
