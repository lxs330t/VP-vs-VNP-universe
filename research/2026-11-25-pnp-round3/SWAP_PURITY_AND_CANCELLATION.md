# Round 3: Synchronization, swap purity, and mixed-cut cancellation

Date: 2026-11-25. Status: analytic derivations and finite exact checks; neither P=NP nor P≠NP is proved. This note builds on Round 2's BOOLEAN_GLOBAL_INTERFACE.md and the historical graph tensor in VPVNP_Forward_Completion_Obstructions_20261109/research_notes/graph.md. It deliberately distinguishes an exact universal reader from a one-instance decision algorithm.

## 1. A weighted graph interface inside the original rank-two reader

Let G=(V,E) be a finite simple graph, N=|V|≥2, Δ=max degree, and d_v=deg(v). Let w_v(0),w_v(1) be nonnegative rational weights. Define
$$
Z_G(w)=\sum_{a\in\{0,1\}^{V}}\mathbf1[a\text{ independent}]\prod_v w_v(a_v).
$$
Make one clause (¬x_u∨¬x_v) for each edge and one weighted tautological clause (¬x_v∨x_v) for each vertex. Put M=|E|+N, L=2M, q=2L=4M. Give each literal occurrence o its own b_o and two z tokens z_o^0,z_o^1. Occurrences of each variable are cyclically ordered; o^+ denotes the next occurrence. As in Round 2, introduce one c_C per clause and L-M filler y variables d_h. There are q distinct y variables, q z variables and q factors:
$$
V_o=b_o z_o^0+b_{o^+}z_o^1,\quad
C_{uv}=c_{uv}(z_{o_u}^0+z_{o_v}^0),\quad
C_v=c_v(w_v(0)z_{o_-}^0+2^{d_v}w_v(1)z_{o_+}^1),\quad
D_h=d_h\sum_{o,t}z_o^t.
$$
In V_o the first choice consumes the false token and represents a_v=1; the second consumes the true token and represents a_v=0. In C_v the notation o_-,o_+ labels the negative and positive occurrences of the tautology, not the cyclic successor. All variable factors have nonnegative rank at most two; all clause and filler factors have nonnegative rank at most one. The explicit factor list has O(q²) nonzero entries; integer scale 2^{d_v} has O(d_v+1) bits.

Let Λ_G(w) be the full square-free coefficient of the product. The b constraints force the two choices to be constant around each variable's cycle (each b must occur exactly once). The surviving token at each occurrence is the assignment value. Each edge factor has exactly 2-a_u-a_v available choices. The vertex factor has exactly one available token with the indicated weighted coefficient. All clause choices use different occurrences. Exactly M=L-M tokens remain for the M distinct filler factors, giving M! assignments. Therefore
$$
\Lambda_G(w)=M!\sum_a\prod_{uv\in E}(2-a_u-a_v)\prod_v 2^{d_v a_v}w_v(a_v)
= M!2^{|E|} Z_G(w). \tag{1}
$$
The last equality holds because any adjacent pair of ones gives a zero factor; for an independent assignment, the number of edges incident to selected vertices is exactly sum_v d_v a_v and the remaining edges contribute 2. The formula also holds for signed rational weights as an identity, though the positivity interpretation requires nonnegative weights. The graph is fixed and only one rank-one factor per vertex varies. No exponential table is part of the input.

For one-hot w_v(t)=1[t=a_v], the normalized reader is the independent-set indicator f_G(a). For optional masks (0,1, or both values allowed), positivity is in P: every vertex must have an allowed value, and the vertices forced to one must be independent; setting all others to zero is sufficient. This is an essential cheap control, not an NP-hardness claim about this graph family.

## 2. Constructive boundary elimination and an exact cut obstruction

