# Round 8: support renormalization, correlation certificates, and collective coupling

Date: 2026-11-25.

## 1. Outcome and relation to the earlier program

This round constructs an exact decision-preserving support calculus for coupled quadratic Boolean systems. On a substantial explicit family, an exponentially large set of reachable outputs can be represented by one affine space and one missing point, merged in polynomial time, and used to reconstruct original input witnesses. A second implementation handles explicit local supports through a bounded past/future boundary. The remaining arbitrary wiring problem is NP-complete, even when every fixed number of original contribution planes have no linear dependence.

The principal distinction is now constructive: the support of a convolution may have a short compositional description while its exact coefficients retain difficult counting information. This implements the Boolean-semiring direction proposed in the earlier rounds. It also gives an explicit limitation of expanded output-correlation certificates on easy coupled systems, so a large correlation order is not mistaken for an unrestricted computational lower bound.

The review started from the previous three-label quadratic block, actual Gram geometry, energy closure and the earlier positivity map. It also retained the Round 6 punctured-cube warning and the requirement to charge decomposition discovery, coefficient access, exact readout and witness recovery. The new algorithms assume the displayed block wiring is supplied. They do not claim to find an unknown nonlinear decomposition of an arbitrary quadratic system.

General P versus NP remains unresolved. The deliverables are proofs, constructive restricted algorithms, exact comparison examples, a sharper hard residual class, and an audited next target.

## 2. A common local source for easy and hard couplings

Over the binary field, use independent copies of

\[
\phi(x,y,z)=(1+xy,\;1+xz+yz).
\]

Its support is exactly

\[
S=\mathbb F_2^2\setminus\{0\},
\]

and the source multiplicities of labels 10, 01 and 11 are respectively 2, 2 and 4. This is the completed Round 7 local block. In that round its three nonzero derived equation values had constant total energy; the present round couples different blocks through shared output coordinates.

For supplied binary linear maps A_j, consider

\[
Q(X_1,\ldots,X_t)=\sum_{j=1}^t A_j\phi(X_j),
\qquad Q(X)=b.
\tag{1}
\]

Existence is equivalent to membership in the Minkowski sum of contribution supports A_j S. Every admissible label has an explicit three-bit source preimage. Exact source counts instead require the unequal local multiplicities.

Every individual output character is still easy. Writing

\[
\gamma(00)=1,\quad\gamma(10)=\gamma(01)=-\tfrac12,
\quad\gamma(11)=0,
\]

independence gives

\[
\beta_a=\mathbb E(-1)^{a\cdot Q(X)}
=\prod_j\gamma(A_j^{\mathsf T}a).
\tag{2}
\]

Thus both the polynomially solvable and the NP-complete wiring classes below have polynomial-time access to every specified correlation. The total number and organization of correlations remain the issue.

## 3. Exact support merging with a witness section

Let P=a+U and R=b+V be affine spaces over F2, with holes p in P and q in R. Put d=dim(U intersect V). Every point of P+R has exactly 2^d carrier decompositions. Deleting the two holes rules out at most two decompositions.

If d is at least two, at least four decompositions existed, so

\[
(P\setminus\{p\})+(R\setminus\{q\})=P+R.
\tag{3}
\]

If U intersect V={0,ell}, the exact result is

\[
(P\setminus\{p\})+(R\setminus\{q\})
=(P+R)\setminus\{p+q+\ell\}.
\tag{4}
\]

The exceptional output has precisely the two forbidden decompositions. All other outputs retain one. This corrects the exploratory conjecture that any nonzero overlap would fill the support: one-dimensional overlap transfers a hole; two-dimensional overlap removes it.

The proof is algorithmic. Solve one binary linear carrier equation. All its decompositions differ by a vector in U intersect V. For dimension at least two, the four candidates 0,ell_1,ell_2,ell_1+ell_2 suffice to avoid the at most two forbidden choices. For dimension one, test its two candidates. Store the merge tree and run this lift backwards, ending at the explicit local source sections. Affine/full supports, singleton translations and full-plus-punctured merges have corresponding exact rules.

### A connected-plane theorem

Suppose all A_j have rank two, and the graph joining two contribution planes when their intersection is nonzero is connected. Let

