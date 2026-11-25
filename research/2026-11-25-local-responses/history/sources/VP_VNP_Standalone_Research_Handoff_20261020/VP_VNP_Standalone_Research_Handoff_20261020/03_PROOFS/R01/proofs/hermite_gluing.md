# Exact Gaussian gluing for arithmetic DAGs

Internal research note, 2026-10-16. Owner: hermite_gluing.

## Status and scope

This note proves exact encoding and gluing statements. It also gives a closed Gaussian Gram operator for the Waring/secant benchmark, including genuine repeated-power reuse. It does **not** prove a new lower bound against general arithmetic circuits, nor a permanent-separating multiplicity identity for all small topologies. The principal new organizational point is a coefficient intertwiner between two color constructions: linear-input-gate colors on its source and certificate-copy colors on its target.

The Gaussian change of coordinates preserves the exact algebraic certificate space. Any gain must come from a new structural restriction on the intertwiner, rather than the basis change alone.

## 1. Model, inner products, and parameterization

Work over the complex numbers. Let V=C^N and let W_e=Sym^e(V) be homogeneous degree-e polynomials equipped with the Fischer inner product

    <x^alpha,x^beta> = alpha! delta(alpha,beta).

Thus x^alpha/sqrt(alpha!) is orthonormal. The symmetric tensor convention on Sym^e(V) is unitarily identified with this polynomial convention by v^tensor e <-> (v.x)^e/sqrt(e!). This harmless degree-dependent normalization must be included when comparing tensor multiplication with polynomial multiplication.

A positive-degree homogeneous weighted arithmetic DAG T has:

* b input gates l_j(x)=sum_i u_{ij}x_i of degree 1;
* multiplication gates p_v=p_a p_b, with d_v=d_a+d_b;
* weighted sum gates p_v=t_{va}p_a+t_{vb}p_b, with d_v=d_a=d_b;
* optionally unary scaling gates p_v=t_v p_a, with d_v=d_a.

All u_{ij} and t_e are independent formal complex parameters. A repeated child vertex is the same polynomial with the same parameters. No resampling is permitted. Write u=(u_1,...,u_b), where each u_j belongs to V, and t in C^a for all scalar-weight coordinates. The output q_T(u,t) has degree d in x. Multiplication by a scalar can be represented by a unary scaling gate. This is the model to which standard homogeneous normal forms must be reduced; claims about general VP require the usual polynomial-overhead model conversion separately.

For certificate degree D define

    H_D=Sym^D(W_d),
    F_T,D(u,t)=q_T(u,t)^tensor D in H_D.

Pure powers are regarded as vectors in symmetric tensor spaces, with their inherited tensor inner products.

The fixed-topology certificate span is

    S_T,D = span_C {F_T,D(u,t):(u,t) in C^(Nb+a)}.

## 2. Exact Gaussian coefficient theorem

### Theorem 1: a natural holomorphic Gaussian version

Give every complex parameter the standard circular Gaussian law, with density pi^(-1) exp(-|z|^2) and E|z|^2=1. If

    F(z)=sum_alpha A_alpha z^alpha

is any finite vector-valued holomorphic polynomial, define v_alpha=sqrt(alpha!) A_alpha. Then

    F(z)=sum_alpha v_alpha h_alpha(z),
    h_alpha(z)=z^alpha/sqrt(alpha!),
    E[conj(h_alpha)h_beta]=delta(alpha,beta),

and consequently

    Sigma_F=E |F(z)><F(z)| = sum_alpha |v_alpha><v_alpha|.       (2.1)

Moreover

    ran Sigma_F=span_alpha v_alpha=span_z F(z),                 (2.2)

and for any w,

    w in ker Sigma_F
      iff <w,F(z)>=0 for every complex parameter value z.    (2.3)

Proof. Orthogonality follows coordinatewise from the polar-coordinate integral E[conj(z)^m z^n]=n! delta(m,n). Equation (2.1) is a finite sum, with no convergence issue. Its kernel is the common orthogonal complement of the v_alpha. A polynomial is zero for all z exactly when all coefficients vanish, proving (2.2)-(2.3).

