# Round 7 — independent audit

Date: 2026-10-19. Field: \(\mathbb C\). This report reconstructs the relevant arguments from the frozen model and explicit formulas. Agreement with another branch is not used as proof. No novelty claim or VP/VNP separation is asserted.

## 1. Objects and cost conventions

Let \(R=\mathbb C[x_1,\ldots,x_N]\), \(W_d=R_d\), and let \(T=\mathbb C[y_1,\ldots,y_N]\) act on \(R\) by \(y_i=\partial_{x_i}\). The apolar ideal of a homogeneous \(p\) is
\[
I_p=p^\perp=\{q\in T:q(\partial)p=0\}.
\]
The Betti number \(\beta_{i,j}(A)\) means the number of summands \(T(-j)\) in homological degree \(i\) of the minimal graded free resolution of \(A=T/I_p\). In particular, for a quadratically generated ideal, \(\beta_{2,4}\) counts minimal first relations with quadratic coefficients. It is not a circuit complexity measure by definition.

The nonscalar multiplicative complexity \(\operatorname{MC}\) counts products of two nonconstant quantities; additions and multiplication by complex constants are free. Circuits are division free. The frozen homogeneous-state cost \(\mu\) counts the internal states of degrees \(2,\ldots,d-1\), with a unique degree-\(d\) output. Thus a quadratic output costs zero internal states although it may require several ordinary products.

For the matrix problem, \(N=n^2,d=n\), and \(\mathcal S_n\subset W_n\) is the linear span of the perfect-matching monomials \(\prod_i x_{i,\sigma(i)}\).

## 2. Joint differentiation: the valid cost statement

### Proposition A — shared gradient at cost at most \(3m\)

**Assumptions.** A division-free circuit with \(m\) nonscalar multiplication gates computes \(p\). Linear operations are free.

**Conclusion.** A single division-free circuit computes \((p,\nabla p)\) with at most \(3m\) nonscalar products.

**Proof.** Retain every forward gate value. Initialize the output adjoint to \(1\), and process the original gates in reverse topological order. At \(z=u+v\), add \(\bar z\) to both parent adjoints. At \(z=c u\), add \(c\bar z\) to \(\bar u\). These steps are free. At \(z=uv\), make exactly the two updates
\[
\bar u\mathrel{+}=v\bar z,\qquad
\bar v\mathrel{+}=u\bar z.
\]
They cost at most two products. The chain rule, or induction on the reverse traversal, gives \(\bar x_i=\partial_i p\). Adding the original \(m\) products proves the bound. Fan-out is handled by addition into the same adjoint, so genuine reuse is retained. Arbitrary cancellation does not affect the identities. \(\square\)

**Literature status.** This is the division-free specialization of Baur–Strassen, *The complexity of partial derivatives* (1983), Theorem 1, pp. 318–322; Theorem 2, pp. 329–330 also tracks additions and scalar products. Primary PDF: https://web.vu.lt/mif/s.jukna/tropical/Baur-Strassen.pdf . The original theorem allows rational computations; the explicit reverse construction above adds no divisions to a division-free input.

**Limits.** This does not say that arbitrary bases of derivative spaces, kernels, apolar generators, or syzygies can be extracted at constant-factor cost. Those require further computation. It also does not give a constant-factor cost for writing every entry of every higher derivative tensor.

### Hessian audit

A safe full-Hessian bound is obtained by first computing the shared gradient in \(3m\) products, then reverse differentiating each gradient component using the same forward circuit. Each separate reverse pass adds at most \(6m\) products. Thus
\[
\operatorname{MC}_{\rm joint}(p,\nabla p,\nabla^2p)
\le (3+6N)m.
\]
This crude bound is sufficient for a polynomial-size transfer. No optimality is claimed.

For the Hessian-vector product, introduce independent variables \(v_1,\ldots,v_N\) and form \(D_vp=\sum_i v_i\partial_i p\) by a forward tangent sweep. At a product, \(\dot z=\dot u\,v+u\,\dot v\), so retaining the forward values costs at most \(3m\) products. A reverse sweep on this circuit computes \(\nabla_xD_vp=(\nabla^2p)v\) with at most \(9m\) products in total. The distinction between the full Hessian and its product with one vector must be retained.

## 3. No additional coefficient information from jets

### Proposition B — a fixed jet is a linear re-encoding

**Assumptions.** \(p\in W_d\), \(d>0\), and \(0\le r\le d\). Let \(J_r\) contain any fixed collection of derivatives up to order \(r\), including \(p\), or let it contain all derivatives of exactly order \(r\).

**Conclusion.** \(J_r\) is an injective linear map on coefficient spaces. Every polynomial test of coefficient degree \(k\) on \(J_r(p)\) pulls back to an ordinary coefficient test on \(p\) of degree at most \(k\). Homogeneous degree-\(k\) tests remain homogeneous or become zero. For every circuit parameter map \(\Phi\),
\[
(J_r\circ\Phi)^*=\Phi^*\circ J_r^*.
\]

