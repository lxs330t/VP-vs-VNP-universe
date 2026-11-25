# Exact Boolean support elimination, punctured subspaces and graph orientations

Date: 2026-11-25. This note supplies the main constructive lift beyond Round 7. Its mechanisms are elementary finite-field linear algebra, sumset convolution and established graph-orientation identities. The explicit quadratic interface, symbolic witness algorithm and comparisons are project derivations. No global priority or unrestricted P-versus-NP claim is made.

## 1. The source and the information retained

Use the fixed map

\[
\phi(x,y,z)=(1+xy,\ 1+(x+y)z),\qquad (x,y,z)\in\mathbb F_2^3.
\tag{1}
\]

It has image S=F2^2 minus zero. Its multiplicities are w(10)=w(01)=2 and w(11)=4. Explicit sections are

\[
10\longleftarrow(1,0,1),\quad
01\longleftarrow(1,1,0),\quad
11\longleftarrow(0,0,0).
\tag{2}
\]

For independent source blocks and supplied two-column binary maps A_j into F2^M, the coupled problem is

\[
\exists X_1,\ldots,X_t:\quad
\sum_j A_j\phi(X_j)=b.
\tag{3}
\]

All vector sums in this note are over F2. Ordinary counting sums are identified explicitly. The local block decomposition and wiring columns are part of the input. Recognizing an arbitrary hidden affine scrambling of all source variables is not assumed. Invertible changes of the output equation basis preserve the subspace geometry and are handled directly by the algorithm.

For nonnegative functions f,g, the support of convolution is the sumset of their supports:

\[
\mathbf1[(f*g)(w)>0]
=\bigvee_{u+v=w}\bigl(\mathbf1[f(u)>0]\land\mathbf1[g(v)>0]\bigr).
\tag{4}
\]

Thus existence can be propagated through supports even when the multiplicities become complicated. The information retained here is an affine carrier and possibly one missing point, together with a source-witness decomposition tree. Exact weights are not propagated.

If A_j has rank two, its contribution support is V_j minus zero, where V_j=im A_j. Rank one gives the full line V_j because a nonzero kernel label realizes zero; rank zero gives the singleton zero. These cases are directly recognized by Gaussian elimination.

## 2. The exact two-support calculation

Let U,V be linear subspaces of a finite-dimensional binary space. Let

\[
A=(a+U)\setminus\{p\},\quad
B=(b+V)\setminus\{q\},
\]

where p and q belong to their respective affine carriers. Put I=U intersect V and d=dim I. Every point w of a+b+U+V has exactly 2^d decompositions w=u+v with u in a+U, v in b+V. Removing p excludes at most one decomposition; removing q excludes at most one more.

**Lemma 2.1.** If d>=2 then

\[
A+B=a+b+U+V.
\tag{5}
\]

If d=1 and I={0,l}, then

\[
\boxed{A+B=(a+b+U+V)\setminus\{p+q+l\}.}
\tag{6}
\]

**Proof.** For d>=2, at least four decompositions exist and at most two are excluded. For d=1, exactly two exist. Both are excluded precisely when the bad pair with first coordinate p and the bad pair with second coordinate q are present and distinct. This requires w in p+q+I, and excludes w=p+q, where those two bad pairs coincide. The unique failing point is p+q+l. All other points retain a decomposition.

At d=0, the decomposition is unique, and the excluded set is generally the union

\[
(p+b+V)\cup(a+U+q).
\tag{7}
\]

That union is usually not one point. The algorithm does not force it into a one-hole representation.

The one-dimensional overlap condition does not imply full support. For U=span(e1,e2), V=span(e2,e3), the sum of their nonzero parts omits exactly e2. The two decompositions of e2 are (0,e2) and (e2,0), both forbidden. This counterexample rejected an initially tempting stronger smoothing claim and determines the correct boundary in (6).

### Affine supports and free directions

For A=a+U and B=(b+V) minus q, the sum is the full carrier whenever U intersect V is nonzero: every sum fiber has at least two decompositions and only one can be excluded. If U is zero, addition merely translates the puncture. Two full affine supports always add to their full affine sum.