This is the parameter-side Bargmann realization. Gate maps are holomorphic, so a real Hermite representation is not compulsory. The holomorphic basis eliminates unnecessary lowering terms while keeping all shared-parameter dependence.

### Real Hermite alternative

For independent standard real Gaussian coordinates theta, let

    h_alpha(theta)=He_alpha(theta)/sqrt(alpha!).

Expand F=sum_alpha v_alpha h_alpha. The same equations (2.1)-(2.3) hold, with complex polynomial identities recovered from real values because R^r is Zariski dense in C^r. Complex gate parameters can alternatively be split into real and imaginary coordinates.

The exact product formula is

    h_alpha h_beta
      = sum_{r<=min(alpha,beta)} c(alpha,beta,r) h_(alpha+beta-2r),

    c(alpha,beta,r)
      = r! binom(alpha,r) binom(beta,r)
        sqrt((alpha+beta-2r)!/(alpha! beta!)).                  (2.4)

All factorials and inequalities are multi-index operations. With unnormalized He_alpha the product coefficients are integers. Formula (2.4) follows by multiplying generating functions

    exp(s.theta-|s|^2/2) exp(t.theta-|t|^2/2)
       = exp(s.t) exp((s+t).theta-|s+t|^2/2)

and comparing coefficients.

### Basis-change limitation

The monomial-to-real-Hermite transformation on polynomials of degree at most L is triangular, with nonzero diagonal. Thus

    span{monomial coefficient vectors}
      = span{real-Hermite coefficient vectors}.

For circular complex Gaussians the transformation is merely diagonal factorial rescaling. The exact kernel and the exact degree-D vanishing ideal do not become stronger by Gaussianization itself.

## 3. Exact gate gluing and the failure of marginal closure

### Physical multiplication

Let m_(e,f):W_e tensor W_f -> W_(e+f) denote polynomial multiplication. On orthonormal monomials,

    m_(e,f)(x^alpha/sqrt(alpha!) tensor x^beta/sqrt(beta!))
      = sqrt((alpha+beta)!/(alpha! beta!))
        x^(alpha+beta)/sqrt((alpha+beta)!).                    (3.1)

It is GL(V)-equivariant, and

    m_(e,f) m_(e,f)^dagger = binom(e+f,e) I.                 (3.2)

Indeed the coefficient on a normalized monomial of occupation gamma is

    sum_{alpha<=gamma, |alpha|=e} gamma!/(alpha!(gamma-alpha)!)
       = binom(e+f,e)

by the multivariate Vandermonde identity. Thus normalized multiplication is a coisometry; its unnormalized norm is sqrt(binomial(e+f,e)). This is an exact operator statement, not an efficient physical multiplication implementation.

### Parameter multiplication, including overlap

Suppose P=sum_alpha v_alpha h_alpha and Q=sum_beta w_beta h_beta are polynomials in the **same** parameter vector.

For circular complex Gaussians, their product coefficients are

    [m(P,Q)]_gamma
       = sum_{alpha+beta=gamma}
          sqrt(gamma!/(alpha! beta!)) m(v_alpha,w_beta).      (3.3)

For real Hermite coordinates, replace the condition alpha+beta=gamma by gamma=alpha+beta-2r and use (2.4). Weighted sum gates add coefficient arrays; multiplication by a scalar parameter z_j has the circular-Gaussian rule

    z_j h_alpha = sqrt(alpha_j+1) h_(alpha+e_j),              (3.4)

or the real-Gaussian rule

    theta_j h_alpha
       = sqrt(alpha_j+1) h_(alpha+e_j)
         +sqrt(alpha_j) h_(alpha-e_j).                       (3.5)

These are finite exact formulas.

Writing C_P e_alpha=v_alpha, let G be the finite Gaussian fusion map

    G(e_alpha tensor e_beta)
       = sqrt((alpha+beta)!/(alpha! beta!)) e_(alpha+beta)

in the holomorphic case. Then

    C_(PQ) = m(C_P tensor C_Q) G^dagger.                     (3.6)

This identity encodes coherent summation over all pairs with the same total parameter occupation. Reuse appears precisely through that coherent summation.

If P and Q use disjoint independent parameter blocks, their parameter fusion becomes the isometric coordinate concatenation and

    Sigma_(PQ)=m(Sigma_P tensor Sigma_Q)m^dagger.             (3.7)

