# Round 6 branch E: independent adversarial audit

All statements are over C. This is an internal mathematical audit, not a claim of novelty or an external certification of a VP/VNP breakthrough. The Round 6 contract is authoritative. The strongest positive result below is the exact conditional cubic classification in Section 7; the strongest negative result is the all-degree matching-coordinate obstruction in Section 4.

## 1. Objects, quantifiers, and proof status

Write W_d=C[X]_d, X=(x_ij), N=n^2, d=n. For each profile r=(N,r_2,...,r_{d-1},1), the actual shared-state map Phi_r has transition coefficients as independent parameters. Every state is a bilinear combination of strictly lower positive physical grades; all usages share the same earlier states. The budget is sum_{e=2}^{d-1}r_e. Empty/redundant state coordinates are allowed.

The two frozen target maps are

    Psi_+(T)=per_n(T.*X),       Psi_-(T)=det_n(T.*X).

These have permutation coefficients z_sigma(T)=prod_i t_{i,sigma(i)}, respectively sgn(sigma)z_sigma(T), and zero coefficients outside the permutation support. The *joint* polynomials have X-degree n, T-degree n, total degree 2n. The first is a VNP family, the second VP. Statements about the physical homogeneous degree must not silently use 2n instead of n.

For completeness, the VNP packaging does not hide a hard coefficient oracle. Let B=(b_ij) be Boolean witness variables and let E_1(b_1,...,b_n)=sum_j b_j prod_{k!=j}(1-b_k). Set chi(B)=prod_i E_1(row_i B) prod_j E_1(col_j B). Then the polynomial

    G(X,T,B)=chi(B) prod_ij (1-b_ij+b_ij t_ij x_ij)

has polynomial degree and a polynomial-size arithmetic circuit, while sum_{B in {0,1}^{n^2}}G(X,T,B)=per_n(T.*X). This is a literal VNP witness formula.

On the dense torus t_ij!=0 the map Psi_+(t) is simply per_n with an invertible diagonal change of variables. The actual state class is GL(W_1)-invariant: substitute the linear change into every state and re-expand each use of W_1; reverse substitution gives equality of optimal budgets. Thus mu(Psi_+(t))=mu(per_n) on that torus. The target family gives useful algebraic parameters, not a fundamentally different hard family.

For a finite-dimensional coefficient test space L, a strict pullback-rank inequality against EVERY legal profile is a sufficient certificate. A rank gap against one profile or against Psi_- alone is not a general circuit lower bound.

The literature search supporting the scope conclusions is recorded in Section 10. Every mathematical theorem in Sections 2--9 is proved below, without importing an unverified toric-generation theorem.

## 2. The rank-gap implication is valid, with precise hypotheses

Let T be an irreducible affine variety, Psi:T->W a polynomial map, and {Phi_r:Theta_r->W}_{r in R} a FINITE family of polynomial maps. Let L be finite-dimensional. Suppose

    rank(Psi^*|L) > rank(Phi_r^*|L)     for every r.

Then dim ker(Phi_r^*|L)>dim ker(Psi^*|L), so there exists F_r in L with

    F_r o Phi_r =0,       F_r o Psi !=0.

The nonzero functions F_r o Psi belong to the coordinate domain C[T]. Their product is nonzero because T is irreducible, hence a point t exists at which every F_r(Psi(t)) is nonzero. Consequently

    Psi(t) notin union_r closure(im Phi_r).

The finiteness and irreducibility hypotheses are essential to this last simultaneous conclusion. In our contract, there are finitely many nonnegative integer profiles at fixed d,s, and T=A^{n^2}, so they hold. The resulting certificate excludes the border class, not merely exact realization.

For the weighted-permanent target the avoiding point can be chosen with all t_ij!=0: multiply the nonzero product of pulled-back witnesses by prod_ij t_ij. Thus a successful contract rank gap directly implies mu(per_n)>s by variable-change invariance, not merely a lower bound for an unrelated specialization. No efficient algorithm for finding t is needed for this nonuniform lower-bound implication.

