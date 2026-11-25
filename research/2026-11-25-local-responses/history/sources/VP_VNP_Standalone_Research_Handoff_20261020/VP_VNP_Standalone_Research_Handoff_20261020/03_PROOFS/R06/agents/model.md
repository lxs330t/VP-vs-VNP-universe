# Round 6 branch A: Actual profiles, uniform transfer, and support-conditioned maps

Date: 2026-10-19. Field: C, characteristic zero.

This report proves model and calibration statements. It does not prove a new asymptotic arithmetic-circuit lower bound or a VP/VNP separation. Novelty is not claimed. The determinant construction is a regrading of the classical Faddeev–LeVerrier algorithm. The universal-map viewpoint has direct precedents in Raz's elusive-functions work.

## 1. Exact state profiles: slots, spans, and polynomial maps

Let X=(x_1,...,x_N) and W_e=C[X]_e, with d>=2. A slot profile is

\[
\mathbf r=(r_1=N,r_2,\ldots,r_{d-1},r_d=1),
\qquad r_e\in\mathbb Z_{\ge0}.
\]

Set u_{1,j}=x_j. For every e>=2 and i in [r_e], introduce independent transition parameters

\[
c_{e,i;a,j;b,l},\qquad a,b\ge1,\quad a+b=e,
\quad j\in[r_a],\ l\in[r_b],
\]

and define recursively

\[
u_{e,i}=\sum_{a+b=e}\sum_{j,l}
c_{e,i;a,j;b,l}\,u_{a,j}u_{b,l}.
\tag{1.1}
\]

Ordered pairs (a,b) are used; their redundancy is harmless. The parameter space is an affine space Theta_r=C^{q(r)}, where

\[
q(\mathbf r)=\sum_{e=2}^{d}r_e\sum_{a+b=e}r_ar_b.
\tag{1.2}
\]

The coefficient map is

\[
\Phi_{\mathbf r}:\Theta_{\mathbf r}\longrightarrow W_d,
\qquad \theta\longmapsto u_{d,1}(X;\theta).
\tag{1.3}
\]

All coordinates are polynomials in the transition parameters. More precisely, every coefficient of u_{e,i} is homogeneous of parameter degree e-1: this holds in degree one, and each summand in (1.1) has parameter degree 1+(a-1)+(b-1)=e-1. Thus Phi_r has parameter degree exactly d-1 unless it is identically zero.

Slots are not required to be linearly independent at a parameter value. The actual span U_e=span{u_{e,i}} has dimension at most r_e. This convention is essential for a closed affine parameter domain, for padding, and for specialization. Conversely, a compatible tuple of spaces of dimensions at most r_e can be represented by choosing spanning lists and expressing their elements in the available lower-grade products. Therefore the image is exactly the set realizable with those slot bounds. It does not impose independence or genericity assumptions.

Define

\[
\mu(p)=\min\left\{\sum_{e=2}^{d-1}r_e:p\in\operatorname{im}\Phi_{\mathbf r}\right\},
\quad
\mathcal C_s=\bigcup_{\sum_{e=2}^{d-1}r_e\le s}
\operatorname{im}\Phi_{\mathbf r}.
\tag{1.4}
\]

The fixed first grade W_1 is free, so essential-variable dimension is not charged in mu. This is the model in the contract, including zero targets and redundant states. If a different convention charged first-grade dimensions, all statements require the corresponding additive N term.

The number of profiles is finite:

\[
M_s=\binom{s+d-2}{d-2}.
\tag{1.5}
\]

Indeed it counts nonnegative (d-2)-tuples with total at most s. Also

\[
q(\mathbf r)\le(s+1)(N+s)^2.
\tag{1.6}
\]

For a test space L subset Sym^k(W_d^*) the elementary parameter-count bound is

\[
\operatorname{rank}(\Phi_{\mathbf r}^*|_L)
\le\min\left\{\dim L,
\binom{q(\mathbf r)+k(d-1)-1}{k(d-1)}\right\}.
\tag{1.7}
\]

