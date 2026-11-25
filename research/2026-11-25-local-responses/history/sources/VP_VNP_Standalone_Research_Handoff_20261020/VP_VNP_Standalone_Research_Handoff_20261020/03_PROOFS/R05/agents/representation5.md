# Round 5 — actual state operators, polar degree, and compatible band factorizations

Researcher: representation5. Field: C. Status: independent derivations and primary-source comparison, not a novelty claim. Main conclusion: the actual forward/reverse state graph supplies a quantitative bridge to finite gradient-fiber length. It is uniform over every profile, but the scalar fiber-length route has an explicit polynomial ceiling. Compatible band Koszul operators are an exact secondary formulation; no additional general lower bound is established from them.

## 1. Shared definitions

Let R=C[x_1,...,x_N], let p be a nonzero homogeneous degree-d form, and let a coherent tuple U_e satisfy the Round-4 conditions. An optimum has U_1 equal to the essential linear-variable space and U_d=Cp. Write

    mu(p)=rho(p)-E(p)-1=min sum_{2<=e<=d-1} dim U_e.

After choosing bases of the internal U_e and ordering them by degree, there are s internal registers y_1,...,y_s and polynomials

\[
 P_j(x,y_{<j})\quad (1\le j\le s),\qquad Q(x,y_1,\ldots,y_s)
\]

of ordinary degree at most 2, such that y_j=P_j and p=Q(x,y(x)). In the coherent homogeneous model one can take s=mu(p). The P_j and Q need not be single products: they are genuine quadratic sums in the same state registers. This is why the model retains shared coefficients, additions, and cancellations.

The following statements are stronger than merely asserting that an equivariant map exists: every polynomial and every Jacobian below is computed from these actual P_j,Q.

## 2. Main operator theorem: exact forward/reverse graph

**Theorem R5-O1.** Suppose p has the triangular quadratic realization above, with s internal registers. Define P=(P_1,...,P_s)^T and

\[
 F(x,y)=y-P(x,y),\qquad K=I_s-P_y.
\]

The matrix P_y is strictly lower triangular, so

\[
 \det K=1,\qquad K^{-1}=\sum_{a=0}^{s-1}P_y^a.
\]

Introduce reverse registers lambda=(lambda_1,...,lambda_s)^T by

\[
 K^T\lambda=Q_y^T.
\]

Then the exact physical gradient is

\[
 \boxed{\nabla_xp=Q_x^T+P_x^T\lambda.}
\]

Here x is differentiated in the original physical variable space before any affine slice is imposed.

**Proof.** Differentiate y=P(x,y): K dy=P_x dx. Therefore

\[
 dp=Q_x dx+Q_y\,dy
   =\bigl(Q_x+Q_yK^{-1}P_x\bigr)dx.
\]

The reverse equation gives lambda^T=Q_yK^{-1}, proving the formula. All inverses are polynomial finite sums because P_y is strictly triangular. Equivalently, the reverse recurrence is

\[
 \lambda_j=\frac{\partial Q}{\partial y_j}
       +\sum_{k>j}\lambda_k\frac{\partial P_k}{\partial y_j}.
\]

Thus lambda is uniquely determined, from j=s down to 1, after the uniquely determined forward y. No generic-rank assumption occurs. QED.

**Exact scheme consequence.** Let

\[
 I_{\rm AD}=(y-P,\ K^T\lambda-Q_y^T)
       \subset C[x,y,\lambda].
\]

Successive monic elimination of the y_j and then of the lambda_j gives

\[
 C[x,y,\lambda]/I_{\rm AD}\simeq C[x].
\]

The Jacobian of the 2s equations with respect to (y,lambda) has block form

\[
 \begin{pmatrix}K&0\\ *&K^T\end{pmatrix},
 \qquad \det=1.
\]

Consequently this is an exact, smooth, scheme-theoretic graph. Adding any equations in the actual gradient is exactly the same as adding the corresponding equations on p; no hidden affine components or fiber multiplicity are introduced by automatic differentiation.