There is no need for one COMMON polynomial F_r for every profile: multiplying finitely many profile-specific equations gives such a polynomial, although its degree can be enormous. Conversely, successful separation from each profile does not by itself give an efficient equation or a polynomial-time procedure to choose the same avoiding t.

The rank comparison is sufficient, not necessary. A nonzero kernel vector outside the target kernel may exist even if rank(Psi^*|L)<=rank(Phi_r^*|L). Equal ranks do not prove inclusion of images or equality of kernels.

## 3. Sharpened circuit-to-profile transfer: correct and polynomial over target parameters

Let P(X,T) be division-free, X-homogeneous of degree d>=3. Suppose a circuit uses m nonscalar multiplication registers and arbitrary affine operations/fanout. Then there exists ONE fixed profile

    r_e=m,  2<=e<d,

whose transition parameters can be chosen as polynomials in T so that its output is P(X,T). Thus every specialization p_t satisfies

    mu(p_t) <= (d-2)m.

Proof. Absorb free affine gates and write each multiplication register in order as

    y_i=A_i(X,T,y_<i) B_i(X,T,y_<i),

where A_i and B_i are affine in X and the earlier registers, with polynomial (indeed originally constant or affine-input) coefficients in T. Work over the coefficient ring R=C[T], and write y_i,e for the homogeneous X-degree-e component. The X-degree-zero parts lie in R; the degree-one parts are R-linear forms in X. For e>=2,

    y_i,e = A_i,0 B_i,e + A_i,e B_i,0
            + sum_{a+b=e, a,b>=1} A_i,a B_i,b.

The first two terms are R-linear combinations of y_j,e with j<i. The final sum is R-linear combinations of products of degree-one forms and y_j,a for 2<=a<e. Inducting in i at fixed e eliminates all same-grade linear terms triangularly. No division is used: every replacement substitutes an already constructed finite polynomial expression. Each resulting y_i,e therefore is an allowed bilinear combination of positive, strictly lower grades.

Use m state slots y_i,e at each e=2,...,d-1, including zero slots. The output is an R-affine combination of input coordinates and registers; its degree-d part is an R-linear combination of y_i,d. Eliminate these same-grade terms by the same register-order recursion, leaving one allowed bilinear output. Since P is X-homogeneous, that part is P. Cancellation of higher physical degrees causes no problem: extraction of grade e never depends on components of degree>e.

This proof does not assume homogeneous intermediate registers. T-only multiplication gates may be absorbed into R-coefficients, which only decreases the needed number of state slots. If m originally counts all nonscalar joint gates, the bound is certainly valid.

Consequently, a proven target specialization with mu>s forces

    MC(P) > s/(d-2).

This transfer is stronger than using a generic binom(d,2) homogenization factor. It is still only a transfer theorem, not a lower-bound certificate.

## 4. All-degree obstruction for EVERY test depending only on permutation coefficients

Define the easy row product

    Q_n(T;X) = prod_{i=1}^n (sum_{j=1}^n t_ij x_ij).

For n>=2, Q_n has an actual fixed shared-state profile with one state at each grade 2,...,n-1, hence budget n-2: multiply the first two row forms, then successively multiply by the next row form; the degree-n multiplication is the output. All transition coefficients are polynomials in T. This is a genuine specialization of the contract's Phi_r, not a formal lift that forgets sharing.

For EVERY permutation sigma,

    [prod_i x_{i,sigma(i)}] Q_n = prod_i t_{i,sigma(i)}
                              = [prod_i x_{i,sigma(i)}] Psi_+(T).

Let L be ANY finite-dimensional subspace of the polynomial ring in the permutation coefficient coordinates. It can contain arbitrary coherent linear combinations and arbitrary coefficient degrees. Then

    Q_n^*|L = Psi_+^*|L.

Since the Q family lies in im Phi_r by a polynomial parameter substitution h(T),

    Psi_+^*|L = h^* Phi_r^*|L,