**Proof.** Differentiation is linear in the coefficients. Injectivity is immediate when \(p\) is included. If only derivatives of order \(r\) are included, iterated Euler identities give
\[
p=\frac{1}{d(d-1)\cdots(d-r+1)}
\sum_{i_1,\ldots,i_r}
x_{i_1}\cdots x_{i_r}
\partial_{i_1}\cdots\partial_{i_r}p.
\]
To check the identity on \(x^\alpha\), the sum of the falling-factorial coefficients counts ordered selections of \(r\) objects from \(d=|\alpha|\) objects and is \((d)_r\). Multiplication by the fixed monomials \(x_{i_1}\cdots x_{i_r}\) is still linear between coefficient spaces. Finally, substituting linear expressions into a degree-\(k\) coefficient polynomial cannot increase its degree, and composition proves the pullback identity. \(\square\)

**Complexity consequence.** A jet may expose a useful shared transition law, but it cannot bypass coefficient-degree saturation just by introducing more derivative coordinates. Universal relations expressing symmetry, Euler identities, or \([\partial_i,x_j]=\delta_{ij}\) hold for easy and hard polynomials alike.

## 4. Support quotient and all-profile audit

Let \(\Phi_{\mathbf r}:\mathbb A^{a_{\mathbf r}}\to W_d\) be one actual universal state-profile map, and let \(c_\alpha(\theta)\) be its output coefficients. Set
\[
J_{{\rm bad},\mathbf r}
=\langle c_\alpha(\theta):x^\alpha\notin\mathcal S_n\rangle.
\]
Then \(Z_{\mathbf r}=V(J_{{\rm bad},\mathbf r})\) is exactly the set of parameters whose final output belongs to \(\mathcal S_n\). No internal support condition has been imposed.

### Proposition C — exact conditional kernel

For a coefficient polynomial \(F\) on \(\mathcal S_n\), the following are equivalent:
\[
\begin{aligned}
&F(\Phi_{\mathbf r}(\theta))=0\quad\forall\theta\in Z_{\mathbf r},\\
&F\circ\Phi_{\mathbf r}\in\sqrt{J_{{\rm bad},\mathbf r}},\\
&(F\circ\Phi_{\mathbf r})^q\in J_{{\rm bad},\mathbf r}
\quad\text{for some integer }q\ge1.
\end{aligned}
\]
This is precisely Hilbert's Nullstellensatz over \(\mathbb C\). The corresponding coefficient ideal cuts out
\[
\overline{\operatorname{im}\Phi_{\mathbf r}\cap\mathcal S_n}.
\]
It does not automatically cut out
\(\overline{\operatorname{im}\Phi_{\mathbf r}}\cap\mathcal S_n\).

An illustrative polynomial-map counterexample is \(\Phi(a,b)=(a,ab)\) and \(\mathcal S=\{x=0\}\): the closure of the image is \(\mathbb A^2\), whereas \(\operatorname{im}\Phi\cap\mathcal S=\{(0,0)\}\). This example demonstrates the general logical distinction; it is not asserted to be an instance of the state-profile map.

**All-profile consequence.** For fixed \(s,d\), there are finitely many nonnegative profiles \((r_2,\ldots,r_{d-1})\) with sum at most \(s\), namely \(\binom{s+d-2}{d-2}\). The universal profile includes all allowed lower-grade products, so no topology restriction remains inside one profile. A universal lower-bound claim must exclude every such profile, possibly using different certificates. If \(F_{\mathbf r}\) is nonzero on the weighted target family for every profile, then their finite product remains nonzero because \(\mathbb C[T]\) is a domain and vanishes on the union of the model loci. A certificate for a single profile cannot replace this quantifier.

**Novelty status.** These are standard algebraic-geometric facts applied to the frozen parameter maps. They do not give a new lower bound.

## 5. First apolar-syzygy proposal: explicit counterexamples

### Literature fact, with its exact range

Alper–Rowlands, arXiv:1709.09286, Theorem 1.2, gives in characteristic different from \(2\):
\[
\beta_{2,4}(T/I_{\det_n})=0,
\qquad
\beta_{2,4}(T/I_{\operatorname{per}_n})
=2\binom n2\binom n4.
\]
Both ideals are generated by \(\binom{n+1}{2}^2\) quadrics (Theorem 2.2, summarizing Shafiei). Thus the first determinant/permanent distinction in this particular number is at \(n=4\), not \(n=3\). The paper's Section 1.2 explicitly states that its search for complexity lower bounds from these free resolutions had not produced such a bound. Primary text: https://arxiv.org/pdf/1709.09286 .

### Proposition D — the smallest counterexample to universal linear presentation

**Assumptions.** \(p=x_1x_2\), with essential variables \(x_1,x_2\).

