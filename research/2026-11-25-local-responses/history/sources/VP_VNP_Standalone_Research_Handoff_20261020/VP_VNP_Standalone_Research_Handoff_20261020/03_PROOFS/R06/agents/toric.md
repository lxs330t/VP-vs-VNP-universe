# Round 6 branch C: toric fibers, coherent tests, and support-conditioned repair

Status: complete internal derivations and exact finite regressions. No VP/VNP separation, novelty claim, or general superpolynomial lower bound. Field is C. Root owns the common contract and main synthesis.

## 1. Frozen maps and notation

Let `X=(x_ij)`, `T=(t_ij)`, physical degree `d=n`, and `W_n=C[X]_n`.

For a permutation sigma, write

\[
X^\sigma=\prod_{i=1}^n x_{i,\sigma(i)},\qquad
T^\sigma=\prod_{i=1}^n t_{i,\sigma(i)},\qquad
\epsilon_\sigma=\operatorname{sgn}(\sigma).
\]

The frozen target and control are

\[
\Psi_+(T)=\operatorname{per}_n(T\odot X),\qquad
\Psi_-(T)=\det_n(T\odot X).
\]

Let `z_sigma` denote the coefficient coordinate of `X^sigma`; denote all other physical degree-n coefficient coordinates by `z_alpha`, alpha not a permutation exponent. Their pullbacks are

\[
\Psi_+^*z_\sigma=T^\sigma,\qquad
\Psi_-^*z_\sigma=\epsilon_\sigma T^\sigma,
\qquad
\Psi_\pm^*z_\alpha=0\quad(\alpha\notin S_n).
\]

No restrictions on circuit constants, cancellations, or internal topology are introduced.

## 2. Coordinate-monomial tests cannot distinguish the signed and unsigned targets

For a degree-k monomial in supported coefficient coordinates,

\[
z^a=\prod_{\sigma\in S_n}z_\sigma^{a_\sigma},\qquad
|a|=k,
\]

define

\[
M(a)=\sum_\sigma a_\sigma P_\sigma\in\mathbb N^{n\times n},
\qquad
\chi(a)=\prod_\sigma\epsilon_\sigma^{a_\sigma}\in\{1,-1\}.
\]

Then

\[
\Psi_+^*z^a=T^{M(a)},\qquad
\Psi_-^*z^a=\chi(a)T^{M(a)}. \tag{2.1}
\]

Any coefficient monomial containing an unsupported coordinate maps to zero under both maps.

**Theorem 2.1 (all-degree monomial blindness).** If L is spanned by an arbitrary subset of coefficient-coordinate monomials, including unsupported coordinates if desired, then

\[
\operatorname{rank}(\Psi_+^*|_L)
=\operatorname{rank}(\Psi_-^*|_L)
=\#\{M(a):z^a\in L,\ a\text{ supported on permutations}\}. \tag{2.2}
\]

**Proof.** The distinct physical parameter monomials `T^M` are linearly independent. Each nonzero column of either pullback is a nonzero scalar multiple of exactly one such monomial. The set of nonzero fibers is identical for the two signs. This proves (2.2), without any bound on k. QED.

For the entire degree-k supported coordinate ring, the rank is the number of nonnegative integer matrices with every row and column sum k. Indeed a sum of k permutation matrices has these margins; conversely, a k-regular bipartite multigraph has a perfect matching by Hall's theorem, and removing one matching and inducting decomposes the matrix into k permutation matrices. Thus this rank is the Ehrhart function of the Birkhoff polytope.

For n=3 its Hilbert series is

\[
\frac{1-t^3}{(1-t)^6},\qquad
H_3(k)=\binom{k+5}{5}-\binom{k+2}{5}, \tag{2.3}
\]

where the second binomial is zero for k<3. The first ranks are 6, 21, 55.

## 3. Exact Gram blocks: even all global spectra are sign-blind

