# Model, master theorem, and degree window

Status: exact elementary reductions and known normal-form facts. No new general circuit separation is claimed. The genuinely open step remains a certificate that vanishes on every permitted small circuit and is nonzero on the permanent.

Preferred cost convention for the final packet: Section 12 gives a simpler single-map model with charged nonscalar multiplications and free affine operations. Earlier sections' total-internal-gate counts remain correct under their explicitly stated convention; do not interchange those numerical budgets. The border/kernel arguments are unchanged.

## 1. Models and costs

Let V be the N-dimensional space of homogeneous linear forms and W=Sym^d V, over C, d>=1. Write M=dim W=binom(N+d-1,d). The group GL(V) acts by linear substitution; U(V) is used to choose the Fischer metric and perform compact twirling.

For a particularly clean exact Gaussian model define C_s^[d] as the degree-d homogeneous components of outputs of all one-output directed acyclic arithmetic circuits with at most s binary internal gates. An internal gate is addition or multiplication; its incoming edges and the output may carry arbitrary complex scalar weights. Leaves may be arbitrary affine linear forms in the N inputs. Reuse and cancellation are permitted. Only the number of internal arithmetic gates is charged; all topology choices are included. The free output scalar makes C_s^[d] a cone. This convention is polynomially equivalent to the usual variable/constant-leaf model, but its finite-size constants should not be confused with standard gate counts.

Two facts justify this convention.

1. GL(V) stability is exact at the same s: substitute into each affine input form. Projecting onto degree d commutes with linear substitution.
2. Every ordinary size-s circuit computing a homogeneous degree-d output belongs to C_s^[d]. Conversely, computing each affine leaf in the usual model and propagating the components of degrees 0,...,d gives an ordinary circuit of size O(s(N+d^2)+N) for every member of C_s^[d]. For a product gate use (uv)_[j]=sum_{i=0}^j u_[i]v_[j-i]. The total number of operations for degrees <=d is O(d^2). Thus polynomial-size C_s^[d] families are exactly VP when N,d are polynomially bounded.

An equally valid working model C_s^hom uses positive syntactic degrees at every gate, equal degrees at addition gates, degree sums at multiplication gates, homogeneous linear leaves and scalar weights. General homogeneous outputs admit such circuits after polynomial homogenization overhead. C_s^hom is useful for sharper parameter-degree estimates. Do not place a full Gaussian on arbitrary edge parameters of general circuits and then silently condition on the final output being homogeneous: those parameters can satisfy algebraic equations. Either use syntactically homogeneous topology or explicitly project the final output to degree d.

For each fixed topology T there is a polynomial coefficient map Psi_T(theta) into W, with theta the complex leaf/edge parameters. There are finitely many relevant topologies at each s. A mixture with positive weight on every topology and a full-support complex Gaussian on every parameter space gives an exact measure on the circuit outputs. This mixture is not asserted efficient to sample, enumerate, or integrate.

## 2. Exact kernel and multiplicity theorem

Put H_D=Sym^D W and

S_s,D = span{ q^tensor D : q in C_s^[d] }.

With the chosen mixture define

Sigma^0_s,D = E_theta |Psi(theta)^tensor D><Psi(theta)^tensor D|,

and let Sigma_s,D be its U(N) twirl. No state normalization is imposed.

For v in H_D, let Phi_v(q)=<v,q^tensor D>, where the Hermitian inner product is conjugate-linear in its first argument. Phi_v is a holomorphic coefficient polynomial of degree D. Positivity gives

<v,Sigma^0_s,D v> = E |Phi_v(Psi(theta))|^2.

This expectation vanishes iff the polynomial Phi_v o Psi_T vanishes identically for every T. Indeed, if a continuous nonzero polynomial has a nonzero value, it is nonzero on an open neighborhood, which has positive Gaussian measure. Therefore

ker Sigma^0_s,D = S_s,D^perp,
ran Sigma^0_s,D = S_s,D.

The full circuit class is GL(V)-stable, so S_s,D is invariant. Twirling leaves this range and kernel unchanged. Decompose

H_D = direct_sum_lambda V_lambda tensor M_lambda,D,
S_s,D = direct_sum_lambda V_lambda tensor R_lambda,s,D.