and therefore

    rank(Psi_+^*|L) <= rank(Phi_r^*|L).

Thus for every budget s>=n-2, the contract's universal-profile rank gap is IMPOSSIBLE for all matching-coordinate-only test spaces, regardless of coefficient degree or coherence. This is stronger than monomial-span sign blindness and stronger than the generic low-degree saturation bound.

Scope. This does not show weighted permanent has a small circuit: Q_n has nonzero off-permutation coefficients which permanent does not have. It proves that observing only the matching coordinates discards exactly the information needed to reject Q_n. It also does not apply after intersecting the circuit family with the off-support-zero conditions; that is a different, support-constrained problem treated in Section 7.

The obstruction has a physical/representation interpretation, but that interpretation must preserve its cost:

    per_n(T.*X) = [z_1...z_n] prod_i(sum_j t_ij x_ij z_j).

Taking the column-weight (1,...,1) component of an easy row product already produces permanent. One cannot assume this coefficient projection is a cheap operation in the original circuit model. An algorithm that simply performs this projection has moved the entire hard computation into the projection.

## 5. Independent low-degree saturation theorem for arbitrary full-coordinate tests

Let L(d) be an addition-chain multiplication count for t^d and a(d)=L(d)-1. For d>=3, a(d)>=1, and binary exponentiation gives L(d)<=2 floor(log_2 d). There exists one profile of budget k a(d) containing every sum

    sum_{j=1}^k c_j ell_j(X)^d.

Indeed run k copies of the same degree addition chain, sharing W_1 but keeping the internal chain states separate; combine their final bilinear products linearly at the output. Repeated uses of ell_j are encoded by consistent polynomial specializations of the independent transition parameters.

If a degree-k coefficient equation F vanishes on this profile image, let B be its symmetric k-linear polarization. Expanding

    F(sum_{j=1}^k t_j ell_j^d)

and taking coefficient t_1...t_k gives

    k! B(ell_1^d,...,ell_k^d)=0.

Pure dth powers span W_d in characteristic zero (equivalently, Veronese pure tensors span the symmetric power). Multilinearity now implies B=0, hence F=0. Consequently Phi_r^* is injective on ALL of Sym^k(W_d^*) for that one profile. It is injective on any subspace L as well.

Therefore if s>=k a(d), no strict universal-profile pullback-rank gap exists for ANY degree-k test space, including tests using all off-support coefficients. Any nonzero degree-k equation for the full budget class must satisfy

    k > s/a(d).

This is a bounded-coefficient-degree obstruction. It is not a no-go for high-degree equations, for all rank methods, or for all representation-theoretic constructions. A low physical derivative-order rank condition can have high coefficient degree through large minors; the two orders must not be conflated.

## 6. The coherent n=3 determinant separator fails without support constraints

Use coordinates a=x11,b=x12,c=x13,d=x21,e=x22,f=x23,g=x31,h=x32,i=x33, and matching coefficient coordinates

    A=z_123, B=z_231, C=z_312,
    D=z_132, E=z_213, F=z_321.

Set U=ABC and V=DEF. Each edge of K_3,3 appears once in the product of the three even permutations and once in the product of the three odd permutations. Thus

    Psi_+^* U = Psi_+^* V = prod_{i,j<=3}t_ij,
    Psi_-^* U = -Psi_-^* V = prod_{i,j<=3}t_ij.

The coherent line L=C(U+V) has target ranks 1 and 0 respectively. This is a genuine coherent distinction between the two frozen toric target families.

But p=(a+b+...+i)^3 has every selected matching coefficient equal to 6, so

    (U+V)(p)=2*6^3=432.

It has only ONE internal state, q=(a+...+i)^2, with output ell q. Hence U+V is not universal even at budget 1.