**Conclusion.** \(\operatorname{MC}(p)=1\), \(\mu(p)=0\), but \(I_p=(y_1^2,y_2^2)\) has a minimal quadratic first relation and no nonzero linear first relation.

**Proof.** A differential monomial survives on \(p\) exactly when each exponent is at most \(1\). Hence \(I_p=(y_1^2,y_2^2)\). The two generators have the relation
\[
y_2^2e_1-y_1^2e_2.
\]
If \(\ell_1y_1^2+\ell_2y_2^2=0\) with \(\ell_1,\ell_2\) linear, the four cubic monomials \(y_1^3,y_1^2y_2,y_1y_2^2,y_2^3\) have independent coefficients, so \(\ell_1=\ell_2=0\). Since the two quadrics are relatively prime, every relation is a multiple of the displayed one. Thus \(\beta_{2,4}=1\), and no linear relation can generate it. One product computes \(p\); in the frozen model a quadratic is the final output and contributes no internal state. \(\square\)

The matrix version \(x_{11}x_{22}\in\mathcal S_2\) respects final matching support. Consequently, neither small circuits nor correct output support imply a linearly presented apolar ideal.

### Proposition E — exponential apolar structure in a linear-size circuit

For \(p=x_1\cdots x_d\),
\[
I_p=(y_1^2,\ldots,y_d^2),\quad
H_{T/I_p}(t)=(1+t)^d,\quad
\beta_{i,2i}=\binom di,
\]
with all other graded Betti numbers zero. Yet \(\operatorname{MC}(p)\le d-1\) and \(\mu(p)\le d-2\) for \(d\ge2\).

**Proof.** The apolar basis consists of all squarefree differential monomials, proving the ideal and Hilbert series. The sequence \(y_1^2,\ldots,y_d^2\) is regular: adjoining a new variable square remains a non-zero-divisor modulo the previous variable squares, as a monomial-basis argument shows. Its minimal free resolution is the Koszul complex, with \(\binom di\) basis wedges of degree \(2i\). All differentials lie in the homogeneous maximal ideal, so the resolution is minimal. The product chain gives the costs. \(\square\)

**Limit exposed.** Apolar dimension \(2^d\), exponentially large middle Betti numbers, and nonlinear first relations coexist with a very small circuit. A raw apolar dimension or raw Betti count is not already a shared-state lower bound.

## 6. Stronger scalable counterexample inside matching support

### Proposition F — apolar tensor product for disjoint factors

**Assumptions.** Nonzero homogeneous \(f(x)\) and \(g(z)\) use disjoint variable sets.

**Conclusion.**
\[
A_{fg}:=\mathbb C[\partial_x,\partial_z]/(fg)^\perp
\simeq A_f\otimes_{\mathbb C}A_g.
\]
Their minimal graded resolutions tensor, and
\[
\beta_{i,j}(A_{fg})
=\sum_{a+b=i\atop u+v=j}
\beta_{a,u}(A_f)\beta_{b,v}(A_g).
\]

**Proof.** The apolar action in bidegree \((a,b)\) is the tensor product of the two derivative maps. Over a field,
\(\ker(L\otimes M)=\ker L\otimes V+U\otimes\ker M\).
Outputs from different derivative bidegrees have different residual bidegrees and cannot cancel. Therefore \((fg)^\perp=I_f\mathbb C[\partial_x,\partial_z]+I_g\mathbb C[\partial_x,\partial_z]\), giving the algebra identity. Tensoring free resolutions over a field is exact by the Künneth formula, or by splitting each vector-space complex into its homology and contractible pairs. The total-complex differential has entries in the joint homogeneous maximal ideal, so minimality is retained. Counting summands proves the convolution. \(\square\)

### Proposition G — easy matching-supported polynomials have more quadratic syzygies than permanent

Let \(n\ge4\), \(m=\lfloor n/2\rfloor\), and \(\ell=n-m\). Define
\[
p_n(X)=\det_m(X_{[m],[m]})\det_\ell(X_{\{m+1,\ldots,n\},\{m+1,\ldots,n\}}).
\]
Then \(p_n\in\mathcal S_n\), the family belongs to VP, and
\[
\boxed{
\beta_{2,4}(A_{p_n})
=\binom{m+1}{2}^{\!2}\binom{\ell+1}{2}^{\!2}
=\Theta(n^8).
}
\]
In contrast, \(\beta_{2,4}(A_{\operatorname{per}_n})=\Theta(n^6)\).

**Proof.** Each monomial of the block determinant product selects exactly one entry in each row and column, so the final support condition holds. Each determinant factor has \(b_r=\binom{r+1}{2}^2\) quadratic apolar generators, zero degree-4 first relations, and no linear apolar generators in its essential variables. Proposition F gives
\[
\beta_{2,4}(A_{p_n})
=0+b_m b_\ell+0.
\]
Unused off-block variables contribute a tensor factor \(\mathbb C\) over their polynomial ring, whose resolution is linear Koszul. They do not change \(\beta_{2,4}\), because the two-block algebra has no \(\beta_{1,3}\) or \(\beta_{0,2}\) term to combine with these linear factors.

