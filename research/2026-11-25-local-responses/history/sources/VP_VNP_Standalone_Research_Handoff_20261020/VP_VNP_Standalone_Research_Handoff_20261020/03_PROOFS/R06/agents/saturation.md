# Round 6, branch B: universal pullback saturation

Status: rigorous reconstruction and extensions; no VP/VNP separation and no novelty claim. All fields below have characteristic zero, and the intended field is C. Primary-source antecedents are recorded at the end. The ordinary symbol `k` means degree in the OUTPUT COEFFICIENTS, not physical polynomial degree or differentiation order.

## 1. Definitions and exact result

Let V=C^N, W_e=C[x_1,...,x_N]_e, and M_e=dim W_e=binom(N+e-1,e). The fixed bottom states are x_1,...,x_N. A legal profile r has r_1=N, r_d=1, and nonnegative internal multiplicities r_e. Its recursively shared-state map is

    u_(e,i)=sum_(a+b=e,j,l) c_(e,i;a,j;b,l) u_(a,j)u_(b,l),
    Phi_r(theta)=u_(d,1).

Missing degrees have zero states. All transition coefficients are independent parameters, and states need not be linearly independent. Internal cost is sum_(2<=e<=d-1) r_e. Let C_s be the union of actual images of all profiles of cost at most s. Because d,s are fixed, this union has finitely many profiles. A coefficient test space is any L subset Sym^k(W_d^*), including coherent linear combinations of coefficient monomials.

An addition chain for d>=2 is

    A: 1=a_0<a_1<...<a_L=d,
    a_j=a_(b_j)+a_(c_j), with b_j,c_j<j.

Let l(d) be its minimum length L. Write a(d)=l(d)-1; for d=2, a(2)=0. The binary chain gives l(d)<=2 floor(log_2 d), so a(d)<=2 floor(log_2 d)-1 for d>=2.

**Theorem B1 (one fixed profile saturates all degree-k tests).** For every N>=1, d>=2, k>=1, and addition chain A, there exists one legal profile of cost k(L-1) for which

    Phi_r^*: Sym^q(W_d^*) -> C[Theta_r]

is injective simultaneously for all 0<=q<=k. Consequently, whenever s>=k a(d),

    max_(cost(r)<=s) rank(Phi_r^*|L)=dim L

for EVERY test space L subset Sym^k(W_d^*). In particular, for every target map Psi:T->W_d,

    rank(Psi^*|L) <= max_(cost(r)<=s) rank(Phi_r^*|L).

Thus the proposed strict rank gap is impossible throughout that range, independently of the target and of the choice of coherent tests. The statement is about a single explicit legal profile, not merely a union of separate profiles that detect different functions.

## 2. Polynomial specialization realizing Waring sums

Put ell_i=sum_j A_ij x_j, for i=1,...,k, and introduce independent weights t_i. Consider

    Sigma_k(A,t)=sum_(i=1)^k t_i ell_i^d.

At every internal chain degree a_j, 1<=j<L, allocate k states u_(a_j,i)=ell_i^(a_j). No internal state is allocated at degree one, because ell_i is an available linear combination of the fixed x_j.

Here is an explicit polynomial specialization eta:(A,t)->Theta_r.

* If a_j=1+1, set the state's quadratic coefficients to A_ip A_iq, using ordered pairs p,q. This gives ell_i^2 exactly.
* If a_j=1+a_b with a_b>1, use coefficients A_ip on products x_p u_(a_b,i).
* If a_j=a_b+a_c with a_b,a_c>1, use coefficient 1 on u_(a_b,i)u_(a_c,i).
* At the final gate, multiply the same selected products by t_i and sum over i.

All unused coefficients are zero. If the final product involves degree one, its coefficients are t_i A_ip; the exceptional final 1+1 case has coefficients sum_i t_i A_ip A_iq. In all cases eta is polynomial. It can be chosen with coordinate total degree at most three, and

    Phi_r o eta = Sigma_k.