This is only a dimensional bound. No strong lower-bound consequence is asserted for it.

## 2. Physical linear substitutions preserve every profile

For an arbitrary matrix A in Mat_N(C), substitution X -> AX preserves im Phi_r, without increasing any slot count.

To prove this directly, transform each state u_{e,i}(X) to u_{e,i}(AX). In a transition involving a grade-one factor, expand

\[
u_{1,j}(AX)=\sum_h A_{jh}x_h.
\]

Absorb the factors A_{jh} into that transition's coefficients. A transition with no grade-one factor is unchanged; one with one grade-one factor depends linearly on A; one with two grade-one factors depends quadratically on A. This defines a polynomial parameter transformation M_A:Theta_r -> Theta_r satisfying

\[
\Phi_{\mathbf r}(M_A\theta)(X)
=\Phi_{\mathbf r}(\theta)(AX).
\tag{2.1}
\]

This includes singular A. Hence both im Phi_r and its Zariski closure Z_r are preserved by every linear substitution. For invertible A the action is invertible, so Z_r is GL_N-stable.

For diagonal A=diag(t_1,...,t_N), the formula is especially simple: multiply c_{e,i;a,j;b,l} by t_j if a=1, by t_l if b=1, and by both if a=b=1. The parameter lift has degree at most two in T.

Consequently, for a fixed homogeneous p and its diagonal weighted family

\[
\Psi_p(T)(X)=p(t_1x_1,\ldots,t_Nx_N),
\]

we have

\[
\sup_t\mu(\Psi_p(t))=\mu(p),
\tag{2.2}
\]

because substitution cannot increase mu, and t=(1,...,1) recovers p.

The same statement holds with membership in any fixed Z_r. In particular, replacing permanent by its weighted family does not make the lower-bound problem easier: if permanent belongs to one small profile closure, its entire weighted family belongs to that closure.

## 3. The rank-gap criterion and the finite-union issue

Let T be an irreducible affine variety, Psi:T -> W_d a morphism, and L a finite-dimensional coefficient test space. For each profile let

\[
A_{\mathbf r}=\Phi_{\mathbf r}^*|_L,
\quad B=\Psi^*|_L.
\]

Suppose

\[
\operatorname{rank}B>
\max_{\sum r_e\le s}\operatorname{rank}A_{\mathbf r}.
\tag{3.1}
\]

For each r, linear algebra gives F_r in ker A_r but not in ker B. To see this, if ker A_r were contained in ker B, then B would factor through L/ker A_r, and rank B<=rank A_r. Therefore

\[
F_{\mathbf r}\circ\Phi_{\mathbf r}\equiv0,
\qquad F_{\mathbf r}\circ\Psi\not\equiv0.
\tag{3.2}
\]

Each F_r vanishes on Z_r. Hence Psi(T) is not contained in any individual Z_r. A finite union of proper closed subsets cannot cover an irreducible T, so there exists t with

\[
\Psi(t)\notin\bigcup_{\mathbf r}Z_{\mathbf r}
=\overline{\mathcal C_s}.
\tag{3.3}
\]

There is also an explicit certificate combination: set

\[
F=\prod_{\mathbf r}F_{\mathbf r}.
\tag{3.4}
\]

Then F vanishes on the entire finite union, while Psi^*F is a product of nonzero elements in the domain C[T], and is nonzero. If all tests are homogeneous of degree k, F has degree at most k M_s. This degree and representation cost cannot be discarded in a quantitative construction.

The irreducibility assumption matters for a general target: a reducible target can have one component in one profile image and another component in a different image, while neither individual image contains the entire target.

For Psi_p(T)=p(T odot X), Section 2 gives a stronger conclusion. If p were in some Z_r then Psi_p(T) would be contained in Z_r. Thus (3.1) implies directly

\[
p\notin\overline{\mathcal C_s}.
\tag{3.5}
\]

This conclusion uses substitution stability and does not need the generic-target finite-union argument. It also shows that the weighted-family criterion is a border lower bound for p, not a way to avoid the fixed-point problem.