Schur's lemma gives

Sigma_s,D = direct_sum_lambda I_Vlambda tensor sigma_lambda,s,D,
ran sigma_lambda,s,D = R_lambda,s,D.

With these conventions,

sigma_lambda,s,D = (1/dim V_lambda) Tr_Vlambda( P_lambda Sigma^0_s,D P_lambda ).

For a fixed p in W the following conditions are equivalent:

(a) p is outside the Zariski closure of C_s^[d].
(b) There is D>=1 with p^tensor D not in S_s,D.
(c) There are D,lambda with P_lambda p^tensor D not in V_lambda tensor R_lambda,s,D.
(d) There are D,lambda and A>=0 on M_lambda,D such that Tr(A sigma_lambda,s,D)=0 and <P_lambda p^tensor D,(I tensor A)P_lambda p^tensor D> >0.

Proof of the remaining equivalence: the vanishing ideal of a cone is graded. If p is outside the closure, some polynomial equation is nonzero at p; at least one homogeneous component gives a homogeneous degree-D equation nonzero at p. Riesz identifies it with a vector in S_s,D^perp. Conversely every such equation vanishes on the closure. For (d), take A to be the orthogonal projector onto ker sigma in a block with nonzero target component. A positive trace zero against sigma implies its range annihilates ran sigma.

Thus the UNBOUNDED degree kernel hierarchy is complete for border membership. This is an exact reformulation, not an efficient solution or a new lower bound.

## 3. Relation to VP versus VNP

Let p_n=per_n, with N=n^2,d=n. If for every fixed integer k>=1 there are infinitely many n, some D=D(n,k), and a blockwise witness from Section 2 for s=n^k, then permanent is not in VP and VP!=VNP over C. The quantifier must defeat every fixed polynomial exponent. A bound for one fixed k, or a numerical example for finitely many n, is insufficient. A single explicit VNP family other than permanent also suffices if it has superpolynomial general-circuit complexity.

No polynomial upper bound on certificate degree, coefficient bit length, or certificate evaluation complexity is logically necessary for a mathematical lower-bound proof. Such bounds can be vital for a tractable research program and can invoke additional algebraic natural-proof barriers, but should not be silently made part of the theorem.

Because coefficient equations also vanish on the Zariski closure, the method excludes border complexity <=s. This is stronger than excluding exact complexity <=s. Exact VP!=VNP by itself does not imply that every separation has such a border witness at the same polynomial budget. State any resulting theorem with this distinction.

If one instead works in C_s^hom, an ordinary size-n^k circuit for per_n homogenizes to size O(n^(k+2)) before accounting for the fixed convention conversion. To obtain VP!=VNP it suffices to beat every polynomial homogeneous budget, because the exponent shift is immaterial once all k are covered. For a fine-grained finite-size bound the overhead must remain explicit.

The determinant is complete for weakly skew circuits / algebraic branching programs, not known complete for general VP. A permanent-versus-determinant orbit statement alone should not be labeled a full VP versus VNP separation.

## 4. Sharpened saturation obstruction via sums of powers

General lemma (standard secant-variety fact, elementary proof): if X is a cone spanning a finite-dimensional W and C contains sums of <=D points of X, then no nonzero homogeneous degree-D equation vanishes on C.

Proof. Polarize a putative equation Phi into a symmetric D-linear form B. For arbitrary x_1,...,x_D in X, the coefficient of t_1...t_D in Phi(sum_i t_i x_i) is D! B(x_1,...,x_D), hence zero. Since X spans W, multilinearity forces B=0.

Apply X={ell^d:ell in V}, which spans Sym^d V. Over C scalar coefficients can be absorbed into ell using d-th roots. Let ell(d) denote the shortest addition-chain length of d; an addition-chain circuit computes ell^d with ell(d) multiplications, genuinely reusing intermediate powers. The standard binary method gives ell(d)<=floor(log_2 d)+popcount(d)-1<=2 floor(log_2 d), with ell(1)=0. A sum of D such powers has

s_D = D ell(d)+(D-1) = D(ell(d)+1)-1

internal gates in the free-linear-form-input convention. Therefore

