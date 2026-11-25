# Independent adversarial audit of the Hermite–multiplicity VP/VNP route

Date: 2026-10-16. Scope: exact mathematics over C, arbitrary scalar constants, cancellation, shared subcircuits, and union of topologies. None of the results below proves VP != VNP. The Hessian lower bound is explicitly known; the saturation and color statements are proved here as calibration/audit lemmas, without novelty claims.

## 1. Stronger coefficient-degree saturation

Let V=C^N, W=Sym^d V, and H_D=Sym^D W. Let X={ell^d: ell in V}. X spans W: if a linear functional on W annihilates all powers, its associated degree-d polynomial in the coefficients of ell is zero, so all its coefficients vanish.

**Saturation lemma.** The tensors q^D, where q is a sum of at most D d-th powers of linear forms with arbitrary complex weights, span H_D.

**Proof.** Let B:W^D -> C be symmetric multilinear and suppose Phi(q)=B(q,...,q) vanishes on all such sums. For any x_1,...,x_D in X, put q(t)=sum_j t_j x_j. This is still a sum of at most D powers (or absorb t_j into a chosen d-th root, since the field is C). The coefficient of t_1 ... t_D in Phi(q(t)) is D! B(x_1,...,x_D), so it vanishes. Since X spans W, multilinearity gives B=0. Dualizing proves the span assertion. QED.

Let ell(d) be the length of any valid addition chain for d (not necessarily optimal). A power ell^d can be computed with ell(d) nonscalar multiplications, using genuine reuse. Binary exponentiation gives

    ell(d) <= floor(log_2 d) + popcount(d) - 1 <= 2 floor(log_2 d).

With arbitrary linear forms as free inputs, edge scalar weights, and binary additions counted, sums of D powers have size at most

    D ell(d) + D - 1.

Consequently, for that GL-stable convention,

    s >= D ell(d)+D-1  =>  S_{s,D}=H_D.

For multiplicative complexity (additions and all scalar operations free), the threshold is simply m >= D ell(d). In the standard variable-input, total-gate-count model, constructing D linear forms adds O(ND) operations. All conventions are polynomially equivalent for VP, but the finite threshold must not be mixed between them.

This improves the earlier O(D d) monomial saturation test to O(D log d) in the linear-input general-circuit convention. It rules out every nonzero degree-D HOLomorphic coefficient certificate in this range. It also rules out every PSD operator O with <q^D,O q^D>=0 for all such circuits, because positivity implies O q^D=0 and the q^D span H_D. For an indefinite O, zero expectation does NOT imply annihilation; one must not use that inference.

Thus general circuit lower bounds at size s need certificate degree at least on the scale s/log d in this convention. Fixed D cannot survive growing size. This is a structural constraint on this exact-certificate program, not a barrier to all circuit lower-bound techniques.

## 2. Exact all-topology Hessian gate decomposition

Consider a division-free arithmetic DAG over C, with arbitrary affine inputs and arbitrary free affine combinations. Count only m nonscalar multiplication gates; all constants, additions, scalar operations, and any fanout are allowed. Let the output be p(x).

Fix x=a. For each node g define its value v_g and first differential delta v_g. Initialize output sensitivity a_out=1 and propagate backwards along every edge, accumulating contributions. For an affine gate g=sum_e c_e v_e+c_0, send c_e a_g to its input e. For a multiplication g=u v, send v(a) a_g to u and u(a) a_g to v. If u and v are the same node, both contributions are accumulated. Thus a_g is the usual reverse sensitivity of output to the value at node g, evaluated with the rest of the DAG composed.

Second differential propagation gives

    delta^2(uv) = v delta^2u + u delta^2v + 2 delta u delta v.

Every affine input has zero intrinsic second differential. Expanding the recursive second differential of the final output and collecting each gate's intrinsic contribution, with reverse sensitivities as weights, gives the exact identity

    Hess p(a) = sum_{g=u_g v_g} a_g(a)
      [grad u_g(a) grad v_g(a)^T + grad v_g(a) grad u_g(a)^T].        (H1)

This is an identity for any DAG, including cancellations and reused nodes. For u_g=v_g, the bracket is 2 grad u_g grad u_g^T; it is counted once at that gate. The sums over incoming edges in reverse propagation ensure that repeated downstream uses contribute the correct total coefficient. Scalar multiplication gates have zero intrinsic bracket and can be omitted.