When d=2, there are no internal states; the output itself is an arbitrary quadratic form, so Phi_r is a surjective linear map onto W_2. It is then injective on coefficient tests of every degree, a stronger conclusion than merely the stated range.

The scalar t_i does not require a new physical state or a new physical degree. It is an output transition parameter. Confusing coefficient degree with physical degree would overcharge this construction.

## 3. Polarization proof, including all quantifiers

For q<=k, suppose F in Sym^q(W_d^*) satisfies F o Phi_r=0. By the specialization above,

    F(sum_(i=1)^q t_i ell_i^d)=0

for all ell_i,t_i, after setting the unused t_i to zero. Let B_F be the symmetric q-linear polarization normalized by F(v)=B_F(v,...,v). The coefficient of t_1...t_q is

    q! B_F(ell_1^d,...,ell_q^d)=0.

Pure powers span W_d. One elementary verification is that a linear functional lambda on W_d annihilating all ell^d obeys

    0=lambda((sum_j A_j x_j)^d)
      =sum_(|alpha|=d) binom(d,alpha) lambda(x^alpha) A^alpha;

all lambda(x^alpha) therefore vanish. Multilinearity now implies B_F=0 on all of W_d^q, and hence F=0. The q=0 case is immediate from nonemptiness.

This is a proof over the actual image; no limit, denominator cancellation, generic parameter choice, or irreducibility assumption is needed. Passing to image closures therefore preserves the result. It applies to arbitrary subspaces L, with no assumption that L has a coefficient-monomial basis or decomposes into irreducible representations.

The same profile is injective on the full filtered space of coefficient polynomials of degree <=k. Indeed its image contains the weighted sums, hence is a cone for the purpose of the vanishing test. Scaling all t_i simultaneously separates the homogeneous components of any vanishing F.

### Parameter multidegrees

For F homogeneous of coefficient degree q,

    F(Sigma_k(A,t))=sum_(|beta|=q) t^beta G_beta(A_1,...,A_k),

where G_beta has degree d beta_i in the variables A_i, and total A-degree dq. The fully multilinear t-part at q=k is k! B_F(ell_1^d,...,ell_k^d). This records the exact multidegree used in the proof; no Hermite truncation is implicit.

An invertible change of basis in the test space or parameter-function space cannot change injectivity. Exact Hermite/Wick expansion and decomposition into source subrepresentations therefore do not evade Theorem B1. A further codomain projection can create a kernel, but such a kernel is not an output coefficient identity unless the actual unprojected pullback vanishes.

## 4. The single-power cost is exact

**Proposition B2.** Every nonzero homogeneous degree-d output needs at least l(d)-1 internal states in this model. In particular mu(ell^d)=l(d)-1 for ell!=0.

Proof. Restrict variables to x_j=v_j z with p(v)!=0. Every surviving state becomes a nonzero scalar multiple of z^e. Each surviving state of degree e must have at least one nonzero product term with surviving degrees a,b and a+b=e; otherwise it would be zero. Collect the distinct surviving internal degrees, add 1 and d, and sort them. This is an addition chain: each degree has a witness pair of earlier degrees. There are at most s internal degrees, hence l(d)<=s+1. The single-power construction attains equality. This also explains why one cannot improve the basic secant cost by assigning less than a(d) cost to each independent degree-d summand; any improvement must exploit joint sharing or a cheap family with higher low-degree spanning capacity.

This exact state statement must not be silently transferred to nonhomogeneous arithmetic registers; it is proved for the frozen homogeneous state model.

## 5. Compressed fixed profiles

The uncompressed specialization is polynomial, but it is not always the smallest state profile.

**Theorem B3.** For a fixed chain A, one legal profile of cost

    B_A(N,d,k)=sum_(j=1)^(L-1) min{k,M_(a_j)}

contains every sum of k weighted d-th powers in its actual image. Consequently its pullback is injective on all coefficient degrees <=k.

Proof. For given ell_1,...,ell_k, at internal degree e choose a basis of

    U_e=span{ell_i^e:1<=i<=k},