s >= D(ell(d)+1)-1  ==>  S_s,D = H_D,

and every nonzero ambient multiplicity block is full rank. Consequently any degree-D exact equation separating from C_s must satisfy

D(ell(d)+1)-1 > s,

or equivalently D > (s+1)/(ell(d)+1).

For d=2^a the exact sufficient saturation cost is D(a+1)-1. This improves the earlier D-sparse-monomial estimate O(Dd) to O(D log d) in this GL-stable convention. In the standard variable-leaf model, explicitly forming D dense linear inputs adds O(DN) gates, so the corresponding statement is O(D(N+log d)). The exact finite-size advantage depends on the declared cost convention; the polynomial-family interpretation does not.

For permanent d=n and free linear input size s=n^k, fixed D is eventually useless, and a useful coefficient degree must be at least on the order of n^k/log n. The bound constrains D (copies/colors), not directly the balanced-exchange word length r or the Hermite chaos order h. Those three parameters must remain distinct.

This obstruction is established standard geometry, not claimed novel: Landsberg-Manivel, On the projective geometry of rational homogeneous varieties, Comment. Math. Helv. 78 (2003), Lemma 2.2 states I_k(sigma_k X)=0 for linearly nondegenerate X in the setting used there. The direct polarization proof above applies to arbitrary spanning cones.

## 5. Exact finite calibration: binary quartics are already fully saturated at 3 gates

The root agent pointed out a stronger elementary statement than the initial eight-gate dominance check: over C every binary degree-d homogeneous polynomial factors into d homogeneous linear forms, with its scalar absorbed into one factor. Thus in the declared free-linear-input model,

C_[d-1]^[d] = Sym^d C^2 EXACTLY.

In particular C_3^[4]=Sym^4 C^2. Therefore all general binary-quartic circuit Gram kernels vanish at size >=3, for every certificate degree D. The same statement holds for syntactically homogeneous circuits. This uses arbitrary complex linear input forms, so it is an existence statement in the nonuniform algebraic model, without an assertion that computing those factors from input coefficients is free in an algorithmic bit model.

There is also an exact two-gate capacity classification:

C_2^[4] = {g^2 : g in Sym^2 C^2}.

Proof: to obtain a nonzero quartic component using at most two binary gates, the first gate must multiply two affine leaves, giving degree-two part ell_1 ell_2. The second gate must be multiplication, and both its operands must depend on that first gate: it is the only available source with degree >=2. Consequently its quartic component is c(ell_1 ell_2)^2. Absorb c into a square root over C. Conversely every binary quadratic factors into two linear forms, so computing g followed by squaring it uses two multiplications. This argument retains affine constant parts, arbitrary scalar edge weights, cancellations and actual reuse; the degree-four part is unaffected by those lower-degree details.

The initial eight-gate check below remains correct but is strictly weaker and should not be reported as the saturation threshold.

For N=2,d=4 consider

F(ell_1,ell_2,ell_3)=ell_1^4+ell_2^4+ell_3^4.

Each fourth power needs two squarings, and the three terms need two sums: 8 internal gates total. At (ell_1,ell_2,ell_3)=(x,y,x+y), first derivatives span

x^4, x^3 y, xy^3, y^4, x(x+y)^3.

These span all five binary quartic monomials because the last contains 3x^2 y^2 while the first four do not. More explicitly the five columns 4x^4,4x^3y,4xy^3,4y^4,4x(x+y)^3 form a 5x5 coefficient matrix of determinant +/-3072. The parameter map is dominant. Hence C_8^[4] is Zariski dense in Sym^4 C^2, and for EVERY D,

S_8,D=Sym^D(Sym^4 C^2),
ker Sigma_8,D=0.

The previously computed O_col eigenvalue splitting on Sym^4(Sym^4 C^2) is therefore a valid finite representation calibration, but cannot supply an exact general-circuit annihilator at size >=3 by the stronger factorization argument. This is not a defect of that calculation; it identifies what the finite example cannot establish.

## 6. Positive counterpart: exact kernels exist at polynomial degree for polynomial circuit budgets