For n>=3, extend the six permutations by fixing all outside diagonal positions. The same cubic U+V vanishes on weighted det_n and is nonzero on weighted per_n. On p=(sum_ij x_ij)^n it equals 2(n!)^3, while mu(p)<=a(n)=O(log n). A support-correct alternative counterexample at O(n) budget is per_3(first block)*prod_{i=4}^n x_ii: it has exactly the six selected matching monomials and U+V=2. Thus the separator is a family discriminator, not a scalable universal circuit obstruction.

## 7. Support-constrained repair is mathematically valid; exact cubic classification

For a fixed profile, let J_bad be generated in C[Theta_r] by all coefficients of Phi_r outside permutation support. A matching-coordinate equation H vanishes on all support-correct outputs of this profile iff

    H o Phi_r in sqrt(J_bad).

Over C, this is equivalent by Nullstellensatz to the existence of q>=1 and polynomials h_beta with

    (H o Phi_r)^q = sum_{beta bad} h_beta [Phi_r]_beta.

These equations constrain the OUTPUT only; they do not impose set-multilinearity on intermediate registers. Thus this repair does not silently restrict general circuits. An abstract radical-membership equivalence does not, by itself, construct or bound the complexity of the certificates h_beta.

The correct coordinate ring for pointwise support-conditional tests is C[Theta_r]/sqrt(J_bad). The raw quotient C[Theta_r]/J_bad records a stronger scheme-theoretic relation; nilpotents can make its rank different.

CRITICAL BORDER DISTINCTION. Write S for the linear subspace of matching-supported forms. The preimage V(J_bad) parametrizes exactly im(Phi_r) intersect S. Its equations therefore control closure(im(Phi_r) intersect S), NOT automatically closure(im(Phi_r)) intersect S. These sets need not agree. For example Phi(a,b)=(a,ab), S={(u,v):u=0}, gives im(Phi) intersect S={(0,0)}, whereas closure(im(Phi))=A^2 and closure(im(Phi)) intersect S is the entire v-axis. Thus a support-conditional rank gap proves an exact state/circuit lower bound and a support-preserving border lower bound; an unrestricted border conclusion needs an additional theorem. General exact VP/VNP would still be separated by sufficiently strong exact lower bounds, so this is a scope correction rather than a fatal flaw in the repair.

Here is a rigorous positive classification when d=3. Define ell(p) as the smallest dimension of a linear space L of forms with p in (L). For every cubic,

    mu(p)=ell(p).

If p is realized with r quadratic states, its output is sum_{j=1}^r ell_j q_j, so ell(p)<=r. Conversely a decomposition p=sum_{j=1}^r ell_j q_j supplies r quadratic states and one output, so mu(p)<=ell(p).

For any nonzero polynomial p whose support consists of bipartite perfect-matching monomials, ell(p) equals the minimum number tau(supp p) of matrix variables meeting every supported matching.

Proof. The upper bound is immediate from the coordinate ideal generated by a hitting set. For the reverse bound, suppose p in (L), dim L=r. Let a diagonal row/column torus act by x_ij -> t^{a_i+b_j}x_ij, choosing integers so that all weights a_i+b_j are pairwise distinct. Every matching monomial has common weight sum_i a_i+sum_j b_j, so p is a torus eigenvector. Hence p in (t.L) for every t!=0.

Take the Grassmannian limit L_0=lim_{t->0}t.L. It is invariant under this one-parameter torus. Distinct eigenweights on W_1 force L_0 to be spanned by r individual matrix variables. The incidence p in (L)_d is closed: it is the zero locus of the section given by p in the vector bundle Sym^d(W_1/L) over Gr(r,W_1), which has constant rank. Therefore p in (L_0), and those r variables hit every supported monomial. Thus tau<=r.

For cubics in the 3x3 matching support, this proves the exact formula

    mu(p)=tau(supp p).

In particular the 3 even permutations are pairwise edge-disjoint, as are the 3 odd permutations. If mu(p)<=2, the support cannot contain all three even matchings or all three odd matchings. Thus U=V=0 and H=U+V vanishes on the entire support-correct budget-2 class, without restricting intermediates. Both per_3 and det_3 have tau=3 (three edge-disjoint matchings, and the three variables in one row form a cover), hence

    mu(per_3)=mu(det_3)=3.