Equation (3.7) generally fails for shared parameters. Even scalar P=z,Q=z and independent P=z,Q=w have identical marginal second moments, but E|PQ|^2 is 2 and 1 respectively. A marginal Gram matrix has discarded information needed for subsequent reuse. Likewise, marginal Grams alone cannot distinguish Q=P from Q=-P before an addition gate.

## 4. Joint-copy frontier gluing theorem

For a frontier B of DAG vertices and a demand profile k=(k_v) define the joint lift

    F_(B,k)(u,t)= tensor_{v in B} p_v(u,t)^tensor k_v

in tensor_{v in B} Sym^(k_v)(W_(d_v)). A vertex occurs once in B: all demands for the same vertex are combined.

### Theorem 2: exact reverse gluing with a conserved copy budget

Starting from D copies of a degree-d output, reverse-topological substitution expresses its joint coefficient array using only frontier profiles satisfying

    sum_{v in B} d_v k_v = dD.                              (4.1)

Every step is a finite sum of GL(V)-equivariant linear maps on these joint spaces, together with exact parameter multiplication (3.3) or (2.4). There is no resampling of shared vertices. In particular, the number of copies demanded of a degree-e vertex never exceeds floor(dD/e), and the total number of frontier copies never exceeds dD.

Proof. The initial profile is k_output=D. Reverse a multiplication gate v=ab occurring k times by sending k demands to a and k to b. Degree conservation follows from d_v=d_a+d_b. The physical map applies m_(d_a,d_b) to paired copies, followed by symmetrization of output copies.

Reverse a sum gate v=t_a a+t_b b occurring k times using

    (t_a a+t_b b)^tensor k
      = sum_{j=0}^k binom(k,j) t_a^j t_b^(k-j)
         Sym_k(a^tensor j tensor b^tensor(k-j)).              (4.2)

Every term replaces degree d_v times k by d_v times j plus d_v times (k-j), and handles the scalar parameters exactly by Gaussian fusion.

When a child is already on B, its demands are added. Algebraically this uses the canonical copy-splitting inclusion

    Delta_(r,k):Sym^(r+k)(W_e)
                  -> Sym^r(W_e) tensor Sym^k(W_e),

    Delta_(r,k)(p^tensor(r+k))=p^tensor r tensor p^tensor k.  (4.3)

This is a linear map on the **already lifted** space. It does not clone one unknown vector into several copies. A square p_v=p_a^2 needs the same p_a lifted to 2k copies, rather than two independently parameterized k-copy lifts. This preserves (4.1). Iterate until input gates remain.

The theorem is exact but is not an efficient evaluation guarantee. Joint spaces, the number of demand profiles, and D itself can be large. For a frontier of width w the number of possible demand profiles is at most (dD+1)^w, before accounting for their representation dimensions.

## 5. Polynomial parameter degree despite DAG reuse

Let A be the set of weighted sum/scaling gates. For v in A write d_v for its positive homogeneous degree.

### Theorem 3: degree bounds

The coefficient polynomials of q_T(u,t) have:

* total degree exactly d in all vector-input coordinates u;
* total scalar-parameter degree at most

      K_1=sum_{v in A} floor(d/d_v);

* total parameter degree at most

      L=d+K_1 <= d(|A|+1).                                 (5.1)

The D-copy lift has total vector-input degree dD, scalar degree at most DK_1, and total degree at most DL.

Proof. Unfold a contributing parse tree: at each sum choose one child, and at multiplication retain both. Since every input has x-degree 1 and the circuit is homogeneous of positive degree, there are exactly d input leaves. Each leaf contributes one u coordinate. Each occurrence of a weighted sum/scaling gate contributes one scalar parameter. Distinct occurrences of the same DAG gate in an unfolded parse tree are incomparable: one cannot be an ancestor of another because the original DAG is acyclic. Their descendant leaf sets are therefore disjoint. Each occurrence of v has d_v leaves, so v occurs at most floor(d/d_v) times. Summing gives (5.1). A forest of D parse trees gives the D-lift statement. This argument permits arbitrary fan-out/reuse and is independent of cancellations after parameter specialization.