## 3. Uniform polar/fiber capacity bound

Let B in C^N, V:C^D->C^N, and Pi:C^N->C^D be fixed affine-slice data. Define

\[
 H(t)=\Pi\nabla p(B+Vt).
\]

Pi need not equal V^T. In particular, one must not silently replace a projected ambient gradient by the gradient of the restricted polynomial. The operator formula from Section 2 still applies with x=B+Vt.

**Theorem R5-O2.** If H has a generic finite fiber of length delta, then

\[
 \boxed{\delta\le 2^s\binom{s+D}{D}.}
\]

It suffices that some generic fiber be finite and reduced. If H is homogeneous of common degree e>=1 and H^{-1}(0)={0}, then delta=e^D and hence

\[
 \boxed{e^D\le2^s\binom{s+D}{D}.}
\]

**Proof.** Fix a generic eta in C^D. Add to I_AD the D equations

\[
 \Pi\bigl(Q_x^T+P_x^T\lambda\bigr)-\eta=0.
\]

Section 2 identifies its coordinate algebra with C[t]/(H(t)-eta), preserving length. Group the variables as X=(t,y), of dimension D+s, and Z=lambda, of dimension s. The s forward equations have bidegree at most (2,0). The s reverse equations and D output equations have bidegree at most (1,1). Their bihomogenizations on P^{D+s} x P^s have intersection class

\[
 (2X)^s(X+Z)^{s+D}.
\]

The multihomogeneous Bezout bound on isolated affine zeros is its top coefficient:

\[
 [X^{D+s}Z^s](2X)^s(X+Z)^{s+D}
       =2^s\binom{s+D}{D}.
\]

The bound on isolated affine zeros remains valid if the bihomogenized system has extra components at infinity; no assumption that the chosen circuit is generic is needed. One can use a small generic perturbation within the stated bidegree spaces, retaining each isolated simple affine solution, and then apply the complete-intersection intersection number. For a generic finite fiber in characteristic zero, all solutions are simple, since H is generically separable. Alternatively, the scheme-length version follows from the standard isolated-component multihomogeneous Bezout theorem.

For the homogeneous zero-fiber condition, H_1,...,H_D form a homogeneous system of parameters and a regular sequence in C[t_1,...,t_D]. Thus

\[
 \operatorname{Hilb} C[t]/(H)
   =\frac{(1-z^e)^D}{(1-z)^D},\qquad
 \dim_C C[t]/(H)=e^D.
\]

C[t] is finite free of rank e^D over C[H]; its generic fiber has the same length. Characteristic zero makes that generic fiber reduced. QED.

**Important source comparison.** The polynomial-optimization literature has exactly this type of Lagrange-system geometry. Nie–Ranestad, Theorem 2.2 and Section 3.2, give the generic algebraic degree of a quadratic objective subject to s quadratic constraints in D+s variables as

\[
 2^s h_D(\underbrace{1,\ldots,1}_{s+1})
      =2^s\binom{s+D}{D}.
\]

The needed nongeneric isolated-component inequality is an ordinary multihomogeneous Bezout bound; Safey El Din–Trebuchet provide a strong bihomogeneous formulation. Our argument independently verifies the actual triangular graph and applies the inequality to all legal realizations. The general Pi version is a bilinear system even when it is not literally a critical-point system of an optimization problem. No generic optimization formula is being invoked as an equality for circuits.

**Explicit quantitative corollary.** Put a=log_2 e and s/D=u. Using

\[
 \binom{s+D}{D}\le [\exp(1)(1+u)]^D
\]

gives

\[
 a\le u+\log_2(1+u)+\log_2\exp(1).
\]

If u<=a, substitute u<=a on the logarithm; if u>a the resulting bound is already trivial. Therefore

\[
 \boxed{s\ge D\bigl[\log_2e-\log_2(1+\log_2e)
                                  -\log_2\exp(1)\bigr].}
\]

The right side may be negative at small e. The exact binomial inequality is preferable for finite parameters.