Give the coefficient and parameter polynomial rings their standard complex Gaussian/Fischer inner products. Thus the norm squared of a monomial is its multi-index factorial. In the orthonormal bases

\[
e_a=z^a/\sqrt{a!},\qquad f_M=T^M/\sqrt{M!},
\]

the two pullbacks act by

\[
A_+e_a=\sqrt{M(a)!/a!}\,f_{M(a)},\qquad
A_-e_a=\chi(a)\sqrt{M(a)!/a!}\,f_{M(a)}.
\]

Let `D_k e_a=chi(a)e_a`, extending D by any unit signs on monomials involving unsupported coordinates. Then

\[
A_-=A_+D_k,\qquad
B_-:=A_-^\dagger A_-=D_k^\dagger B_+D_k. \tag{3.1}
\]

On the fiber `F_M={a:|a|=k,M(a)=M}`, the Gram block is

\[
(B_+)_{a,b}=\frac{M!}{\sqrt{a!b!}},\qquad
(B_-)_{a,b}=\chi(a)\chi(b)\frac{M!}{\sqrt{a!b!}}. \tag{3.2}
\]

Each block has exactly one nonzero eigenvalue,

\[
\lambda_M=M!\sum_{a\in F_M}\frac1{a!}. \tag{3.3}
\]

Hence ranks, all singular values, all Schatten norms, spectral moments, and any unitary-conjugacy invariant of these complete pullbacks or Grams agree. Arbitrary diagonal monomial inner products give the same conjugacy conclusion because D remains unitary.

**Scope.** This is a statement about the full coefficient test space, or a D-invariant test subspace. It does not say arbitrary coherent subspaces have equal ranks. It also does not say physical `GL_(n^2)` isotypic blocks have equal spectra: the coefficient sign flip is not established to arise from a physical variable substitution, so it need not preserve those blocks.

## 4. Degree three is the first coherent det/per distinction

### 4.1 Equality of all degree-at-most-two kernels

For a degree-two supported coefficient monomial `z_sigma z_tau`, form the bipartite multigraph with adjacency matrix `P_sigma+P_tau`. Each connected component is an alternating even cycle, with double edges allowed. Let c(M) be the number of components. The cycles of `sigma^(-1) tau` are exactly these components, so

\[
\epsilon_\sigma\epsilon_\tau
=\operatorname{sgn}(\sigma^{-1}\tau)
=(-1)^{n-c(M)}. \tag{4.1}
\]

Thus the sign is constant on each degree-two exponent fiber. At degree one the permutation exponent determines sigma uniquely. Consequently on each k=0,1,2 there is an invertible diagonal map on the parameter-monomial image with

\[
\Psi_-^*=U_k\Psi_+^*,
\quad
\ker\Psi_-^*=\ker\Psi_+^*.
\]

This equality includes unsupported coordinates, which belong to both kernels. Therefore **no arbitrary coherent coefficient-degree-one or coefficient-degree-two test subspace distinguishes the frozen targets by pullback rank**.

### 4.2 The explicit cubic

For n=3 set

\[
E=z_{123}z_{231}z_{312},\qquad
O=z_{132}z_{213}z_{321},\qquad F_3=E+O.
\]

The three even and the three odd permutation matrices each sum to the all-ones matrix. Therefore

\[
\Psi_+^*F_3=2\prod_{i,j=1}^3t_{ij},\qquad
\Psi_-^*F_3=0. \tag{4.2}
\]

On `L=C F_3`, the ranks are respectively one and zero. For any n>=3 extend all six permutations by the identity on indices 4,...,n. The same formula becomes

\[
\Psi_+^*F_3
=2\left(\prod_{i,j\le3}t_{ij}\right)
\left(\prod_{i=4}^nt_{ii}^3\right),\qquad
\Psi_-^*F_3=0. \tag{4.3}
\]

Together with the degree-two kernel theorem, coefficient degree three is the exact first degree in which any coherent pullback-rank distinction between these targets is possible, for every n>=3. For n=1,2 the supported monomial map has no toric relations and the kernels agree in every degree.