This is an exact, all-profile, support-conditional lower bound, but it is tiny and cannot distinguish permanent from determinant. The degree-three equation H is not a complete certificate: H(det_3)=0 although det_3 still requires three states.

For general n, the linear-ideal theorem remains valid and yields ell(per_n)=ell(det_n)=n via n edge-disjoint cyclic permutations. However mu=ell is special to cubic degree. Every realization implies ell(p)<=N trivially; a direct general lower bound mu>=ell is NOT supplied by this argument. For higher degree, output products can multiply two nonlinear states.

## 8. Why the linear-ideal torus proof cannot toricize full coherent profiles

It is tempting to apply the previous Grassmannian limit to every U_e and conclude an optimal realization can be taken monomial. This is false: the coherent multiplication incidence is not generally closed.

An explicit torus-orbit counterexample is

    U_2(t)=span{x^2, xy, y^2+t^2 z^2},
    U_4(t)=C x^2 z^2.

For every t!=0,

    x^2 z^2 = t^{-2}[x^2(y^2+t^2 z^2)-(xy)^2]

lies in U_2(t)U_2(t). At t=0 the product space becomes C[x,y]_4, which does not contain x^2z^2. The spaces U_2(t) are obtained from U_2(1) by the one-parameter diagonal action with distinct degree-one weights 0,1,2 on x,y,z (rescaling basis vectors does not change the subspace); the target line U_4 is invariant.

The product-image dimension drops from 6 to 5. The linear-ideal quotient bundle had constant rank, while the product-image bundle here does not. One must retain transition coefficients or a suitable compactification/flat limit if trying to control this behavior. Even then its complexity consequences remain to be proved.

## 9. Full pullback Gram spectra cannot distinguish the two frozen target maps

Choose coefficient-diagonal orthogonal metrics on W_n and their induced symmetric-power metrics, e.g. Fischer/Gaussian metrics. Let S act on W_n by multiplying each permutation coefficient by sgn(sigma), and by +1 on remaining coefficients. S is unitary and Psi_-=S Psi_+.

On H_k=Sym^k(W_n^*), let D=Sym^k(S^*) be the induced unitary. Let A_+=Psi_+^* and A_-=Psi_-^*, with the same Gaussian/Fischer codomain metric on the T-polynomials of degree nk. Then

    A_-=A_+ D,
    B_-=A_-^dagger A_-=D^dagger B_+ D.

Thus the full Gram spectra, ranks, kernel dimensions, and all Schatten/spectral invariants agree. If a test subspace L is not D-invariant, restrictions can differ, as the cubic line in Section 6 demonstrates. If physical-group projectors fail to commute with D, block orientations and physical representation data need not agree. Therefore this is a precise spectral obstruction, not an assertion that all representation-aware tests fail.

## 10. Primary-source provenance and literature cautions

1. Anand Kumar Narayanan, *Arithmetic circuit lower bounds from sumset expansion*, ECCC TR26-138 (2026), https://eccc.weizmann.ac.il/report/2026/138/ and full PDF https://eccc.weizmann.ac.il/report/2026/138/download. Full text inspected. Section 1.3 explicitly uses a monomial test span and its pullback, together with roots of unity and Chebotarev Fourier minors. The abstract and introduction explicitly retain the exponential-degree obstacle; the paper does not prove VP!=VNP. Web refs: turn441view0, turn442view0.

2. Ran Raz, *Elusive Functions and Lower Bounds for Arithmetic Circuits*, Theory of Computing 6 (2010), 135--177, https://toc.cs.uchicago.edu/articles/v006a007/v006a007.pdf. Full text inspected. Universal-map noncontainment is an existing framework; explicitness and the conversion to a VNP-definable joint polynomial are actual hypotheses, not automatic consequences of dimension counting. Web refs: turn438view3, turn440view3.