**Ordinary MC consequence.** A division-free circuit with m>=1 nonscalar products has m product registers and affine output. Substitute the last product into that output, obtaining a quadratic output in only s=m-1 registers. Hence

\[
 \boxed{\delta\le 2^{m-1}\binom{m-1+D}{D}.}
\]

This requires no homogeneity of intermediate computations. Do not extend this proof without additional work to valid division circuits: a chosen affine slice can lie identically in the zero set of a circuit denominator.

## 4. Why this is an actual FRO realization

The finite fiber algebra

\[
 A_\eta=C[t]/(H(t)-\eta)
\]

is a function space of dimension delta. Its regular representation

\[
 \mathcal E:A_\eta\longrightarrow\operatorname{End}_C(A_\eta),
 \qquad \mathcal E(f)=M_f
\]

is faithful because M_f(1)=f. It obeys

\[
 M_fM_g=M_{fg},\qquad M_{H_i}=\eta_i I.
\]

The same forward state operators Y_j=M_{y_j(t)} and reverse operators Lambda_j=M_{lambda_j(t)} obey the actual common quadratic identities

\[
 Y_j=P_j(M_t,Y_{<j}),\quad
 K(M_t,Y)^T\Lambda=Q_y(M_t,Y)^T,
\]

with the source coefficients used everywhere. The fiber length lower bound and the quadratic graph capacity therefore concern the same object, not a free source invariant space.

For generic eta the algebra is a product C^delta; the multiplication operators diagonalize simultaneously at the fiber points. No positivity, orthogonality, or inverse-polynomial spectral weight is assumed. In the singular zero fiber the same regular representation remains faithful but need not diagonalize.

State gauge is also exact. For a degree-preserving change of internal state basis y'=Sy,

\[
 P'(x,y')=S P(x,S^{-1}y'),\quad Q'(x,y')=Q(x,S^{-1}y'),
\]

so K'=SKS^{-1} and lambda'=S^{-T}lambda. The gradient formula is unchanged. Physical GL_N covariance follows from the ordinary chain rule. These facts do not imply that gauge gives the full parameter quotient.

### 4.1 Root's rational extension: full gradient graph before specializing a program

The main thread proposed the following extension, independently checked here. Let f be a polynomial in N physical variables, computed by a valid rational straight-line program with m nonscalar multiplications/divisions. Use m registers y_j. For multiplication, the register equation is y_j-A_jB_j=0; for division it is y_j B_j-A_j=0. Here A_j,B_j are affine in the physical variables and previous registers. Write these m quadratic equations as F(z,y)=0 and the affine output as o(z,y).

There is a nonempty principal open Omega in A^N on which all registers and divisors are defined. On this open, K=F_y is lower triangular and invertible, with diagonal entries either 1 or the corresponding nonzero divisor. Define the actual reverse covector by

\[
 K^T\lambda=o_y^T,\qquad
 w=o_z^T-F_z^T\lambda.
\]

Implicit differentiation gives w=grad f on Omega. Let Gamma_f={(z,grad f(z))} be the full closed gradient graph in A^{2N}. It is isomorphic to A^N since f is polynomial.

**Theorem R5-O2r.**

\[
 \boxed{\deg\Gamma_f\le 2^m\binom{m+N}{N}.}
\]

**Proof.** Choose N general affine hyperplanes in (z,w)-space. Their section with Gamma_f consists of deg Gamma_f reduced affine points: general hyperplanes are transverse on the smooth graph and avoid the infinity locus of its projective closure. They also avoid the graph over A^N minus Omega, because that closed subvariety has dimension at most N-1. Every section point has a unique lift (y,lambda) on Omega. The lift is isolated and reduced, by invertibility of K and the graph identity on this open. Extra components supported over invalid poles cannot contain such a point locally.

Substitute w=o_z^T-F_z^T lambda into the N hyperplane equations. In blocks X=(z,y), of dimension N+m, and Z=lambda, of dimension m, the m register equations have bidegree at most (2,0). The m adjoint equations and N substituted hyperplanes have bidegree at most (1,1). Multihomogeneous Bezout bounds the number of the isolated lifted section points by