### 4.3 Interpretation and its strict limitation

The unsigned toric relation is `E-O`; the signed image is annihilated by `E+O`. This is an instance of different embedded kernels with identical Hilbert functions and global spectra.

It also gives an elementary obstruction to direct entrywise reweighting: there is no fixed complex matrix eta with

\[
\det(\eta\odot X)=\operatorname{per}_n(X),\qquad n\ge3.
\]

All eta entries involved would have to be nonzero. Comparing permutation coefficients and multiplying the three even equations and the three odd equations gives the same product of eta entries with opposite sign. This forces 1=-1. This is a restricted Pólya-type signing/reweighting obstruction, not a general circuit lower bound and not an obstruction to larger determinantal representations.

## 5. Stronger universal countermodel: the row product

Define

\[
Q_n(X,T)=\prod_{i=1}^n\left(\sum_{j=1}^nt_{ij}x_{ij}\right). \tag{5.1}
\]

It has a legal shared-state chain with one state in each degree 2,...,n-1, hence

\[
\mu(Q_n(\cdot,T))\le n-2. \tag{5.2}
\]

Every permutation coefficient is exactly

\[
[X^\sigma]Q_n=T^\sigma=[X^\sigma]\Psi_+(T). \tag{5.3}
\]

Let `pi_perm` retain only permutation-monomial coefficient coordinates. Then

\[
\pi_{\rm perm}Q_n=\Psi_+,
\]

where the right side is viewed in the supported coordinate subspace.

**Theorem 5.1 (all-degree coherent support-only ceiling).** For every polynomial coefficient test space L using only permutation coordinates, with no restriction to monomial-spanned spaces or to a fixed degree,

\[
Q_n^*|_L=\Psi_+^*|_L.
\]

Since the Q chain is one legal profile of budget n-2,

\[
\operatorname{rank}(\Psi_+^*|_L)
\le\max_{|\mathbf r|\le s}\operatorname{rank}(\Phi_\mathbf r^*|_L),
\qquad s\ge n-2. \tag{5.4}
\]

**Proof.** Equation (5.3) is an identity in independent parameters T, so substituting into any polynomial in those coordinates preserves it. Q is obtained from the universal state map by a polynomial parameter specialization; specialization cannot increase pullback rank, so its rank is at most that of its covering universal profile. QED.

The cubic F_3 from Section 4 therefore does not annihilate all small-state realizations. For n=3 it is already nonzero on the budget-one profile (a product of a linear form and a quadratic). For general n it is nonzero on the Q chain of budget n-2.

**Corollary 5.2 (full-coordinate monomial ceiling at budget n-2).** If L is spanned by arbitrary coefficient-coordinate monomials, including unsupported ones, then (5.4) holds as well.

**Proof.** Every coefficient monomial with nonzero permanent pullback involves only permutation coordinates, on which Q has the identical image. Thus Q's image span contains the permanent's image span. Additional coefficient monomials may enlarge Q's image but cannot reduce that span. QED.

This is stronger than using determinant merely as a polynomial-budget control. It says that even unlimited coefficient degree and coherent combinations of supported coordinates cannot prove a universal state lower bound beyond n-2 under this target family.

## 6. Off-support coherence can evade Q, but not automatically all circuits

Index row-transversal monomials by `j=(j_1,...,j_n)`, writing

\[
z_j=[\prod_i x_{i,j_i}]p.
\]

For n>=2 take

\[
a=(1,2,3,\ldots,n),\quad b=(2,1,3,\ldots,n),
\quad c=(1,1,3,\ldots,n),\quad d=(2,2,3,\ldots,n).
\]

The first two are permutation coordinates and the latter two are unsupported collision coordinates. The Segre quadric

\[
F_2=z_a z_b-z_c z_d \tag{6.1}
\]

satisfies

\[
Q_n^*F_2=0,
\]

while