3. Michael A. Forbes, Amir Shpilka, Ben Lee Volk, *Succinct Hitting Sets and Barriers to Proving Lower Bounds for Algebraic Circuits*, Theory of Computing 14(18) (2018), https://theoryofcomputing.org/articles/v014a018/v014a018.pdf. Full text inspected, especially Section 1.3 and Theorem 1.4. The succinct-hitting-set equivalence is not an unconditional ban on arbitrary equations. The comparison scale for efficient equations is full coefficient-vector length. Web refs: turn438view2, turn440view4.

4. Prerona Chatterjee, Mrinal Kumar, C. Ramya, Ramprasad Saptharishi, Anamay Tengse, *On the Existence of Algebraic Natural Proofs*, arXiv:2004.14147v4 (2025 revision), https://arxiv.org/html/2004.14147v4. Theorems 1.6 and 1.8 give equations for bounded-output-coefficient subclasses of VP and VNP. This does not construct a separating equation nonzero on permanent, and internal complex constants remain allowed. Its VNP equation barrier is conditional on strong permanent hardness. Web ref turn438view1.

5. Takashi Yamaguchi, Mitsunori Ogawa, Akimichi Takemura, *Markov degree of the Birkhoff model*, Journal of Algebraic Combinatorics 40(1) (2014), 293--311; arXiv:1304.1237, https://arxiv.org/abs/1304.1237; author PDF https://www.keisu.t.u-tokyo.ac.jp/data/2013/METR13-05.pdf. This is the appropriate source for the valid Birkhoff-specific cubic-generation result, should another branch need it. Our n=3 cubic computation above is elementary and does not depend on that general theorem. Search ref turn442academia36, turn442search42. The bibliographic attribution is also explicit in K. Mori et al., arXiv:2501.19209v3, https://arxiv.org/pdf/2501.19209, reference [22] and introduction (web refs turn438view4, turn440view1, turn440view2).

6. IMPORTANT WITHDRAWAL: Matthias Lenz, *Toric Ideals of Flow Polytopes*, arXiv:0801.0495v3, https://arxiv.org/abs/0801.0495, explicitly states its main degree-three generation proof had an unfixable error and was withdrawn. Do not use its main theorem. The arXiv record says the Groebner-basis results are unaffected. Web ref turn436view1. Later valid flow results must be checked separately rather than inferred from this withdrawn paper.

7. Peter Burgisser, Christian Ikenmeyer, Greta Panova, *No occurrence obstructions in geometric complexity theory*, arXiv:1604.06431, https://arxiv.org/abs/1604.06431. Its scope is the standard padded permanent/determinant orbit-closure occurrence-obstruction setting; it is not a no-go for all multiplicity obstructions or our universal state maps. Search ref turn442academia38; this branch does not import a new theorem from it.

8. Grochow--Pitassi's IPS connection must not be reversed: an ideal-membership identity certifies unsatisfiability, but strong lower bounds on IPS certificate circuits are themselves linked to VP/VNP. We use Nullstellensatz only as a semantic equivalence in Section 7 and do not import any claim of efficient certificate construction.

## 11. Safe strongest conclusions

The proposed rank-gap implication is logically correct; the sharpened circuit transfer is valid. However, the frozen weighted-permanent target cannot produce such a gap through ANY matching-coordinate-only tests once s>=n-2, because an easy row product reproduces all those observed coordinates. Coherent tests do not escape this obstruction.

Adding off-support constraints is a mathematically honest repair. At cubic physical degree it yields an exact support-based state classification, but this treats determinant and permanent identically. For higher degree, a direct extension by torus degeneration fails because multiplication-image rank can drop. Full Gram spectra of the two toric target maps also agree exactly; representation-block orientations can still contain information not captured by those spectra.

No result here separates VP/VNP or proves a no-go for the full FRO framework. A next useful theorem must retain off-support information or condition on it without converting the hard coefficient projection into a free operation, and must analyze actual high-degree multiplicative compatibility with all profile/cost quantifiers intact.