Let B be the N by 2m matrix whose columns are grad u_g, grad v_g. Let K be block diagonal with 2 by 2 blocks [[0,a_g],[a_g,0]]. Then

    Hess p(a)= B K B^T,
    rank Hess p(a) <= 2m.                                      (H2)

No positivity of K or the holomorphic Hessian is asserted. The rank bound holds at every a and therefore all (2m+1)-minors of Hess p(a), viewed as coefficient polynomials in p, vanish on the entire circuit class and on its Zariski closure.

Optional extension: at a valid division g=u/v the intrinsic second differential has the local 2-input Hessian

    -v^{-2}(grad u grad v^T + grad v grad u^T)
       +2u v^{-3} grad v grad v^T,

which also has rank at most 2 and range in span{grad u,grad v}. Thus rank <=2L for L nonscalar multiplication/division gates at every point in the circuit domain. Since the output is polynomial, vanishing minors extend from that dense open set to all points.

### 2.1 Exact multiplicative complexity of one quadratic form

Let q(x) be a polynomial of degree <=2 and let r=rank Hess q. Free affine operations do not affect the argument. (H2) gives

    MC_C(q) >= ceil(r/2).

Over C, a linear change of variables writes its quadratic part as y_1^2+...+y_r^2. Each pair satisfies

    y_{2j-1}^2+y_{2j}^2=(y_{2j-1}+i y_{2j})(y_{2j-1}-i y_{2j}),

and an unpaired last square uses one multiplication. The linear and constant parts are free, so

    MC_C(q)=ceil(r/2).                                         (H3)

This includes arbitrary circuits with reuse and cancellation, not merely depth-two expressions. It is a known elementary quadratic-complexity result and an exact closure benchmark.

### 2.2 Permanent: full Hessian at the all-ones matrix

For p=per_n in N=n^2 variables, n>=2, at X=J_n:

    d^2 p / (dx_ij dx_kl) = (n-2)! if i!=k and j!=l, else 0.

In row-major coordinates this is

    H_per(J_n)=(n-2)! (J_n-I_n) tensor (J_n-I_n).

The unscaled eigenvalues and multiplicities are

    (n-1)^2 : 1;
    -(n-1)  : 2(n-1);
    1       : (n-1)^2.

Hence rank=n^2 and

    det H_per(J_n)=[(n-2)!]^{n^2}(n-1)^{2n} !=0.                (H4)

It follows that MC(per_n)>=ceil(n^2/2), even in the unrestricted DAG model above. This is a KNOWN quadratic lower bound, not progress beyond the current lower-bound baseline. It is a valid first calibrated certificate meeting the user's requirements of real reuse, cancellation, multiple topologies, and a permanent violation.

The polynomial coefficient certificate

    Phi(p)=det Hess p(J_n)

has degree D=N=n^2 in the coefficients of p. It vanishes when 2m<N and is nonzero on per_n.

### 2.3 Determinant control

At X=I_n,

    d^2 det(I_n)[Y,Z]=tr(Y)tr(Z)-tr(YZ).

This bilinear form is nonsingular for n>=2: if it is zero for all Z then Y=tr(Y)I_n, so (n-1)tr(Y)=0 and Y=0. Thus det_n also has a full-rank N by N Hessian at a suitable point and satisfies the same MC >=N/2 calibration.

At J_n, Hess det_n has rank 4 for n=3 and is zero for n>=4 (all complementary (n-2)-minors vanish on a rank-one matrix). At n=2 its Hessian is constant and full rank 4. Comparing only a chosen point would therefore misleadingly exaggerate permanent/determinant differences. The GL-generated Hessian covariant treats all points and does not separate their polynomial-versus-exponential circuit behavior.

### 2.4 An explicit Schur module and positive operator

The polynomial map p -> det Hess p(x) has degree N in coefficients and output degree e=N(d-2) in x. Under p_g(x)=p(g^T x):

    det Hess p_g(x)=det(g)^2 det Hess p(g^T x).

Its polarization is an equivariant linear map

    Hcal: Sym^N(Sym^d V) -> (det V)^2 tensor Sym^{N(d-2)} V.