Suppose C_s is contained in the image of a polynomial coefficient map Gamma:C^r -> W of total parameter degree <=L. For F_D(theta)=Gamma(theta)^tensor D, the number of possible parameter monomials is at most binom(r+LD,r). Thus

dim S_s,D <= binom(r+LD,r).

Consequently, if

binom(M+D-1,D) > binom(r+LD,r),

there is a nonzero homogeneous degree-D equation on C_s. This does NOT say the equation is nonzero on permanent.

A convenient sufficient condition is D=r and M>e(L+1)r, because

binom(M+r-1,r) >= (M/r)^r,
binom(r+Lr,r) <= [e(L+1)]^r.

Raz's normal universal coefficient map provides a single polynomial parametrization covering every ordinary size-S homogeneous degree-d circuit, with r=O((S+N)^2 d^8) parameters and L=2d-1. See Raz 2010, Propositions 2.8, 3.2, 3.3; the map is stated there for multiple outputs, and a single output can be padded with zeros. The universal image can include circuits with a polynomially larger budget; this is safe for an upper-cover argument. For the exact projected model C_s^[d], first use S=O(s(N+d^2)+N) from Section 1. For syntactically homogeneous linear-input C_s^hom, S=O(sN+N) suffices before applying the normal form theorem.

For N=n^2,d=n,s=n^k, M=binom(n^2+n-1,n) grows exponentially in n while r,L are polynomial for fixed k. Thus for all sufficiently large n there exist nonzero degree-r equations on ALL those size-s circuits. After projecting with respect to the GL-stable exact class, at least one multiplicity block has a kernel. Generic polynomials are separated. The unresolved issue is whether per_n has nonzero overlap with any such missing direction.

This gives a useful degree window:

  no equations at D <= about s/log d;
  nonzero equations guaranteed at some D <= poly(s,N,d).

The obstacle is not mere existence of an exact Gram kernel. It is explicit target-sensitive control of that kernel as all circuit topologies, cancellations and reuse are included.

## 7. The Gaussian layer is exact coefficient linear algebra

For holomorphic complex gate parameters write

Gamma(theta)^tensor D=sum_alpha theta^alpha w_alpha.

A standard circular complex Gaussian satisfies E theta^alpha conjugate(theta^beta)=alpha! delta_alpha,beta. Hence

Sigma^0_D=sum_alpha alpha! |w_alpha><w_alpha|.

Equivalently, with normalized Bargmann monomials theta^alpha/sqrt(alpha!), this is a coefficient Gram decomposition. A real multivariate Hermite expansion gives a different exact basis for the same finite polynomial span. Full-support changes of Gaussian covariance affect positive weights but not the kernel. Shared gate parameters must retain their shared labels; replacing them by independent copies changes the coefficient map and may change its exact vanishing ideal.

For arbitrary projected circuits a generic safe parameter-degree bound is exponential in s. For positive-degree syntactically homogeneous circuits there is a direct polynomial bound O(ds): each parse tree has d linear leaves; the shared parameters may repeat but unrolling preserves their labels. With scalar labels on both addition and multiplication edges, a monomial parse tree has d leaf-coefficient factors, d-1 product gates contributing <=2(d-1) scalar labels, and <=ds selected addition-edge factors, plus an optional output scalar. Thus L<=ds+3d-1 is safe. If only addition edges are weighted and product edges carry 1, the sharper induction is L_v<=d_v(a_v+1), where a_v is maximum addition depth and d_v the x-degree, before an optional output scalar. Normalization to Raz's alternating form improves the parameter degree further to the exact value 2d-1, at polynomial circuit-size overhead. This is a useful existing normal-form result for controlling Hermite/Bargmann order; it does not by itself create a missing target direction.

## 8. Sources (primary)