and pad by zero states to min{k,M_e}. If e=a+b is the chosen chain decomposition, each ell_i^e=ell_i^a ell_i^b lies in span(U_a U_b), so every basis vector of U_e does too. This supplies legal transition coefficients. The top weighted sum is also in the allowed product span. The degree-one space remains the fixed W_1. This gives one profile independent of ell_i, although the choice of transition coefficients may vary by basis chart. Its actual image contains the complete Waring-sum family, so the polarization proof applies.

Important distinction: this proof does NOT claim a global polynomial section eta for the compressed profile. Such a section is unnecessary for image inclusion or injectivity. The explicit global polynomial eta belongs to the uncompressed construction in Section 2.

One may minimize B_A over addition chains. For the contract N=n^2,d=n and polynomial k below M_2, compression gives no improvement, since every internal chain degree is >=2. It is useful in small ambient dimension or at larger test order.

Another fixed profile allocates M_(a_j) states at every internal chain degree and spans each full W_(a_j). Multiplication W_a W_b spans W_(a+b), so this profile surjects onto ALL W_d. Its cost is sum_j M_(a_j), and it saturates every coefficient degree. This is an ambient-space ceiling, not a polynomial-size permanent construction.

A stronger elementary ambient ceiling uses balanced output support. Define G(N,1)=0; for a>=2 let

    G(N,a)=min_(chains 1=e_0<...<e_L=a) sum_(j=1)^L M_(e_j).

This is the cost to produce full monomial bases at all selected degrees INCLUDING degree a as internal states. Then one fixed profile surjects onto W_d with cost at most

    U(N,2a)=G(N,a),
    U(N,2a+1)=G(N,a)+M_a.

For the even case, arbitrary output coefficients on products of the full degree-a monomial basis span W_(2a). For the odd case, deterministically split each degree-(2a+1) monomial into a degree-a monomial x^alpha and a degree-(a+1) monomial. Grouping the output gives

    p=sum_(|alpha|=a) x^alpha q_alpha,  q_alpha in W_(a+1).

Allocate M_a degree-(a+1) states for the arbitrary q_alpha. Each is legally computed from W_1 W_a, since that product spans W_(a+1). The output pairs these states with the fixed degree-a monomials. All fixed basis transitions are constants, and the q_alpha coefficients are linear in the desired output coefficients; this gives a polynomial section. For a=1, the full degree-a basis is already free at the bottom. In particular C_N=W_3, which improves the direct full-W_2 cost M_2. None of these all-forms upper bounds is claimed optimal.

## 6. A strictly stronger saturation mechanism

The elementary Waring bound is sufficient, not sharp. A useful extension is the following.

**Lemma B4 (higher-capacity secant saturation).** Let X subset W be a cone. Suppose restriction to X is injective on coefficient polynomials in every degree <=t. Then restriction to sums of r points of X is injective in every degree <=rt. For a family that is not a cone, the same statement holds for WEIGHTED sums of r points.

Proof. Let q<=rt and F in Sym^q(W^*) vanish on all sums of r points. Choose nonnegative q_1,...,q_r<=t with sum q_i=q. Let C be the t_1^(q_1)...t_r^(q_r) coefficient of F(sum_i t_i v_i), viewed as an element of tensor_i Sym^(q_i)(W^*). Vanishing on X^r means its restriction is zero. Each factor restriction is injective, so their tensor product is injective; hence C=0. Setting all v_i=v gives C(v,...,v)=binom(q;q_1,...,q_r)F(v), so F=0. For q_i=0 the factor is C and causes no problem.

If X is realized by one legal profile of internal cost c, r parallel copies can be merged into one output without storing the r degree-d outputs: their final bilinear formulas are summed at the unique top state. Hence one fixed profile of cost rc saturates all coefficient degrees <=rt.

This lemma is a direct proof of the equation-degree behavior of joins/secants appearing in Sidman–Sullivant, Proposition 4.3; it is not a novelty claim.

### 6.1 Quartics: saturation through degree 2s

Let d=4 and X={q^2:q in W_2}. One internal quadratic state computes an arbitrary q, and the output is q^2.