The target is irreducible of highest weight

    lambda=(N(d-2)+2,2,...,2), with N parts.                   (H5)

It is nonzero: for p=sum_i x_i^d, the Hessian determinant is a nonzero scalar times product_i x_i^{d-2}. Thus Hcal is surjective and Hcal^dagger selects one definite copy of this representation in H_N (dual labels change if all polynomial representations are dualized).

With the Fischer inner product and the unitary determinant-line metric, define

    O_H=Hcal^dagger Hcal >=0.

Then O_H commutes with U(N),

    <q^N,O_H q^N>= ||det Hess q||_F^2,

and this is zero for every q of multiplicative complexity m<N/2 but positive on per_n. Thus a concrete FRO certificate and a concrete multiplicity direction already close the known Hessian lower-bound theorem. Recasting it does not improve its strength. Once 2m>=N, this rank constraint is vacuous; a genuinely higher-capacity invariant is needed.

### 2.5 Correct local Wick/Hermite interpretation

At a fixed expansion point a, first take the quadratic Taylor jet

    q_{p,a}(y)=1/2 y^T Hess p(a) y.

Its Wick image in the second real Gaussian chaos is

    :q_{p,a}:(y)=1/2 sum_ij H_ij(a)[y_i y_j-delta_ij].

The Bargmann image is

    J q_{p,a}=1/2 sum_ij H_ij(a) a_i^dagger a_j^dagger |0>,
    ||Jq_{p,a}||^2=1/2 ||Hess p(a)||_HS^2.

Takagi rank of this two-boson amplitude matrix is exactly Hessian rank. This realizes a precise function–representation–operator dictionary at local jet order 2. The quadratic Hermite projection of the FULL p(a+Y) is generally different because higher Taylor orders contract down into second chaos; e.g. x^4 at a=0 has zero Hessian but nonzero second Hermite component. No varying-point/global-Hermite identity is inferred.

## 3. Permanent and determinant: all particle-RDM spectra coincide

Let p_+=per_n, p_-=det_n. Under Fischer/Bargmann their squared norm is n! and normalized bosonic vectors are psi_+=Jp_+/sqrt(n!), psi_-=Jp_-/sqrt(n!). Let rho_k be the trace-one k-particle RDM, k=0,...,n.

Choose the ordinary Fischer-normalized catalecticant C_k: k derivative variables -> degree n-k polynomials. A nonzero k-th derivative is indexed by a partial matching from a k-row subset I to a k-column subset J. There are k! choices of bijection for fixed I,J. All corresponding columns are identical up to sign and equal the complementary permanent or determinant. That cofactor has squared Fischer norm (n-k)!.

The row/column supports of cofactors for different pairs (I,J) are disjoint, because the surviving row and column sets differ. Therefore the nonzero singular values of C_k are exactly

    sigma^2=k!(n-k)!, multiplicity R_k=binom(n,k)^2.           (R1)

This holds with signs for determinant as well as without signs for permanent. The normalized k-particle Schmidt singular values divide C_k by sqrt(n! binom(n,k)). Consequently

    spec_nonzero rho_k = {1/R_k, repeated R_k times},
    Tr rho_k^2 =1/binom(n,k)^2.                              (R2)

The RDM matrices themselves need not be identical and there is no assertion of global unitary equivalence of the states. Only their spectra coincide at every particle number.

## 4. No-go for every two-color invariant observable

**Two-copy theorem.** If B is any U(n^2)-invariant linear operator on Sym^2(Sym^n C^{n^2}), then

    <psi_+^tensor2,B psi_+^tensor2>
       =<psi_-^tensor2,B psi_-^tensor2>.                      (T1)

No bound on the differential/F-word order of B is required.

**Proof.** Embed W tensor W into V^tensor(2n) using particle symmetrizers within each block. Extend B by zero to the orthogonal complement (also project to the symmetric two-copy subspace if needed). The extension still commutes with U(N)^tensor(2n). Schur–Weyl duality says it is a linear combination of particle permutations (for N<2n there may be linear dependencies, but spanning remains true).