- Ran Raz, Elusive Functions and Lower Bounds for Arithmetic Circuits, Theory of Computing 6 (2010), 135-177. Propositions 2.3 (homogeneous normal form, O(Sd^2) nodes), 2.8 (universal graph), 3.2 (parameter degree 2d-1), 3.3 (universal coefficient map). https://www.theoryofcomputing.org/articles/v006a007/v006a007.pdf
- J. M. Landsberg and L. Manivel, On the projective geometry of rational homogeneous varieties, Comment. Math. Helv. 78 (2003), 65-100, Lemma 2.2 (secant ideals have no equations in degree k for the k-th secant of a nondegenerate variety in their setting). https://ems.press/content/serial-article-files/42952
- Maxim van den Berg, Pranjal Dutta, Fulvio Gesmundo, Christian Ikenmeyer, Vladimir Lysikov, Algebraic metacomplexity and representation theory, arXiv:2411.03444v2. Theorem 1.1 gives explicit parameter-dependent isotypic / highest-weight projection overhead; this explains why representation conversion alone is not a stronger lower bound. https://arxiv.org/html/2411.03444v2
- Chatterjee, Kumar, Ramya, Saptharishi, Tengse, On the Existence of Algebraic Natural Proofs, ECCC TR20-063 / arXiv:2004.14147. Their efficient-equation results have coefficient restrictions and should not be conflated with the elementary nonconstructive dimension argument above. https://eccc.weizmann.ac.il/report/2020/063/

## 9. What a genuinely new next lemma must do

It must give an upper bound R_hat_lambda,s,D containing the multiplicity directions of every allowed small circuit, and exhibit a component of per_n^tensor D outside it. The upper bound must survive a union over all topologies; for fixed topology kernels intersect when topologies are added. A finite operator that distinguishes multiplicity copies is not enough. A local multiplication/addition rule is not enough unless it controls the union while retaining shared parameters and cancellation. A witness that does not distinguish permanent from determinant can still be useful as calibration but cannot at a superpolynomial budget prove a general permanent lower bound, because determinant has polynomial general-circuit complexity.

## 10. Independent end-to-end audit of the restricted binary-quartic witness

The representation agent subsequently constructed a concrete balanced-operator projector A on H_4=Sym^4(Sym^4 C^2). I independently audited it using coefficient Riesz vectors, rather than its claimed highest-weight basis or 2x2 operator matrices. The script is model_chain_quartic_audit.py in this directory.

Write p=sum_{j=0}^4 c_j x^(4-j)y^j and

J = c0*c2*c4/6 + c1*c2*c3/48 - c0*c3^2/16 - c1^2*c4/16 - c2^3/216.

For k=(k1,...,k4) sorted, the color-orbit-average basis e_k has

||e_k||_F^2 = product_i [(4-ki)!ki!] / orbit_size(k),
p^tensor4 = sum_k orbit_size(k) product_i c_ki e_k.

Therefore the Riesz vector of a coefficient monomial product_i c_ki has coefficient 1/product_i[(4-ki)!ki!] at e_k. This cancels the orbit-size factor correctly and is the central normalization check.

Let r_j be the Riesz vector of J*c_j. The five r_j have distinct weights and are exactly orthogonal. Their squared norms are

(7/71663616, 7/17915904, 7/11943936, 7/17915904, 7/71663616).

I constructed B=sum_j |r_j><r_j|/||r_j||^2 and compared every one of its 70 exact rational matrix columns with the balanced-oscillator projector A from repr_binary_quartic.py. All 70 columns agree. In particular the oscillator spectral-projector orientation is correct and A projects onto the Riesz copy of J times linear coefficient functions.

Since 1/(||r_j||^2*(4-j)!j!)=2985984/7 for every j,

<p^tensor4,A p^tensor4> = (2985984/7) |J(p)|^2 ||p||_F^2.

For p=ell_1^4+ell_2^4, its binomially normalized coefficients are a sum of two rank-one Hankel moments, so J=det Hankel_3=0 identically. This proves annihilation for the entire Waring-rank-at-most-two cone, including arbitrary complex amplitudes and cancellations, not merely tested parameter samples.

For q=(x^2-y^2)^2=x^4-2x^2y^2+y^4, J(q)=-8/27 and ||q||_F^2=64. Thus its normalized projector expectation is exactly 1/7. It is also per_4(diag(x+y,x+y,x-y,x-y)). More strongly, q is in C_2^[4]: compute (x-y)(x+y) and reuse it in one squaring gate. The witness is therefore positive on an actual two-gate polynomial. It cannot be a general size-two annihilator, even though its Waring-two kernel is valid. An arbitrary sum of two fourth powers has the natural five-gate implementation (two squarings for each power and one sum), showing concretely that this restricted-model resource can order examples differently from general circuit size.