**Proposition B5.** For every N>=1, X has no nonzero coefficient equations of degree one or two. Therefore a fixed profile with s quadratic states has injective pullback on ALL coefficient tests of degree <=2s.

Here is an independent algebraic verification. The quadratic restriction map is natural and GL(V)-equivariant:

    A_N: Sym^2(Sym^4 V) -> Sym^4(Sym^2 V).

Pieri's rule, together with the swap parity of the two Sym^4 factors, gives

    Sym^2(Sym^4 V)=S_(8)V direct_sum S_(6,2)V direct_sum S_(4,4)V.

To see the parity: the tensor-product decomposition contains S_(8-j,j)V for 0<=j<=4, and interchanging the two factors acts by (-1)^j on its highest-weight vector. Thus only even j remain. Every summand is already visible on two variables and has multiplicity one.

For N=2 write q=A x^2+B xy+C y^2. The coefficient vector of q^2 is

    (A^2, 2AB, B^2+2AC, 2BC, C^2).

Write these five entries as c_0,...,c_4. Their pairwise products span every quartic monomial in A,B,C, by the following explicit identities:

    A^4=c_0^2,             A^3 B=c_0 c_1/2,
    A^2 B^2=c_1^2/4,       A^3 C=(c_0 c_2-c_1^2/4)/2,
    A^2 BC=c_0 c_3/2,      A^2 C^2=c_0 c_4,
    AB^3=(c_1 c_2-2c_0 c_3)/2,
    AB^2C=c_1 c_3/4,       ABC^2=c_1 c_4/2,
    B^4=c_2^2-c_1 c_3-4c_0 c_4,
    B^3C=(c_2 c_3-2c_1 c_4)/2,
    B^2C^2=c_3^2/4,        AC^3=(c_2 c_4-c_3^2/4)/2,
    BC^3=c_3 c_4/2,        C^4=c_4^2.

Thus the 15 pairwise products are linearly independent in the 15-dimensional space C[A,B,C]_4. In the row monomial order A^a B^b C^(4-a-b), with a=0,...,4 and b=0,...,4-a, and lexicographic coefficient-pair order, the exact 15x15 determinant is -16384. The accompanying test script independently checks this over Q.

Since A_2 is injective, the natural map is nonzero on each of the three possible irreducible summands. The highest-weight vector of each summand is supported on the first two coordinates, so the same is true for every N>=2. A GL-stable kernel in a semisimple multiplicity-free source is a sum of some irreducible summands; none can occur. Hence A_N is injective. N=1 is immediate. Linear injectivity follows also because fourth powers span W_4. Lemma B4 with t=2 proves the stated saturation for sums of s arbitrary quadratic squares.

Thus the basic threshold k a(4)=k can be sharpened to ceil(k/2) states for quartics. This is a counterexample to interpreting the Waring threshold as an exact universal saturation threshold.

### 6.2 Even physical degree: an attributed extension

For d=2m with m>=2, use X_m={q^m:q in W_2}. Raicu–Sam–Weyman–Yang, arXiv:2602.15175v2, Theorem 1.4 at b=2, proves that the restriction map for powers of BINARY quadratic forms is injective on coefficient degrees <=2. This actual restriction map is not the classical Hermite isomorphism merely by abstract representation equality; the paper explicitly distinguishes them.

The same two-row argument extends degree-two injectivity to arbitrary N: Sym^2(Sym^(2m)V) is the multiplicity-free sum of S_(4m-2j,2j)V, 0<=j<=m, and all its summands are visible in two variables. Therefore X_m has no coefficient equations through degree two in any number of variables.

An arbitrary q costs one internal state. Powering it to q^m along an addition chain costs a further l(m)-1 internal states, with the last product absorbed into output. The total is c=l(m). Thus a fixed profile of cost r l(m) saturates all test degrees <=2r. In particular the gap is impossible whenever

    s >= ceil(k/2) l(m),  d=2m>=4.

This extension imports a specific published/preprint theorem; the whole geometric core of that theorem is not reproved in this branch. Quartic Proposition B5 is independently checked without importing it. The binary theorem does NOT justify coefficient-degree k>2 injectivity in arbitrary N: Sym^k(Sym^d V) can have irreducible constituents with more than two rows, invisible on a two-dimensional subspace.