In a matrix element on psi tensor psi, any permutation is unchanged by multiplying on the left or right by permutations internal to the two n-particle blocks. Its double coset is determined by a 2 by 2 contingency matrix with row/column sums n, hence by k particles transferred each way. The representative swaps k particles between blocks, so its expectation is Tr rho_k^2. Equality (R2) proves (T1). QED.

**Pair-local extension for arbitrary color number D.** Let O on W^tensor D be a linear sum of terms each supported on at most two colors and invariant under the same U(N) acting on its supported colors. Then product-state factorization and (T1) give

    <psi_+^tensor D,O psi_+^tensor D>
      =<psi_-^tensor D,O psi_-^tensor D>.                    (T2)

It remains valid after restricting to Sym^D W or symmetrizing over S_D. If O>=0 and det_n is among the admitted easy circuits, an exact universal vanishing condition on easy circuits therefore forces zero permanent expectation too. A successful invariant PSD witness for a class containing determinant must contain genuine >=3-color information; this is necessary, not sufficient.

This theorem concerns a LINEAR sum of pair-supported invariant terms. Products of overlapping pair terms can have three-/four-color support and are not excluded. A square of a pair sum can also leave the pair-local class.

### 4.1 Exact diagnosis of the previous O_col

Let F_ab=sum_i a_ia^dagger a_ib and let each of the two colors contain a normalized d-photon state psi. Normal ordering gives

    <F_ab^2 F_ba^2>
      =d^2(d-1)^2 Tr rho_2^2
        +4d^2(d-1)Tr rho_1^2+2d(d-1).                       (T3)

The no-contraction term has two-particle purity; the four single contractions give 4(d-1)d^2 Tr rho_1^2; the two double contractions give 2d(d-1). For d=n and psi=per_n or det_n, n>=2,

    <F_ab^2 F_ba^2>=2n(n+1),
    <sum_{a!=b}F_ab^2 F_ba^2>=2D(D-1)n(n+1).                 (T4)

This is identical and strictly positive for both targets. The operator is positive because each term is (F_ba^2)^dagger F_ba^2. Its ability to split multiplicity copies in the earlier N=2,d=D=4 example does not imply any permanent-versus-easy-circuit separating power.

## 5. Three-color information can distinguish, but zero expectation is not a kernel

This is a concrete calibration beyond the pair-local no-go.

For n=d=D, arrange n^2 particle slots in an n by n grid. Let P_trans swap slot (a,b) with (b,a). Compress this Hermitian involutive particle permutation to Sym^n(Sym^n C^{n^2}). It is a U(n^2)-invariant Hermitian operator (the compression need not be an involution).

For a normalized symmetric n-particle tensor T, define

    I(T)=sum_{i_ab} product_a T_{i_a1,...,i_an}
                        product_b conjugate(T_{i_1b,...,i_nb}).

This is its n-color transpose-grid contraction. For normalized permanent/determinant tensors, a nonzero component corresponds to a perfect matching among modes (row,column), with value +1/n! or sign(matching)/n!. Every contributing mode array i_ab=(r_ab,c_ab) is therefore a pair of Latin squares R=(r_ab), C=(c_ab).

Let L_n be the number of Latin squares of order n and

    epsilon(L) = product of signs of ALL row permutations
                 times product of signs of ALL column permutations,
    A_n=sum_{Latin L} epsilon(L).

Then exact counting gives

    I(psi_per)=L_n^2/(n!)^{2n},
    I(psi_det)=A_n^2/(n!)^{2n}.                              (L1)

For odd n>=3, swapping two rows reorders the row-sign factors and flips the sign of each of the n column permutations. Thus epsilon is multiplied by (-1)^n=-1, so A_n=0. The permanent value is positive since Latin squares exist. This connects the >=3-color invariant data naturally to Latin-square parity/Alon–Tarsi type structure, without claiming this particular construction is new.

At n=3, L_3=12 and A_3=0, so

    I(per_3)=1/324, I(det_3)=0.                              (L2)

An explicit balanced oscillator form for n=3 is

    A = : product_{a!=b in {1,2,3}} F_ab :,

where ALL creators are placed before ALL annihilators, with no contraction terms. It transfers one photon along every directed edge of the three-color complete graph. It preserves degree three per color, commutes with GL_9 and color permutations, and is Hermitian. Each color has two annihilations, leaving one spectator, hence

    <A>=(3*2)^3 I=216 I.

