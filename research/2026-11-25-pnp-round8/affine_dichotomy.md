# Round 8: affine wiring of local supports, an exact dichotomy, and period elimination

Date: 2026-11-25. This branch continues the actual-correlation/decision-compression line of Round 7. It proves an explicit fixed-support classification, constructs a small quadratic hard family with an elementary correlation oracle, and implements a polynomial preprocessing that removes actual local translation periods with a complete witness lift. The classification is an elementary specialization of established Boolean CSP theory, not a new global dichotomy theorem. General P versus NP is not resolved.

## 1. A precise coupled model

Fix a nonempty finite support \(S\subseteq\mathbb F_2^k\). An instance consists of a block count \(t\), an explicit binary matrix \(A\) with \(kt\) columns, and a target \(b\). The task is

\[
\mathrm{Wire}(S):\qquad
\exists s_1,\ldots,s_t\in S,
\quad A(s_1,\ldots,s_t)=b.
\tag{1}
\]

Equivalently, writing A by block columns,

\[
\sum_{j=1}^t A_j s_j=b.
\tag{2}
\]

The local labels have bounded description because S is fixed; only the wiring grows. The same formulation allows individually supplied explicit finite supports \(S_j\). Their list sizes are then part of the input. A succinct local image is not silently assumed to have an explicit table.

This is a natural next step from Round 7: many independent constant-size quadratic blocks are coupled only through linear output equations. The individual block image and every specified character correlation remain easy. Equation (2) asks whether the local choices admit a globally compatible target sum.

## 2. Sharp fixed-support classification

**Theorem 2.1.** For each fixed nonempty \(S\subseteq\mathbb F_2^k\):

- If S is affine, Wire(S) is decidable in deterministic polynomial time, with witness recovery.
- If S is not affine, Wire(S) is NP-complete under polynomial many-one reductions.

The same classification holds for a fixed finite collection of allowed local supports: if all are affine, Gaussian elimination applies; if one is non-affine, using only that support gives the hard subproblem. This statement does not assume or prove P differs from NP. Under P=NP the NP-complete cases would also be polynomial.

### 2.1 The affine case

Write \(S=a+U\), and choose a basis matrix B for U. Each block has a unique coordinate description

\[
s_j=a+Bz_j.
\]

Substitution in (2) gives the ordinary linear system

\[
\sum_j A_jBz_j=b+\sum_j A_ja.
\tag{3}
\]

Gaussian elimination decides consistency and recovers the z_j, hence the labels. When labels are counted with uniform weight, their number is the appropriate power of two given by the nullity of (3). A nonlinear source map onto S can have nonuniform fiber sizes, so this label-count statement is not automatically a weighted source-count algorithm.

### 2.2 Every non-affine support contains an affine three-corner restriction

A nonempty set is affine exactly when it is closed under ternary addition:

\[
x,y,z\in S\Longrightarrow x+y+z\in S.
\tag{4}
\]

For a direct proof, fix \(x\in S\). Then S+x contains zero. Condition (4) is exactly closure of S+x under addition, which makes it a linear subspace. This is the standard affine-relation characterization; it appears as Lemma 3.1A in Schaefer's original paper.

If S is non-affine, choose \(x,y,z\in S\) with \(x+y+z\notin S\). Put

\[
u=y+x,\qquad v=z+x.
\]

The directions u,v are independent: a repeated point or a zero/repeated direction would put x+y+z back in S. The plane

\[
P=x+\operatorname{span}(u,v)
\]

has exactly four points, of which precisely three lie in S:

\[
S\cap P=\{x,x+u,x+v\}.
\tag{5}
\]

Membership in P is expressed by affine linear equations. Thus it is permitted to impose this restriction on every block within the wiring matrix. On the plane, write \(s=x+\alpha u+\beta v\) and define its two-bit color by

\[
c(s)=(1+\alpha,1+\beta).
\tag{6}
\]

Equation (5) becomes exactly

\[
c(s)\in\mathbb F_2^2\setminus\{0\}.
\tag{7}
\]

