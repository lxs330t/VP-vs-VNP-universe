# Scale-dependent constraints and a bounded-color locality obstruction

Author task: scalable all-circuit constraint. Status: exact proofs below; no new VP/VNP separation. Novelty of the elementary consequences is not asserted. The strongest new-to-this-project conclusion is Theorem 2, a necessary lower bound on color locality that remains valid even when the total number of copies is arbitrarily large.

## 1. Model and notation

Work over C in characteristic zero. Let V be N-dimensional, W=Sym^d V for d>=2, and H_D=Sym^D W. Charge nonscalar multiplication gates; affine linear combinations of available quantities are free. Let C_m^[d] denote degree-d homogeneous components of arbitrary division-free circuits of multiplicative complexity <=m. This is the projected all-topology model, and includes every homogeneous output of actual MC<=m.

Let a(d) be the length of any chosen addition chain computing a d-th power. We may take the optimal addition-chain length ell(d), or the explicit binary value floor(log_2 d)+popcount(d)-1. Thus every sum of r d-th powers of linear forms is in C_m^[d] once m>=r a(d). Arbitrary complex amplitudes are absorbed in the linear forms by taking d-th roots.

An operator B on H_D has *color locality at most r* if it is the compression to H_D of a finite sum of operators supported on <=r of the D tensor factors W. No restriction is placed on the dimension, coefficients, or operators acting inside each supported factor. This locality concerns copies/colors of W, not the N physical variables.

## 2. Polarization lemma (standard)

Let X={ell^d:ell in V}, a cone spanning W. Let Sec_r(X) be sums of <=r elements of X. No nonzero homogeneous polynomial of degree <=r on W vanishes on Sec_r(X).

Proof for degree k<=r: polarize Phi into a symmetric k-linear form C. For arbitrary x_1,...,x_k in X, the coefficient of t_1...t_k in Phi(sum_i t_i x_i) is k! C(x_1,...,x_k), hence zero. Since X spans W, C=0. This argument includes zero padding and all complex amplitudes. It is the standard low-degree secant ideal obstruction, not a new theorem.

Primary source confirming the general secant fact: Claudiu Raicu, Secant varieties of Segre-Veronese varieties, Algebra & Number Theory 6 (2012), pp.1817ff, introduction, https://msp.org/ant/2012/6-8/ant-v6-n8-p06-p.pdf. The argument above is self-contained and applies directly to the Veronese cone used here.

## 3. Theorem 2: arbitrarily many copies do not rescue bounded color locality

**Theorem.** Let 1<=r<=D. If B in End(H_D) has color locality <=r, and

    B q^tensor D=0 for all q in C_m^[d],

then B=0 whenever m>=r a(d).

Thus a nonzero exact annihilator at budget m must have color locality

    r > m/a(d).

Taking a(d)=ell(d) gives the strongest stated version. The statement does not assume B is Hermitian, positive, group invariant, or diagonalizable. It holds for every N,d,m,D in the stated range.

**Proof.** It is convenient to use the algebraic dual W*, so no complex conjugations enter. For z in W*, q in W, set L(z,q)=z(q). For an operator supported on k<=r colors,

    <z^tensor D, B_S q^tensor D>
       = L(z,q)^(D-k) b_S(z,q),

where b_S is bihomogeneous of bidegree (k,k). Compression to the symmetric subspace does not change this coherent matrix element. Summing terms and factoring gives

    <z^tensor D, B q^tensor D>
       = L(z,q)^(D-r) b(z,q),

where b is bihomogeneous of bidegree (r,r).

Fix z!=0. Parameterize Sec_r(X) by q(t)=sum_{j=1}^r ell_j^d. The circuit-budget hypothesis makes the left hand side identically zero in all coefficients of the ell_j. Also L(z,q(t)) is not the zero polynomial: otherwise z annihilates all d-th powers and hence W. The parameter polynomial ring is an integral domain. Therefore b(z,q(t)) is identically zero. By the polarization lemma, the degree-r polynomial q -> b(z,q) is zero on all W. This holds for all nonzero z, so b=0. All coherent matrix elements vanish. Pure powers span H_D and its dual, hence B=0. QED.

### Corollary 2a: positive expectation witnesses

If O>=0 has color locality <=r and <q^D,Oq^D>=0 on all C_m^[d], then Oq^D=0 and Theorem 2 forces O=0 when m>=r a(d). The same claim does not follow from positivity of individual local summands alone unless the full O is indeed positive on H_D.

### Corollary 2b: balanced oscillator words

Use colored Bargmann variables z_i^(a), a=1,...,D, and exchanges

    F_ab=sum_i z_i^(a) partial/partial z_i^(b).