The hypothesis of positive-degree homogeneous normalization matters. A generic circuit with repeated squaring of a degree-zero parameter can have exponentially large parameter degree. One must remove pure-constant computations or convert to the stated model before invoking (5.1).

## 6. Parse-flow refinement and a second Howe multiplicity space

For the D-copy parse forest, let m_j count appearances of input gate j, and let beta record the exponents of scalar edge parameters. The feasible pairs (m,beta) are integral parse flows of T:

* output demand is D;
* a product vertex sends its full demand to each child;
* a sum vertex partitions its demand among its chosen children;
* a reused child receives the sum of all incoming demands;
* sum_j m_j=dD and |beta|<=DK_1.

Let F_(T,D) be the finite set of feasible pairs. It records repeated occurrences, rather than forcing each edge multiplicity to be 0 or 1.

### Theorem 4: input-color to output-color coefficient intertwiner

The holomorphic Gaussian coefficient map C_T,D factors through the GL(V)-stable source

    A_T,D = direct_sum_{(m,beta) in F_(T,D)}
               (tensor_{j=1}^b Sym^(m_j)V) tensor |beta>    (6.1)

inside

    Sym^(dD)(V tensor C^b) tensor P_(<=DK_1)(C^a).           (6.2)

Its target is H_D=Sym^D(Sym^d V). It is GL(V)-equivariant.

Proof. Total vector-input degree follows from Theorem 3. Grouping vector-input monomials by their degree m_j in each input color j gives tensor_j Sym^(m_j)V. Only feasible parse flows can occur in the circuit expansion, which proves the factorization. For g in GL(V), replacing all u_j by gu_j gives q_T(gu,t)=R_d(g)q_T(u,t), because all gate operations are natural under variable transformations. Comparing polynomial coefficients yields C_T,D Gamma_source(g)=R_H(g)C_T,D.

For each fixed scalar parameter occupation beta, the map can also be realized as a sum over parse-forest leaf permutations, followed by grouping/symmetrization into D output blocks of size d. Thus the underlying linear maps belong to the usual symmetric-group commutant; the circuit graph determines which combinations occur.

By Cauchy/Howe duality,

    Sym^(dD)(V tensor C^b)
      = direct_sum_{lambda partition dD} S_lambda V tensor S_lambda C^b,

while

    H_D=direct_sum_lambda S_lambda V tensor M_(lambda,d,D).

Consequently the coefficient map has blocks

    I_(S_lambda V) tensor c_(lambda,T,D),

    c_(lambda,T,D): S_lambda(C^b) tensor P_(<=DK_1)(C^a)
                      -> M_(lambda,d,D),                   (6.3)

with a potentially much smaller domain given by (6.1). This is an exact bridge between b input-gate colors and D output-copy colors.

### Quantitative constraints

Let K_(lambda,m) denote the multiplicity of S_lambda V in tensor_j Sym^(m_j)V, equivalently the Kostka number for the content m. Then the multiplicity support R_(lambda,T,D)=ran c_(lambda,T,D) obeys

    dim R_(lambda,T,D)
       <= min(dim M_(lambda,d,D),
              sum_{(m,beta) in F_(T,D)} K_(lambda,m)).        (6.4)

In particular,

    dim R_(lambda,T,D)
       <= min(dim M_(lambda,d,D),
              dim S_lambda(C^b) binom(a+DK_1,a)),            (6.5)

and R_(lambda,T,D)=0 if lambda has more than b rows. Independently,

    rank Sigma_T,D <= # feasible parameter monomials
       <= binom(Nb+a+DL,Nb+a).                              (6.6)

These are non-tautological, cost/topology-dependent restrictions, but are generally weak at VP scales. They recover generic dimension-counting and essential-variable limitations. To separate permanent from all small circuits, one needs a substantially sharper range restriction on the maps c_(lambda,T,D), surviving the union of allowed topologies.

## 7. Automatic compact-group invariance and topology mixtures

With independent isotropic circular Gaussian u_j and independent scalar weights, the law of q_T is U(N)-invariant. Simultaneously replacing every u_j by Uu_j preserves the parameter law and rotates the output by R_d(U). Thus Sigma_T,D already has Schur form

    Sigma_T,D=direct_sum_lambda I_(S_lambda V) tensor sigma_(lambda,T,D),

    sigma_(lambda,T,D)=c_(lambda,T,D)c_(lambda,T,D)^dagger.   (7.1)