\[
 [X^{N+m}Z^m](2X)^m(X+Z)^{N+m}
       =2^m\binom{m+N}{N}.
\]

QED. This argument never specializes the rational program to a potentially invalid affine slice. Once the degree of the closed full gradient graph is bounded, any separate finite affine slice can lower-bound that degree by ordinary affine Bezout, as in the classical gradient-graph criterion. The N in the binomial is the ambient input dimension; it cannot silently be replaced by a smaller slice dimension D in the presence of potentially invalid specialization.

This is a circuit-specific instance of Lagrange/conormal bilinear geometry, consistent with the polynomial-optimization sources. It uses the actual reverse operator, not the dimension of a source invariant space.

### 4.2 Specialization and the all-profile common kernel

**Optional appendix / pending second independent audit.** The following is an independent derivation supplied to the main thread, not an accepted main-report conclusion. The root requested that it remain separate pending another audit.

**Lemma R5-O4 (gradient graph degree under specialization).** Let A=C[[t]], K=C((t)), and let f_t in A[x_1,...,x_N] have bounded physical degree. Then

\[
 \deg\Gamma_{\nabla f_0}\le\deg\Gamma_{\nabla f_K}.
\]

**Proof.** The actual affine graph over A is isomorphic to A^N_A, with coordinate algebra A[x]. Embed it in affine 2N-space and take its scheme-theoretic projective closure X in P^{2N}_A. The closure has no A-torsion: equivalently, its homogeneous ideal is saturated with respect to t, as follows by contracting the generic graph ideal. Its structure sheaf is therefore flat over the DVR A. The projective flat family has a constant Hilbert polynomial, in particular constant total top-dimensional degree. The special fiber contains the ordinary affine graph of grad f_0, because affine graph equations specialize exactly. Taking its closure inside the projective special fiber gives the irreducible N-dimensional graph closure Gamma_{grad f_0}, with multiplicity at least one as a component. Its degree cannot exceed the total degree of the special fiber, which equals the degree of the generic fiber. QED.

Consequently the full-gradient graph upper bound extends along coefficientwise border degenerations of valid rational polynomial outputs of a fixed budget. This does not require that the underlying circuit parameters have a finite limit or that the circuit is valid on a chosen target-side affine slice. A formal curve has regular output coefficients even if its circuit parameters or registers have poles.

In a fixed finite coefficient space, suppose a target p satisfies

\[
 \deg\Gamma_{\nabla p}>2^m\binom{m+N}{N}.
\]

Then p lies outside the Zariski closure of every degree-bounded polynomial output family of rational circuits of cost at most m. Algebraic curve selection reduces any putative border membership to the preceding DVR lemma. Hence some coefficient equation F exists that annihilates the union of all those legal actual images and not p. In the coefficient-degree D containing F,

\[
 F\in\bigcap_\tau\ker\Phi_{\tau,D},\qquad F(p)\ne0.
\]

This is an existential bridge to the all-profile common kernel. It does not construct F, bound D, or compute its multiplicity block. The direct graph-degree inequality is useful even without such a construction. The elementary scalar-degree ceiling in Section 5.3 still applies.

### 4.3 The exact Koszul complex is affine; its filtration carries the information

**Proposition R5-O5.** For the polynomial triangular realization, order the equations as: the s forward equations in increasing register order; the s reverse equations in decreasing register order; then H_1-eta_1,...,H_D-eta_D. If the gradient fiber is finite and nonempty, this is a regular sequence of length 2s+D in C[t,y,lambda]. Its affine Koszul complex is an exact free resolution of A_eta.

**Proof.** Each forward equation is monic in a new y_j. After eliminating all y, each reverse equation is monic in a new lambda_j, in reverse order. These 2s equations are a regular sequence and their quotient is C[t]. The finite nonempty fiber ideal generated by D polynomials has height D in the Cohen–Macaulay ring C[t_1,...,t_D]. A system of parameters in this ring is a regular sequence. Concatenating the sequences proves the claim. QED.