\[
W=\sum_j V_j,\quad V_j=\operatorname{im}A_j,
\quad R=\dim W.
\]

Then R is at most t+1, and

\[
\sum_j(V_j\setminus\{0\})=
\begin{cases}
W\setminus\{h\},&R=t+1,\\
W,&R\le t,
\end{cases}
\tag{5}
\]

with h computed by the one-dimensional rule. In a connected insertion order each new intersection has dimension one or two, and

\[
R=t+1-\#\{\text{two-dimensional insertions}\}.
\]

A first two-dimensional insertion fills the support; further positive intersections preserve fullness. This gives polynomial recognition, decision and source recovery from the supplied wiring, even after an invertible output-coordinate change. A disconnected pairwise-overlap graph does not imply that its component spans are independent.

### A genuine extension beyond pairwise overlap

If three two-planes have pairwise zero intersection and together span dimension four, their nonzero support sum is the full four-space. Write the first two as a direct sum. The third projects isomorphically onto both. Among its three nonzero points, at most one makes the first required summand zero and at most one makes the second zero. A valid third choice always exists. Affine translations and arbitrary single holes are handled by translation.

This rule is also implemented with original-source backtracking. The generic merger remains incomplete when neither a supported binary nor a supported three-plane merge exists; it returns UNKNOWN in that case.

## 4. Graph coupling: explicit decision, partition functions and orientations

Take a simple loopless graph G=(V,E). Put one independent phi block on each edge uv, and embed its two outputs in the coordinates u and v. The resulting source has 3|E| bits and |V| output equations.

For a connected tree with at least one edge, the edge planes have total rank |V|=|E|+1, and their support is

\[
\operatorname{im}Q_G=\mathbb F_2^V\setminus\{h_G\},
\qquad (h_G)_v=\deg(v)-1\pmod2.
\tag{6}
\]

For a connected graph containing a cycle, |E| is at least |V|, and the support is the entire output space. An isolated vertex has image {0}, consistent with treating it as a one-vertex tree with missing label one. A general graph is feasible at b exactly when no tree component receives its missing vector.

This is a complete polynomial algorithm with an explicit source witness. A path on 80 vertices has exactly 2^80-1 reachable outputs, yet the implementation handles both attainable and excluded targets with a polynomial representation. An 80-cycle and K20 provide full-support controls. These examples are structured; their purpose is not a claim of general SAT performance.

### Comparison to the earlier correlation procedures

Translate a t-edge path's missing output to zero. Its image is the punctured cube in m=t+1 bits, and its integer energy attains every value 1 through m. The complete actual output algebra therefore has dimension 2^m-1. The generic energy-moment procedure reaches the full correlation-level range even though the final energy polynomial has only m roots.

The preceding affine-consequence/common-radical routine also has no initial reduction here: every nonzero output combination has a nonzero quadratic part, and the common polar radical is zero. Its specified Fourier fallback retains 2^m phases. The support merger avoids all three particular expansions. This comparison shows a representation improvement, not inherent hardness of the example.

The boundary-width method below has an independent limitation on this graph family: for K_n, n>=3, its best edge ordering has width n-1. Just before the first vertex finishes all its incident edges, that vertex and at least n-2 already encountered neighbors are active across the cut. A vertex-star ordering attains the bound. Nevertheless, the support-merging algorithm is polynomial. The n=2 case is exceptional, with width zero.

### Exact counting reconnects to the previous partition-function route

For I subset V, (2) is zero if I contains an edge; otherwise it equals (-1/2) raised to the sum of degrees in I. Fourier inversion yields

\[
\#Q_G^{-1}(b)
=2^{3|E|-|V|}
\sum_{I\in\operatorname{Ind}(G)}
\prod_{v\in I}(-1)^{b_v+\deg(v)}2^{-\deg(v)}.
\tag{7}
\]

This is an exact independence-polynomial evaluation. Although its displayed activities can be negative, the source count is nonnegative. An orientation expansion makes that positivity explicit:

\[
\#Q_G^{-1}(b)
=2^{2|E|-|V|}\sum_{\omega\text{ orientation}}
\prod_{v\in\operatorname{Sink}(\omega)}
\bigl[1+(-1)^{b_v+\deg(v)}\bigr].
\tag{8}
\]