No extra Haar twirl is needed in this parameterization. Constants may be fixed or Gaussian; independent isotropic input vectors are enough for the invariance. General full-support priors preserve the kernel but need not preserve this convenient block-diagonal numerical realization.

For a finite set of allowed topologies T and probabilities pi_T>0,

    Sigma_s,D=sum_T pi_T Sigma_T,D,

    ker Sigma_s,D=intersection_T ker Sigma_T,D,
    ran Sigma_s,D=sum_T ran Sigma_T,D.                       (7.2)

At each lambda the same formulas hold for sigma. This proves exact coverage of shared parameters, constants, cancellation, and alternative topologies within the specified model. A fixed-topology equation is not a general circuit equation unless it survives this kernel intersection.

## 8. Closed benchmark: sums of r powers, including repeated squaring

Let

    u_d(v)=v^tensor d in W_d,
    q=sum_{j=1}^r c_j u_d(v_j),

where v_j are independent standard circular Gaussian vectors and c_j independent standard circular Gaussian scalars. In Fischer polynomial notation u_d(v)=(v.x)^d/sqrt(d!). Scaling factors do not affect Waring rank or the certificate kernel.

For a composition alpha=(alpha_1,...,alpha_r), |alpha|=D, let

    B_alpha: tensor_j Sym^(d alpha_j)V -> Sym^D(Sym^d V)

be the unique GL(V)-equivariant grouped-powers map satisfying

    B_alpha(tensor_j v_j^tensor(d alpha_j))
      = Sym_D(tensor_j (v_j^tensor d)^tensor alpha_j).        (8.1)

For each j the map Sym^(d alpha_j)V -> Sym^(alpha_j)(Sym^d V) is the normalized Cartan inclusion. The final map multiplies the symmetric-copy factors. It exists because pure powers span each source factor.

### Theorem 5: exact Waring Gram formula

    Sigma_(r,D)
      = (D!)^2 sum_{alpha in N^r, |alpha|=D}
          [product_j (d alpha_j)!/alpha_j!]
          B_alpha B_alpha^dagger.                          (8.2)

Therefore

    S_(r,D)=sum_{|alpha|=D} im B_alpha.                       (8.3)

Proof. The multinomial expansion gives

    q^tensor D
      = sum_alpha (D!/alpha!) c^alpha
          B_alpha(tensor_j v_j^tensor(d alpha_j)).

The c moments satisfy E[c^alpha conj(c)^beta]=alpha! delta(alpha,beta). For a standard circular Gaussian vector v,

    E |v^tensor k><v^tensor k|=k! I_(Sym^k V).

Integrating the independent v_j now gives exactly (8.2). Every weight is positive, proving the span formula and the kernel intersection statement.

Permuting alpha gives the same image. It is enough in (8.3) to sum over partitions alpha of D with length at most r. Equal positive parts t occurring m_t times allow the source to be reduced further to

    tensor_{t>=1} Sym^(m_t)(Sym^(dt)V),

because B_alpha is invariant under permutations of equal parts. This can reduce representation computations. A weaker immediate upper bound is obtained from the Kostka multiplicities in tensor_j Sym^(d alpha_j)V.

Writing B_alpha=direct_sum_lambda I tensor b_(lambda,alpha), equation (8.2) gives the exact multiplicity Gram blocks

    sigma_(lambda,r,D)
      = (D!)^2 sum_alpha [product_j (d alpha_j)!/alpha_j!]
             b_(lambda,alpha)b_(lambda,alpha)^dagger.       (8.4)

This is a fully explicit operator realization of the degree-D coordinate space of a Veronese secant variety. It should be compared against the existing equations literature rather than advertised as a new lower-bound principle by itself.

### Saturation check

If r>=D, then S_(r,D)=H_D. Indeed u_d(v) spans W_d. The coefficient of t_1...t_D in (sum_{j=1}^D t_j u_d(v_j))^tensor D gives D! times the symmetric product of D arbitrary pure powers. Those products span Sym^D(W_d). Hence there are no nonzero degree-D equations on sums of D powers.