The coordinate map in (6) is affine linear in s on P: extend the dual coordinate functionals of u,v to the ambient space. Consequently no unrestricted auxiliary variables are needed. The plane restrictions and all ensuing color equations can be assembled directly as affine equations on the original S-block coordinates.

For an explicitly listed S, such a plane is constructible: fix an anchor x and search y,z in S for a failed closure x+y+z. This takes O(|S|^2) membership queries plus polynomial coordinate arithmetic. It is not a semantic oracle about the global solution set.

### 2.3 Three nonzero two-bit labels encode graph 3-coloring

Let G=(V,E) be a loopless graph. Introduce one nonzero two-bit color \(c_v\) for each vertex and one nonzero two-bit label \(e_{uv}\) for each edge. Impose

\[
c_u+c_v+e_{uv}=0\qquad(uv\in E).
\tag{8}
\]

For nonzero vertex colors, an edge admits a nonzero e_uv exactly when c_u differs from c_v. When it exists, e_uv is uniquely determined. Thus solutions of (8) are in bijection with proper colorings of G by the three nonzero vectors of F2^2.

Replace each nonzero label in this construction by the affine encoding (5)–(6). The plane restrictions and (8) give a Wire(S) instance with |V|+|E| blocks and O(k(|V|+|E|)) equations. Every solution corresponds to a unique proper 3-coloring. Graph 3-colorability is NP-complete, and Wire(S) belongs to NP by directly checking the listed labels and affine equations. This proves the theorem.

Schaefer's dichotomy already gives this classification as a special case when arbitrary affine constraints are available. His Lemma 3.3 explicitly constructs three-element binary relations from a non-affine relation. The present four-point argument is particularly short because the model already permits arbitrary affine equations. The contribution here is the explicit connection to the prior quadratic source and the fully exposed coupling and witness maps, rather than a new complexity classification.

### 2.4 A necessary scope qualification

The target b is arbitrary in Theorem 2.1. If 0 belongs to S and the model is restricted to homogeneous equations with b=0, setting every block to zero solves every instance. Thus the general non-affine implication must not be stated without its affine-constant allowance. For the specific three-point support F2^2 minus zero, the graph construction (8) is already homogeneous and remains NP-complete.

The local support cardinality alone is not the classification parameter. In F2^2, one- and two-point supports are affine, three-point supports are non-affine, and the full four-point support is affine again. Arbitrary linear coupling is easy in the affine cases and NP-complete in the three-point case.

## 3. The same quadratic source as Round 7 realizes the hard support

Use the fixed three-input quadratic map

\[
\phi(x,y,z)=\bigl(1+xy,\ 1+xz+yz\bigr).
\tag{9}
\]

Its image is precisely F2^2 minus zero. If the first coordinate vanishes then x=y=1 and the second coordinate is one. Conversely the three nonzero outputs all occur. Its exact fiber multiplicities are

\[
w(10)=2,\qquad w(01)=2,\qquad w(11)=4.
\tag{10}
\]

The normalized local character transform is

\[
\gamma(00)=1,\qquad
\gamma(10)=\gamma(01)=-\tfrac12,\qquad
\gamma(11)=0.
\tag{11}
\]

For example, the first output bit is zero on two inputs and one on six inputs. The joint character is positive on the four inputs yielding 11 and negative on the four yielding 10 or 01. This verifies all normalizations in (11).

Give independent copies of phi to the vertices and edges of G, and use (8) as the output equations. The resulting quadratic Boolean system has

\[
N=3(|V|+|E|),\qquad m=2|E|.
\tag{12}
\]

In explicit coordinates its equations for edge uv are

\[
1+x_uy_u+x_vy_v+x_ey_e=0,
\]

\[
1+(x_u+y_u)z_u+(x_v+y_v)z_v+(x_e+y_e)z_e=0.
\tag{13}
\]