Therefore

    <per_3^tensor3,A per_3^tensor3>=2/3,
    <det_3^tensor3,A det_3^tensor3>=0.                       (L3)

BUT A is not positive and it does not annihilate determinant. Exact integer action in the monomial basis with Fischer factorial metric gives

    ||A per_3^tensor3||^2=2984,
    ||A det_3^tensor3||^2=2976.                              (L4)

Thus replacing A by A^dagger A does not produce a vanishing small-circuit witness. Even more directly, the normalized one-monomial state q=x_1 x_2 x_3 has multiplicative complexity 2 and <q^tensor3,A q^tensor3>=12, by the 12 Latin squares of order 3. Thus A does not define a universal small-circuit relation even at a tiny budget. This example simultaneously demonstrates useful new three-color information and the essential zero-expectation/zero-kernel distinction.

Reproducible exact code: ../code/audit_three_color.py. It enumerates 216 input monomials, then all legal ordered annihilation choices; no floating point is used. Output is 8418 nonzero output monomials for permanent and 8406 for determinant; expectations and squared norms are exact Fractions. An independent Latin-square enumeration gives L_3=12 and A_3=0.

## 6. Global audit conditions for the proposed research program

### 6.1 Exact Gaussianization does not itself impose a useful constraint

For a polynomial parameterization Psi_T(theta) of a fixed topology, F(theta)=Psi_T(theta)^D has a finite exact Hermite expansion sum_alpha h_alpha(theta)v_alpha. A full-support Gaussian measure gives

    Sigma_T=sum_alpha |v_alpha><v_alpha|,
    ker Sigma_T={v: <v,v_alpha>=0 for every alpha}.

This is exactly the degree-D part of the vanishing ideal of that topology. Replacing it by Gaussian language preserves the problem; it does not by itself make the kernel computable or prove it nonzero in a useful target direction.

Parameter degree can grow exponentially with unrestricted formal circuit degree. If a polynomial parameter-degree bound is used, explicitly normalize constant-only subcircuits and justify degree-bounded homogeneous normal form (including its size overhead). Finite exact expansion always exists for a fixed polynomial DAG; efficient truncation need not.

### 6.2 One topology is insufficient

For the union of all allowed size-s topologies and a positive mixture of full-support parameter measures,

    ker Sigma_{s,D}=intersection_{T:|T|<=s} ker Sigma_{T,D}.

A relation for a reused square may disappear when another topology is added. The example (ax+by)^2 has discriminant zero, whereas (ax+by)(cx+dy) has discriminant (ad-bc)^2. No independence assumption about branches may be introduced without changing the model. Reusing theta requires exact Hermite product contractions.

### 6.3 Kernels need exact identities

Trace-norm/operator-norm approximations do not preserve zero eigenvalues: diag(0,1) and diag(epsilon,1) are epsilon apart but have different kernels. Changing full-support parameter measures preserves the kernel but not the nonzero spectrum. A spectral gap or lower bound on the smallest nonzero eigenvalue must be proved before quantitative numerical approximation can certify an exact kernel.

### 6.4 Model and asymptotic coverage

- GL stability is exact for multiplicative complexity with free affine operations, and for the stated linear-form input convention. Standard total gate count has a cost conversion.
- Arbitrary complex constants/cancellation prevent monotone support or positivity arguments unless a new reduction justifies them.
- Polynomial equations vanish also on Zariski closure. Exact kernel separation therefore gives a border-complexity lower bound, which is stronger than the exact lower bound needed to refute VP.
- Determinant is complete for VBP=VP_ws, not known complete for all VP. Permanent-versus-determinant alone does not establish VP!=VNP.
- For each fixed k, excluding size n^k for infinitely many n suffices to refute polynomial-size circuit families, provided arbitrary constants and the full general circuit model are covered. Constants in size bounds can be absorbed by increasing k.
- Under standard depth-four reduction, a general VP family yields homogeneous depth-four size n^{O(sqrt n)} for permanent degree n. A lower bound merely n^{c sqrt n} with one fixed c does not exclude all constants; n^{omega(sqrt n)} is sufficient in the appropriate reduced model.

## 7. Primary-source positioning and barriers