If ell(d) is an addition-chain length, each (v.x)^d uses ell(d) multiplication gates through reuse. A sum of r such powers uses r ell(d)+(r-1) arithmetic gates when linear forms and scalar edge weights are free. Therefore

    s>=D(ell(d)+1)-1  =>  S_(s,D)=H_D                       (8.5)

in that cost convention. This substantially strengthens the elementary D-monomial saturation check for large d.

### Exact tiny example: one reused square vs two squares

Take V=C^2,d=2,D=2. Write a generic quadratic as A x^2+2Bxy+C y^2. For q=c(ax+by)^2, A=ca^2,B=cab,C=cb^2, so

    B^2-AC=0.

Its six degree-2 lift coordinates (A^2,AB,AC,B^2,BC,C^2) have circular-Gaussian Gram matrix

    diag(48,12, [ [8,8],[8,8] ],12,48),                     (8.6)

where the 2 by 2 block corresponds to (AC,B^2). The rank is 5 and the kernel is exactly the discriminant direction AC-B^2.

For q=c_1(ax+by)^2+c_2(ex+fy)^2, the same coordinate Gram is

    diag(112,28, [ [24,16],[16,20] ],28,112).                (8.7)

It has rank 6; the discriminant is no longer an equation. In fact

    B^2-AC=-c_1 c_2 (af-be)^2,
    E|B^2-AC|^2=12.                                       (8.8)

All entries in (8.6)-(8.8) are exact integers, obtained from E[z^k conj(z)^l]=k! delta(k,l). The attached Python check independently expands the polynomials and computes these exact Gram matrices using integer arithmetic.

In normalized symmetric tensor coordinates, Theorem 5 specializes to

    Sigma_(1,2)=48 P_(4),
    Sigma_(2,2)=96 P_(4)+16 I,

where P_(4) projects onto Sym^4(C^2) inside Sym^2(Sym^2(C^2))=S_(4) plus S_(2,2). Thus the first model occupies only the Cartan component; adding a second independent square fills the missing irreducible direction. This is a transparent topology/model-union failure mode, not a general circuit lower bound.

### A sharper gluing test: a cheap reused product enters a missing Waring direction

Write a binary quartic in divided-power coordinates

    q=A x^4+4B x^3y+6C x^2y^2+4D xy^3+E y^4,

and define its cubic catalecticant invariant

    J(q)=det [[A,B,C],[B,C,D],[C,D,E]].

For u=a x^2+2bxy+c y^2, its square has

    A=a^2, B=ab, C=(ac+2b^2)/3, D=bc, E=c^2.

Substitution and collection give the exact pullback identity

    J(u^2)=(8/27)(ac-b^2)^3.                               (8.9)

One direct verification sets t=ac,s=b^2 and uses

    J=t^2 C+2ts C-2t^2s-C^3,
    C=(t+2s)/3,

after which 27J=8(t-s)^3. The Python check verifies (8.9) coefficientwise over the rationals.

In particular u=(x+y)(x-y)=x^2-y^2, q=u*u uses only two multiplication gates with genuine reuse and free linear inputs, yet J(q)=-8/27. The cubic invariant J vanishes on a sum of two fourth powers, since its catalecticant is a sum of two rank-one matrices. Thus a relation valid for the Waring-two model is broken by a very small product-and-reuse circuit.

At degree-D=4 the certificates J times a linear coefficient functional pull back to degree 8 in the quadratic u. The exact reuse gluing source is correspondingly Sym^8(W_2), mapped to Sym^4(W_4) by the lifted multiplication map composed with Delta_(4,4). This makes the entry into the missing quartic multiplicity direction precise. A model that keeps only the two separate four-copy marginals would not represent this map correctly.

## 9. Implications and limits for the VP/VNP program

What is established here:

1. Exact shared-parameter gate gluing, including a conserved dD copy budget.
2. A polynomial parameter-degree bound after positive homogeneous normalization.
3. An explicit source-to-target multiplicity intertwiner c_(lambda,T,D), with flow-sensitive quantitative bounds.
4. Automatic U(N) invariance under a natural parameter prior.
5. A closed Gram formula for a nontrivial model containing repeated-power reuse and arbitrary complex cancellations between terms.
6. Exact saturation and a minimal example showing a fixed-topology equation can disappear when the model expands.