Thus, although arbitrary state-band generators can have non-Koszul syzygies, the full forward/reverse graph admits an exact affine Koszul construction without any generic-state assumption. The bidegree filtration and the embedding into physical variables encode the cost restriction. One cannot assume its separate bihomogenization is a complete intersection at infinity; that is precisely why the proof above uses an isolated-component Bezout inequality.

There is also a useful negative conclusion. Higher affine Koszul homology of this full regular sequence vanishes for every legal realization; vanishing itself cannot distinguish permanent from easy targets. At a generic reduced fiber the abstract function algebra is just C^delta for every map of fiber degree delta. Therefore a further FRO obstruction must retain physical coordinates, degree filtrations, common parameter maps, or actual representation blocks. Abstract cohomology or abstract finite-algebra type alone discards these distinctions.

## 5. Controls, limitations, and a precise ceiling

### 5.1 Cheap Gaussian powers

For p=q_N^a with a>=2,

\[
 \nabla p=2a q_N^{a-1}x,\qquad
 \operatorname{Crit}(p)=V(q_N).
\]

For any linear homogeneous slice x=Vt of dimension D>=2, the quadratic q_N(Vt) has a nonzero complex zero (or vanishes identically). At that point the ambient gradient vanishes, so every projected gradient H has a nonzero zero. Thus H^{-1}(0)={0} forces D<=1. This is why a full Gaussian catalecticant does not trigger a large-dimensional finite-gradient-slice lower bound. For p=q_N^{2^h}, s=h and e=2^{h+1}-1 on a nonisotropic line, the exact capacity inequality is

\[
 2^{h+1}-1\le 2^h(h+1),
\]

which holds for every h>=1.

**Optional control / pending second independent audit: affine map degree versus graph degree.** The following radial-graph degree formula is independently derived here and finite-checked, but is not promoted to an accepted main-report conclusion pending separate audit. For nondegenerate q_N and a>=2, normalize the gradient by its harmless nonzero scalar 2a. The map x->q_N(x)^{a-1}x is generically finite of degree 2a-1: given generic w with q_N(w)!=0, all preimages have x=cw and

\[
 c^{2a-1}=q_N(w)^{-(a-1)}.
\]

Its nonzero zero fiber explains why this degree is not (2a-1)^N. Its full gradient graph has the different exact degree

\[
 \boxed{\deg\Gamma_{\nabla(q_N^a)}=2N(a-1)+1.}
\]

To prove this, a general codimension-N affine section of the graph has equations Ax+Bw+c=0, with B invertible generically. Set b=a-1, s=q_N(x)^b, M(s)=A+sB, D(s)=det M(s), and v(s)=adj(M(s))c. At a nonpole section point,

\[
 x=-v(s)/D(s),\qquad
 sD(s)^{2b}-q_N(v(s))^b=0.
\]

The eliminant has degree 2bN+1 because D has degree N whereas q_N(v) has degree at most 2N-2. Generic sections have no pole roots: resultant(D,q_N(v)) is nonzero for A diagonal with distinct diagonal entries, B=I, and every coordinate of c nonzero, so it is nonzero on a nonempty open set of sections. Every eliminant root then gives exactly one section point, and conversely. A general section is transverse on the smooth affine graph and avoids infinity, so its 2bN+1 roots are simple and count the graph degree. This proves the formula.

For a=2 the internal state cost is s=1 and the full-gradient graph capacity from the state theorem is 2*binom(N+1,N)=2N+2, whereas the actual graph degree is 2N+1. Thus the ambient-dimension factor in a graph-degree upper bound in terms of internal states is necessary; no bound depending only on s can hold. The script verifies exact pole-free squarefree eliminants over Q for N=1,...,4 and a=2,...,4. This calibration does not constrain the ordinary-MC bound in the same way, because constructing q_N itself already costs products in MC.

### 5.2 Determinant