\[
\Psi_+^*F_2
=t_{11}t_{12}t_{21}t_{22}\prod_{i=3}^nt_{ii}^2,
\qquad
\Psi_-^*F_2=-\Psi_+^*F_2. \tag{6.2}
\]

Thus adding off-support terms coherently can expose Q's unwanted coefficients. But this is only a certificate against the row-product model. Determinant violates it too and lies in a polynomial-budget state class. It cannot be promoted to a universal-circuit certificate.

## 7. An explicit polynomial-budget determinant profile

Set `A=T odot X`. Write

\[
\det(\lambda I-A)=\lambda^n+c_1\lambda^{n-1}+\cdots+c_n,
\quad c_0=1.
\]

Use the division-free Newton recurrence over C,

\[
c_1=-\operatorname{tr}A,
\quad
c_k=-\frac1k\left(
\sum_{i,j}(A^{k-1})_{ij}A_{ji}
+\sum_{h=1}^{k-1}c_{k-h}\operatorname{tr}A^h
\right). \tag{7.1}
\]

For each 2<=k<=n-1 choose U_k spanned by all n^2 entries of A^k and c_k. Matrix entries obey

\[
(A^k)_{ij}=\sum_l(A^{k-1})_{il}A_{lj}.
\]

Every expression in (7.1) uses products of already available lower-degree states (c_1 belongs to U_1). The same recurrence gives c_n as output; no degree-n matrix entries need be stored. Hence

\[
\mu(\det_n(T\odot X))\le(n-2)(n^2+1),\qquad n\ge2. \tag{7.2}
\]

All transition coefficients depend polynomially on T, with rational constants 1/k. Thus weighted determinant has an actual legal profile, not merely a pointwise complexity assertion.

Equations (2.2) and (7.2) already rule out all-degree coordinate-monomial rank separation above this budget. The Q countermodel strengthens the budget to n-2 and also rules out supported coherent tests.

## 8. Positive repair: impose actual matching support before testing

The countermodel Q has many unwanted row-transversal coefficients. One can therefore restrict each universal state map by the equations setting every non-permutation coefficient to zero. Let `J_bad` be the ideal generated by those pulled-back coordinates. Certificates on this constrained model must vanish on its whole complex zero set, equivalently belong to `sqrt(J_bad)` after pullback. Merely deleting the unsupported coordinates of the map is not this restriction.

**Closure qualification.** In general this treats the closure of the actual support-constrained image, `closure(im(Phi) intersect S_match)`, not `closure(im(Phi)) intersect S_match`. These can differ: `(a,b)->(a,ab)` has `(0,1)` in its full image closure, whereas the image under the exact constraint `a=0` is only `(0,0)`. Thus a support-conditioned certificate is initially an exact-computation or support-preserving-border certificate. It is not automatically an unrestricted border-complexity certificate. The cubic class below has a separate closedness proof, so its border consequence is legitimate.

There is a complete positive theorem for linear-ideal complexity and, consequently, for all cubic state profiles.

### 8.1 Linear-ideal complexity equals support hitting size

For a homogeneous p define

\[
\lambda(p)=\min\{\dim L:L\subseteq W_1,\ p\in(L)\}.
\]

For its monomial support define

\[
\tau(p)=\min\{|S|:\text{every supported monomial is divisible by some variable in }S\}.
\]

**Theorem 8.1.** Suppose p is homogeneous for a positive integer variable weighting w, and all variable weights are pairwise distinct. Then

\[
\lambda(p)=\tau(p). \tag{8.1}
\]

**Attribution.** This is an elementary reconstruction/application of the slice-strength hitting-set principle, not a new claimed theorem. Brand–Kaski–Wang, *Partition Rank and Algebraic Circuit Lower Bounds*, arXiv:2607.02241v2, Section 3 Lemmas 7–8, prove equality on Gale-antichain supports. Ordering variables by their distinct w weights makes our equal-weight support a Gale antichain: a nontrivial Gale comparison strictly changes the positive weighted sum. The direct Gaussian-elimination proof below is included to make the special case self-contained.