For X⊆V, let B_X be the vertices of X with a neighbor outside X. On a fixed binary tree with one vertex per leaf define
$$
F_X(b)=\sum_{a_X:a_{B_X}=b}\prod_{v\in X}w_v(a_v)\prod_{uv\in E[X]}(1-a_ua_v).
$$
For disjoint children X,Y all crossing edges between them have endpoints in B_X,B_Y. Also B_{X∪Y}⊆B_X∪B_Y. Multiply the two child tables and the crossing factors, then sum the boundary variables that cease to be exposed:
$$
F_{X\cup Y}(c)=\sum_{b,d:(b,d)|_{B_{X\cup Y}}=c}F_X(b)F_Y(d)
\prod_{uv\in E(X,Y)}(1-b_ud_v). \tag{2}
$$
Here d_v in (2) is a component of the boundary assignment d, not the graph degree. At the root B_V=∅ and F_V=Z_G. Each merge enumerates at most 2^{|B_X|+|B_Y|} assignments. If the maximum node boundary is b, O(N 2^{2b} poly(N,Δ)) arithmetic operations and O(N 2^b) stored coefficients suffice, including graph preprocessing. With rational weights clear all denominators by a common denominator of bit length bounded by the input length; all partial sums have polynomial bit lengths (each summand has at most N weight factors and there are at most 2^N summands). Formula (1) multiplies by a factorial of polynomial bit length. Thus bounded boundary gives an exact constructive reader, not just a rank statement.

Example: on the path 1--2--3, first combine the two leaves 1 and 2 and eliminate vertex 1:
F_{12}(b)=w_2(b)[w_1(0)+(1-b)w_1(1)]. Next multiply by w_3(c)(1-bc) and sum b,c. This is two actual merges with a Boolean elimination, retaining the shared value b throughout.

For any cut S|T, let m be the size of an induced matching of crossing edges, with endpoints u_i∈S,v_i∈T. Pin all other vertices to zero. The matrix of f_G on the remaining endpoint assignments is
$$
D^{\otimes m},\qquad D=\begin{pmatrix}1&1\\1&0\end{pmatrix}. \tag{3}
$$
Its rank is 2^m. Even an arbitrary matrix over any field that is zero exactly on the infeasible pairs and nonzero on all feasible pairs has rank at least 2^m: label row A⊆[m] by its ones and column B by the complement of B. Feasibility is A⊆B, so ordering by cardinality gives an upper triangular matrix with nonzero diagonal. This applies to exact zero/nonzero preservation, not sign-threshold decisions.

In particular if a graph-dependent but input-independent cut is summarized by arbitrary maps s(w_S)∈K^d, t(w_T)∈K^{d'} and a fixed bilinear readout, then min(d,d')≥2^m for a reader that returns f_G on all one-hot inputs or is exactly support-faithful. A fixed tree with bilinear merges and a linear final readout has the same restriction at every edge, since the rest of the tree is linear in that edge's state once its external inputs are fixed. Nonlinear readouts, input-dependent cuts, and arbitrary Boolean computations are not covered.

## 3. Main lemma: swap purity detects synchrony

Let Ω be the independent sets of G, Z=|Ω|, μ(a)=1[a∈Ω]/Z and ψ(a)=sqrt(μ(a)). For a cut S|T, let H_{S|T} be the matrix ψ(a_S,a_T). Then ||H||_F=1. For two independent samples I,J from μ, define the crossed assignments I_S∪J_T and J_S∪I_T. A direct expansion yields
$$
\operatorname{tr}[(HH^*)^2]=\Pr[I_S\cup J_T\in\Omega,\ J_S\cup I_T\in\Omega]. \tag{4}
$$
This is an exact mixed moment, rather than a sum-of-images or frame bound.

**Conditional occupancy lemma.** In a graph of max degree Δ, consider the uniform independent-set distribution conditioned on an arbitrary feasible partial assignment. For an unassigned vertex v not adjacent to any vertex pinned to one, its conditional probability of occupation is at least
$$
p=(1+2^\Delta)^{-1}. \tag{5}
$$
Proof: remove the fixed vertices and the neighbors of fixed ones. The remaining measure is uniform independent sets of the induced residual graph, which contains v. Map each independent set not containing v to the independent set obtained by deleting its neighbors of v and adding v. Each image has at most 2^{deg(v)} preimages: outside N[v] the set is unchanged, and within N(v) any subset is an upper bound on the possible preimages. Thus the number excluding v is at most 2^Δ times the number including v. This proves (5), also in the presence of arbitrary feasible earlier pins.