## 4. Partial X-homogenization with a uniform profile

Let P(X,T) be computed by a division-free arithmetic circuit over C using m nonscalar multiplication gates. Affine operations, field constants and fanout are free. Let H_d^X P denote its component homogeneous of X-degree d>=3. No bound is imposed on intermediate X-degrees or intermediate cancellations.

**Theorem 4.1.** There is one profile with r_e=m for every 2<=e<=d-1, and a polynomial map eta:C^{|T|}->Theta_r, such that

\[
H_d^X P(X,T)=\Phi_{\mathbf r}(\eta(T))(X).
\tag{4.1}
\]

In particular,

\[
\mu(P(\cdot,t))\le(d-2)m
\tag{4.2}
\]

when P is X-homogeneous of degree d.

**Proof.** Put R=C[T]. Collapse affine operations into a multiplication-register representation

\[
y_j=A_j(X,y_{<j})B_j(X,y_{<j}),\qquad 1\le j\le m,
\tag{4.3}
\]

where A_j and B_j are affine-linear over R in X and previous registers. The output is affine-linear over R in X and all registers. This relaxation allows all T-only expressions to be treated as coefficients, so it can only reduce the relevant complexity.

For any expression f write f[e]=H_e^X f. Let V_1=W_1 over R, and for e>=2 let V_e be the R-span of y_1[e],...,y_m[e]. For j fixed,

\[
y_j[e]=A_j[0]B_j[e]+A_j[e]B_j[0]
+\sum_{a=1}^{e-1}A_j[a]B_j[e-a].
\tag{4.4}
\]

The first two terms are R-linear combinations of y_i[e] with i<j. For a>=1 each A_j[a],B_j[a] belongs to V_a, with the understanding that V_1 includes the input variables. Therefore, with

\[
S_e=\sum_{a=1}^{e-1}\operatorname{span}_R(V_aV_{e-a}),
\]

equation (4.4) shows by induction on j that y_j[e] belongs to S_e. No division or independence assumption is used; same-grade terms are eliminated using gate order. Thus V_e subset S_e.

Take all m register components as slots at each internal grade. Their transition coefficients are polynomials in T because all eliminations use additions and multiplications in R. The degree-d output is a linear combination of y_j[d], and substituting their decompositions produces the final bilinear transition without storing any grade-d register other than the output. This proves (4.1). ∎

This is a state-count theorem, not a gate-count claim that dense bilinear forms cost one multiplication. It improves the loss needed for transferring mu lower bounds; it does not improve conventional homogenization gate counts.

**Corollary 4.2.** If the rank gap (3.1) holds for a coefficient family Psi of an X-degree-d polynomial P(X,T), at state budget s, then

\[
\operatorname{MC}(P)>\frac{s}{d-2}.
\tag{4.5}
\]

The strict inequality means MC(P)>=floor(s/(d-2))+1. If MC(P)<=s/(d-2), Theorem 4.1 provides one budget-admissible profile through which Psi factors, so rank Psi^* cannot exceed the rank of that profile's pullback.

The same argument with no T gives mu(p)<=(d-2)MC(p). Together with the previous model's polynomial upper simulation of a state realization, polynomial mu and polynomial circuit size remain equivalent for polynomial N,d. Theorem 4.1 does not apply as stated to division circuits; denominators need separate treatment.

## 5. Weighted permanent belongs to VNP, and weighting does not change hardness

Let N=n^2 and

\[
P_n(X,T)=\operatorname{per}_n(T\odot X)
=\sum_{\sigma\in S_n}\prod_{i=1}^n t_{i,\sigma(i)}x_{i,\sigma(i)}.
\tag{5.1}
\]

It has 2n^2 variables, X-degree n, T-degree n, total degree 2n, and coefficients in {0,1}.

Here is an explicit VNP witness without invoking closure rules. For Boolean variables b_{ij}, define

