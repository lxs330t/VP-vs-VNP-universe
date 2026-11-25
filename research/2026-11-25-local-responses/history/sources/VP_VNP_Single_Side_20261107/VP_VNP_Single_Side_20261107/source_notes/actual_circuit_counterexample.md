# A genuine-circuit counterexample to universal one-sided label coverage

Status: proved below for every loopless graph with no isolated vertices and every even n. In particular the construction applies to the *same* bounded-degree bipartite expander family. It disproves the proposed universal-for-all-L coverage statement. Its size is n^{Theta(k)} on a constant-degree expander; it does **not** refute a version promised only for L <= n^C.

## 1. Parameters and one-bit Fourier basis

Let H=(V,E), |E|=k, |V|=v, and n=2m. Identify each label with (a,b) in F_2 x [m]. Orient edges from the fixed bipartition; orientation is otherwise immaterial. For e=uw, b,c in [m], and sigma,tau in F_2, put

Y^{(e)}_{b,c;sigma,tau} = sum_{a,d in F_2} (-1)^{sigma a+tau d} X^{(e)}_{(a,b),(d,c)}.

For each edge this is an invertible 4-by-4 Fourier transform within every residual-label block (b,c), so the Y's form a coefficient-space basis.

Let C_2(H) be the binary half-edge code

C_2(H)={xi in F_2^{Inc(H)}: sum_{e incident u} xi_{u,e}=0 for every u}.

Because vertex constraints concern disjoint sets of half-edge coordinates, |C_2(H)|=2^{2k-v}. Orthogonality gives the exact identity

T_{H,2m} = 2^{v-2k} sum_{beta:V->[m]} sum_{xi in C_2(H)} product_{e=uw} Y^{(e)}_{beta(u),beta(w);xi_{u,e},xi_{w,e}}.       (1)

Proof: at each vertex u, summing over its incident binary frequencies constrained to have even parity gives 2^{deg(u)-1} if the incident label bits are all equal, and zero otherwise. The residual labels beta enforce equality of the remaining label coordinates. Multiplying these factors over vertices proves (1).

Number of words: M=m^v 2^{2k-v}=n^v 2^{2k-2v}. All coefficients are real, and only +/-1 and the final power of 2 are required.

## 2. Vertex-bit-flip characters

The group G=F_2^V acts by flipping the first label bit at every occurrence of each selected vertex. Every edge linear form Y above is a character vector with character supported on the endpoints whose xi-bit is 1.

For a type S and a Fourier coordinate xi on its half-edges define the syndrome

sigma_S(xi)_u = sum_{e in S, e incident u} xi_{u,e} mod 2.

Let K_S^(r) be the span of all mixed Fourier coordinate monomials of type S whose syndrome has Hamming weight at most r. Equivalently it is the sum of G-isotypic spaces for characters supported on at most r vertices.

For disjoint A,B,

K_A^(r) K_B^(s) subset K_{A disjoint-union B}^(r+s).       (2)

Indeed the product syndrome is the XOR of the two syndromes. Sums preserve membership in the same coordinate subspace.

## 3. Pairing each invariant word into paths and cycles

Fix a word (beta,xi) in (1). At each original vertex, the active half-edges (xi=1) are even in number. Pair them arbitrarily, using a deterministic fixed convention.

Define an auxiliary multigraph K_xi whose vertices are the original edges of H. Each paired pair at an original vertex gives an auxiliary edge between its two original-edge vertices. Each original edge has at most one active half-edge at each endpoint, so its auxiliary degree is at most 2. Hence every auxiliary component is a path, a cycle, or an isolated vertex.

For a subset A of original edges, the syndrome sigma_A(xi) is the parity, vertex by vertex, of auxiliary pairing edges crossing A. Consequently

wt sigma_A(xi) <= |delta_{K_xi}(A)|.       (3)

Build the product for the fixed word as follows. Compute each Y linear form separately (do not share these internal nodes across words). In each auxiliary path or cycle choose a linear traversal; multiply its Y factors by a left-associated chain in that order. Then multiply the completed component products by another chain. Use distinct internal and scalar-constant nodes for all words. Original X input nodes may and should be shared.

Every proper product gate inside a component represents a contiguous initial segment of that path/cycle, hence has at most two auxiliary crossing edges. A product gate combining complete components has zero crossings. Therefore every such gate is a single character vector of weight at most 2. Every full word is invariant (character zero). Add the full words only at type E, and multiply their sum by the constant 2^{v-2k}.