These are the other rules used in `punctured_support_solver.py`. A one-dimensional punctured affine carrier is normalized to its remaining singleton. Empty supports are not admitted as nonempty symbolic states.

### Witness recovery uses at most four candidate decompositions

Gaussian elimination finds one carrier decomposition w=u0+v0. All decompositions are

\[
(u_0+z,v_0+z),\qquad z\in I.
\tag{8}
\]

For d>=2, try z=0,l1,l2,l1+l2 for independent overlap vectors l1,l2. At most two fail the hole tests. For d=1, try its two points. The full-affine and singleton cases are simpler. Recursing through the recorded merge tree yields a contribution from each original block, then the constant-size section (2) gives the actual quadratic input assignment.

No support table of size 2^{dim(U+V)} is constructed. The carrier bases, holes and split data require polynomial space; the recovery uses polynomially many binary linear-algebra operations.

## 3. A complete tractable regime: connected overlapping planes

Let V_1,...,V_t be two-dimensional binary subspaces, t>=1. Form their intersection graph: two vertices are adjacent when V_i intersect V_j is nonzero. Suppose this graph is connected, and put W=sum_j V_j and R=dim W.

**Theorem 3.1.** The following exact classification holds:

\[
\sum_{j=1}^t(V_j\setminus\{0\})=
\begin{cases}
W\setminus\{h\},&R=t+1,\\
W,&R\le t,
\end{cases}
\tag{9}
\]

where h is computed by repeated one-dimensional hole transfers. In particular R<=t+1. The support description, target membership and an actual source witness for every attainable target are computable in polynomial time from the supplied wiring columns.

**Proof.** Order the planes along a spanning tree of their intersection graph. Every new V_j intersects the accumulated carrier W_{j-1} nontrivially, so d_j=dim(W_{j-1} intersect V_j) is one or two. Hence

\[
R=2+\sum_{j=2}^t(2-d_j)
=t+1-\#\{j:d_j=2\}.
\tag{10}
\]

As long as d_j=1, equation (6) preserves exactly one missing point and updates h by adding the nonzero overlap vector. If d_j=2 ever occurs, (5) fills the hole. Thereafter a full affine support plus a punctured plane with positive overlap remains full. Equation (10) gives exactly the alternatives in (9). Every step includes the witness lift (8).

All required ranks, intersections and an intersection-graph spanning tree are constructed by Gaussian elimination. This is an effective recognition result for the stated overlap-connected class, rather than a supplied unknown semantic quotient. An invertible linear transformation B of the output sends V_j to BV_j and preserves every intersection dimension; the algorithm does not need to recover B.

The reference solver also tries sound merges beyond this sufficient class. It stops with `UnsupportedCoupling` when no implemented rule applies. This means UNKNOWN. Disconnected intersection-graph components must not be called independent without checking their aggregate spans: pairwise disjoint planes can have collective linear dependencies.

## 4. A higher-order positive motif

Pairwise intersections alone are insufficient even for very small positive examples. Suppose V1,V2,V3 are two-planes, intersect pairwise only in zero, and span a four-dimensional space W. Then

\[
\boxed{(V_1\setminus0)+(V_2\setminus0)+(V_3\setminus0)=W.}
\tag{11}
\]

Since W=V1 direct-sum V2, both projections from V3 to V1,V2 are isomorphisms. For a target u+v in W, choose a nonzero c in V3. Of its three choices, at most one makes u+projection_1(c)=0 and at most one makes v+projection_2(c)=0. One choice remains. This also supplies a constant-size label lift. Translating the three deleted points gives the same full-carrier result for arbitrary punctured affine translates.

The solver implements this as `merge_three`, with direct three-child backtracking. Its applicability is checked by pairwise intersections and total rank. The proof does not authorize merging arbitrary pairwise-transverse planes. The companion dichotomy note shows an NP-complete class where even every fixed-size set of original planes is in direct sum.

## 5. Graph specialization and an explicit global image

Let G=(V,E) be a finite simple loopless graph. For each edge e=uv introduce an independent phi block and place its two output coordinates at u and v:

\[
Q_G(X)=\sum_{e=uv\in E}
\bigl(\phi_1(X_e)e_u+\phi_2(X_e)e_v\bigr).
\tag{12}
\]