## 12. Exact independent finite checks

Run tests/audit_exact.py with ordinary Python (standard library only). It writes tests/audit_exact_results.json. Checks completed successfully:

* Row-product matching-coordinate agreement for n=2,3,4,5, including the nonmatching monomial counts 2,21,232,3005 that explain the lost information.
* Exact matching-monomial pullback ranks for n=3 and coefficient degree k=1,...,5: 6,21,55,120,231 for both signs.
* All 64 subsets of the 3x3 matching support: 49 have hitting number at most 2, and every such support omits each parity triple, confirming the conditional U=V=0 conclusion.
* The unconditional coherent cubic on the one-state cube is exactly 432.
* Exact rational product-image ranks in the torus-limit counterexample are 6 at t=1,2 and 5 at t=0.

These finite checks supplement, and do not replace, the symbolic all-parameter proofs above.

## 13. Follow-up audit: support-conditional low-degree saturation (verified)

Let S be the linear span of ANY dictionary of degree-d monomials, d>=3, and let k>=1. For matching support its dictionary size is M=n!, but the proof does not depend on this value. Fix the SINGLE profile r_e=k for 2<=e<d; its internal budget is k(d-2).

For any chosen dictionary monomials m_1,...,m_l with l<=k and coefficients a_1,...,a_l, realize each m_j as a sequential product of its d physical variables. The jth chain has one state at each grade 2,...,d-1, while the final multiplication contributes directly to the common output sum sum_j a_j m_j. Pad the remaining chains by zero. This produces a polynomial parameter substitution h_C(a) into Phi_r with exactly that output. Every bad output coordinate vanishes identically along h_C, so h_C lands in V(J_bad).

Therefore the support-constrained image contains every coordinate subspace of S spanned by at most k dictionary monomials (if k>=M, this already includes all of S).

Now let F be a coefficient polynomial of total degree at most k in the dictionary coordinates. If its conditional pullback is zero in C[Theta_r]/sqrt(J_bad), it vanishes on V(J_bad), hence on all these coordinate subspaces. Write F=sum_alpha c_alpha z^alpha. For every alpha, the index set I=supp(alpha) has cardinality at most |alpha|<=k. On the coordinate subspace C^I, the coefficient of z^alpha remains exactly c_alpha, so the vanishing restriction implies c_alpha=0. This includes the constant coefficient. Thus F=0 and the conditional pullback is injective on C[S]_{<=k}.

Consequences:

1. If s>=k(d-2), no strict universal-profile conditional pullback-rank gap is possible using coefficient tests of total degree at most k.
2. The conclusion also holds for tests L in the FULL coefficient ring, including off-support coordinates: both target and conditional maps factor through q:F->F|S. The chosen profile has rank dim(q(L)), while every supported target map has rank at most dim(q(L)).
3. Raw scheme quotient C[Theta_r]/J_bad has an even smaller kernel than the radical quotient, so injectivity on dictionary-coordinate tests also follows there. The radical quotient is the appropriate pointwise conditional interpretation; no radical-versus-ideal equality is assumed.
4. A nonzero degree-q pointwise equation for the entire budget-s support-correct class must have q>s/(d-2). This is only a degree threshold, not a no-go for higher-degree equations or stronger methods.
5. There is no conflict with the positive n=3, budget-2 cubic certificate U+V: k=3,d=3 gives saturation budget 3, whereas that certificate applies at budget 2.
6. The sparse-plane argument is sharp as an abstract interpolation statement: if k<M, a product of k+1 distinct coefficient coordinates vanishes on every k-sparse point. This does not assert that such a product vanishes on the full support-correct circuit class.

All profile quantifiers, parameter sharing, and intermediate cancellations remain as in the contract. The sparse construction is merely a subfamily of one unrestricted actual profile; it does not assume sparse intermediate states for arbitrary circuits. The border-scope distinction in Section 7 remains necessary.