This is a closed restricted-model Waring separation and an exact FRO realization of the classical catalecticant equation. It does not give a new general-circuit lower bound. Section 5's stronger binary factorization argument gives C_3^[4]=W exactly, so enlarging to all three-gate topologies eliminates the entire kernel in every degree.

## 11. Closed full two-multiplication witness and its exact three-multiplication target

The two-gate classification in Section 5 extends to multiplicative complexity <=2 with ARBITRARILY MANY free addition gates. Before the first multiplication, all quantities are affine linear. Let g be that first multiplication's output. Before the second multiplication every available quantity is alpha*g+ell with ell affine. The second multiplication's degree-four part is a scalar multiple of (g_[2])^2. After the second multiplication, additions only form linear combinations of those quantities. Thus the quartic homogeneous component remains a scalar quadratic square. Conversely, every binary quadratic factors, so every square is attainable with two multiplications. Reuse, arbitrary constants, arbitrary topology, affine inputs and cancellations are all included in this full classification.

Define the classical Hessian determinant and Jacobian covariant by

H(p)=p_xx*p_yy-p_xy^2,
T(p)=p_x*(H(p))_y-p_y*(H(p))_x.

If p=g^2 for a binary quadratic g, the matrix identity

Hess(g^2)=2 grad(g)grad(g)^T+2g Hess(g)

and the 2x2 adjugate formula give

H(p)=4[g^2 det Hess(g)+g grad(g)^T adj(Hess(g)) grad(g)].

Since grad(g)=Hess(g)*(x,y)^T and (x,y)Hess(g)(x,y)^T=2g, the bracket's second term is 2g^2 det Hess(g). Hence

H(p)=12 det(Hess(g)) p,
T(p)=0.

This proof does not require Hess(g) to be invertible; the adjugate identity is polynomial.

For p=x^4+y^4 one has H(p)=144x^2y^2 and

T(p)=1152(x^5y-xy^5) != 0.

Therefore x^4+y^4 has multiplicative complexity at least 3. Factoring it into four complex homogeneous linear factors gives an upper bound of 3 multiplications. Thus its EXACT free-addition multiplicative complexity is 3. This is an elementary finite calibration, not a new asymptotic lower bound.

T is cubic in the quartic's coefficients and has variable order 6. Its GL2 covariant type is det^3 tensor Sym^6, corresponding to lambda=(9,3). The plethysm decomposition is

Sym^3(Sym^4 C^2) = S_(12,0) + S_(10,2) + S_(9,3) + S_(8,4) + S_(6,6),

with dimensions 13+9+7+5+1=35 and no multiplicities. The quadratic-square parameter source is Sym^6(Sym^2 C^2), whose image omits the (9,3) block. Thus the orthogonal isotypic projector P_(9,3) annihilates all quartics of multiplicative complexity <=2.

I independently implemented this projector on all 35 color-orbit-average basis vectors using exact rational arithmetic in model_cost2_audit.py. With C2=sum_ij E_ij E_ji, its eigenvalues are 156,112,96,84,72, so

P_(9,3)=product_{c in {156,112,84,72}}(C2-cI)/(96-c).

The audit checks all matrix columns for idempotence and Fischer self-adjointness, obtains trace/rank 7, and symbolically substitutes the full three-parameter family (a x^2+bxy+c y^2)^2. Every output coefficient is exactly zero. For the target x^4+y^4 it obtains

||p^tensor3||_F^2=110592,
<p^tensor3,P_(9,3)p^tensor3>=110592/5,

so the normalized expectation is EXACTLY 1/5. This gives a closed general-multiplication-budget witness at the tiny budget m=2, in contrast to the Waring-two witness of Section 10, which is not a general size-two annihilator. The C3=W saturation means this binary-quartic example has no remaining higher-budget content in the main model.

## 12. Preferred exact single-map model: nonscalar multiplicative complexity

The root agent proposed the following simplification, independently audited here. Charge only nonscalar multiplications, with all affine linear combinations of previously available quantities free. Work division-free over C. A circuit with at most m charged products can be written in the straight-line form