Hence every individual equation is quadratic and depends on at most nine input bits. The reduction establishes NP-completeness for this linearly coupled fixed-gadget family, even with target zero. Given a coloring, choose an arbitrary one of the constant-size preimages in (10) for every vertex and edge label; this is an explicit polynomial witness lift. Reading the vertex labels from a quadratic solution recovers a coloring.

### 3.1 Every individual correlation still factors in polynomial time

For independent source blocks \(X_j\in\mathbb F_2^3\), define

\[
Q(X)=\sum_{j=1}^t A_j\phi(X_j).
\]

For any supplied output frequency a,

\[
\boxed{
\mathbb E(-1)^{a\cdot Q(X)}
=\prod_{j=1}^t\gamma(A_j^{\mathsf T}a).
}
\tag{14}
\]

This follows from independence and (11). The arithmetic beyond the explicitly supplied matrix products is O(t); a generic quadratic Gauss elimination is not even needed. If Q has r output coordinates, the exact count at b is

\[
\#Q^{-1}(b)
=2^{3t-r}\sum_{a\in\mathbb F_2^r}
(-1)^{a\cdot b}\prod_j\gamma(A_j^{\mathsf T}a).
\tag{15}
\]

Thus the obstruction in the NP-complete class cannot be attributed to difficulty computing an individual high-order correlation. It is in the global consistency or aggregation of these easily accessed coefficients. Equations (14)–(15) do not impose a lower bound on every possible algorithm; they locate the work within this representation.

### 3.2 Exact source counting is a weighted coloring sum

For the graph instance in (13), the number of original quadratic input assignments is exactly

\[
\boxed{
\#Q_G^{-1}(0)
=\sum_{\substack{c:V\to\{10,01,11\}\\c_u\ne c_v\ (uv\in E)}}
\left[\prod_{v\in V}w(c_v)\right]
\left[\prod_{uv\in E}w(c_u+c_v)\right].
}
\tag{16}
\]

Every proper vertex coloring fixes its edge labels, and its independent block preimages contribute the product of the positive weights (10). This is a weighted three-color constraint partition sum. Positivity means existence agrees with ordinary 3-colorability. The source count is not the unweighted chromatic polynomial value, and a uniform three-state distribution must not be substituted for (10). A deterministic map from uniformly random bits cannot have a uniform three-element output support, since equal positive fiber sizes would require three to divide a power of two.

The root's separately developed easy graph family places source blocks on edges and syndrome coordinates on vertices. The hard family here places source blocks on both vertices and edges, and syndrome equations on edges. They use the identical local phi and character table. The distinct coupling geometry is essential and prevents conflating the two graph constructions.

### 3.3 Hardness persists when every pair of contribution planes intersects trivially

The preceding hard family admits a sharper geometric restriction. Let

\[
S=\mathbb F_2^2\setminus\{0\},\qquad
V_j=\operatorname{im}A_j.
\]

**Theorem.** Deciding whether

\[
0\in\sum_{j=1}^t A_jS
\]

is NP-complete even when every A_j has rank two and

\[
V_i\cap V_j=\{0\}\quad(i\ne j).
\]

The statement also holds for the source realization using one independent phi block per contribution. Individual correlations still have the polynomial-time product formula (14). This is a hardness statement for the class of restricted instances, not for every family of pairwise-disjoint planes.

**Proof.** First reduce ordinary 3-coloring of a simple loopless graph to the restriction with minimum degree at least three. Repeatedly delete a vertex of current degree at most two. Any proper 3-coloring of the remaining graph extends when that vertex is restored: at most two colors are excluded by already colored neighbors. Record the deletion sequence and restore vertices in reverse order. Thus 3-colorability is equivalent to that of the remaining 3-core. If the core is empty, the original graph is colorable; replace it by the fixed colorable minimum-degree-three graph K_{3,3}. Otherwise retain the core. This is a deterministic polynomial-time many-one reduction, with an explicit witness lift through the deletion stack.

Apply the vertex-and-edge wiring (8) to the resulting graph G. View the output space as one two-bit slot per edge. For an edge e, V_e consists of the vectors supported only on slot e. For a vertex v, V_v consists of the vectors which put the same two-bit label on every edge incident to v and zero elsewhere. These are all rank-two planes. Every nonzero element of V_v has nonzero labels on every slot in the star of v.