**Swap bound.** For the m induced crossing matching edges, reveal both copies' bits on both endpoints of each edge successively. Conditional on any feasible transcript of earlier endpoints, the two copies remain independent, since the conditioning specifies each copy's bits separately. The next endpoints are distinct from and nonadjacent to all previous endpoints by inducedness. By (5), the conditional probability that u_i∈I and v_i∈J is at least p². This event creates a forbidden edge in I_S∪J_T. Hence even conditioned on all earlier tested edges passing both crossed checks, the next edge passes with probability at most 1-p² (average over the feasible transcripts that passed). Both crossed assignments being independent requires every tested edge to pass. It follows that
$$
\operatorname{tr}[(HH^*)^2]\le(1-p^2)^m,\qquad
\|H\|_{\rm op}\le(1-p^2)^{m/4}. \tag{6}
$$
No independence between different crossing checks is assumed. The fourth power follows from the singular value expansion of the trace in (4). This proof uses only a bounded-degree local modification and exact conditioning. It is not a statement about the hardness of sampling independent sets.

**Balanced cuts simultaneously.** Assume Δ≥1 and edge expansion |E(S,T)|≥h min(|S|,|T|) for all cuts. Greedily choose a crossing edge uv and delete all remaining crossing edges incident to N[u]∪N[v]. Each choice deletes at most 2Δ(Δ+1) edges, and chosen edges form an induced matching. Every 1/3-balanced cut consequently has m≥hN/(6Δ(Δ+1)). Set
$$
m_*=\min_{N/3\le|S|\le2N/3}\operatorname{im}_G(S,V\setminus S),\quad
\kappa=(1-p^2)^{m_*/4}.
$$
For any bounded-degree expanding family with constant h>0, κ=exp(-Ω(N)). For all balanced cuts and all product probability distributions ν(a)=P(a_S)Q(a_T),
$$
\sum_a\sqrt{\mu(a)\nu(a)}
=\langle\sqrt P,H\sqrt Q\rangle\le\kappa. \tag{7}
$$
The same operator norm bounds the absolute overlap of ψ with any normalized complex product vector on a balanced cut. This is a single simultaneous certificate for all balanced cuts; the product factors may be arbitrary functions, not just low-degree ones.

## 4. Mixed cuts and signed cancellation: quantitative theorem

The following theorem allows unrelated balanced partitions for every term, with no nonnegativity hypothesis on local functions. Let
$$
g(a)=\sum_{j=1}^r t_j(a),\qquad t_j(a)=A_j(a_{S_j})B_j(a_{T_j}),
\qquad W=\sum_{j=1}^r\|t_j\|_1.
$$
All cuts S_j|T_j are 1/3-balanced; functions can be complex. Suppose ε=||g-μ||_1<1. Then
$$
\boxed{rW\ge (1-\varepsilon)^2\kappa^{-2}
=(1-\varepsilon)^2(1-p^2)^{-m_*/2}.} \tag{8}
$$
Proof: terms of zero norm can be removed. For the others ν_j=|t_j|/||t_j||_1 is a product probability distribution. Using |g|≤sum_j |t_j|, sqrt(sum_j x_j)≤sum_j sqrt(x_j), and (7),
$$
1-\varepsilon
\le\sum_a\min\{\mu(a),|g(a)|\}
\le\sum_a\sqrt{\mu(a)|g(a)|}
\le\kappa\sum_j\sqrt{\|t_j\|_1}
\le\kappa\sqrt{rW}.
$$
The first inequality uses ||μ-|g|||_1≤||μ-g||_1; squaring proves (8). If g itself is a probability distribution, replace ε by total variation distance TV(g,μ), since the first sum equals 1-TV. In particular a nonnegative mixture of r product distributions with arbitrary balanced cuts has W=1, so even fixed total variation error below one requires exp(Ω(N)) terms. An exact signed decomposition with r=poly(N) must have exponentially large W; the conclusion is a norm/cancellation tradeoff, not an unconditional signed rank lower bound. For real exact decompositions the aggregate negative mass is (W-1)/2. Unnormalized f_G is handled by dividing each term by Z.