## 7. A support-completion obstruction specific to the frozen permanent target

Let S be the n! permutation monomial coordinates in W_n, and pi_S:W_n->C^S the coordinate projection. Define the easy row-product family

    E_T(X)=product_(i=1)^n (sum_(j=1)^n t_ij x_ij).

For every permutation sigma,

    [X_sigma]E_T=product_i t_(i,sigma(i))
               =[X_sigma]per_n(T entrywise-times X).

Hence

    pi_S E_T = pi_S Psi_plus(T).

For n>=3, prefix products of the row-linear forms at degrees 2,...,n-1 realize E_T in one fixed profile with n-2 internal states. The specialization is polynomial: the degree-two coefficients are t_1j t_2l, subsequent coefficients are t_ij, and the last row multiplication is output. For n=2 the output directly represents the row product with zero internal states.

**Theorem B6.** For all n>=2 and all coefficient degrees k>=0, for EVERY coherent space

    L subset C[c_sigma:sigma in S]_k,

and every budget s>=n-2,

    rank(Psi_plus^*|L) <= max_(cost(r)<=s) rank(Phi_r^*|L).

Proof. For the prefix profile there is a polynomial specialization eta(T) such that the two pullbacks agree on L. Thus Psi_plus^*|L=eta^* o Phi_r^*|L, and rank cannot increase under composition.

This obstruction has NO coefficient-degree cutoff: even arbitrarily high coherent tests using only permanent's nonzero output coordinates cannot distinguish the target rank from a small completion. It is stronger in this restricted test algebra than Theorem B1. A useful test must involve off-support coefficient constraints essentially.

For example, on the first two rows use sigma=id and tau=(12), with all remaining rows fixed diagonally. Let alpha choose column 1 in both first two rows, and beta choose column 2 in both. Then

    F=c_sigma c_tau-c_alpha c_beta

vanishes on E_T but not on Psi_plus(T), since the target's off-support coefficients vanish. This illustrates why off-support combinations can detect the row product. It is NOT a universal small-state identity: Theorem B1 guarantees other cheap profiles defeat every fixed low-degree F in the saturation regime. One must not replace the maximum over all profiles by the prefix profile.

## 8. First permissible degree and prolongation filter

If s>=r a(d), then C_s contains the actual r-fold sum of pure powers, and its closure contains the r-th secant of the degree-d Veronese variety. Therefore

    I_q(overline(C_s))=0  for q<=r.

At the first potentially nonzero degree q=r+1, every universal equation must lie in

    I_2(Veronese_d)^(r-1),

the (r-1)-st prolongation: all (r-1)-st derivatives are quadrics vanishing on pure powers. This is only a necessary condition for a circuit equation, not a sufficient one.

A direct proof uses polarization. F of degree r+1 vanishes on sums of r pure powers iff B_F(v_1,v_1,v_2,...,v_r)=0 for all pure powers v_i. Extend the last r-1 slots by linearity using that pure powers span W_d. The resulting condition is exactly that each (r-1)-fold directional derivative belongs to I_2(Veronese_d). Conversely every r+1-tuple chosen from r points has a repeated point, so every coefficient of F(sum_i t_i v_i) vanishes. This is the classical Landsberg–Manivel prolongation phenomenon, not a new source of lower bounds by itself.

## 9. What this says about VP/VNP

For d=n, N=n^2, Theorem B1 gives a target-independent obstruction:

    strict rank gap at coefficient degree k requires s<k(l(n)-1),

and compressed/even-degree extensions can make the required k larger still. Thus excluding s=n^C requires at least k>n^C/(l(n)-1). A test order bounded by one fixed polynomial n^b cannot exclude every polynomial state budget: sufficiently large polynomial budgets already saturate that whole test degree.