Distinct edge planes have disjoint coordinate supports. A vertex plane cannot meet an edge plane nontrivially because its star contains at least three edges. For two distinct vertices u,v, their edge stars intersect in at most the edge uv; a nonzero common vector would have to be supported on that single edge while also being nonzero on every edge of each star. This is impossible. Hence all contribution planes intersect pairwise only at zero. The color-wiring equivalence proves NP-hardness, and membership in NP is direct.

Every contribution support here is V_j minus zero. Its translation-period space is zero: a nonzero translation exchanges its missing point with a present point. Therefore the local-period preprocessing of Section 4 has no initial elimination, and a merger requiring a nonzero pairwise plane intersection has no first step. This identifies a precise remaining obstruction for those two methods: global linear dependencies among several local contributions can encode an NP-complete task even though no pair of their planes overlaps.

Pairwise trivial intersection alone is not a hardness criterion. For example, in F2^2 direct-sum F2^2, take

\[
V_1=\{(a,0):a\in\mathbb F_2^2\},\quad
V_2=\{(0,b):b\in\mathbb F_2^2\},\quad
V_3=\{(c,c):c\in\mathbb F_2^2\}.
\]

These three planes intersect pairwise only at zero, yet

\[
(V_1\setminus\{0\})+(V_2\setminus\{0\})+
(V_3\setminus\{0\})=\mathbb F_2^4.
\]

Indeed, for any target (x,y), choose c among the three nonzero two-bit values while avoiding x and y. At most two values are forbidden. Then a=x+c and b=y+c are nonzero, and (a,0)+(0,b)+(c,c)=(x,y). A successful wider compression theory must distinguish such collectively easy configurations from the color-wiring family. The theorem does not rule out polynomial algorithms without the additional assumption P differs from NP, and it does not assert global novelty for this elementary geometric refinement of the reduction.

### 3.4 The hard family can hide every dependence among a fixed number of local planes

For every fixed integer k at least two, the same decision problem remains NP-complete under the stronger promise that every subfamily of at most k contribution planes is in direct sum:

\[
\dim\left(\sum_{j\in J}V_j\right)=2|J|
\qquad (|J|\le k).
\]

Here k counts original source blocks, not the number of aggregate factors in an adaptive algorithm. This is an explicit limit on detecting global conflict through linear dependencies among a bounded number of original blocks. It is not a lower bound for every bounded-arity algorithm or for recursively constructed representations. This direct-sum condition is also distinct from k-wise independence of the output bits or vanishing low-order output correlations; neither of those statistical properties is asserted.

To prove the promise, take any simple graph of minimum degree at least k and form the color wiring. Suppose a nontrivial linear relation involves r vertex planes and f edge planes with r+f at most k, retaining only nonzero two-bit coefficients. If it has no vertex coefficient, the disjoint edge slots immediately force every coefficient to be zero. Otherwise choose a vertex v with a nonzero coefficient. Of its at least k neighbors, at most r-1 have a nonzero vertex coefficient. Thus at least k-r+1 edges from v lead to vertices absent from this relation. On each such edge slot, cancellation requires the corresponding edge-plane coefficient to equal the nonzero coefficient at v. All these edge planes must be included, so

\[
f\ge k-r+1,
\]

contradicting r+f at most k. Hence the restriction of the sum map to any k planes is injective.

It remains to enforce minimum degree at least k by a polynomial reduction. Delete isolated vertices from an arbitrary graph; if no vertices remain, replace the graph by the fixed YES graph K_2. Replace every remaining vertex by k independent clones and replace each original edge by the complete bipartite graph between the two clone groups. The new minimum degree is at least k. An original coloring extends by giving all clones of a vertex its color. Conversely, from any coloring of the clone graph, select one clone per original vertex; the selected colors form a proper original coloring because every pair of neighboring clone groups was completely joined. There are k|V| vertices and k squared times |E| edges. For fixed k, this is a polynomial many-one reduction. The source-bit reduction and its positive nonuniform multiplicities remain as in Sections 3.1 and 3.2.