What remains missing:

* A new structural property of c_(lambda,T,D) shared by **all** circuits within a useful cost budget.
* Proof that it yields a nonzero common annihilator after summing over every allowed topology.
* A permanent component outside the resulting support.
* A sufficient asymptotic scale to rule out every polynomial-size general circuit family.

Waring/catalecticant lower bounds calibrate the formalism but cannot distinguish general circuit hardness: determinant has polynomial-size circuits and large ordinary derivative/Waring measures. Short balanced color operators distinguish multiplicity copies only if the circuit support is proved to avoid one of the distinguished directions. That avoidance is the unresolved lower-bound step.

A focused follow-up is to choose an intermediate model broader than sums of powers but still admitting exact recursive source intertwiners: sums of products of shared power blocks, with an explicit budget and at least one genuine nontrivial shared intermediate. Compute its c_lambda ranges at the first unsaturated D, compare permanent and determinant with exactly the same probe, and test whether any relation survives enlargement of the topology family.

## 10. Primary sources and attribution

* V. Bargmann, On a Hilbert space of analytic functions and an associated integral transform, Part I, Comm. Pure Appl. Math. 14 (1961), 187-214. https://doi.org/10.1002/cpa.3160140303 . Source for the analytic Gaussian Hilbert-space realization; the finite formulas above are proved directly here.
* H. Fournier, G. Malod, S. Mengel, Monomials in arithmetic circuits: Complete problems in the counting hierarchy, STACS 2012. https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2012.362 . Parse-tree/edge-multiplicity background; the explicit dD frontier and parameter-degree estimates above are derived here under the stated homogeneous model.
* J. M. Landsberg, G. Ottaviani, Equations for secant varieties of Veronese and other varieties, arXiv:1111.4567. https://arxiv.org/abs/1111.4567 . Primary reference for representation-theoretic secant equations and catalecticant modules. The Waring Gram is an exact operator realization of that setting; no novelty of the algebraic variety or its known equations is claimed.
* Roger Howe, (GL_n,GL_m)-duality and symmetric plethysm. https://link.springer.com/article/10.1007/BF02837817 . Primary representation-theoretic setting for the input/output color multiplicity descriptions.

## Appendix A. A closed full-cost binary-quartic benchmark

This appendix strengthens the Waring-only benchmark to the entire class of binary quartics computed with at most two non-scalar multiplication gates. Additions, subtractions, scalar multiplication, affine inputs, arbitrary complex constants, cancellation, and reuse are unrestricted. Intermediate polynomials need not be homogeneous. The elementary circuit normal form was independently obtained by the model_chain agent; the covariant calculation and norm constant below were checked independently here.

### A.1 Exact two-multiplication classification

Before the first multiplication all available quantities are affine. Its output is g=L_1 L_2. Before the second multiplication every quantity has the form alpha*g+l, where l is affine. Thus the second output is

    h=(alpha*g+l)(beta*g+m).

The final output is a linear combination of h,g, and affine quantities. Its degree-four homogeneous component is

    gamma*alpha*beta*(g_[2])^2
      = gamma*alpha*beta*(ell_1 ell_2)^2.

Complex scalar square roots can be absorbed. In two variables every quadratic factors into linear forms. Consequently the entire quartic component class is exactly

    C_2^[4]={u(x,y)^2 : u is a binary quadratic}.             (A.1)

This conclusion covers every allowed two-multiplication topology and arbitrary cancellation. Every binary quartic factors into four linear forms, so three multiplication gates suffice for every such quartic.

### A.2 A complete differential covariant test

For a binary quartic p define

    H(p)=p_xx p_yy-p_xy^2,
    T(p)=Jac(p,H(p))=p_x H(p)_y-p_y H(p)_x.                  (A.2)

Then

    T(p)=0 iff p=u^2 for some binary quadratic u.           (A.3)

Proof of the reverse implication: for u=ax^2+2bxy+cy^2 direct differentiation gives

    H(u^2)=48(ac-b^2)u^2,

so its Jacobian with u^2 vanishes. The identity was independently expanded and checked over the rationals in hermite_gluing_check.py.