There are 3|E| source bits and |V| output equations. This graph family is distinct from the NP-complete coloring family: here blocks live on edges and equations on vertices; in the coloring family blocks live on both vertices and edges, and equations live on edges.

For a connected component C, put

\[
h_C(v)=\deg_C(v)-1\pmod2.
\tag{13}
\]

**Theorem 5.1.** For every connected component with at least two vertices,

\[
\operatorname{im}Q_C=
\begin{cases}
\mathbb F_2^C\setminus\{h_C\},&C\text{ is a tree},\\
\mathbb F_2^C,&C\text{ contains a cycle}.
\end{cases}
\tag{14}
\]

An isolated vertex always has output zero; equivalently its image is F2 minus the point h=1. Different connected components use disjoint coordinates and sources. Thus Q_G(X)=b is feasible exactly when, on every tree component C, b restricted to C differs from h_C. A source assignment is constructed in polynomial time when feasible.

**Proof by symbolic support elimination.** The edge planes are span(e_u,e_v); their intersection graph is connected whenever C is connected and has edges. For a spanning tree, add one leaf edge at a time. Every attachment has one-dimensional overlap generated by its old endpoint coordinate. The hole flips at that endpoint. Each vertex is an old attachment endpoint deg_C(v)-1 times, giving (13). The carrier is all F2^C. If there is an additional edge, its whole two-plane lies in this carrier, so its intersection has dimension two and fills the hole. Subsequent additions preserve full support. This also proves the statement without a graph-orientation theorem.

### A comparison family with exponential moment representations

For a t-edge path, |V|=t+1 and

\[
\operatorname{im}Q_G=\mathbb F_2^{t+1}\setminus\{h_G\}.
\]

Target b=h_G and translate the output by b. The resulting unsatisfiable quadratic map has image the entire punctured cube. Its full actual-correlation algebra has dimension 2^{t+1}-1; its attained integer energies are exactly 1,...,t+1. The exact Round 7 full-algebra construction and the stated energy-level enumeration therefore pay exponential dimension or correlation count on this family. The new support algorithm maintains a carrier basis and one hole throughout.

The preceding Round 6 preprocessing also leaves this example unchanged. A nonzero linear combination of output equations has a nonzero quadratic part: at an edge, the coefficient of xy is the multiplier of its first endpoint equation, and those of xz,yz are the multiplier of the other endpoint. A nonzero endpoint coefficient cannot disappear because every vertex has an incident edge. Thus there is no nonzero affine consequence in the equation span. Each edge sees both local polar forms, whose radicals have trivial intersection; since source blocks are disjoint, the global common polar radical is zero. The specified Fourier fallback retains all |V| independent output equations. These comparisons concern the specified procedures, not all SAT algorithms.

The punctured-cube mechanism appeared in Round 6 as a representation control. The additional content here is the coupled local source, exact symbolic image construction, polynomial witness lift, and the associated correlation-certificate bounds in the companion note.

### A comparison with boundary width

For this graph arrangement and an edge ordering, the subspace intersection at a cut is spanned by vertices incident to both processed and unprocessed edges. Thus its dimension equals the active vertex frontier size.

For K_n, n>=3, every edge order has a cut of width at least n-1. Immediately before the first vertex v becomes finished, n-2 of its incident edges have appeared. The vertex v and these n-2 neighbors have appeared, and no vertex has finished; all n-1 are active. A vertex-by-vertex star order attains width at most n-1. Therefore the minimum boundary width is exactly n-1. The n=2 one-edge exception has width zero.

The symbolic algorithm nevertheless solves every K_n target in polynomial time because a cycle fills the support. This shows that the boundary-width guarantee in the companion algorithm is sufficient, not a necessary characterization of easy decision. Conversely, its boundary algorithm handles coupled YES/NO families not covered by the current symbolic merge rules.

## 6. Exact counts return to independent-set partition functions

Write d_v=deg_G(v). The local normalized character transform of phi is

\[
\gamma(00)=1,\quad\gamma(10)=\gamma(01)=-\tfrac12,
\quad\gamma(11)=0.
\tag{15}
\]