Restrict to column degree d in every color and then to S_D invariants. A word of length L can survive column-degree projection only if its directed color multigraph is balanced: every touched color has equal incoming and outgoing edge multiplicity. Every touched color then has at least one outgoing edge, so the number of touched colors is <=L. Thus a sum of projected balanced words of maximum length r is r-color-local. It cannot be a nonzero all-MC-m annihilator for m>=r ell(d), independently of the number D of colors.

Products of such words should be charged by the length after multiplication, or more sharply by actual color support. A global isotypic projector P_lambda is generally NOT bounded-color-local, even if presented as a compact spectral formula. A witness P_lambda B may evade this theorem precisely through its global projection; this global cost must remain explicit. The theorem makes no claim excluding such global witnesses.

### Consequence for the VP/VNP program

For per_n, d=n. To exclude MC budget m=n^k with raw bounded-word annihilators, both the number of copies D and actual color locality r must grow at least on the scale n^k/log n (up to the chosen addition-chain cost). Increasing D alone cannot repair bounded r. This is a necessary condition on this proof method, not evidence that sufficiently large r produces a separating witness.

## 4. Two universal structural relaxations and their ceilings

### 4.1 Essential variables / Cauchy occurrence

The centered recurrence

    h_i=(L_i+sum_{t<i}b_it h_t)(M_i+sum_{t<i}e_it h_t)

shows by induction that every h_i is in C[L_1,M_1,...,L_m,M_m]. Therefore its degree-d output belongs to Sym^d U for some U subset V of dimension <=2m. Consequently the first catalecticant has rank <=2m. For permanent all N=n^2 first partial derivatives are independent, so

    MC(per_n)>=ceil(n^2/2).

At the representation-source level this is the partition-length restriction length(lambda)<=2m from Cauchy duality for Sym^(dD)(V tensor C^(2m)). It becomes vacuous when 2m>=N. Any bound obtained solely from this source occurrence condition is therefore capped at the quadratic variable-count scale. It cannot settle VP/VNP.

### 4.2 Split-quadratic ideal relaxation

Let I_i=(L_1 M_1,...,L_i M_i). From the centered recurrence,

    h_i = L_i M_i + terms in (h_1,...,h_(i-1)),

so h_i belongs to I_i. Since I_m is homogeneous and generated in degree two, every output p_[d] has a decomposition

    p_[d]=sum_{i=1}^m L_i M_i q_i,
    q_i in Sym^(d-2) V.

This is a valid scale-dependent necessary condition for every projected MC<=m circuit, including reuse and cancellation. It loses the triangular compatibility among the q_i.

#### Stronger budget-degree version

In fact let a=ceil(log_2 d). For a nonzero output one necessarily has m>=a. Put j=m-a+1. In the homogeneous quotient ring C[V]/I_j, the first j gate outputs vanish. Only m-j remaining multiplication gates remain, and their input linear forms have degree one. Consequently the final quotient output has degree at most 2^(m-j)=2^(a-1)<d. Its degree-d component vanishes in this quotient. Therefore

    p_[d] belongs to (L_1M_1,...,L_jM_j),
    s_split2(p_[d])<=m-ceil(log_2 d)+1,

and hence the exact all-circuit lower-bound criterion is

    MC(p)>=s_split2(p)+ceil(log_2 d)-1.

This is an elementary quotient-degree argument, not a claimed new literature result. The quotient may have zero divisors; this does not affect the maximum-degree induction because it is a graded quotient. Arbitrary constants were already removed by the budget-preserving centering step. The statement covers degree-d homogeneous components, so it is not using unproved homogeneous-circuit overhead.

As a calibration, if the projective hypersurface p=0 is smooth, the simultaneous linear space {L_i=M_i=0 for every i} is contained in the affine critical locus of sum_i L_iM_i q_i. Smoothness makes that critical locus {0}, so s_split2(p)>=ceil(N/2). Thus

    MC(p)>=ceil(N/2)+ceil(log_2 d)-1.

For Fermat forms this is weaker asymptotically than the classical Strassen/Baur-Strassen Omega(N log d) lower bound; it should only be used as a transparent check of the new-to-this-project quotient-degree bookkeeping. It is not a complexity record.

For the permanent, expand the first two rows:

    per_n = sum_{j!=k} x_(1j) x_(2k) per_(n-2)(X excluding rows1,2,colsj,k).

Thus its split-quadratic strength is <=n(n-1). Any lower bound based only on this relaxation can never yield a superpolynomial bound for per_n. More generally Euler's identity gives for every homogeneous p

    p=[1/(d(d-1))] sum_(i,j) x_i x_j partial_i partial_j p,