\[
R_i(B)=\sum_{j=1}^n b_{ij}\prod_{l\ne j}(1-b_{il}),
\quad
C_j(B)=\sum_{i=1}^n b_{ij}\prod_{h\ne i}(1-b_{hj}),
\]

and

\[
V_n(X,T,B)=
\left(\prod_iR_i(B)\right)
\left(\prod_jC_j(B)\right)
\prod_{i,j}(1-b_{ij}+b_{ij}t_{ij}x_{ij}).
\tag{5.2}
\]

The first two products equal one on permutation matrices B and zero on all other Boolean B. At a permutation matrix the final product is its selected weighted monomial. Therefore

\[
P_n(X,T)=\sum_{B\in\{0,1\}^{n^2}}V_n(X,T,B).
\tag{5.3}
\]

The witness has degree at most 5n^2 and an explicit polynomial-size circuit. This proves the p-family is in VNP.

Specialization T=1 and the substitution x_{ij}->t_{ij}x_{ij} show

\[
\operatorname{MC}(\operatorname{per}_n)
\le\operatorname{MC}(P_n)
\le\operatorname{MC}(\operatorname{per}_n)+n^2.
\tag{5.4}
\]

Thus this weighted family is a useful algebraic probe, but not a distinct easier VNP target whose hardness avoids permanent. Section 2 gives the sharper equality of worst specialization state complexity with mu(per_n), and the direct border conclusion (3.5).

## 6. A homogeneous determinant profile with (n-2)n^2 internal slots

Let A=T odot X. The following construction works over C[T] with X-homogeneous grades. It holds at every specialization T, including zero and singular matrices of weights.

Write

\[
q(z)=\det(I-zA)=\sum_{e=0}^n c_ez^e,
\qquad c_0=1,\quad c_n=(-1)^n\det A.
\]

The formal Jacobi identity gives

\[
q'(z)=-q(z)\operatorname{tr}(A(I-zA)^{-1})
=-q(z)\sum_{i\ge1}\operatorname{tr}(A^i)z^{i-1}.
\]

Coefficient comparison yields Newton's identity

\[
e c_e=-\sum_{i=1}^e c_{e-i}\operatorname{tr}(A^i).
\tag{6.1}
\]

Define

\[
B_e=\sum_{j=0}^e c_jA^{e-j},\qquad B_0=I.
\]

Then

\[
c_e=-\frac1e\operatorname{tr}(AB_{e-1}),
\qquad B_e=AB_{e-1}+c_eI.
\tag{6.2}
\]

In particular B_1=A-tr(A)I is X-linear and needs no internal state. For each 2<=e<=n-1, store the n^2 entries of B_e. The scalar c_e is not stored separately: substituting it into the second relation gives

\[
(B_e)_{ij}=\sum_h A_{ih}(B_{e-1})_{hj}
-\frac{\delta_{ij}}e\sum_{a,h}A_{ah}(B_{e-1})_{ha}.
\tag{6.3}
\]

Every summand is a product of grade-one and grade-(e-1) objects. The final output is

\[
\det A=\frac{(-1)^{n+1}}n
\sum_{a,h}A_{ah}(B_{n-1})_{ha}.
\tag{6.4}
\]

Hence, for n>=2,

\[
\boxed{\mu(\det(T\odot X))\le(n-2)n^2.}
\tag{6.5}
\]

For n=2 this means zero internal states and the output is directly quadratic. For n>=3 it is stronger than the requested (n-2)(n^2+1). The latter follows from storing A^e and c_e separately, but is unnecessary.

All coefficient expressions are polynomial in T, giving a polynomial factorization Psi_minus=Phi_r o eta_minus with r_e=n^2. Therefore for every finite L and s>=(n-2)n^2,

\[
\max_{\sum r_e\le s}\operatorname{rank}(\Phi_r^*|_L)
\ge\operatorname{rank}(\Psi_-^*|_L).
\tag{6.6}
\]

Consequently any test space on which weighted permanent and determinant have equal pullback rank cannot yield the proposed gap above this polynomial budget. This is a test-space limitation, not an arithmetic-complexity upper bound for permanent.