For an explicit state budget, Faddeev–LeVerrier gives a determinant realization of size \(r^2(r-2)\) for \(r\ge2\): set
\[
B_0=I,\quad c_e=-\frac1e\operatorname{tr}(A B_{e-1}),\quad
B_e=A B_{e-1}+c_eI.
\]
Here \(B_1\) is linear, every degree-\(e\) entry of \(B_e\) is a linear combination of products between entries of \(A\) and \(B_{e-1}\), and the output is \(\det A=(-1)^r c_r\). Store \(r^2\) entries for each \(e=2,\ldots,r-1\). When each factor becomes an internal state for the final product, add one state for its output. Thus
\[
\mu(p_n)\le m^2(m-2)+\ell^2(\ell-2)+2=O(n^3).
\]
The characteristic-polynomial recurrence follows from the formal identity for \(q(t)=\det(I-tA)\),
\(q'(t)=-q(t)\operatorname{tr}(A(I-tA)^{-1})\), or equivalently from the adjugate identity. This proves VP membership without a division gate. \(\square\)

**Smallest decisive calibration.** At \(n=4\),
\[
p_4=(x_{11}x_{22}-x_{12}x_{21})(x_{33}x_{44}-x_{34}x_{43}),
\quad \mu(p_4)\le2,
\quad \beta_{2,4}(A_{p_4})=9^2=81.
\]
Meanwhile \(\beta_{2,4}(A_{\operatorname{per}_4})=12\). Thus even the magnitude of the particular permanent nonlinear-syzygy feature is larger in an extremely cheap supported control.

**Exact scope.** This refutes universal assertions based solely on linear presentation or on a monotone upper bound for \(\beta_{2,4}\) that is smaller than these easy controls. It does not rule out a finer syzygy orientation, a budget-sensitive joint map, or a carefully restricted full-support chart. This block product has sparse matching support, although it belongs to the exact support subspace required by the frozen quotient.

### A second local-permanent control

The family \(q_n=\operatorname{per}_4(X_{[4],[4]})\prod_{i=5}^n x_{ii}\) also belongs to VP and \(\mathcal S_n\). Its apolar resolution contains the \(12\) degree-4 permanent-four first relations as a direct tensor contribution. It has the explicit bound \(\mu(q_n)\le n+8\): expand permanent-four along its first two rows, store the twelve quadratic \(2\times2\) permanents, form the six paired products, and then multiply by the outside diagonal variables. For \(n=4\), there are twelve internal quadratic states; for \(n>4\), the permanent-four and subsequent products add \(n-4\) internal states. Any proposed obstruction based on a fixed local permanent-four pattern must reject this family before being called universal.

## 7. Cubic-action proposal — independent positive audit

The root proposed representing circuits by a cubic auxiliary action, and conversely using a nonsingular formal critical branch. The following equivalence is valid with its hypotheses stated explicitly.

### Proposition H — every circuit has a cubic action with a unique auxiliary critical point

**Assumptions.** A division-free circuit with \(m\) nonscalar products computes \(p(x)\). Flatten free linear gates so that its product registers satisfy
\[
z_a=u_a(x,z_{<a})v_a(x,z_{<a}),\qquad a=1,\ldots,m,
\]
where \(u_a,v_a\) and the final output \(h(x,z)\) are affine linear.

**Construction.** With multipliers \(\lambda_1,\ldots,\lambda_m\), set
\[
\mathcal A(x,z,\lambda)
=h(x,z)+\sum_{a=1}^m\lambda_a\big(u_av_a-z_a\big).
\]
The total degree is at most three and there are \(2m\) auxiliary variables. A dense affine-register description has polynomial size in the original circuit and the input dimension.

**Conclusion.** For every \(x\), there is a unique auxiliary critical point, all its coordinates are polynomials in \(x\), and its critical value is \(p(x)\). The auxiliary Hessian determinant is the nonzero constant \((-1)^m\) at every point, even away from the critical locus.

**Proof.** Let \(H_a=u_av_a-z_a\), and write \(J=\partial H/\partial z\). Since \(H_a\) depends only on \(z_1,\ldots,z_a\) and its \(z_a\) coefficient is \(-1\), \(J\) is lower triangular with diagonal \(-1\).

The equations \(\partial_{\lambda_a}\mathcal A=H_a=0\) uniquely recover the original forward registers in topological order. Then
\[
\partial_z\mathcal A=h_z+J^T\lambda=0
\]
uniquely recovers \(\lambda\) by back substitution. Because \(J\) has constant invertible diagonal, its inverse is polynomial; no division by a nonconstant occurs. At the critical point all \(H_a\) vanish, so the action value is \(h=p\).

Let \(B=\partial_z^2\mathcal A\). The full auxiliary Hessian is
\[
K=\begin{pmatrix}B&J^T\\J&0\end{pmatrix}.
\]
Swapping its two groups of \(m\) columns has sign \((-1)^{m^2}=(-1)^m\) and produces the block upper-triangular matrix \(\left(\begin{smallmatrix}J^T&B\\0&J\end{smallmatrix}\right)\). Therefore
\[
\det K=(-1)^m\det(J)^2=(-1)^m.
\]
This calculation does not impose the critical equations. \(\square\)

**Novelty and consequence.** The argument is an explicit circuit/Lagrange-multiplier construction. Its literature priority has not been established. It proves a normal form, not a lower bound or a physical quantum algorithm.

### Proposition I — nonsingular polynomial critical values have polynomial-size circuits

**Assumptions.** Let \(\mathcal A(x,Y)\) be a polynomial of fixed total degree (in particular degree at most three), with an explicitly given arithmetic circuit of size \(a\) or an explicit sparse description of comparable size. There are \(M\) auxiliary variables. Suppose
\[
F(x,Y)=\partial_Y\mathcal A(x,Y),\quad
F(0,y_0)=0,\quad
J_0:=F_Y(0,y_0)\text{ is invertible}.
\]
Let \(Y(x)\) be the formal branch with \(Y(0)=y_0\). Assume its critical value \(p(x)=\mathcal A(x,Y(x))\) is a polynomial of degree at most \(d\).

**Conclusion.** A division-free circuit over \(\mathbb C\) of size \(\operatorname{poly}(a,M,d,N)\) computes \(p\). The constants \(y_0\) and \(J_0^{-1}\) may be hardcoded. No global uniqueness, global convexity, triangularity, or analytic radius bound is needed.

**Proof in the truncated ring.** Set \(R=\mathbb C[x]\), \(\mathfrak m=(x_1,\ldots,x_N)\), and work in \(R/\mathfrak m^{d+1}\). Start at \(Y^{(0)}=y_0\), whose residual belongs to \(\mathfrak m\). Every iterate retains constant term \(y_0\), so
\[
H_j=F_Y(x,Y^{(j)}),\quad
E_j=I-J_0^{-1}H_j\in\mathfrak m.
\]
The matrix inverse in the truncated ring is the finite expression
\[
H_j^{-1}
=\left(\sum_{q=0}^{d}E_j^q\right)J_0^{-1}
\pmod{\mathfrak m^{d+1}}.
\]
Use the Newton update
\[
Y^{(j+1)}=Y^{(j)}-H_j^{-1}F(x,Y^{(j)})
\pmod{\mathfrak m^{d+1}}.
\]
If the residual has order at least \(s\), then the increment has order at least \(s\), and Taylor expansion cancels its linear part; the new residual has order at least \(2s\). The inverse truncation creates only terms beyond the required precision. Hence after \(\lceil\log_2(d+1)\rceil\) steps, the iterate equals the unique formal solution modulo \(\mathfrak m^{d+1}\). Formal uniqueness also follows directly by comparing the first degree at which two branches differ: multiplying that difference by \(J_0\) must give zero.

**Why the circuit size is polynomial.** Do not expand into individual monomials. Store each intermediate as an array of its homogeneous components of degrees \(0,\ldots,d\), each represented by a shared arithmetic circuit. Addition is componentwise, and a truncated product uses
\[
(uv)_e=\sum_{i=0}^e u_i v_{e-i},
\]
requiring at most \((d+1)(d+2)/2\) ordinary products for the entire array. A matrix product uses \(O(M^3)\) such ring products; the finite inverse uses \(O(d)\) matrix products. For a sparse cubic action, direct differentiation gives circuits for \(F,H\) of polynomial size, for example \(O(M^2a)\) by a deliberately loose estimate. A valid crude bound is therefore
\[
O\!\left(\left[M^2a(d+1)^2+M^3(d+1)^3\right]\log(d+2)\right)
\]
products, plus polynomial overhead for the final action evaluation. The bound is independent of the exponential monomial count \(\binom{N+d}{d}\). Evaluate \(\mathcal A(x,Y^{(j)})\) in the same truncated ring. Because the true value is promised to be a polynomial of degree at most \(d\), its truncation is exactly \(p\). \(\square\)

**Nonuniformity.** Hardcoding \(y_0,J_0^{-1}\) is allowed in VP over \(\mathbb C\). A uniform or constant-free claim needs an additional efficient representation of these constants; the proposition does not supply one.

**Essential promise.** Let
\[
\mathcal A(x,y)=\frac12y^2-xy-\frac13y^3.
\]
The critical equation is \(y-y^2=x\); at \((0,0)\) the Hessian is \(1\). The branch
\(y=(1-\sqrt{1-4x})/2\) has infinitely many nonzero Catalan coefficients. For the critical value, differentiating through stationarity gives \(p'(x)=\mathcal A_x=-y\), so \(p\) is not a polynomial. Thus nonsingularity alone does not imply a polynomial critical value. Also, the degree bound \(d=\operatorname{poly}(N)\) is needed to infer VP: a short repeated-squaring circuit and its cubic action may encode degree \(2^{\Theta(M)}\).

### Corollary — exact characterization with scope stated

A polynomial family of polynomially bounded degree belongs to VP over \(\mathbb C\) if and only if it admits polynomial-size, bounded-degree cubic actions with polynomially many auxiliary variables and nonsingular formal critical branches whose critical values are that family. Forward actions may be chosen with globally constant nonzero auxiliary Hessian determinant.

This is a cost-preserving change of research language up to polynomial overhead. Excluding all such polynomial-size actions for permanent would be a circuit lower bound; no such exclusion has been proved here. The converse is a standard Newton–Hensel/implicit-function circuit argument, not a reason to assume the desired exclusion.

Adjacent primary literature: https://arxiv.org/abs/2506.19604 , *A primer on the closure of algebraic complexity classes under factoring*, for Newton/Hensel circuit lifting and the role of degree bounds. The proof above is self-contained and does not require importing a factoring theorem.

## 8. Additional action-model audit requirements

1. **Auxiliary coordinate changes.** Under a constant invertible change \(Y=CZ\), the Hessian changes by congruence \(K\mapsto C^TKC\). Its ordinary eigenvalues are not intrinsic. Its determinant is multiplied by \(\det(C)^2\).
2. **Stabilization.** Replacing \(\mathcal A\) by \(\mathcal A+uv\) adds a unique critical pair \((u,v)=(0,0)\), leaves the critical value unchanged, and multiplies the Hessian determinant by \(-1\). Minimal auxiliary size may be meaningful; unrestricted size and determinant sign are not value invariants.
3. **Critical value versus integral.** The formal stationary value is not automatically equal to a Gaussian, oscillatory, or quantum expectation integral. Cubic fluctuation terms can produce extra Wick contractions. Such an identification requires a separate exact theorem or controlled approximation.
4. **Singular extraction.** Choosing a basis for \(I_2\), a minimal syzygy module, or a rank-stratified block involves solving coefficient-dependent linear systems and may introduce denominators. Derivative availability alone does not make these extracted objects cheap.
5. **Border.** A nonsingular formal branch at a fixed parameter point does not automatically persist in a degeneration where its Hessian becomes singular. No general border-VP characterization is asserted.

## 9. Endpoint and remaining proof obligation

### New normalized jet interface — independent audit

Let \(\mathcal P_{N,M}\) be the affine coefficient space of all polynomials \(\mathcal A(X,Y)\) of total degree at most three satisfying
\[
\mathcal A_Y(0,0)=0,\qquad \mathcal A_{YY}(0,0)=I_M.
\]
There are
\[
\binom{N+M+3}{3}-M-\binom{M+1}{2}
\]
free coefficients, including the constant and pure-\(X\) coefficients. The conditions fix the linear \(Y\) coefficients to zero, all off-diagonal quadratic \(Y\) coefficients to zero, and all square coefficients to \(1/2\). This is an affine space, not an open Hessian chart.

**Normalization.** For any regular cubic action at a seed \((X,Y)=(0,y_0)\), translate \(Y=y_0+CZ\), where \(C\) is a constant complex invertible matrix with \(C^T\mathcal A_{YY}(0,y_0)C=I\). Such a congruence exists for any nonsingular symmetric matrix over \(\mathbb C\). The normalized action stays cubic, preserves auxiliary dimension and the critical value, and has zero seed. This is an existential coordinate change for each action. No global polynomial choice of \(C\) or of the seed is asserted as a function of unnormalized action coefficients.

Write the normalized critical equation as
\[
F_a(X,Y)=Y+B_aX+Q_a(X,Y)=0,
\]
where \(Q_a\) is homogeneous quadratic in \((X,Y)\), with coefficients linear in the free cubic parameters \(a\). The formal solution has no constant term and satisfies the exact recursion
\[
Y_{a,1}=-B_aX,\qquad
Y_{a,e}=-H_eQ_a\left(X,\sum_{j=1}^{e-1}Y_{a,j}\right),\quad e\ge2.
\]
The degree-\(e\) equation never contains the unknown \(Y_{a,e}\) on its right, since every occurrence of \(Y\) in \(Q\) is multiplied by a positive-physical-degree variable or branch term. The recursion proves existence, uniqueness, and polynomial dependence on all \(a\) globally.

**Sharp parameter-degree bounds.** By induction,
\[
\deg_aY_{a,e}\le2e-1.
\]
The \(XY_{e-1}\) contributions have degree at most \(1+2(e-1)-1=2e-2\), and the \(Y_iY_j\) contributions have degree at most \(1+(2i-1)+(2j-1)=2e-1\). The \(X^2\) term contributes only at \(e=2\) and has parameter degree one. Therefore
\[
\Gamma_{N,M,d}(a):=H_d\mathcal A_a(X,Y_a(X))
\]
is a global polynomial coefficient map satisfying
\[
\deg_a\Gamma_{N,M,d}\le
\begin{cases}1,&d=0,1,\\2d-2,&d\ge2.\end{cases}
\]
To check the latter bound, the fixed \(Y^2/2\) term has maximum parameter degree \(2d-2\); \(BXY\) has degree at most \(1+2(d-1)-1=2d-2\); and the four cubic types \(X^3,X^2Y,XY^2,Y^3\) have degree at most \(1,2d-4,2d-3,2d-2\), respectively, when present in physical degree \(d\). Pure-\(X\) constant, linear, and quadratic terms cause no exception.

These upper bounds are attained already for \(N=M=1\): take
\[
\mathcal A=Y^2/2+bXY+cY^3/3.
\]
The branch coefficients are
\[
Y_e=-\operatorname{Cat}_{e-1}b^e c^{e-1}X^e,
\]
and stationarity gives \(\partial_X\mathcal A(X,Y(X))=bY(X)\), hence
\[
\Gamma_d=-\frac{\operatorname{Cat}_{d-2}}d\,b^dc^{d-2}X^d
\quad(d\ge2).
\]
Its parameter degree is exactly \(2d-2\).

**Cost.** With an explicit dense cubic, the recursion requires at most \(O((N+M)^3(d+1)^2)\) arithmetic nodes, using shared homogeneous-component arrays: for each quadratic monomial and each output degree, sum over its two homogeneous indices; the total number of index pairs over degrees at most \(d\) is \(O(d^2)\). The final cubic evaluation at degree \(d\) has \(O(d^2)\) degree triples per cubic monomial. Coefficients can be treated jointly as input variables, so this is also a uniform circuit in \((a,X)\). Specialized action parameters only reduce the requirement. No polynomiality promise for the entire critical value is needed to compute this finite homogeneous component.

**Coverage quantifiers.** Every homogeneous degree-\(d\) output of a circuit with at most \(m\) nonscalar products lies in \(\operatorname{im}\Gamma_{N,2m,d}\): construct its forward/reverse action, translate its seed, perform the constant congruence, and, if its actual cost is below \(m\), append independent \(w^2/2\) terms until the auxiliary dimension is \(2m\). The original critical value is the polynomial output, so taking \(H_d\) recovers it. Conversely every point of \(\operatorname{im}\Gamma_{N,M,d}\) has a circuit of the polynomial bound above, regardless of whether its full critical value is polynomial. This gives an exact polynomial-overhead parameterization of VP families, not a lower bound and not a linear equality between auxiliary dimension and multiplicative complexity.

**Stronger polynomial factorization for circuit families.** I also independently checked the model branch's explicit uniform normalization. For a circuit family with polynomial operand coefficients, its seed is polynomial in the original parameters and its auxiliary seed Hessian is
\[
K_0=\begin{pmatrix}R_0&-D_0^T\\-D_0&0\end{pmatrix},
\]
where \(D_0\) is unitriangular. Thus \(D_0^{-1}\) is polynomial at every specialization. Set \(S=D_0^{-T}R_0D_0^{-1}\), which is symmetric, and substitute
\[
\delta z=D_0^{-1}\xi,\qquad
\delta\lambda=\eta'+S\xi/2.
\]
The quadratic form becomes \(-\eta'^T\xi\): the two terms \(\xi^TS\xi/2\) cancel. The fixed change
\[
\xi=(U+iV)/\sqrt2,\qquad \eta'=(-U+iV)/\sqrt2
\]
then gives \((U^TU+V^TV)/2\). All new cubic coefficients are polynomial functions of the circuit parameters. Therefore the whole circuit family's homogeneous output map factors polynomially through \(\Gamma\), including at every specialization. This uses the special triangular lift and does not contradict the warning about arbitrary regular actions.

**Sharper cost after coefficient specialization.** In the nonscalar model, fixed action coefficients are scalars, so every tensor contraction with them is a free linear operation. One can share all products \(X_iX_j\), all \(X_i(Y_r)_j\), and all \((Y_u)_i(Y_v)_j\) with \(u+v\le d\). These cost respectively \(O(N^2)\), \(O(NMd)\), and \(O(M^2d^2)\). They suffice for every branch recurrence. For the final action term \(XY^2\), contract the shared \(YY\) products first and then multiply by each \(X_i\), costing at most \(N\) further products. For \(Y^3\), group by the third grade/component and multiply that \(Y\) entry by a free linear combination of shared \(YY\), costing \(O(Md)\). Group a pure cubic in \(X\) as \(\sum_iX_iq_i(X)\), using the shared \(XX\) products and at most \(N\) more products. Thus
\[
\operatorname{MC}(\Gamma_{N,M,d}(a))
=O(N^2+NMd+M^2d^2)=O(N^2+M^2d^2).
\]
This is a specialized nonscalar bound; when all coefficient parameters are charged as variables, the free-contraction argument no longer applies. The preceding polynomial ordinary-size bound remains the appropriate global statement.

**Remaining representation caveat.** The target coefficient space \(W_d\) may have dimension \(\binom{N+d-1}{d}\), which is exponential. A compact generating circuit for \(\Gamma(a)(X)\) has been proved; a polynomial-time algorithm listing or extracting every coordinate has not. Passing to this universal coefficient map therefore does not itself make the separating equation or permanent nonmembership easier to prove.

### Cross-branch proof audit: full-support square-zero control

The representation branch proposes, for \(n\ge4\),
\[
g_n=\sum_{r\in\mathbb Z/n\mathbb Z}\prod_i x_{i,i+r},
\qquad h_n=g_n+2\det_n.
\]
I independently checked its proof, rather than using its finite tests as evidence. The conclusion is valid: \(h_n\) is concise, has full matching support, has a polynomial circuit, and its square-zero cone has dimension \(n\), with exactly the same \(2n\) top-dimensional coordinate row and column components as permanent for \(n\ge4\).

Here is the decisive proof detail. Fix two edges of one cyclic matching and set \(A=a_{ij}a_{k\ell}\), \(B=a_{i\ell}a_{kj}\). A residual matching monomial in \((\sum a_{ij}\partial_{ij})^2h_n/2\) can arise only from these two diagonal completions: its missing rows and columns force the differentiated pair. The cyclic completion gives a coefficient row \((1+2s,-2s)\), where \(s\) is the cyclic matching's determinant sign. Each diagonal has at most one cyclic completion, since even one edge determines a cyclic offset. For \(n\ge5\), an unmodified remaining completion exists and gives \((2s',-2s')\); the two rows have determinant \(-2s'\ne0\). For \(n=4\), if both possible completions are exceptional, the second row is \((-2s,1+2s)\), giving determinant \(1+4s\in\{5,-3\}\). Thus \(A=B=0\), and all within-cyclic-block pair products vanish. This proves that the square-zero cone of \(h_n\) is
\[
\mathcal Z_2(A_{g_n})\cap\{a:\operatorname{rank}a\le1\}.
\]
A rank-one matrix has rectangular support \(R\times C\); the cyclic-block condition forces all differences \(j-i\) there to be distinct, hence \(|R||C|\le n\). If both support sizes are at least two, the rank-one cone has dimension \(|R|+|C|-1\le n-1\). Only full row and column spaces attain dimension \(n\). This is a particularly strong adversarial control because neither inactive variables nor missing matching coefficients explain away the failure. It does not identify the entire square-zero scheme with permanent's, and it does not disprove every refined scheme invariant.

The gradient-cost and cubic-action statements genuinely retain a common computation; they replace an unsupported small-controller expectation by actual constructions. The apolar counterexamples show that a natural determinant/permanent distinction does not yet constrain arbitrary small circuits, even under exact output support.

The remaining substantive problem is to construct a budget-sensitive invariant of actual joint transitions or of the cubic implicit presentation that:

- is forced by every circuit of the declared budget, with all profiles and cancellation allowed;
- survives or correctly tracks coordinate changes, auxiliary stabilization, and the relevant support condition;
- is violated by permanent in a parameter range that grows with \(n\) and the budget;
- is not merely raw Hessian rank, apolar dimension, a Betti count, or the existence of nonlinear relations.

No such invariant is established by this audit. In particular, no new superpolynomial lower bound, VP/VNP separation, or general border lower bound follows.

## 10. Source ledger and status

| Source | Exact use | Status |
|---|---|---|
| Baur–Strassen, 1983, https://web.vu.lt/mif/s.jukna/tropical/Baur-Strassen.pdf | Theorems 1–2: joint differentiation costs | Literature theorem; division-free proof reconstructed |
| Alper–Rowlands, https://arxiv.org/pdf/1709.09286 | Theorem 1.2, Theorem 2.2, Section 1.2 | Literature syzygy formulas and explicit absence of a complexity theorem there |
| https://arxiv.org/abs/2506.19604 | Newton/Hensel lifting context | Adjacent literature; converse proof supplied independently |
| https://arxiv.org/abs/1710.09502 | Rank-method barriers | Scope reminder only; not used as a blanket obstruction to nonlinear certificate methods |

The tensor-product and Koszul arguments are elementary standard constructions. The cubic-action equivalence is reconstructed here; priority is unassessed. Exact finite-field and rational tests in `tests/r7_audit_exact.py` corroborate finite formulas; finite computations do not replace the general proofs.