For the forward implication, zero is a square, so assume p is nonzero. A nonsingular linear coordinate change can ensure that no root lies at infinity; vanishing is unchanged because

    T(p composed with g)=det(g)^3 [T(p) composed with g].

Write p(x,y)=y^4 f(x/y). Direct differentiation gives

    H(p)=y^4 h(x/y),
    h=12 f f''-9(f')^2,
    T(p)=4 y^6 (f' h-f h').                                (A.4)

If a is a simple root of f, then h(a)=-9f'(a)^2, and

    T(p)(a,1)=-36 f'(a)^3 !=0.

Thus T(p)=0 forbids every simple root. The only partitions of total root multiplicity four without a simple part are (4) and (2,2). All root multiplicities are even, so p is a quadratic square over C. This proves (A.3), including all degenerate forms.

Equivalently, T=0 makes the rational derivative (h/f)' zero, so H(p)=kappa*p. The corresponding ordinary differential equation

    12 f f''-9(f')^2=kappa*f

has precisely the quartic square solutions in this setting. This supplies a literal generator/differential-equation interpretation of the algebraic cost locus, rather than a special-function analogy alone.

For nonzero homogeneous binary quartics, multiplicative complexity is therefore exactly 2 when T=0 and exactly 3 when T!=0. This is a finite-model calibration and is not an asymptotic general circuit lower bound.

### A.3 Representation lift and the exact projector normalization

The sextic T is cubic in the coefficients of p. Its polarization is a linear GL_2 map

    T_tilde:Sym^3(W_4) -> W_6 tensor det^3 = S_(9,3)(C^2),
    T_tilde(p^tensor3)=T(p).

The source decomposition is multiplicity free:

    Sym^3(W_4)=S_(12) + S_(10,2) + S_(9,3) + S_(8,4) + S_(6,6),

with dimensions 13+9+7+5+1=35. Since T is nonzero, Schur's lemma gives T_tilde^dagger T_tilde=c P_(9,3). Under the Fischer/symmetric tensor metrics used throughout,

    c=14400,
    T_tilde^dagger T_tilde=14400 P_(9,3).                   (A.5)

Independent exact check: write p=sum_(i=0)^4 a_i x^(4-i)y^i, and let t_alpha(x,y) be the coefficient of a^alpha in T(p), |alpha|=3. The Hilbert-Schmidt norm is

    ||T_tilde||_HS^2
      = sum_alpha [alpha!/3!]
          ||t_alpha||_F^2 / product_i((4-i)!i!)^(alpha_i)
      =100800.

Dividing by dim S_(9,3)=7 proves (A.5). The standard-library Python audit computes all coefficients, including all factorial weights, using exact integers and fractions. It does not use the independently computed target projection to obtain this constant.

The exact shared-square gluing map is

    K:Sym^6(W_2) -> Sym^3(W_4),
    K(u^tensor6)=(u^2)^tensor3.                              (A.6)

It groups six copies of the same quadratic into three pairs before physical multiplication. Its source decomposes as S_(12)+S_(10,2)+S_(8,4)+S_(6,6), dimension 28, so the (9,3) component is absent. The multiplicity_operators agent independently checked rank(K)=28 by exact rational elimination, implying

    ran K=ker T_tilde,
    ker Sigma_(C2,D3)=S_(9,3).

This is a genuine all-topology exact-cost certificate in the specified finite model.

For the explicit target p_0=x^4+y^4,

    T(p_0)=1152xy(x^4-y^4),
    ||T(p_0)||_F^2=318504960,
    <p_0^tensor3,P_(9,3)p_0^tensor3>=110592/5>0.

Since ||p_0||_F^6=48^3=110592, its normalized projector expectation is 1/5. It therefore has multiplicative complexity exactly three.

### A.4 Attribution

Hessian and sextic Jacobian covariants of binary quartics are classical. For a primary modern reference displaying them and their determinant-weight transformation rules, see J. E. Cremona and T. A. Fisher, On the equivalence of binary quartics, https://johncremona.github.io/papers/quartequiv.pdf, sections 1 and 3. The source was read directly. This appendix supplies explicit self-contained proofs and the exact FRO normalization; no novelty of the classical covariant or finite arithmetic classification is claimed.