The algorithm and its proof are classical. Only the slot bookkeeping (6.3)–(6.5) is reconstructed here. It would be incorrect to count a dense quadratic output as a single multiplication gate; the present model counts span dimensions, and ordinary gate simulation remains polynomial.

## 7. Support-conditioned parameter maps: retain final-output cancellation

Let S be the set of permutation monomials in W_n. Write a_alpha(theta)=[X^alpha]Phi_r(theta). To restrict to exactly matching-supported outputs, define

\[
A_r=C[\theta],\qquad
J_{\mathrm{bad},r}=(a_\beta:\beta\notin S)\subseteq A_r.
\tag{7.1}
\]

This restricts only the final polynomial. Intermediate states retain arbitrary monomials and arbitrary cancellations. It is therefore valid for the original general model; it does not assume syntactic row/column multilinearity.

Define the reduced conditional pullback

\[
\bar\Phi_r^*:C[z_\sigma:\sigma\in S_n]
\longrightarrow A_r/\sqrt{J_{\mathrm{bad},r}},
\quad z_\sigma\longmapsto a_\sigma\bmod\sqrt J.
\tag{7.2}
\]

By Hilbert's Nullstellensatz,

\[
F\in\ker\bar\Phi_r^*
\iff F(a_\sigma)^M\in J_{\mathrm{bad},r}
\text{ for some }M\ge1.
\tag{7.3}
\]

Using A_r/J instead of A_r/sqrt J demands the stronger certificate F(a_sigma) in J. Its kernel may be smaller; one must not identify these two kernels unless radicality is proved. No useful bound on M or on the ideal-membership representation is supplied here.

Conditional rank gaps use barPhi_r^* in place of Phi_r^*. Since weighted permanent is matching-supported, the linear-algebra and finite-union arguments apply to the **conditional** images. These quotients genuinely avoid an unconditional support-projection obstruction: an easy polynomial whose projection to matching support equals permanent is excluded unless its bad final coefficients actually vanish.

The closure scope changes. If S denotes the matching-support linear subspace, the conditional method excludes

\[
\bigcup_r\overline{\operatorname{im}\Phi_r\cap S},
\tag{7.4}
\]

not, without a separate theorem, \(\overline{\mathcal C_s}\cap S\). A sequence of outputs with bad coefficients tending to zero can approach a supported polynomial without being supported at any finite stage. For example, Phi(a,b)=(a,ab) has (0,1) in its full closure, whereas its intersection with S={first coordinate=0} is just (0,0). Thus conditional certificates imply exact state lower bounds and support-preserving border lower bounds, but do not automatically imply unrestricted border lower bounds. Section 3's unconditional conclusion (3.5) must not be imported into the conditional setting.

This is an exact constructive interface, but it is not yet a lower-bound theorem. Computing the radical quotient may itself be very hard.

## 8. Complete n=3 support-conditioned calibration

### 8.1 Cubic state budget equals linear-ideal codimension, and the class is closed

For every cubic p, the state budget mu(p) is exactly the least r such that

\[
p\in(\ell_1,\ldots,\ell_r)
\tag{8.0}
\]

for r linear forms. Indeed a realization has p=sum_i ell_i q_i with at most r quadratic states; conversely such a representation supplies those states directly. Equivalently, V(p) contains a linear subspace of codimension at most r.

The class of such cubics is Zariski closed. For r<=N take the incidence

\[
\mathcal I_r=\{(H,p)\in\operatorname{Gr}(N-r,N)\times W_3:p|_H=0\}.
\]

It is closed because restriction is algebraic (equivalently it is the zero locus of a vector-bundle section). Its projection to W_3 is closed since the Grassmannian is projective and the projection is proper. This projected image is precisely C_r. Therefore in the cubic model the exact and unrestricted border state budgets agree.

### 8.2 Torus degeneration removes arbitrary linear-factor cancellation