The following sources were checked directly. Claims below are deliberately limited to what they support.

1. Jizhou Guo, **An n^2 log log n Lower Bound for Permanent Circuits with Valid Division**, arXiv:2609.29568v2 (08 Oct 2026), https://arxiv.org/html/2609.29568v2 . Remark 6.5 explicitly gives rank<=2L through arbitrary multiplication/division gates and the all-ones permanent Hessian formula. Thus Section 2's lower bound is definitely an existing baseline. Its other stronger asymptotic claims depend on inputs carefully distinguished in the paper; this audit does not independently validate them. Web refs: turn211view0, turn212view1, turn212view2.

2. T. Mignon and N. Ressayre, **A quadratic bound for the determinant and permanent problem**, IMRN 2004(79), 4241–4253. This is the classical Hessian/determinantal-complexity lineage; see direct journal citation in source 1 and primary related arXiv:1504.00151, **Bi-polynomial rank and determinantal complexity**. Distinguish determinant-size lower bounds from arbitrary circuit-size lower bounds. Web ref: turn212view0.

3. Klim Efremenko, Ankit Garg, Rafael Oliveira, Avi Wigderson, **Barriers for Rank Methods in Arithmetic Complexity**, arXiv:1710.09502, https://arxiv.org/abs/1710.09502 . Unconditional barriers concern rank/flattening methods for tensor/Waring rank in specified models and parameter regimes. They do not assert all operator witnesses are impossible. Recasting a flattening as an oscillator operator does not evade a barrier applying to the same map. Web refs: turn211view2, turn212view3.

4. Peter Bürgisser, Christian Ikenmeyer, Greta Panova, **No occurrence obstructions in geometric complexity theory**, arXiv:1604.06431v3, https://arxiv.org/abs/1604.06431 . The no-go concerns occurrence obstructions for determinant and padded permanent orbit closures in the stated asymptotic regime. It explicitly leaves multiplicity obstructions open. It does not prohibit Hessian modules for a very small universal circuit class, nor every new circuit variety. Web refs: turn211view3, turn212view4.

5. Michael Forbes, Amir Shpilka, Ben Lee Volk, **Succinct Hitting Sets and Barriers to Proving Algebraic Circuits Lower Bounds**, arXiv:1701.05328v2, https://arxiv.org/abs/1701.05328 . Natural-proof barrier equivalences depend on succinct hitting-set assumptions/complexity classes. They are not an unconditional impossibility theorem against general arithmetic lower bounds. Need audit both certificate degree and circuit complexity as a function of the ambient coefficient dimension. Web refs: turn211view4, turn212view5.

6. Ignacio Garcia-Marco, Pascal Koiran, Timothee Pecatte, Stephan Thomasse, **On the complexity of partial derivatives**, arXiv:1607.05494, https://arxiv.org/abs/1607.05494 . Its abstract reports #P-hardness of computing the full partial-derivative span dimension from sparse input and a trace-method lower bound; no efficient generic invariant computation can be assumed merely from a Gram representation. Web ref: turn209academia20.

7. P. Bürgisser and C. Ikenmeyer, **Fundamental invariants of orbit closures**, Journal of Algebra 477 (2017), https://doi.org/10.1016/j.jalgebra.2016.12.035 . Primary abstract discusses determinant/permanent and invariant evaluations tied to Alon–Tarsi-like combinatorics. This is relevant conceptual context for Section 5; the exact formulas in Section 5 are independently derived, not attributed as a new theorem or quoted from that paper. Web ref: turn217search1.

## 8. Recommended next mathematical target after this audit

A valid next theorem must beat two obstructions at once:

1. D must scale beyond the sum-of-D-powers saturation threshold for the targeted budget.
2. The invariant must use genuinely >=3-color information if the admitted class includes determinant.

The exact all-topology Hessian certificate closes one nontrivial known benchmark and exposes the desired pattern: a gate-local identity -> a global covariant -> a definite multiplicity copy -> a PSD witness -> explicit permanent nonvanishing. The unknown step is a higher-order replacement whose obstruction capacity grows beyond the trivial ambient Hessian rank N, while surviving shared subcircuits and cancellation. The three-color example recovers missing information but supplies no universal circuit upper bound. These two ingredients must not be conflated.