All gates are syntactically set-multilinear. A direct conservative total-node bound is

L <= 32 k (M+1).       (4)

For example each four-term Y uses at most four variable inputs (shared globally), four scalar constants, four scalar products, and three additions; all products and final sums add O(kM) nodes. There are at most 4kM input occurrences, so even a total-node convention is covered by (4). The precise constant is unimportant.

## 4. Audit of every allowed common source

Let Z={f_g} union {q_{u,g}} union {h_g^fr} be exactly the report's source family. Here q_{u,g} is the formal gate-port/path derivative on the original circuit, including all original input and scalar nodes.

Claim:

z in Z with type S => z in K_S^(4).       (5)

### 4.1 Forward gates

A gate inside the four-term construction of Y has one-edge type; every character occurring in it is supported on the two endpoints of that edge. All product gates constructed above are character-pure with weight <=2, and all full-word sums are invariant. Scalar gates have empty type. Thus all forward values belong to K^(2).

### 4.2 Gate-pair responses with a non-input internal port

Internal nodes are not shared across words. For a port g inside a word and an ancestor u in that word, q_{u,g} is its product context times a scalar. If g is a character-pure product node, removing its descendant factors subtracts its character, so the response character is kappa_u XOR kappa_g, of weight <=4. This also follows geometrically: the difference of two nested intervals has at most four auxiliary boundary edges; a complete-component union minus an interval has at most two.

If g is an internal node of the one-edge Y computation, the response removes that one edge's Y factor. Its character differs from kappa_u at only the two endpoints, hence has weight <=4. If u itself is in the one-edge computation, its response has empty or one-edge type and the bound is immediate.

If u is a sum of complete words, the contribution from a unique nonshared internal port g is the corresponding full-word context, with weight <=2. The final scalar normalization does not affect characters.

### 4.3 Shared original variable inputs

For a proper product gate u inside one word, differentiating by any X input removes that edge's Y factor and replaces its derivative by a scalar, giving weight <= wt(kappa_u)+2 <=4. For a full-word sum u, each differentiated word has character supported only on the endpoints of that input's edge, so even the aggregate response has character weight <=2. Thus shared inputs do not invalidate (5); no exclusion of degree k-1 responses is actually necessary for this argument.

### 4.4 Scalar constant ports

Each scalar constant in an edge Fourier form is kept as a separate node. Differentiating it replaces exactly one Y factor by a single X variable. Relative to the original word restriction at u, this changes only that edge's two endpoint character bits. Every Fourier coordinate in the response has weight <= wt(kappa_u)+2 <=4. For full-word sums the original character is zero, so the bound improves to 2. A constant used only for the final overall normalization gives an invariant response. Hence scalar-port derivatives also satisfy (5).

### 4.5 Truncated frontier multipliers

Along the true balanced heavy-child frontier, the full-type addition tree is expanded into words. For k sufficiently large the stopping nodes are inside the cloned product structures. A stopping node g therefore has a unique word and its truncated multiplier is the product of the complementary Y factors times the word coefficient. Since the complete word has zero character, this multiplier has the same character as g, of weight <=2. If tiny k permits stops within one-edge preprocessing, the direct two-endpoint bound still applies. Thus all h_g^fr satisfy (5).

By (2) and (5), for the exact original source spaces of the report,

V_S^[d] subset K_S^(4d) for every S and every d.       (6)

No arbitrary subspace is substituted for the real source family.

## 5. Pure-label directions require all Q-characters

Lemma. Let Q be a set of vertices each incident to at least one edge in S. For any full label assignment alpha on Q and any r<|Q|,

K_S^(r) intersect H_{S,alpha} = {0}.       (7)

Proof by group action. Let 0 != f in H_{S,alpha}. The subgroup G_Q=F_2^Q flips the first bit of alpha independently at each vertex. The 2^{|Q|} vectors g f have pairwise disjoint coefficient supports, because every Q vertex occurs at least once in S. Hence for every character chi of G_Q, its character projection

P_chi f = 2^{-|Q|} sum_{g in G_Q} chi(g) g f

is nonzero: the original H_{S,alpha} block contains exactly the nonzero identity-translate contribution. In particular the character with support all of Q occurs. But K_S^(r) contains only global characters whose restriction to Q has support at most r. This contradicts r<|Q|. Q need not even be a boundary set; the boundary assumption in the question is sufficient. QED.