If p is matching-supported, it is a semi-invariant under row and column scaling. Choose one-parameter weights w_ij=3i+j for i,j in {0,1,2}; all nine variable weights are distinct and every matching monomial has the same total weight. Thus diagonal scaling lambda(t) preserves V(p).

Suppose H is a codimension-r linear subspace in V(p). The limit

\[
H_0=\lim_{t\to0}\lambda(t)H
\]

exists in the projective Grassmannian. The closed Fano incidence ensures H_0 is still in V(p). It is fixed by lambda, since lambda(a)H_0=lim_{t->0}lambda(at)H=H_0. Because the nine eigenweights on the ambient coordinate vector space are distinct, an invariant subspace is a sum of one-dimensional coordinate eigenspaces. Hence H_0 is a coordinate subspace of the same codimension.

Its missing variables must hit every active monomial of p, since distinct surviving monomials cannot cancel identically after setting the missing coordinates to zero. Conversely every coordinate hitting set gives a linear ideal containing p. Consequently, for every matching-supported 3x3 cubic,

\[
\mu(p)=\tau(\operatorname{supp}p),
\tag{8.01}
\]

where tau is the minimum number of matrix entries meeting all active permutations. This proof retains arbitrary internal linear combinations and cancellations; it does not assume the displayed factors are individually multihomogeneous.

Each matrix entry corresponds bijectively to one pair consisting of an even and an odd permutation. A hitting set for active even set E and active odd set O needs at least max(|E|,|O|) entries, because each chosen entry hits at most one permutation of each parity. Conversely pair min(|E|,|O|) active permutations across parities and cover any unmatched active permutations using arbitrary opposite-parity partners. This attains max(|E|,|O|). Therefore

\[
\boxed{\mu(p)=\max\{|E|,|O|\}.}
\tag{8.02}
\]

In particular mu(per_3)=mu(det_3)=3, including unrestricted border budget. This is only a fixed-size calibration, not an asymptotic separation.

### 8.3 The one-state case by elementary factorization

For cubic outputs and one internal slot, every nonzero output has the form

\[
p(X)=\ell(X)q(X)
\]

with ell linear and q quadratic. Suppose p is supported on the six 3x3 permutation monomials. Then p is homogeneous of degree one in each row and in each column.

For any one row grading, maximum and minimum degrees add in a product of nonzero polynomials over a domain. Since p has width zero in that grading, both ell and q have width zero. Apply this separately to all rows and columns. Hence ell is homogeneous for all row and column gradings. A nonzero linear form with this property must be a scalar multiple of one x_ij, because variables have pairwise distinct row/column weight vectors.

The remaining quadratic q must use each other row and column once. It is therefore a linear combination of the two complementary 2x2 matching monomials. These two permutations have opposite parity. Conversely, every even permutation and every odd permutation in S_3 share exactly one matrix entry (their relative permutation is a transposition), so every two-coordinate plane consisting of one even and one odd coefficient is realizable.

Let e_1,e_2,e_3 be even matching coefficient coordinates and o_1,o_2,o_3 odd ones. The exact conditional image is

\[
\bigcup_{i,j=1}^3\operatorname{span}\{e_i,o_j\}.
\tag{8.1}
\]

Its ideal is the squarefree monomial ideal

\[
I=(e_ie_j:i<j)+(o_io_j:i<j).
\tag{8.2}
\]

Proof of the ideal description: a monomial survives on some coordinate plane precisely when its support contains at most one even coordinate and at most one odd coordinate. All other monomials are divisible by one of the displayed quadratic generators; linear independence of distinct monomials prevents cancellation between them. This proves both containments and radicality of the **image ideal**. It does not prove radicality of the parameter ideal J_bad.

Thus degree-two conditional equations already exist. On L=span{e_i e_j:i<j} plus span{o_i o_j:i<j}, the conditional state-model rank is zero and the weighted-permanent target rank is six. The same is true for weighted determinant; this tiny-budget result is a factorization obstruction, not a strong permanent/determinant distinction.