For det_n, the ambient homogeneous gradient vanishes on rank<=n-2; its affine codimension is 4 for n>=2. A homogeneous finite-gradient slice therefore has D<=4. For det_3 the symbolic script constructs the actual 3-state Laplace realization, verifies all 9 physical gradient entries against the corresponding cofactors, and verifies the forward/reverse graph identity. This is a positive consistency check at a certified realization; no unsupported claim about the minimal determinant state budget is made.

### 5.3 The scalar fiber method cannot prove VP != VNP

For a target of N variables and degree d, every finite gradient slice has D<=N and polynomial coordinate degrees at most d-1. Thus its generic fiber length is at most

\[
 (d-1)^D\le(d-1)^N.
\]

Meanwhile the capacity C_s(D)=2^s binom(s+D,D) is at least 2^s. Consequently s_0=ceil(N log_2(d-1)) already satisfies the capacity inequality for every such slice. Inverting this scalar inequality cannot exclude s=s_0. For permanent, N=n^2,d=n, this is O(n^2 log n), a polynomial ceiling. This statement limits the particular scalar fiber-length certificate, not the FRO framework or higher actual-image invariants.

To obtain a superpolynomial separation from the present objects, one must retain more than the length of a single fiber: e.g. a uniform family of compatible graded multiplication operators, state-syzygy constraints, or actual coefficient-space pullback restrictions with a controlled cost transfer.

## 6. Secondary theorem: compatible degree-band matrix factorizations

Let t>=2, 2t-2<d, and let q_t list bases of all U_e with t<=e<=2t-2. Set r_t=len(q_t). The ideal-band induction gives p in (q_t). A deterministic first-band-stop recursion constructs a cofactor vector g_t with

\[
 p=q_t^Tg_t,
\]

where every q_i and g_i is homogeneous and deg g_i=d-deg q_i>=1. One explicit routing rule is: in each product summand representing a state of degree >2t-2, choose the first child of degree >=t, express that child in the band ideal by recursion, and multiply its cofactor by the other child. This terminates since all child degrees are smaller. It uses the actual shared state coefficients; it does not make tail parameters independent.

**Theorem R5-O3 (Koszul operator and compatible band maps).** On the exterior algebra Lambda E_t, with E_t=R^{r_t}, define

\[
 \delta_t=\iota_{q_t}+\varepsilon_{g_t}.
\]

Here iota denotes contraction by q_t in E_t^*, and epsilon denotes exterior multiplication by g_t in E_t. The canonical anticommutation relations give

\[
 \boxed{\delta_t^2=p I.}
\]

The even/odd parts each have rank 2^{r_t-1}; the two parity blocks are a reduced matrix factorization of p. To make all maps homogeneous, assign x weight 2 and the i-th exterior generator weight 2 deg q_i-d. Then delta_t has weight d and delta_t^2 has weight 2d.

Suppose two nested bands have vectors q and q', with

\[
 q'=Aq,
 \qquad p=q'^Tg'.
\]

Choose g=A^Tg'. Then p=q^Tg. The exact exterior map