**Proof, upper bound.** If S hits every supported monomial, assign each monomial to one chosen variable dividing it. This gives `p=sum_(x_i in S) x_i q_i`, so lambda<=tau.

**Proof, lower bound.** Suppose `p in (L)` and dim L=r. Order variables by decreasing w and Gaussian-eliminate a basis of L. Its reduced linear basis can be written

\[
\ell_j=x_{p_j}-\sum_{q\notin S}a_{jq}x_q,
\qquad S=\{p_1,\ldots,p_r\},
\]

where each nonzero a_jq has `w_q<w_(p_j)`. Thus modulo (L), replacing a pivot variable strictly lowers weight. If p has common weight D, its quotient normal form has weight-D part exactly equal to the sum of p's monomials avoiding S: those monomials are unchanged, while every monomial using S yields only smaller weights after substitution. Because p lies in (L), its normal form is zero. The original nonpivot monomials are distinct and linearly independent, so none occurs. Therefore S hits every supported monomial and tau<=r. QED.

Equivalently, the weighted initial ideal of an ideal generated by r linears is generated by r coordinate variables; weighted homogeneity gives `in_w(p)=p`. The proof above spells out the relevant initial-ideal argument without relying on a Grassmannian theorem.

### 8.2 Application to matching-supported polynomials

Every polynomial

\[
p(X)=\sum_{\sigma\in S_n}c_\sigma X^\sigma
\]

is homogeneous for the pairwise distinct positive integer weights

\[
w_{ij}=(n+1)i+j.
\]

Indeed every permutation monomial has weight

\[
\sum_i((n+1)i+\sigma(i))
=(n+2)n(n+1)/2.
\]

If all permutation coefficients are nonzero, then tau(p)=n: a full row is a hitting set of size n, while the n cyclic permutation matchings are pairwise edge-disjoint, so fewer than n entries cannot hit them all. Hence

\[
\boxed{\lambda(p)=n\quad\text{for every full-supported matching polynomial.}} \tag{8.2}
\]

The conclusion is insensitive to the coefficient signs. It therefore holds equally for weighted permanent and weighted determinant when all T entries are nonzero. This is a support/linear-ideal theorem, not an all-degree circuit lower bound.

### 8.3 Cubic state complexity is exactly linear-ideal complexity

At physical degree three, the only internal space is U_2. If `dim U_2=r`, expanding the output in a basis q_1,...,q_r gives

\[
p=\sum_{j=1}^r\ell_jq_j,
\]

so lambda(p)<=r. Conversely every such expression is a legal profile by choosing `U_2=span{q_j}`. Thus

\[
\mu(p)=\lambda(p)\qquad(d=3). \tag{8.3}
\]

The zero polynomial has both quantities zero. A degree-three output has no direct linear or constant contribution: every allowed output product has degree split 1+2, so the budget-zero profile outputs only zero. This verifies profile coverage, including r=0. Every quadratic is a linear combination of products from U_1, so the converse construction introduces no additional restriction on U_2.

In fact for every matching-supported cubic, including coefficients that vanish,

\[
\mu(p)=\lambda(p)=\tau(p)\in\{0,1,2,3\}.
\]

For n=3 and all T entries nonzero,

\[
\boxed{\mu(\operatorname{per}_3(T\odot X))
=\mu(\det_3(T\odot X))=3.} \tag{8.4}
\]

This covers every cubic profile and all cancellations. It does not rely on requiring intermediate states to be multihomogeneous.

There is also an unrestricted border statement specifically at cubic degree. For fixed r, the incidence variety

\[
\{(L,p)\in\operatorname{Gr}(r,W_1)\times W_3:p\in (L)_3\}
\]