On the full 21-dimensional Sym^2(C^6)^*, target pullback rank is 21 and conditional model rank is 15: the six squares and nine mixed even/odd products survive. There are no degree-two relations among 3x3 matching monomials; exact enumeration is supplied in tests/model_checks.py. A direct combinatorial proof uses that the union of two perfect matchings on three rows admits only that unordered decomposition into two matchings.

### 8.4 All supported image ideals and Hilbert functions

More generally, by (8.02) the conditional mu<=r image is the union of coordinate subspaces with at most r even and r odd coordinates. Its ideal is

\[
I_r=(\text{squarefree degree-}(r+1)\text{ monomials in }e_1,e_2,e_3)
+(\text{squarefree degree-}(r+1)\text{ monomials in }o_1,o_2,o_3).
\tag{8.3}
\]

These ideals are radical, since they are coordinate-subspace intersection ideals. For r=1, the degree-k quotient dimension is h_1(0)=1 and

\[
h_1(k)=9k-3\quad(k\ge1).
\]

Indeed there are six pure powers and 9(k-1) monomials involving one positive even and one positive odd exponent. For r=2 set

\[
E=e_1e_2e_3,\qquad O=o_1o_2o_3.
\]

Then I_2=(E,O), and disjoint supports make E,O a regular sequence. Inclusion–exclusion directly gives

\[
h_2(k)=\binom{k+5}{5}-2\binom{k+2}{5}+\binom{k-1}{5},
\tag{8.4}
\]

with binomial terms interpreted as zero when the top index is below five. For r>=3 the conditional image is all C^6 and h_r(k)=binom(k+5,5).

For the weighted-permanent target, the toric relation ideal is exactly (E-O). To prove this, label the six permutation incidence vectors P_sigma. Each of the nine matrix entries belongs to exactly one even/odd pair, so a linear relation sum_sigma a_sigma P_sigma=0 gives a_e+a_o=0 for every such pair. Hence the integer relation lattice is generated by (1,1,1,-1,-1,-1). Any binomial relation, after canceling a common monomial factor, is divisible by E-O. Monomial linear independence shows all relations are generated by these binomials. For weighted determinant the ideal is (E+O). Therefore both targets have degree-k pullback rank

\[
h_{\mathrm{target}}(k)=\binom{k+5}{5}-\binom{k+2}{5}.
\tag{8.5}
\]

At k=3, h_target=55 while h_2=54, so the full cubic coefficient test has a valid conditional rank gap at budget two. The target distinction is not the scalar rank itself, because both signs have the same h_target. The coherent polynomial E+O lies in I_2, is nonzero on weighted permanent, and vanishes on weighted determinant; however E alone already excludes both targets at this budget. This is a useful cancellation-sensitive calibration, not an asymptotic breakthrough.

Because the full cubic state class C_r is closed by Section 8.1, the conditional and unrestricted border conclusions coincide in this special n=3 calibration. That equality is not assumed in growing physical degree.

### 8.5 A conditional low-degree saturation bound

Support conditioning does not make arbitrary fixed-degree equations effective at arbitrarily large budgets. Every matching monomial of degree d needs at most d-2 internal chain states. A fixed profile with r_e=k for 2<=e<=d-1 realizes every supported polynomial with at most k matching monomials: use one chain per monomial and sum their last products at the output. Its budget is k(d-2).

If a homogeneous coefficient polynomial F of degree k vanishes on all these k-sparse coefficient vectors, then F=0. Every coefficient monomial of F involves at most k coordinates, and restricting to the corresponding coordinate subspace isolates its coefficient among ordinary monomials. Equivalently use polarization on k coordinate vectors. Thus the conditional pullback of this single profile is injective in coefficient degree k whenever s>=k(d-2). In particular

\[
s\ge k(d-2)\quad\Longrightarrow\quad
\text{no degree-k conditional rank gap for any test subspace L}.
\tag{8.6}
\]

This bound does not apply the earlier pure-power saturation argument incorrectly to the support-conditioned domain; it uses supported monomials and one fixed profile. It is compatible with n=3: for s=2, degree k=2 is saturated, whereas the first gap occurs at k=3.