For a Fourier frequency a=1_I on the output vertices, independence of source blocks gives

\[
\beta_I=\prod_{uv\in E}\gamma(a_u,a_v)
=\begin{cases}
(-1/2)^{\sum_{v\in I}d_v},&I\text{ is independent},\\
0,&\text{otherwise}.
\end{cases}
\tag{16}
\]

Fourier inversion therefore proves

\[
\boxed{
\#Q_G^{-1}(b)
=2^{3|E|-|V|}
\sum_{I\in\operatorname{Ind}(G)}
\prod_{v\in I}\left[(-1)^{b_v+d_v}2^{-d_v}\right].
}
\tag{17}
\]

This is an exact independence-polynomial evaluation with specified activities. It reconnects the source-support route to the earlier independent-set/partition-function interface. Every individual correlation (16) is easy, while their complete sum can retain difficult counting information.

### An orientation representation makes positivity transparent

Orient every edge independently and uniformly. A vertex is a sink if it has no outgoing edge. For an independent vertex set I,

\[
\Pr[I\text{ consists of sinks}]=2^{-\sum_{v\in I}d_v}.
\]

For a set containing an edge, this probability is zero. Thus, for s_v=(-1)^{b_v+d_v}, expanding the product gives

\[
\sum_{I\in\operatorname{Ind}(G)}\prod_{v\in I}s_v2^{-d_v}
=2^{-|E|}\sum_{\omega\text{ orientation}}
\prod_{v\in\operatorname{Sink}(\omega)}(1+s_v).
\]

Combining with (17),

\[
\boxed{
\#Q_G^{-1}(b)
=2^{2|E|-|V|}\sum_{\omega}
\prod_{v\in\operatorname{Sink}(\omega)}
\bigl[1+(-1)^{b_v+d_v}\bigr].
}
\tag{18}
\]

Each factor is zero or two. An orientation contributes exactly when all its sinks belong to the allowed set A_b={v:b_v=d_v mod2}; in that case its weight is 2 to the number of sinks. The prefactor can be fractional for isolated vertices or sparse graphs, but (18) is an exact rational identity whose value is the integer source count. No individual orientation is asserted to have a fractional number of source preimages.

This independently confirms (14): a cyclic connected component admits an orientation with no sink, by directing a cycle cyclically and the attached spanning trees toward it. A tree requires a sink but can be oriented toward any selected allowed vertex. Hence it is feasible precisely when A_b is nonempty on every tree component.

At the special target b=h_G, every s_v=-1, and

\[
\boxed{
\#Q_G^{-1}(h_G)
=2^{2|E|-|V|}\,\#\mathrm{SFO}(G).
}
\tag{19}
\]

The independence-polynomial and sink-free-orientation connection is established literature. Cohn--Pemantle--Propp (2002) explicitly recall the Bubley--Dyer (1997) #P-completeness of exact SFO counting and the tree-component existence criterion. Anand--Freifeld--Guo--Wang--Wang (2025), §4.2, give the negative-activity independence-polynomial formulation and develop new approximation algorithms. This project derives their exact connection to the fixed quadratic block, including the factor in (19); it does not claim to have discovered sink popping or its classical counting complexity.

### Passing from the cited graph class to simple loopless graphs

The inspected Cohn--Pemantle--Propp paper allows multiple edges and self-loops; a self-loop has one orientation under its convention. The quoted general-graph hardness statement alone should therefore not silently be treated as a restricted simple-graph theorem. The following exact interpolation supplies the required bridge.

**Lemma.** Exact SFO counting for finite undirected multigraphs with that loop convention reduces in deterministic polynomial time, using polynomially many counting-oracle calls and exact rational arithmetic, to exact SFO counting for simple loopless graphs.

**Proof.** Let G have M edges, counting multiplicity, and ell self-loops. For an integer L>=3, replace every edge by a path of length L with its own L-1 fresh internal vertices. A loop becomes a length-L cycle based at its original vertex. Denote the resulting graph by G_L. All internal vertices are distinct across original edges, so G_L is simple and loopless, including when G had parallel edges or loops.