Combining (6) and (7), for every balanced S, every Q subset boundary_H S, and every alpha,

|Q|>4d => V_S^[d] intersect H_{S,alpha}={0}.       (8)

Thus the user's coverage probability is exactly zero, not merely below 1/2.

## 6. Parameters, scope and consequences

For every fixed c>0, take d<=c log k and t=ceil((log k)^2). For sufficiently large k, t>4d. The circuit above then violates the coverage conclusion on the very same H, including any specified bounded-degree bipartite expander. Choose any even n with k=Theta(log n); no change to H's expansion is made.

The construction has L=O(k n^v 2^{2k-2v}); for bounded-degree expanding families v=Theta(k), so L=n^{Theta(k)} when k=Theta(log n). It lies well above the hoped-for n^{Omega(log k)} lower bound. Consequently:

- the universal claim "every exact L-gate circuit has half coverage at d=O(log k)" is false;
- exact output invariance and complete first-order gate-pair responses alone do not force the demanded label directions;
- a claim restricted to hypothetical polynomial-size circuits L<=n^C remains open, and this construction does not contradict VP != VNP or prove VP=VNP;
- any source enlargement consisting only of boundedly many products of the present character-weight<=4 sources must reach order at least t/4 to create even one nonzero Q-pure direction;
- allowing d=Theta(t) in the original dimension budget loses the desired superpolynomial conclusion: n^t <= binom(v,t)(L+1)^{2d} would then give only a constant exponent lower bound on L.

The missing kind of source is now explicit: one needs operations that increase vertex-bit-flip character weight to Theta(t) while retaining a cheaper joint dimension budget, or one must use the small-circuit promise in a way that rules out this low-character realization.

## 7. Literature boundary

The one-bit transform and even-subgraph pairing are elementary character orthogonality and path/cycle decomposition. The proof above is self-contained and makes no claim of literature novelty. Hrubes' epsilon-sensitive normalization provides a different reason why full-support masking alone is unreliable, but is not used in this counterexample. Gate-port derivatives are exactly the real original-DAG responses in the prior report, not an appeal to an unproved depth-reduction theorem.

## 8. Exact verification performed

The script `../checks/verify_low_character_circuit.py` uses rational arithmetic and stores its results in the adjacent JSON file.

- K_3,3: all 4096 binary half-edge flows were checked. This includes 69,632 forward product nodes, 308,680 nested differences, 189,156 one-edge deletions, and 756,624 one-edge frequency replacements. The maxima are respectively 2,4,4,4; all actual heavy-frontier contexts have weight at most 2.
- C4, n=2: the actual original-X DAG has 785 nodes, with shared X inputs and private constants. All 9,187 nonzero q_{u,g} were computed by genuine reverse accumulation, including 2,870 constant-port responses. All have weight <=4. Every one of the 256 X coefficients was checked: 16 legal coefficients are 1 and 240 illegal coefficients are 0. Actual truncated frontier reconstruction is exact, with multiplier character weight <=2.
- The four-edge path, n=2: 401-node actual DAG; all 4,211 nonzero gate-pair responses have weight <=3. All 256 X coefficients were checked, with 32 legal and 224 illegal. Actual frontier reconstruction is exact.

These finite checks validate the delicate source accounting but do not substitute for the general proof.

## 9. What the obstruction does and does not survive

The source obstruction is invariant under arbitrary linear combinations and under all vertex-bit-flip translates/averages, since each K_S^(r) is G-invariant. Merely adjoining those symmetry translates cannot create a pure Q-label direction. A product of d current sources has character support size at most 4d, irrespective of the number of summands or how they cancel.

Coordinate restriction to a fixed label or fixed bit can increase this character weight and hence is a genuinely new operation relative to the present source library. Its total dimension cost must be explicitly counted; the proof does not authorize such restrictions for free.

The construction uses no limits, divergent constants, divisions, or numerical instability. Constants are +/-1 and the bounded scalar 2^{v-2k}. The large-circuit scope is essential: it is the number of explicit invariant words, not a hidden coefficient blow-up, that is expensive.

The prior two-sided d=O(log k) source-inclusion conjecture, when quantified over every L-gate circuit, is also false for these circuits because all its required pure intersections vanish. The unrestricted correction-rank conjecture is not refuted: it permits new factors outside these source spaces, and its large-L right-hand side can already pay for a direct label-pinned expansion of T.