For any subfamily J with at most k members, the nonzero support sum consequently has exactly 3 to the power |J| elements in an affine hull of dimension 2|J|. Its translation-period space is zero: in direct-sum coordinates it is the Cartesian product of the three-point local supports, each of which has no period. For two or more such original planes, this image is neither the full span nor the span with one point removed. Thus a group of between two and k original planes has no nonzero translation period and admits neither a full-span nor a one-hole support representation. A method may still carry their product symbolically and later reason about a larger family; the theorem leaves that possibility entirely open.

## 4. A constructive positive preprocessing: eliminate actual local periods

For the general explicit-support model (2), first replace each local support by its contribution set

\[
C_j=A_jS_j\subseteq W,
\tag{17}
\]

where W is the output vector space. Record one original label for every contribution, so a contribution witness can later be lifted to source labels. This aggregation can already make a non-affine S_j into an affine C_j.

Define its translation period space

\[
T_j=\{u\in W:C_j+u=C_j\}.
\tag{18}
\]

It is a linear subspace: zero is a period and a sum of two periods is a period. For a fixed c in C_j, every period belongs to C_j+c, so all candidates are enumerated from the explicit support table. Direct membership tests and Gaussian elimination construct T_j in polynomial time in |C_j| and dim W.

**Theorem 4.1 (exact local-period quotient).** If T_j is nonzero, let \(\pi:W\to W/T_j\). Then

\[
b\in C_1+\cdots+C_t
\quad\Longleftrightarrow\quad
\pi b\in\pi C_1+\cdots+\pi C_t.
\tag{19}
\]

Moreover every witness on the right lifts in polynomial time to a witness on the left.

**Proof and lift.** The forward implication is immediate. Given projected labels, choose arbitrary preimages c_i in C_i. Their discrepancy

\[
\delta=b+\sum_i c_i
\]

lies in T_j. Replace only c_j by c_j+delta. Equation (18) guarantees that this corrected point stays in C_j, and the corrected sum is b. This gives the explicit witness lift.

Repeat this operation while any local period exists; remove singleton contributions by shifting b. Quotienting can expose new periods in other blocks, so it is useful to iterate. Every nonzero quotient decreases the current vector-space dimension, and every singleton removal decreases the number of blocks. Thus there are at most dim W+t operations. Support tables never grow, and the exact description, discovery and lift costs are polynomial in the explicit input.

All affine contribution supports are completely removed by this process: for C_j=a_j+U_j the period space is U_j, and its quotient support is a singleton. At the end, an empty residual instance is YES exactly when its residual target is zero. A nonempty residual is preserved as an equivalent smaller problem; it is not reported as UNSAT.

### A genuine propagation example

Let a,b be independent and use

\[
C_1=\{0,a\},\qquad
C_2=\{a,b,a+b\}.
\]

The second support initially has no nonzero period. Quotienting by the period span(a) of C_1 makes its image \(\{0,\bar b\}\), which now has a full one-dimensional period. A second quotient removes it. The global image is span(a,b), and all four targets are certified and lifted. This is a small example of a global quotient making previously non-affine local data affine.

The algorithm uses explicit local support tables, not the unknown global solution set or a supplied semantic-equivalence oracle. It preserves existence and a witness. Nonuniform multiplicity weights need additional information and are not preserved merely by taking support.

### Compatibility with boundary-width algorithms

Choose an anchor a_i in C_i and define \(V_i=\operatorname{span}(C_i+a_i)\). A local period satisfies T_j subset V_j. At any cut of a block ordering, suppose the side U contains block j, and let W' be the span of the opposite side. For quotienting by T=T_j,