This does not rule out a parameterized hierarchy in which the coefficient degree increases with the desired budget exponent C. Nor does it rule out nonlinear ranks whose determinantal equations have a growing coefficient degree, actual-image refutations outside closure methods, or new bounds for high-degree coherent tests. It does rule out treating a low-order Hermite/representation calculation as a universal separating identity merely because its ambient spaces are large.

The logical role of this branch is a rigorously proved ceiling and a design constraint, not a superpolynomial lower bound. The next positive task must work ABOVE these saturation thresholds and must also defeat easy support completions.

## 10. Exact regression record

Run `python3 tests/saturation_exact.py`; no third-party modules are needed. It writes `tests/saturation_exact_results.json`.

The exact rational ranks are:

| N | d | coefficient degree q | Waring summands | source dimension | rank |
|---|---|---|---|---|---|
| 2 | 3 | 1 | 1 | 4 | 4 |
| 2 | 3 | 2 | 1 | 10 | 7 |
| 2 | 3 | 2 | 2 | 10 | 10 |
| 2 | 4 | 2 | 2 | 15 | 15 |
| 2 | 5 | 3 | 3 | 56 | 56 |
| 3 | 3 | 2 | 2 | 55 | 55 |

The one-summand cubic example explicitly shows that nondegeneracy alone gives linear injectivity, not higher-degree injectivity; adding k summands is the step that gives general degree-k saturation. The binary quartic-square determinant is -16384. Additional direct exact tests give rank 120/120 for coefficient quadrics on squares of ternary quadratics, and rank 28/28 for coefficient quadrics on cubes of binary quadratics. The row-product/permanent projected coefficient equality is checked for n=2,3,4. These finite checks accompany proofs and do not establish novelty or asymptotic claims on their own.

## 11. Primary-source provenance

1. J. M. Landsberg and Laurent Manivel, *On the ideals of secant varieties of Segre varieties*, arXiv:math/0311388 (2003), Found. Comput. Math. 4 (2004), 397–422. Relevant location in this paper: Lemma 3.1, which cites an earlier Lemma 2.2. It records no degree-r equations for an r-th secant of a nondegenerate variety and the first-degree prolongation description. Read PDF: https://arxiv.org/pdf/math/0311388 . Web reference retrieved by branch: turn434view1 / turn437view0. Do not cite this paper's Lemma 2.2 by mistake.

2. Jessica Sidman and Seth Sullivant, *Prolongations and computational algebra*, arXiv:math/0611696v3 (2008), Canad. J. Math. 61 (2009), 930–949, DOI 10.4153/CJM-2009-047-5. Theorems 1.2 and 4.2 and Proposition 4.3 describe generalized equation-degree bounds for secants and their relation to prolongations. Read PDF: https://arxiv.org/pdf/math/0611696 . Web references: turn434view0 / turn437view1. Sections 3 and 4 connect the differential construction to combinatorial computation, joins, and symbolic powers; there is no claim that such computation is automatically efficient.

3. Claudiu Raicu, Steven V Sam, Jerzy Weyman, Fuxiang Yang, *Powers of binary forms and derived Hermite reciprocity*, arXiv:2602.15175v2, revised September 2, 2026. Theorem 1.4 proves injectivity through coefficient degree b for the actual power-map pullback on binary degree-b forms. The b=2 case is an explicit input in Section 6.2. Read PDF: https://arxiv.org/pdf/2602.15175 . Web reference: turn449view1. The source notes that the map in question is not the classical abstract Hermite map. This branch does not import higher-dimensional degree>2 conclusions from a binary theorem.

4. Christian Ikenmeyer, *On McKay's propagation theorem for the Foulkes conjecture*, arXiv:1509.04957. It distinguishes existence of plethysm embeddings from injectivity of a particular canonical map and records failures at equal parameters 5 and 6. PDF: https://arxiv.org/pdf/1509.04957 . Web reference: turn443view0. This is a caution against conflating abstract representation multiplicities with the actual circuit pullback. No canonical-map theorem from this paper is needed for the independently proved saturation bounds.

No priority search establishes that the profile-specific formulations B1/B3/B5/B6 are new. Their mathematical ingredients have substantial classical antecedents.