is closed: `(L)_3` is a vector subbundle of constant dimension `dim W_3-dim Sym^3(C^(N-r))`. Projection to W_3 is closed because the Grassmannian is projective. Its image is exactly `{p:lambda(p)<=r}` (enlarge smaller spans to dimension r). Thus the cubic budget-r locus itself is closed. Equation (8.4) therefore gives the same lower bound against unrestricted cubic budget-r border realizations; this relies on the separate linear-ideal argument and must not be generalized to arbitrary graded state models.

This closedness is classical slice-strength geometry, independently reconstructed here; see *Polynomials of small slice rank and strength*, arXiv:2509.12322v1, Section 2 Proposition 2.0 (which attributes the cubic case to DES17, Proposition 2.2).

### 8.4 Explicit constrained coefficient certificates and their exact first degrees

Choose cyclic edge-disjoint permutation matchings `sigma_0,sigma_1,sigma_2` on 3x3 entries. For r=1,2 define

\[
G_r=\prod_{j=0}^{r}z_{\sigma_j}.
\]

**Proposition 8.2.** On all matching-supported cubic outputs with mu<=r,

\[
G_r=0,\qquad r=1,2. \tag{8.5}
\]

**Proof.** By (8.1) and (8.3), all supported matching monomials admit a hitting set of at most r matrix entries. If all r+1 chosen coefficients were nonzero, that set would have to hit r+1 edge-disjoint matchings, impossible. QED.

Both weighted per_3 and det_3 have nonzero G_r for nonzero T. Thus this gives explicit support-conditioned universal certificates for the exact cubic lower bound three.

The coefficient degrees r+1 are minimal. Every coordinate r-plane in the six matching coefficients consists of sums of at most r permutation monomials, and each such monomial costs one internal quadratic state. A polynomial of degree k<=r vanishing on all these planes is zero: every one of its monomials uses at most k<=r distinct coefficient variables and survives on its own supporting coordinate plane. Therefore there is no nonzero coefficient polynomial of degree <=r vanishing on the whole constrained class.

For the state parameterization with r states, (8.5) implies `Phi_r^*G_r in sqrt(J_bad)`. This is an exact radical-membership statement. We have not constructed explicit multipliers expressing a power of this pullback in J_bad.

For r=1, there is also a direct factorization description: any nonzero matching-supported cubic `p=ell q` has multihomogeneous factors for both row and column gradings. Since ell is linear, it must be a scalar multiple of one matrix entry x_ij, so p uses only matching monomials containing that entry. This immediately implies (8.5), and also implies F_3=E+O vanishes on the constrained budget-one model.

### 8.5 Complete support-constrained coefficient ideals for n=3

Denote the three even coefficient coordinates by e_1,e_2,e_3 and the three odd ones by o_1,o_2,o_3. Inside this six-dimensional matching-support space, let `C_r^match` denote all cubic outputs of budget <=r. Their vanishing ideals are exactly

\[
\begin{aligned}
I(C_0^{\rm match})&=(e_1,e_2,e_3,o_1,o_2,o_3),\\
I(C_1^{\rm match})&=(e_i e_j:i<j)+(o_i o_j:i<j),\\
I(C_2^{\rm match})&=(e_1e_2e_3,\ o_1o_2o_3),\\
I(C_3^{\rm match})&=0. \tag{8.6}
\end{aligned}
\]

**Proof.** By (8.1)–(8.3), a coefficient support is allowed precisely when its matchings can be hit by r entries. Distinct same-parity permutations on three symbols have relative permutation a 3-cycle, hence no common entry. Opposite-parity permutations have relative permutation a transposition, hence share exactly one entry. A one-entry hitting set therefore permits at most one even and one odd coefficient, and any such pair shares an entry. This proves the budget-one description. A two-entry set cannot hit all three even matchings, nor all three odd ones. Conversely any support with at most two even and at most two odd matchings can be hit by two entries: pair an even with an odd whenever both are present, use their shared entry, and cover any leftover matching with one arbitrary entry. The full row hits every support with three entries. These descriptions are unions of coordinate subspaces, whose ideals are the displayed squarefree monomial ideals; in particular they are radical. QED.