\[
\begin{aligned}
\dim\pi U&=\dim U-\dim T,\\
\dim\pi W'&=\dim W'-\dim(W'\cap T),\\
\dim\pi(U+W')&=\dim(U+W')-\dim T.
\end{aligned}
\]

Therefore the cut connectivity obeys

\[
\boxed{
\kappa'=\kappa-\dim(W'\cap T)\le\kappa,
\quad
\kappa=\dim U+\dim W'-\dim(U+W').
}
\tag{20}
\]

The formula with the two sides exchanged handles the other case. Recentring after projection gives \(\pi V_i\), so the argument continues under iteration. Singleton removal has zero centered span. Thus period elimination composes with the separate boundary-state algorithm without increasing its supplied-order width. The boundary branch independently checked this argument.

## 5. Independent audit of the punctured-support merge law

An initially tempting strengthening was false: two punctured planes with a nonzero intersection need not sum to a full subspace. For

\[
U=\operatorname{span}(a,\ell),\qquad
V=\operatorname{span}(b,\ell)
\]

with independent a,b,ell, the vector ell has only the decompositions (0,ell) and (ell,0), both forbidden. Indeed,

\[
(U\setminus\{0\})+(V\setminus\{0\})
=(U+V)\setminus\{\ell\}.
\tag{21}
\]

The root's corrected general law passes an independent audit. If P and Q are affine spaces with direction intersection T, holes p in P and q in Q, and d=dim T, then every point in P+Q has 2^d decompositions. At most two are forbidden by the holes. Consequently:

- d>=2: at least four decompositions exist, and the sum of the punctured spaces is all of P+Q.
- d=1, T={0,ell}: both decompositions are forbidden precisely at p+q+ell, and the sum misses exactly that point.
- d=0: every decomposition is unique. The missing locus is the union of the two slices p+Q and P+q, so a one-hole closure cannot be assumed.

The d=1 conclusion also handles the case P or Q is a line. The proof is a finite fiber argument, not a heuristic about large support. The root uses this law to derive graph and chain support formulas and source-witness reconstruction; this branch does not duplicate that implementation.

The root's extension to a connected family of rank-two planes also follows exactly. Let V_1,...,V_t have a connected intersection graph, where adjacency means nonzero intersection, and choose a connected ordering. Put U_j=V_1+...+V_j and d_j=dim(U_{j-1} intersect V_j) for j>=2. Every d_j is either one or two, and

\[
R=\dim U_t=2t-\sum_{j=2}^t d_j\le t+1.
\]

If R=t+1, all intersections have dimension one. Starting with the missing point zero of V_1, each merge updates the missing point by adding the unique nonzero intersection vector; the final sum is U_t with exactly that recursively determined point removed. If R<=t, some merge has intersection dimension two, and the at-most-two-forbidden-decompositions argument fills its entire span. A full U plus V minus zero is all of U+V whenever U and V have positive-dimensional intersection, since each output then has at least two decompositions and only the choice of zero in V is forbidden. Thus fullness persists through the remaining connected ordering. This proves the root's rank criterion. It is a sufficient structural class; Section 3.3 gives a full-image example outside it.

For the edge-block graph family, I also independently checked the root's formulas

\[
\#Q_G^{-1}(b)
=2^{3|E|-|V|}
\sum_{I\text{ independent}}
\prod_{v\in I}(-1)^{b_v+\deg v}2^{-\deg v}
\]

and, for h_v=deg(v)-1 modulo two,

\[
\#Q_G^{-1}(h)=2^{2|E|-|V|}\#\{\text{sink-free orientations of }G\}.
\]

The first follows from (11); an adjacent pair in the dual vertex set forces a local zero character. The second follows by inclusion-exclusion over sink events. More generally, with s_v=(-1)^{b_v+deg v}, the independent-set sum is

\[
\mathbb E_{\omega}\prod_v(1+s_v\mathbf1_{v\text{ is a sink in }\omega}).
\]

This is a nonnegative weighted sum over orientations whose sinks all lie in {v:s_v=1}, with weight 2 per allowed sink. A cyclic connected component has a sink-free orientation; a tree can orient all edges toward any chosen allowed sink. This independently confirms the support classification. These statements concern loopless graphs, including isolated vertices; any rational power-of-two prefactor cancels correctly in the exact identity.