g_i=(a_i0+sum_{j=1}^N a_ij x_j+sum_{t<i} b_it g_t)
    *(c_i0+sum_{j=1}^N c_ij x_j+sum_{t<i} d_it g_t),  1<=i<=m,

p=e0+sum_{j=1}^N e_j x_j+sum_{i=1}^m h_i g_i.

Take Psi_m,N,d(theta) to be the degree-d homogeneous component of this output. All scalar coefficients displayed are independent complex parameters in the universal map. For any particular circuit, parameter choices can make products redundant or scalar; this only lowers its multiplicative complexity.

Exact coverage proof: topologically order the charged multiplication gates. Before the first one, all quantities are affine in the original variables. Before gate i, additions and scalar multiplications produce precisely affine combinations of 1,x_1,...,x_N,g_1,...,g_(i-1). Each gate's two operands therefore have the displayed form. The final output is another such affine combination. Conversely every parameter specialization of the displayed program is a circuit with at most m nonscalar products. Fewer than m products are accommodated by padding and setting unused output coefficients to zero. This captures every topology and every instance of reuse or cancellation with ONE polynomial coefficient map. No topology mixture is necessary.

There are 2(N+i) scalar parameters at gate i and N+m+1 output parameters. Thus

r=sum_{i=1}^m 2(N+i)+(N+m+1)=(2m+1)N+(m+1)^2.

Let L_i be an upper bound on the parameter degree of coefficients of g_i. With L_0=0, one has L_i<=2+2L_(i-1), hence

L_i<=2^(i+1)-2,
deg_theta Psi_m,N,d<=2^(m+1)-1.

The last bound remains valid after the homogeneous projection. The exponential degree is a safe bound for this exact direct parameterization, not a claim of optimality. Constants flowing through repeated squaring explain why an x-degree cutoff does not by itself guarantee a polynomial parameter-degree bound.

Forming the 2m+1 affine combinations explicitly in ordinary binary gates costs O((m+1)(N+m)) operations for the full output BEFORE its degree-d projection, while the reverse inequality (multiplicative complexity <= total ordinary gate count) is immediate. Computing the degree-d component of an arbitrary such output by the standard homogeneous-component construction adds a safe O(d^2) factor. Thus with polynomial N,d, polynomial nonscalar multiplicative complexity, and also polynomial projected multiplicative complexity, give exactly VP. Finite numerical costs must nevertheless be labeled as multiplicative costs, not total gate counts, and the projection overhead cannot be omitted in a fine-grained model conversion. Every genuinely homogeneous degree-d output of multiplicative complexity <=m is included in the projected class at the same m, so a witness annihilating the projected class remains a valid lower-bound witness for those original circuits.

Choose independent standard circular complex Gaussians for ALL r parameters. Under U(N) substitution, the N-vector of x coefficients in each factor and in the output rotates by a unitary matrix; the constants and the coefficients of previous g_t remain unchanged. This is a unitary linear transformation of the full parameter space, and the coefficient map is equivariant under it. Consequently the pushforward output distribution is already U(N)-invariant. The resulting Sigma_m,D commutes with U(N) without an additional Haar twirl. Full Gaussian support gives the exact same kernel theorem of Section 2.

In this free-affine cost convention, sums of D powers ell_i^d use at most D*ell(d) multiplications, so the sharper saturation condition is

m>=D*ell(d)  ==>  S_m,D=H_D.

For d>=2, a nonzero degree-D certificate therefore requires D>m/ell(d). For d=1 all linear forms are free and the entire space is attained already at m=0.

The binary-quartic conclusions in Section 11 are statements in exactly this preferred multiplicative model: at m=2 the class is all quadratic squares, at m=3 it is the whole space, and MC(x^4+y^4)=3.

Important technical distinction: the polynomial-degree equation-existence argument of Section 6 should use Raz's low-degree homogeneous universal COVER, after polynomial conversion overhead, rather than substituting the exponential L of this direct exact map. The direct map is the cleanest exact circuit semantics; the low-degree normal-form cover is a separate useful tool for obtaining polynomial certificate-degree existence bounds. This normal form and its elementary audit are not claimed new classical circuit results.