There is a parallel amplitude statement. If ||ψ-g||_2≤η<1 and g is a sum of balanced-cut product vectors, then
$$
\sum_j\|t_j\|_2\ge (1-\eta)\kappa^{-1}. \tag{9}
$$
Indeed |<ψ,g>|≥1-η, and each term has absolute overlap ≤κ||t_j||_2. For a single fixed balanced cut, any rank-d approximation to H of relative Frobenius error η obeys
$$
d\ge(1-\eta^2)\kappa^{-2}. \tag{10}
$$
By the singular value best rank-d approximation theorem, captured squared norm is at most dκ². This concerns the entire matrix, not only the matching submatrix. Equations (8)–(10) use different norms and should not be conflated.

Support-only positive covers can also be treated without weights: a rectangle contained in Ω must force at least one endpoint of every crossing matching edge to zero throughout the rectangle. Otherwise crossing the two local assignments creates an invalid edge. By (5) sequentially conditioning on these forced zeros, its μ mass is at most (1-p)^m. Thus even mixed-cut covers of Ω require at least (1-p)^{-m_*} rectangles. The latter is a standard-style DNNF/rectangle-cover lower bound; the robust signed norm tradeoff is the useful additional interface here.

## 5. Transfer back to the historical graph tensor (different graph cut)

The old tensor T_{H,n} is a sum over vertex labels φ:V(H)→[n] with one tensor factor per edge uv recording the pair (φ(u),φ(v)). Equivalently, after permutation of the half-edge factors it is the product of unnormalized GHZ tensors δ_v=sum_{a=1}^n |a>^{⊗deg(v)}. Assume there are no isolated vertices. For an edge-set cut S|E(H)\\S, let b(S) count vertices incident to both sides. Normalize the tensor in ℓ². Each boundary vertex contributes a uniform Schmidt vector with n equal Schmidt coefficients; vertices internal to either side contribute a local unit vector. Thus its operator norm across the cut is exactly n^{-b(S)/2}.

Let b_* be the minimum b over balanced edge-group cuts. The uniform probability μ_H on legal labelings has square-root vector equal to that normalized graph tensor (each complete labeling gives a distinct physical basis vector). Apply the argument of (8) to obtain, for any mixed balanced-cut decomposition of μ_H up to ℓ¹ error ε<1,
$$
\boxed{rW\ge (1-\varepsilon)^2 n^{b_*}.} \tag{11}
$$
For amplitude approximations the analogue of (9) is sum_j||t_j||_2≥(1-η)n^{b_*/2}. In particular if b_*≥γk with k=|E(H)|=Θ(log n), polynomially many terms require superpolynomial total normalized ℓ¹ mass. This is compatible with the old source-generation obstruction and isolates the needed cancellation resource; it does not establish the old unrestricted balanced partition rank conjecture or source-cost lower bound. A polynomial bit length can encode a superpolynomial norm; bit complexity alone is insufficient to dismiss this loophole. The Schmidt formula is elementary and may already occur in historical fixed-cut arguments. We claim only the explicit mixed-cut norm implication in this round, not established global priority.

## 6. Scope, cheap controls, and the next target