## 6. Executed verification

The standard-library implementation is `affine_dichotomy.py`; the exact verifier is `verify_affine_dichotomy.py`. The latter writes `affine_dichotomy_results.json` beside itself.

With seed 2026112508, the executed run passed:

- all 274 nonempty supports in F2^k for 0<=k<=3;
- 66 affine identifications and 208 explicit non-affine three-corner restrictions;
- 160 random local-period quotient instances, with feasibility compared to exhaustive label enumeration and 247 residual witnesses lifted;
- 244 cut-width nonincrease checks;
- 40 arbitrary affine-support families completely reduced;
- the two-step global period cascade and contribution-to-source label sections;
- all 76 simple graphs on up to four labelled vertices, with 1,777 proper colorings lifted to quadratic source assignments;
- 93 degree-three-core equivalences and 166 coloring lifts through removed vertices;
- 9,807 pairwise-zero plane-intersection checks in the restricted hard family;
- 22,066 direct-sum checks on subfamilies of up to four original planes in clone graphs, and 162 clone colorings projected to original colorings;
- the explicit three-plane, pairwise-zero-intersection example with full four-dimensional support;
- three independently enumerated full quadratic output histograms, including the triangle instance with 18 source bits;
- 84 exact factored-character checks against those histograms and the weighted coloring count at the zero target.

The tests validate finite support logic, source weights, correlation signs and witness lifts. The classification and asymptotic bounds depend on the proofs and the cited NP-completeness theorem. No proof assistant was used.

## 7. Primary sources and scope

1. Thomas J. Schaefer, *The complexity of satisfiability problems*, STOC 1978, pp.216–226, DOI 10.1145/800133.804350. Original paper PDF inspected: https://www.khoury.northeastern.edu/home/lieber/courses/csg260/f06/materials/papers/max-sat/p216-schaefer.pdf . In particular Lemma 3.1A gives ternary-XOR closure of affine relations, Lemma 3.3 derives three-element binary relations from non-affine relations, and Lemma 4.1 states the constants version of the classification. The fixed-support theorem above is a direct specialization with an explicit short reduction.

2. M. R. Garey, D. S. Johnson and L. Stockmeyer, *Some simplified NP-complete graph problems*, Theoretical Computer Science 1(3), 237–267 (1976), DOI https://doi.org/10.1016/0304-3975(76)90059-1 . Primary paper PDF: https://www.acs.uwinnipeg.ca/ychen2/journalpapers/Garey-Johnson-2maxsat.pdf . The stated graph 3-colorability hardness supplies the external NP-complete source. The full graph-hardness proof is not reproduced here.

3. Round 7 of this repository, especially the constant-energy phi block, actual correlation oracle, and the coefficient-access distinctions. Its completed results are antecedents, not new claims of this round.

For the separate graph counting audit, the primary current paper *Sink-Free Orientations: A Local Sampler with Applications*, by Konrad Anand, Graham Freifeld, Heng Guo, Chunyang Wang and Jiaheng Wang, explicitly attributes exact #P-completeness to Bubley–Dyer 1997 and discusses exact and approximate sampling. Inspected author PDF: https://homepages.inf.ed.ac.uk/hguo/papers/sfo.pdf . The original cited work is *Graph Orientations with No Sink and an Approximation for a Hard Case of #SAT*, SODA 1997, pp.248–257, https://dl.acm.org/citation.cfm?id=314161.314263 . This branch verified the new algebraic identities but did not reconstruct the original exact-counting hardness proof. The classification in Theorem 2.1 does not depend on this counting result.

The substantive interpretation for this project is that local support closure and cheap individual correlations survive both easy and NP-complete couplings. The period quotient supplies one fully effective simplification; the root's punctured-space merger and the boundary algorithm supply others. Their general residual problem remains a genuine NP-complete target. Neither the classification nor the failure of any particular compressor proves an unrestricted complexity-class separation.