Each sink factor is zero or two. A cyclic component can orient a cycle cyclically and the attached trees toward it, leaving no sink. A tree can orient toward any chosen allowed sink. This independently recovers the exact support criterion.

At the particular target h_G in (6),

\[
\boxed{\#Q_G^{-1}(h_G)
=2^{2|E|-|V|}\#\mathrm{SFO}(G).}
\tag{9}
\]

Exact SFO counting is an established #P-complete problem. Consequently exact source counting in this family is #P-hard under polynomial-time exact scaling/Turing reductions and belongs to #P, while its decision and witness tasks are polynomial. This is a task classification; it does not assume or prove a separation of FP and #P.

The SFO/negative-activity independence-polynomial connection is established literature, including Cohn--Pemantle--Propp and Anand et al. The new connection in this interface is the exact quadratic source, its normalization and source recovery. The imported general-graph hardness theorem is attributed to Bubley--Dyer, not reproved. To ensure the simple-graph scope, we prove an additional subdivision/interpolation bridge: replacing each original edge by an internally disjoint path of length L>=3 gives a simple graph whose SFO count is a polynomial P(L-1) of degree at most the original edge count. Its value P(0) is the original SFO count times two for every original loop. Polynomially many exact simple-graph queries therefore recover the general count. The path-state enumeration, loop convention and bit costs are given in the main proof note. The 2025 minimum-degree-three approximation theorem also transfers to the specific fiber (9), but is not implemented and does not extend to arbitrary SAT.

## 5. A second constructive route: boundary information only

For general explicit local contribution supports C_j, choose anchors a_j, center D_j=C_j+a_j, and let V_j=span D_j. The target becomes b'=b+sum_j a_j. In a chosen order define

\[
U_i=\sum_{j\le i}V_j,\quad W_i=\sum_{j>i}V_j,
\quad\kappa_i=\dim(U_i\cap W_i).
\]

A potentially completable prefix state belongs to

\[
U_i\cap(b'+W_i),
\tag{10}
\]

which is empty or an affine space with at most 2^kappa_i points. The exact recurrence adds a local choice and retains it only if the remaining discrepancy lies in W_i. Positive weights multiply along a transition and add at a shared state. Predecessors give a witness.

The total cost is polynomial in the explicit input times

\[
\sum_i |D_i|\,2^{\kappa_{i-1}},
\tag{11}
\]

with polynomial exact rational bit lengths. Local support construction must be charged. A wrapper extracts support labels from a closed Round 7 actual Gram algebra by splitting only nonzero joint projectors, at most its dimension r per depth, and obtains local source witnesses by the earlier pinning interface.

The classic trellis/subspace-arrangement framework supplies order discovery. Jeong--Kim--Oum Theorem 6.3 gives a fixed-parameter algorithm for finding a width-k ordering over a fixed field, or reporting that none exists. Combined with (11), this makes the explicit-support problem FPT in its minimum boundary width. That theorem is an external dependency. The reference code implements supplied-order elimination and an exponential small-instance layout search, not the general FPT layout algorithm.

### A coupled YES/NO example

Use the square of a path, with colors at the first two vertices pinned to distinct values and the last color pinned. Every triangle propagates c_{i+2}=c_i+c_{i+1}. Pinning the last vertex consistently gives YES; an inconsistent pin gives NO after a distant compatibility condition.

For 64 vertices, the wiring has 189 local blocks, 558 actual source bits and 250 equations. The explicit ordering has width four. Both runs retain at most three states; the YES case attempts 1,110 transitions and the NO case 1,106. The global image has at least 3^125 outputs and the energy support at least 126 values. Those lower bounds are proved by fixing vertex labels and varying independent edge labels; no global histogram was enumerated.

### Local periods compose with boundary elimination

For an explicit support C_j, its translation periods

\[
T_j=\{u:C_j+u=C_j\}
\]

can be discovered by testing candidates in C_j+c for one fixed c. Quotient the output space by a nonzero T_j. A projected witness lifts by arbitrary preimages followed by correcting their discrepancy in block j, where the correction is a period. Repeating quotients and singleton removal takes polynomial time and never grows a local table.

This preserves existence and witnesses, not arbitrary nonuniform counts. It completely removes affine contribution supports. For every inherited boundary cut its width obeys

\[
\kappa'=\kappa-\dim(T_j\cap W)\le\kappa,
\]

where W is the span on the side opposite the owner block. Thus the two decision procedures compose without increasing this sufficient parameter.

## 6. The precise NP-complete residual coupling problem

For every fixed nonempty S subset F2^k, allow arbitrary supplied affine wiring and ask whether sum_j A_j s_j=b with s_j in S.

- If S is affine, substituting affine coordinates gives Gaussian elimination.
- If S is non-affine, the problem is NP-complete.

The hard direction has a short explicit proof. Failure of ternary-XOR closure gives three points x,y,z in S with x+y+z absent. Their affine two-plane meets S in exactly those three points. Affine restrictions and coordinates realize F2^2 minus zero using the permitted equations. With nonzero two-bit labels c_v and e_uv, impose

\[
c_u+c_v+e_{uv}=0\qquad(uv\in E).
\tag{12}
\]

The edge label is nonzero exactly when the endpoint colors differ. Thus (12) is graph 3-coloring. The classification is an elementary specialization of Schaefer's established CSP results; all needed restrictions are explicit, with no unrestricted auxiliary Boolean labels silently added.

The same phi generator realizes this hard family, with its positive multiplicities and still-cheap character product (2). The easy edge-to-vertex graph model and the hard vertex-and-edge-to-edge model use different wiring. The local block alone does not determine complexity.

### Hardness survives substantial local simplification

After reducing to minimum-degree-three graphs, all rank-two contribution planes in (12) intersect pairwise only at zero. Edge planes occupy private edge slots; a nonzero vertex-plane vector occupies its entire star. Hence neither an initial nonzero-overlap merge nor an individual period quotient applies.

There is a stronger statement. For every fixed integer k>=2, NP-completeness persists even when every set of at most k original contribution planes is in direct sum:

\[
\dim\sum_{j\in J}V_j=2|J|\qquad(|J|\le k).
\tag{13}
\]

Clone every nonisolated graph vertex k times and replace each edge by the complete bipartite graph between its clone groups. This preserves 3-colorability and ensures minimum degree at least k. A nonzero relation using r vertex planes and f edge planes, r+f<=k, would force at least k-r+1 edge coefficients from any chosen nonzero vertex coefficient. That contradicts f<=k-r.

For such a small subfamily, the support has 3^|J| points, full affine-hull dimension 2|J| and zero translation-period space. For |J|>=2 it is neither full nor one-hole. The theorem limits these specific local simplifications. It concerns original blocks, not statistical k-wise independence of output bits. It leaves open recursive algorithms that retain products symbolically and eventually combine larger groups. The easy three-plane full-image example in Section 3 also prevents pairwise transversality alone from being called a hardness criterion.

## 7. Why target-focused correlation certificates can still expand exponentially

For an explicitly listed Walsh dictionary B, a relation p(y)=sum_{S in B}a_S chi_S(y) excludes b when p(b) is nonzero and E[p(Q)^2]=0. Its norm requires at most |B|^2 specified Gauss correlations. The singular-safe actual-Gram optimization

\[
\lambda_B(b)=\min_{a^\mathsf T v_B=1}a^\mathsf T G_Ba
\]

is exact rational linear algebra. If a kernel vector evaluates nonzero at b, lambda is zero; otherwise solve G_B w=v_B and obtain lambda=1/(v_B^T w). A nonempty target fiber has probability at least 2^-N, so lambda<2^-N is also a sound exclusion. Failure returns UNKNOWN.

On a distribution supported on the entire output cube except b, every exact target-excluding output function is a multiple of delta_b. Its expanded Walsh expression uses all D=2^m characters. For p(b)=1 with K nonzero terms,

\[
\mathbb E p(Q)^2\ge w_{\min}\left(\frac DK-1\right),
\tag{14}
\]

by Parseval and Cauchy--Schwarz, where w_min is the minimum positive output mass.

For the shifted t-block path, N=3t, D=2^(t+1) and w_min=2^-2t. The universal acceptance threshold 2^-3t requires K>=D-1; exact zero norm requires K=D. If the stronger minimum-mass bound has already been certified and is used as the threshold, the derived necessary condition becomes K>D/2, still exponential. The stronger threshold does not inherit the near-full bound.

This does not bound arbitrary certificates. The point indicator has a linear-size factored formula, and our support merger already gives a polynomial source-compositional proof. Another explicit quadratic map, Q_i=x_i and Q_m=1+sum_i x_i y_i, has the same punctured image but the linear-size source identity

\[
1=Q_m+\sum_i y_iQ_i.
\]

The certificate note derives its exact output law and closed Gram optimum. Source multipliers, output functions and expanded Fourier lists are different proof representations. High expanded correlation cost on these easy examples rules out an interpretation of that cost as universal decision hardness.

## 8. A decision-only invariant that remains equivalent to the main question

For any quadratic system Q, let H_Q be the integer number of violated equations and define

\[
g_Q(u)=\prod_{e\in\operatorname{im}H_Q}(u-e).
\tag{15}
\]

Its degree is at most m+1 and its coefficient list has polynomial bit length. Uniform deterministic polynomial-time construction of this exact minimal polynomial for every Q is equivalent to P=NP.

One direction evaluates g_Q(0) after the usual quadratic circuit encoding of SAT. For the other, under P=NP, each of the m+1 questions “does some x have H_Q(x)=e?” is decidable in polynomial time; multiply the attained factors. No energy multiplicities or exact #SAT counts are computed.

This elementary equivalence makes a precise target available without requiring the complete witness law. It also identifies the unresolved part: constructing the correct minimal relation. The always-available product over every energy 0,...,m annihilates the partition function but does not say whether zero is attained. A short displayed polynomial is not a proof that no roots were omitted.

## 9. Verification and limits

The four main packaged exact suites passed. Highlights include all 274 nonempty supports through three bits; 160 period-quotient instances and 247 lifted residual witnesses; 287 supported random punctured merges and 2,113 decomposition lifts; 90 connected-plane arrangements; 1,280 three-plane source/translated-hole lifts; all 76 simple graphs through four vertices and 1,099 exact target fibers; 22,066 direct-sum checks on bounded original-plane subfamilies; 466 weighted boundary target counts; and 120 dictionary optima. A separate exact graph-class check passed eight local path tables, thirteen multigraph cases, 39 subdivided simple-graph orientation counts and thirteen rational interpolations, including loops, parallel edges, isolated vertices and the empty graph. All five program records are included in the aggregate verification. The detailed records include all counts and the growing graph examples.

Independent branches read the mathematical arguments and implementations, reran one another's suites, checked the external FPT theorem, and performed additional dictionary and translated-hole tests. The audit records say which later additions were checked separately. No proof assistant was used. The finite tests check implementations and identities; the general claims rest on their written proofs.

The project claims no global priority for the classical mechanisms, no polynomial discovery of hidden input decompositions, no polynomial exact counting from P=NP, and no unrestricted Boolean lower bound. Historical mathematical files remain unchanged.

## 10. The next minimal lift

The remaining object is explicit: collective relations among many non-affine local supports. Affine period quotients, connected punctured merges and bounded-width explicit tables are now completed subroutines. A next round should retain their source-witness sections while introducing a representation able to keep independent products symbolic and simplify them when a later collective relation arrives.

Three concrete tests should guide that extension. First, it must recover the three-plane full-image motif without expanding its product support. Second, it must handle a growing nontrivial family whose original planes are pairwise transverse, beyond a fixed motif and beyond the already solved boundary width. Third, it must explain what resource grows on the fixed-k coloring construction, with construction and verification charged. A relation presentation, a constrained subspace arrangement or a compositional source proof are candidates; their usefulness must be established by an actual algorithm or a counterexample.

The minimal energy polynomial remains a separate exact decision target, and operator discovery from Round 7 remains open. These routes should be compared on the same explicit controls. A universal polynomial procedure would decide SAT; a restriction on one of these representations would still need a bridge to all Boolean algorithms before separating P from NP. Neither universal step is supplied by the present results.