* The pinned independent-set predicate is computable in O(N+|E|) Boolean time: test every edge, or evaluate the product ∏_{uv}(1-a_u a_v) on Boolean inputs. Its mask satisfiability is equally easy. Thus an exponential cost for universal exact compositional reading does not imply a lower bound for general Boolean computation.
* If only a signed threshold is needed, 1-sum_{uv}a_u a_v is positive precisely on independent sets. This has O(N+|E|) balanced product terms (choose any balanced cut for each monomial and factor the variables accordingly). It takes negative values on many infeasible assignments, so it escapes the exact zero/nonzero and approximation hypotheses. This explicitly prevents a naive transfer to general decision algorithms.
* The term count r and mass W in (8) concern a representation of the full function on all one-hot inputs. They do not restrict an algorithm that processes each instance by its own adaptive nonlinear operations. Fixed graph-dependent preprocessing is allowed; data-dependent changing decompositions need not define one such global representation.
* A universal simulation of polynomial Boolean computation by polynomial-size, polynomial-mass balanced decompositions would already contradict the cheap independent-set control. Therefore that simulation is false; it cannot be the missing bridge to P≠NP. The remaining problem is to exploit SAT witness existence itself, or an invariant that survives overlapping Boolean multiplication and adaptive queries. General signed rank with no norm constraint is open in the old graph route.
* The constructive boundary reader is useful on graph/constraint decompositions with small separators; it is not a polynomial reader for arbitrary SAT instances. The full rank-two SAT reduction in Round 2 is unchanged. Do not infer hardness from a large common state alone.
* Concrete continuation: investigate decision-specific representations that preserve existential projection without preserving all weighted queries; test each proposed normalization against the threshold control and the explicit expander family. For the old algebraic line, look for a source-generation-specific bound on normalized mass or an invariant immune to arbitrary cancellation, not a generic bit-length estimate. The mass lower bound does not by itself close either task.

## 7. Attribution and audit

Relevant established literature, checked at the abstract/proceedings level in this round:
- S. Bova, F. Capelli, S. Mengel, F. Slivovsky, A Strongly Exponential Separation of DNNFs from CNF Formulas, https://arxiv.org/abs/1411.1995. Expander graph CNFs and exponential decomposable representation lower bounds are established.
- The same authors, Knowledge Compilation Meets Communication Complexity, IJCAI 2016, https://ijcai.org/proceedings/2016/147. Balanced rectangles with different partitions are established, including the DNNF-to-cover mechanism.
- I. Razgon, Classification of OBDD size for monotone 2-CNFs, https://arxiv.org/abs/2103.09115. Matching-width lower bounds for variable order representations are established.
- L. Grasedyck, Hierarchical Singular Value Decomposition of Tensors, https://doi.org/10.1137/090764189. Tree matricization ranks and approximation are established.
- S. Hoory, N. Linial, A. Wigderson, Expander Graphs and Their Applications, Bull. AMS 43 (2006), 439–561, for bounded-degree expander families.
- Round 2's explicit weighted token reduction and historical graph tensor definitions are internal dependencies; their prior claims and provenance are preserved.

The exact weighted specialization (1), the local conditional swap argument (4)–(7), and the normalized mixed-cut consequences (8)–(11) were independently derived here. They are not asserted to be globally novel; related coherent Gibbs states, multipartition approximation and tensor norm literature require a fuller priority audit. No claimed RH result is a mathematical dependency. No new Lean verification was performed.

Finite checks executed in Python: all 196 balanced cuts of five small graphs (two disjoint edges, C5, K3,3, a seven-vertex cycle with three extra chords, K6), verifying exact integer purity counts against independent-pair crossed validity, each successive greedy matching edge's conditional failure lower bound, and the disjointness submatrix. Also 155 input weight arrays over five weight pairs for the isolated vertex, single edge and three-vertex path: directly computed the original full coefficient via square-free bit-mask multiplication, and compared with (1). All passed. These are sanity checks, not proofs or an independent second-agent audit.

**Final status:** the shared linear-state route now has an exact obstruction for all fixed balanced cuts, and a robust mixed-cut obstruction allowing arbitrary signs with controlled mass. General P vs NP and the unrestricted VP vs VNP source problem remain open.