This gives explicit constructive equations for the whole support-conditioned model, rather than only one example. Budget-one equations first occur in degree two, budget-two equations first occur in degree three, as already proved optimal above. Both permanent and determinant violate the budget-two equation `e_1e_2e_3=0`; their signs do not change this lower bound. The coherent cubic `E+O` happens to vanish on determinant even though determinant is outside the constrained budget-two class, so it is a weaker separator than either individual generator for that particular purpose.

## 9. Why the support/linear-ideal proof does not extend to arbitrary shared states

The essential property above is flatness of linear-ideal degree pieces, or equivalently Gaussian elimination of linears. Product images of higher-degree state spaces do not preserve dimension under limits.

Here is an explicit torus degeneration. Let

\[
U_1=\operatorname{span}\{x,y\},\qquad
U_2(t)=\operatorname{span}\{x^2,xy+t y^2\},\qquad
U_3=\mathbb Cy^3.
\]

For t!=0, `U_1 U_2(t)=C[x,y]_3`, because

\[
y^3=t^{-1}y(xy+t y^2)
-t^{-2}x(xy+t y^2)+t^{-2}yx^2. \tag{9.1}
\]

Thus `U_3 subset U_1 U_2(t)`. But at t=0,

\[
U_1U_2(0)=\operatorname{span}\{x^3,x^2y,xy^2\}
\not\supseteq\mathbb Cy^3. \tag{9.2}
\]

The family U_2(t) is exactly the Grassmannian orbit obtained by the one-parameter subgroup `g_t(x)=x, g_t(y)=t y` from `span{x^2,xy+y^2}`: the second generator becomes `t xy+t^2 y^2`, and dividing that basis vector by t gives the displayed normalized basis. The line U_3 is unchanged after normalizing `g_t(y^3)=t^3 y^3` by t^3. Thus this is a genuine normalized one-parameter-subgroup degeneration, not an arbitrary parameter limit. Even actual torus degeneration can destroy the required product-space inclusion. The transition coefficients in (9.1) diverge.

This does not prove a circuit lower bound or a hardness barrier. It does rigorously invalidate the naïve extension: one cannot assume an arbitrary compatible family of graded state spaces degenerates, at the same dimensions, to a compatible coordinate or set-multilinear realization. Higher-degree row/column weight spaces also have nontrivial multiplicities, unlike individual degree-one matrix-entry weight spaces.

## 10. Primary-source provenance and caution

1. **Birkhoff Markov/toric generators.** Takashi Yamaguchi, Mitsunori Ogawa, Akimichi Takemura, *Markov degree of the Birkhoff model*, J. Algebraic Combin. 40 (2014), 293–311; https://arxiv.org/html/1304.1237v3, Theorem 2.1. It proves generation in coefficient degrees two and three for the relevant Birkhoff models. Search/open ref: `turn433view0`. This is imported background; our sign-fiber proofs do not need the full generator theorem.

2. **Explicit small toric examples.** *Moment Varieties for Mixtures of Products*, https://arxiv.org/html/2301.09068v2. Example 1 gives the six-coordinate cubic; the Birkhoff discussion records 18 quadrics and 160 cubics for n=4, and the established degree-two/three generation. Refs: `turn433view1`, `turn439view0`, `turn439view1`. The internally checked n=4 degree-three mixed-sign fiber count is 160; no universal circuit consequence is inferred.

3. **Withdrawn source must not be used as a theorem.** Matthias Lenz, https://arxiv.org/abs/0801.0495, explicitly withdraws its main flow-polytope cubic-generation proof because of an uncorrected error in Lemma 4.2(ii). Ref `turn439view3`. The published conference landing page can misleadingly retain the earlier abstract. Use the valid Yamaguchi–Ogawa–Takemura Birkhoff theorem above instead.