Write a path's edge orientations as signs relative to the direction from its first original endpoint to its second. An internal vertex is a sink exactly at a consecutive `+,-` pair. Thus an internally sink-free path has a sequence of the form a run of minus signs followed by a run of plus signs. There are L+1 choices. The two completely directed paths give an outgoing edge to precisely one original endpoint each. Each of the other L-1 choices gives no outgoing edge to either original endpoint. For a loop, the two completely directed cycles both give an outgoing edge to their common original vertex, while the remaining L-1 choices give none.

Consequently there is an integer polynomial P_G(z), of degree at most M, obtained as follows. An original nonloop edge has three states: active from either endpoint, each of weight one, or inactive, of weight z. A loop has two distinguishable active states, each of weight one, and one inactive state of weight z. Sum the state weights subject to every original vertex having an outgoing active state. The path classification proves

\[
\#\mathrm{SFO}(G_L)=P_G(L-1).
\tag{20}
\]

At z=0 every edge must be active. The remaining nonloop choices are exactly the original orientations. Each of the ell loops contributes two active cycle choices in place of its one original orientation. Therefore

\[
P_G(0)=2^{\ell}\#\mathrm{SFO}(G).
\tag{21}
\]

Call the simple-graph oracle at L=3,4,...,M+3. These M+1 values determine P_G(0) by ordinary univariate interpolation. Every query graph has O(|V|+M^2) vertices and O(M^2) edges. Every answer has O(M^2) bits, and the integer interpolation nodes and rational interpolation coefficients have polynomial bit length. Recovering P_G(0) and dividing by 2^ell therefore takes polynomial exact bit complexity. Isolated original vertices correctly make every count zero; the case M=0 can also be returned directly. This proves a polynomial-time Turing reduction, not a parsimonious reduction.

Combining this lemma with the established general-graph #P-completeness of exact SFO counting, (19) makes exact source counting for the simple loopless graph quadratic family #P-hard under polynomial-time Turing reductions and exact scaling. It is in #P by guessing the source assignment. Feasibility and witness construction for the same family remain polynomial by (14). This is a complexity classification of the tasks, not an unconditional separation of complexity classes. The external general-graph hardness theorem is cited rather than reproved; its original publisher full text was not retrievable in this session, and the statement was checked in the primary research papers just named. The graph-class bridge (20)--(21) is proved here explicitly.

The standalone `verify_sfo_subdivision.py` independently checks the local orientation table, compares (20) against exhaustive edge-orientation enumeration on small subdivided simple graphs, and reconstructs (21) by exact rational interpolation. Its JSON record is separate from the four main implementation suites. These finite tests validate the reduction's identities; polynomial complexity follows from the preceding proof.

For minimum degree at least three, the 2025 deterministic approximation theorem also transfers through (19) to multiplicative approximation of this particular fiber count. That external approximation algorithm is not implemented here and gives no general SAT algorithm.

## 7. Implemented scope and independent checks

`punctured_support_solver.py` implements exact binary linear algebra, affine/punctured supports, sound pair and three-plane merges, recursive source recovery and the graph specialization. Its generic merge search is polynomial but deliberately incomplete outside the proved regimes. An unavailable merge raises UNKNOWN; an unattainable target in a certified exact support yields a sound NO.

The exact verifier passed 287 supported random affine/punctured merges, 2,113 decomposition lifts, 90 connected plane arrangements and 1,280 three-plane source/translated-hole lifts. It checked all 76 simple graphs through four vertices, all 1,099 target fibers, and both independent-set and orientation counting identities. Complete-graph minimum widths were enumerated only for n=3,4; the general statement is proved above.

Growing examples were handled without global support enumeration: an 80-vertex path with 237 source bits and 2^80-1 outputs (both YES and NO targets), an 80-cycle with 240 source bits, and K20 with 570 source bits and minimum boundary width 19. All extracted source assignments were directly checked. The independent audit separately reviewed the merge rules and backtracking and tested translated three-plane configurations.

The coupled model with arbitrary wiring remains NP-complete, as the companion dichotomy proves. The unresolved task is to find additional effectively verifiable ways to combine collective subspace relations and support constraints, or to prove limits of a specified larger model. The present results neither bound all SAT computations nor resolve P versus NP.