so the relaxation has universal ceiling <=N(N+1)/2 after grouping symmetric pairs.

For each choice epsilon in {L,M}^m, p vanishes on the subspace cut out by the m selected linear forms. The full 2^m arrangement retains more geometry than a single vanishing subspace, but merely deducing membership in the split-quadratic ideal has the ceiling above.

## 5. Exact growing maximum-degree calibration

For any m>=1, the degree-2^m homogeneous components of all MC<=m outputs are exactly

    { c (L M)^(2^(m-1)) : L,M in V, c in C }.

Proof: before product i all degrees are <=2^(i-1). To reach degree 2^i, both operands must take their top-degree part from the unique preceding product that can have degree 2^(i-1), namely product i-1. Thus the top part is a scalar square of h_(i-1), inductively starting from h_1,[2]=LM. If the final degree-2^m component is nonzero, all maximal doublings must occur; if it is zero, choose c=0. Conversely compute LM and square m-1 times. This theorem retains arbitrary affine constants, which cannot affect the maximal-degree part, all topologies, and reuse.

For d=2^m>=4 and N>=2, Fermat p=x_1^d+x_2^d is squarefree over C, whereas every nonzero member above is a nontrivial power and has at most two projective linear factors on a binary slice. Hence MC(p)>=m+1. A binary factorization gives the weaker upper bound d-1; separately compute u=x_1^(d/2), v=x_2^(d/2), then (u+iv)(u-iv), for an upper bound 2m-1. This is a genuine growing all-circuit separation at the near-minimal-degree budget, not a route to superpolynomial lower bounds. It is included as an exact calibration of what the degree-side structure can and cannot deliver.

## 6. Recommendation to main thread

The most useful new conclusion is not a purported permanent lower bound but an explicit diagnostic: bounded balanced-word locality is exhausted by cheap sums of powers even when D is huge. A next candidate must either (i) provide a symbolic growing-support word family; (ii) exploit an explicitly global projection and control its multiplicity orientation; or (iii) retain joint triangular gate compatibility in a nonlocal contraction identity. Essential-variable, split-ideal and finite-jet degree relaxations each have polynomial ceilings. None can be silently substituted for the needed all-budget missing direction.

The exact coherent-symbol identity is verified in ../code/constraint_locality.py. This numerical-free script checks arbitrary integer coefficient operators of differential order <=r on Sym^D C^M by coefficient arithmetic and checks the polarization spanning statement in a small binary-quadratic example. The general proofs above do not depend on finite checks.

## 7. Further pass: full prefix ideal powers saturate at polynomial budget

The main thread and centered_joint prove the stronger universal condition

    p_[d] in I_s^r_s,
    r_s=max(0,ceil((d-2^(m-s))/(2^s-1))), 1<=s<=m.

This section analyzes the relaxation obtained by requiring existence of arbitrary split quadrics q_1,...,q_m satisfying all these memberships, without requiring that their output cofactors are generated by the same circuit.

### 7.1 Universal saturation for every polynomial

Put R=N(N+1)/2, a=ceil(log_2 d), m=R+a-1. Enumerate q_1,...,q_R as all monomials x_i x_j, i<=j; set q_i=0 later. Thus I_s=(x_1,...,x_N)^2 for s>=R.

For s<R, m-s>=a, so r_s=0. For s>=R, one has r_s<=floor(d/2). For s>=2 this follows from

    r_s<=ceil((d-1)/3)<=floor(d/2).

The only remaining case s=1 requires R=1 and N=1. Then m=a and r_1=max(0,d-2^(a-1))<=floor(d/2). Hence every homogeneous degree-d polynomial belongs to I_s^r_s for every prefix. The entire ideal-power flag is feasible for every polynomial at budget

    m= N(N+1)/2 + ceil(log_2 d)-1.

This is a method ceiling on the pure-membership relaxation, not an upper bound on actual circuit complexity.

An exact finite dimension check makes the gap concrete: N=d=8 gives R=36, a=3, m=38. Every degree-eight form in eight variables satisfies the full flag. But the centered universal coefficient image has dimension at most 2mN+m^2=2052, whereas dim Sym^8 C^8=binom(15,8)=6435. Therefore a Zariski-generic form passes all flag conditions but lies outside even the border-MC<=38 class. This is an existence separation between the relaxation and actual circuits, not an explicit permanent lower bound.

### 7.2 Sharper permanent flag

Let R=n(n-1), d=n, q_jk=x_(1j)x_(2k) for j!=k, and m=R+ceil(log_2 n)-1. Expansion along the first two rows gives per_n in I_R. For s<R, r_s=0. For s>=R, 2^s>=n, so r_s<=1; since I_s=I_R after zero padding, every membership holds. Thus the complete unweighted prefix-power flag already admits permanent at an O(n^2) budget.