4. **Pólya/Pfaffian restricted signing.** Vijay Vazirani and Mihalis Yannakakis, *Pfaffian orientations, 0–1 permanents, and even cycles in directed graphs*, Discrete Applied Mathematics 25 (1989), 179–190; author copy https://ics.uci.edu/~vazirani/VY-Pfaff.pdf. Also Robertson, Seymour and Thomas, *Permanents, Pfaffian orientations, and even directed circuits*, Annals of Mathematics 150 (1999), 929–975; https://annals.math.princeton.edu/1999/150-3/p05 and https://arxiv.org/abs/math/9911268. Refs `turn446search23`, `turn446search6`, `turn446academia26`. These concern restricted signing/graph structure, not arbitrary arithmetic circuits.

5. **Matchgate identities.** Jin-Yi Cai and Aaron Gorenstein, *Matchgates Revisited*, https://arxiv.org/html/1303.6729v2, Theorem 1 and subsequent characterization. Ref `turn433view2`, `turn439view2`. The explicit quadratic alternating identities characterize a physically restricted computational class. They illustrate successful coherent identities, but no argument extends them to all small shared-state realizations.

6. **Direct antecedent for the positive hitting theorem.** Cornelius Brand, Petteri Kaski, Jiaheng Wang, *Partition Rank and Algebraic Circuit Lower Bounds*, https://arxiv.org/html/2607.02241v2, Section 3 Lemmas 7–8 and the beginning of the proof of Lemma 9. Refs `turn460view0`, `turn461view0`, `turn461view1`. It establishes slice-strength bounds by support hitting sets, with equality on Gale-antichain support. Section 8.1 is its equal-distinct-weight special case proved again directly, so it must not be advertised as an independent new lower-bound principle.

7. **Classical slice locus closedness.** *Polynomials of small slice rank and strength*, https://arxiv.org/html/2509.12322v1, Section 2 Proposition 2.0, refs `turn460view1`, `turn461view2`; it explicitly recalls geometric characterization and lower semicontinuity of slice rank/strength and attributes the cubic proof to DES17 Proposition 2.2. The distinction from general strength, which need not be lower semicontinuous, is material here.

All Sections 2–9 are proved explicitly here or standard elementary reconstruction. Originality is not asserted; particularly the toric cubic, Pólya signing obstruction, Segre quadric, and linear-space torus argument have classical antecedents and need a separate priority investigation before any publication claim.

## 11. Exact regressions and handoff

Run `python tests/test_toric.py`. All assertions passed in this session using exact integer exponent and sign calculations, without numerical ranks. Counts:

| n | coefficient degree k | coefficient monomials | rank of each pullback | mixed-sign fibers |
|---|---:|---:|---:|---:|
| 2 | 1,2,3 | 2,3,4 | 2,3,4 | 0,0,0 |
| 3 | 1,2,3 | 6,21,56 | 6,21,55 | 0,0,1 |
| 4 | 1,2,3 | 24,300,2600 | 24,282,2008 | 0,0,160 |
| 5 | 1,2 | 120,7260 | 120,6210 | 0,0 |

The script also checks the embedded cubic signs for n=3,...,6, the off-support quadric exponents for n=2,...,6, and the cubic disjoint-matching certificate combinatorics. General proofs, rather than these finite cases, establish the all-n statements.

**Strongest positive result of this branch:** exact support-conditioned cubic state complexity and explicit first-degree certificates, with a proof valid for arbitrary internal cancellations.

**Strongest negative result:** any supported-only coherent test is perfectly mimicked by a budget-(n-2) row product; full-coordinate monomial tests are also incapable of the proposed rank gap. Global Fischer/Gaussian spectra additionally cannot distinguish signs.

**Specific remaining bridge:** analyze the actual support-constrained universal map, retaining all off-support cancellation equations, for genuinely nonlinear multi-degree state spaces. The linear-ideal degeneration proof does not supply this bridge, and (9.1)–(9.2) show why its naïve extension fails.