\[
 T=\Lambda(A^T):\Lambda R^{r'}\longrightarrow\Lambda R^r
\]

satisfies the intertwining identity

\[
 \boxed{\delta\,T=T\,\delta'.}
\]

**Proof.** The CAR are iota_q^2=epsilon_g^2=0 and iota_q epsilon_g+epsilon_g iota_q=q^Tg I. For the chain map, naturality of contraction and exterior multiplication gives

\[
 \iota_q\Lambda(A^T)=\Lambda(A^T)\iota_{Aq},\qquad
 \varepsilon_{A^Tg'}\Lambda(A^T)=\Lambda(A^T)\varepsilon_{g'}.
\]

Add these identities. If degrees of q_i,q'_j differ, A_{ji} is homogeneous of degree deg q'_j-deg q_i, so the displayed weight assignments make T degree zero. QED.

In a common state realization, every higher-band generator belongs to each lower-band ideal. Matrices A exist by the same stop recursion. Starting at the highest band and pushing g down by A^T gives compatible cofactor choices across the entire flag. Therefore the chain maps can be composed. Their construction uses the same source parameters. No associativity of arbitrary state transition tensors is imposed.

**Exact multiplication-map version.** For fixed q_i of degrees a_i, define

\[
 M_q:\bigoplus_i R_{d-a_i}\to R_d,\qquad
       (g_i)\mapsto\sum_iq_i g_i.
\]

The actual band condition is p in im M_q. The first Koszul differential is M_q; its higher Koszul differentials always give syzygies. They form a resolution only if the q_i are a regular sequence, which cannot be assumed for arbitrary circuits. If g is constrained by the common tail, its allowed image is a proper subspace or subvariety of this free multiplication map; freeing all g loses state cost, exactly as in Round 4.

An explicit legal nonregular band is U_2=span{x^2,xy}. Its coefficient-degree-one syzygy is (y,-x), since y*x^2-x*(xy)=0. The two-generator Koszul syzygy is (xy,-x^2), whose coefficient degree is two, so the first syzygy cannot be a Koszul boundary in total degree three. The actual degree-three multiplication map (R_1)^2->R_3 has rank 3 and a one-dimensional kernel. The script verifies this exact matrix. Thus hypothetical regularity or generic syzygy dimensions of state bands would already fail on a two-state easy circuit.

### 6.1 Literature status

The ungraded Koszul/Clifford construction is classical. Erman 2112.08864v6 explicitly records that an r-term strength decomposition gives a reduced matrix factorization of rank 2^{r-1}. His high-secondary-strength theorem fixes degree and strength and is generic, with ineffective thresholds; it supplies no uniform claim for every permanent decomposition.

Blaser–Eisenbud–Schreyer's Ulrich complexity requires a factor matrix whose entries are linear. A general degree-band Koszul factorization has nonlinear entries and is not an Ulrich representation. The publisher's indexed primary text establishes the definition and determinant example; direct full-text retrieval was blocked by HTTP 403. No unverified theorem from the unavailable full text is used here.

GGIL FSTTCS2022, Theorem 14, relates fixed-degree restricted strength to absence of low-codimension/low-degree subvarieties. Its elementary Bezout proof extends to mixed band generator degrees at most 2t-2. The independent coherent5 branch covers that geometric extension; it is not counted here as an additional result.

### 6.2 Two exact limitations

1. Unrestricted reduced MF rank is capped by Euler's decomposition:

\[
 p=\frac1d\sum_{j=1}^N x_j\partial_jp
 \quad\Longrightarrow\quad
 \operatorname{MF\!rank}(p)\le2^{N-1}.
\]

Thus logarithms of ungraded MF rank alone cannot give superpolynomial state lower bounds in N. Any useful refinement must retain degree bands and their shared parameter compatibility. The trivial factorization (1,p) is excluded: reduced means all entries of both matrices lie in the homogeneous maximal ideal.

2. Compatible chain maps are not automatically invertible, even with equal band widths. Take

\[
 q=(x^2,y^2)^T,\quad A=\operatorname{diag}(x,y),\quad
 q'=(x^3,y^3)^T,\quad g'=(x^3,y^3)^T.
\]

Then p=x^6+y^6 and g=(x^4,y^4)^T. The exterior intertwiner is diag(1,x,y,xy), singular on x*y=0. The symbolic script verifies delta T=T delta'. Hence a naive proof that sums information by assuming full-rank intertwiners between bands is false.

## 7. Sharpness of the factor 2 in the critical-codimension band estimate

For t>=3 set d=2t-1. In pairwise disjoint variable groups, let

\[
 q_i=x_{i1}^t+x_{i2}^t+x_{i3}^t,\qquad
 g_i=y_{i1}^{t-1}+y_{i2}^{t-1}+y_{i3}^{t-1},\qquad
 p=\sum_{i=1}^r q_i g_i.
\]

All q_i belong to U_t; all computations needed for q_i and g_i can be placed in grades below t, apart from these r q_i themselves. Take U_e=0 for t<e<d. Then the entire band [t,2t-2] has dimension exactly r, and p is a legal output in degree d.

For one block, the critical equations are g_i grad q_i=0 and q_i grad g_i=0. Since q_i and g_i are smooth homogeneous forms, their affine critical sets are only the respective origins. Therefore

\[
 \operatorname{Crit}(q_i g_i)
 =V(q_i,g_i)\ \cup\ (\{x_i=0\}\times C^3)
                  \ \cup\ (C^3\times\{y_i=0\}).
\]

The three pieces have codimensions 2,3,3. Thus kappa(q_i g_i)=2. The blocks are disjoint, so kappa(p)=2r. This realizes equality in kappa<=2r_t for every t>=3. For t=2 use d=3 and pair the variables of a Fermat cubic; (x+y)(x^2-xy+y^2)=x^3+y^3 gives kappa=2r and r band states. Consequently no universal replacement of 2 by a smaller constant can use only one band's width and kappa, without another hypothesis.

## 8. Exact verification files

Code: ../code/representation5.py. Results: ../results/representation5.json. Checks include actual automatic differentiation with shared quadratic states, the graph Jacobian determinant, det_3 cofactors, cheap-power failure of the isolated-fiber hypothesis, CAR/Koszul square, compatible exterior chain maps, and numerical integer capacity inequalities. These checks supplement the symbolic proofs and do not replace them.

## 9. Source ledger and usable primary citations

* Jiawang Nie and Kristian Ranestad, Algebraic Degree of Polynomial Optimization, SIAM J. Optim. 20(1), 485–502 (2009), arXiv:0802.1233. Primary full text: https://mathweb.ucsd.edu/~njw/PUBLICPAPERS/polyoptdeg_siopt5.pdf . Read Theorem 2.2, Corollary 2.5, Section 3.2. Web ref turn377view0 / turn379view2.
* Mohab Safey El Din and Philippe Trebuchet, Strong bi-homogeneous Bezout theorem and its use in effective real algebraic geometry, arXiv:cs/0610051v2. Primary full text https://arxiv.org/pdf/cs/0610051 . Read Theorem 1 and its proof on pp.13,22–24. Web ref turn377view1 / turn379view3.
* Fulvio Gesmundo, Purnata Ghosal, Christian Ikenmeyer, Vladimir Lysikov, Degree-Restricted Strength Decompositions and Algebraic Branching Programs, FSTTCS2022, Article20. Primary full text https://drops.dagstuhl.de/storage/00lipics/lipics-vol250-fsttcs2022/LIPIcs.FSTTCS.2022.20/LIPIcs.FSTTCS.2022.20.pdf . Read Propositions6,11, Theorems12,14. Web refs turn364view0 / turn365view0.
* Daniel Erman, Matrix factorizations of generic polynomials, arXiv:2112.08864v6, 26Sep2022. Primary full text https://arxiv.org/pdf/2112.08864 . Read Theorem1.4, matrix-factorization definitions, Remark4.4. Web refs turn365view1 / turn377view3. Strength convention in that paper is number of summands minus one; translate carefully.
* Markus Blaser, David Eisenbud, Frank-Olaf Schreyer, Ulrich complexity, Differential Geom. Appl.55 (2017),128–145. DOI https://doi.org/10.1016/j.difgeo.2017.06.001 . Publisher https://www.sciencedirect.com/science/article/pii/S0926224517300827 . Indexed primary definition/intro read through search, direct full text HTTP403; no full theorem is imported. Search refs turn362search0 / turn384search0 / turn384search7.
* Jizhou Guo, An n^2 log log n Lower Bound for Permanent Circuits with Valid Division, arXiv:2609.29568v2. Primary https://arxiv.org/html/2609.29568v2 . Read Proposition2.2 and finite-slice criterion; its newer geometric inputs require independent target-side audit. Web ref turn348view0.

Root must open primary URLs itself before citing these web IDs in user-facing prose, per tool citation rules. No novelty claim and no VP/VNP separation is made.