One may make the gate degrees genuinely maximal without changing this flag: use h_1=q_1 and h_i=(L_i+h_(i-1))(M_i+h_(i-1)); then deg h_i=2^i while (h_1,...,h_i)=(q_1,...,q_i). Therefore substituting the individual *actual* prefix gate degrees into an otherwise ideal-membership-only analysis is not automatically enough to remove these false positives.

### 7.3 A broader ceiling for arbitrary weighted ideal membership conditions

There is a stronger structural statement that does not rely on the particular exponent formula r_s.

**Theorem (linear flag tests lose cofactor generation).** Fix split quadrics q_1,...,q_R and degree d>=2. At budget m=R+d-2, there is a single fixed full split-quadratic flag

    (q_1,...,q_R,0,...,0)

such that the linear span of actual degree-d circuit outputs possessing this flag is exactly I_R[d]. Consequently, any necessary condition determined solely by this flag that is a linear subspace of the output p must admit every element of I_R[d]. This includes arbitrary weighted-ideal memberships and arbitrary intersections of such memberships.

**Proof.** Compute h_i=q_i in the first R gates. If d>2, append d-2 vine products. The first is

    h_(R+1)=(sum_i alpha_i h_i)*ell,

and each remaining suffix product multiplies the preceding output by ell. Every suffix gate has zero pure linear-times-linear term q_i, because one operand has no direct linear part. Therefore the split-quadratic flag is independent of alpha and ell. Outputs include q_i ell^(d-2) for every i and linear form ell. Powers ell^(d-2) span Sym^(d-2)V, including the d=2 convention ell^0=1. Hence the output span is sum_i q_i Sym^(d-2)V=I_R[d]. Every actual output lies in I_R, proving equality. A linear condition valid for all those outputs is valid for their span. QED.

Taking the complete quadratic monomial basis gives universal saturation of every such linear flag test at m=N(N+1)/2+d-2. Taking permanent's two-row quadrics gives saturation at

    m=n(n-1)+n-2=n^2-2.

This statement applies to any weighted filtration generated by products of q_i with weights, because each fixed weighted-filtration membership is a linear condition on p. It does NOT assert that arbitrary nonlinear conditions on the shared cofactors, or arbitrary D-copy equations, saturate at this budget. Those can retain the missing joint information.

### 7.4 Even fixing every linear port and the degree bounds does not save linear tests

One can strengthen the previous construction by fixing L_i and M_i individually, rather than only their products. After h_1=q_1,...,h_R=q_R, append d-2 layers of N products

    h_(k,j)=x_j * sum_t alpha_(k,j,t) h_(k-1,t),

where stage zero consists of the R quadratic generators, subsequent stages have N outputs, and the final output is an arbitrary linear combination of the last layer. The linear ports of every appended gate are fixed as (0,x_j); all appended q_i are zero. Each stage-k output is homogeneous of degree k+2, or zero, so the same syntactic gate-degree bounds are fixed as well. By choosing a single path and one starting generator, actual outputs include every q_i x^beta with |beta|=d-2. Therefore their span is again I_R[d], now with fixed individual linear ports and degree bounds, at budget

    m=R+N(d-2).

For permanent this is O(n^3); for the full quadratic monomial basis it is O(N^2+Nd). Thus a method that retains only these fixed data and linear output restrictions still has a polynomial ceiling. A successful stronger condition must retain nonlinear joint restrictions on the generated cofactors or on several output copies.

### 7.5 Weighted degree/valuation formulation that remains valid

For nonnegative weights w_i define homogeneous weighted ideals

    F_w^t = ( product_i q_i^alpha_i : sum_i w_i alpha_i >= t ).

A safe dynamic programming lower bound on the weighted order of h_i,[e] follows from the exact centered expansion

    h_i=q_i + L_i sum_t e_it h_t + M_i sum_t b_it h_t
              + sum_(t,u) b_it e_iu h_t h_u.

Write nu_i(e) for the guaranteed weighted order and use infinity for nonexistent components. The recurrence takes the minimum of

    w_i                         if e=2;
    nu_t(e-1)                   for t<i;
    nu_t(a)+nu_u(e-a)            for t,u<i and 2<=a<=e-2.

Scalar coefficients can vanish, which raises actual orders and preserves this lower bound. Shared earlier h_t are not replaced by independent copies. The result is a valid weighted-ideal membership statement, potentially sharper in small examples, but Section 7.3 gives its polynomial ceiling when treated only as a linear condition on the output and generator flag. Exact cofactor compatibility, rather than further weights alone, is the next substantive missing structure.