## 9. What is closed and what remains open

Closed here:

1. Actual affine profile maps with redundancy and all topology coverage.
2. A precise finite-union rank-gap theorem, including certificate-product cost.
3. Polynomial lifting under physical substitutions and the consequence that weighting does not evade fixed permanent hardness.
4. Uniform partial X-homogenization with state loss (d-2)m.
5. Explicit VNP packaging of the weighted permanent.
6. Classical determinant control with internal state budget (n-2)n^2.
7. A support-conditioned radical-quotient interface and complete n=3 calibration for all budgets.

Open:

1. A useful uniform rank upper bound in the support-conditioned quotient for growing budgets.
2. A target lower bound larger than that upper bound after all costs.
3. A way to calculate or certify the quotient relations at growing coefficient degree.
4. Any mechanism yielding unbounded lower-bound exponent.

Nothing in the profile representation, rank criterion, determinant calibration, or tiny supported example alone establishes a new asymptotic lower bound. A full proof must still find an explicit gap that survives polynomial budgets and all actual realizations.

## 10. Primary-source provenance

The following were directly browsed; statements above have full derivations and do not depend on importing unverified theorems beyond standard algebraic facts.

1. Ran Raz, *Elusive Functions and Lower Bounds for Arithmetic Circuits*, Theory of Computing 6 (2010), 135–177. DOI 10.4086/toc.2010.v006a007. https://theoryofcomputing.org/articles/v006a007/v006a007.pdf . Proposition 2.8 constructs universal normal homogeneous circuit graphs; Propositions 3.1–3.3 give coefficient maps and degree/cost control. Retrieved web refs: turn444view0, turn445view2, turn445view3. This is a direct precedent; no novelty is claimed for coefficient-map formulations.
2. Christian Bär, *The Faddeev–LeVerrier algorithm and the Pfaffian*, arXiv:2008.04247. https://arxiv.org/pdf/2008.04247 . Section 2 derives the trace recursion, including equations (4)–(6), using Jacobi's formula. Retrieved refs: turn445view0, turn447view0. Our indexing B_e=N_{e+1} shifts the paper's indexing.
3. Fredrik Johansson, *On a fast and nearly division-free algorithm for the characteristic polynomial*, arXiv:2011.12573. https://arxiv.org/pdf/2011.12573 . Algorithm 1 states the same Faddeev–LeVerrier recursion, and explains that only small fixed integers are divided. Retrieved refs: turn445view1, turn447view1. Over C these are allowed scalar operations.
4. Nathanaël Fijalkow, Guillaume Lagarde, Pierre Ohlmann, Olivier Serre, *Lower Bounds for Arithmetic Circuits via the Hankel Matrix*, STACS 2020, LIPIcs 154, 24:1–24:17. https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2020.24 . Retrieved refs: turn444view1, turn445view4, turn447view2. Its nonassociative/parse-tree viewpoint is a genuine antecedent, and its proved lower bounds are for constrained parse-tree regimes, not general VP/VNP.
5. L. G. Valiant, *Completeness Classes in Algebra*, STOC 1979, 249–261. https://doi.org/10.1145/800135.804419 ; author-paper scan at https://sites.math.washington.edu/~billey/colombia/references/valiant.completeness.1979.pdf . Retrieved refs: turn448search0, turn448search35. Section 5 here supplies its own Boolean-sum membership witness; no completeness theorem is needed for that membership proof.
6. Guillaume Rabusseau, Borja Balle, Shay B. Cohen, *Low-Rank Approximation of Weighted Tree Automata*, AISTATS 2016. https://proceedings.mlr.press/v51/rabusseau16.html and https://proceedings.mlr.press/v51/rabusseau16.pdf . Retrieved refs turn448search22, turn448search39. Hankel rank/minimal realization provides conceptual precedent; no new theorem above is inferred from approximate realization theory.

Primary-literature search also located current sumset/elusive work arXiv:2607.15848, but its claims are investigated by the other Round 6 branches; this branch does not import its parameter bounds.
