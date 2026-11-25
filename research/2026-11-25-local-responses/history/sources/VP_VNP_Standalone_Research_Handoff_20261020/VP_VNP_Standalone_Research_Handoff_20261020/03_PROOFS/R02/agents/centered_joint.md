# Centered universal arithmetic circuits, exact joint gluing, and parse-flow multiplicities

Owner: `centered_joint`. Date: 2026-10-16. Work over \(\mathbb C\), division-free circuits. All affine operations are free; only nonscalar products are charged. This note proves exact normal-form and coefficient-map statements, including cancellation and reuse. It does not prove a superpolynomial general-circuit lower bound. Elementary statements below are not claimed to be new classical circuit results.

## 1. Exact budget-preserving centering

Let \(x=(x_1,\ldots,x_N)\). An arithmetic straight-line program with at most \(m\) charged products can be written
\[
g_i=u_i v_i,\qquad
u_i,v_i\in\operatorname{span}_{\mathbb C}\{1,x_1,\ldots,x_N,g_1,\ldots,g_{i-1}\},
\]
with the output in the same affine span after gate \(m\). This formulation covers all topologies, arbitrary complex constants, free affine cancellation, and arbitrary fan-out.

**Theorem 1 (centered normal form, same product budget).** There are polynomials \(h_1,\ldots,h_m\), each vanishing to order at least two at the origin, such that
\[
h_i=
\left(L_i(x)+\sum_{t<i}b_{it}h_t\right)
\left(M_i(x)+\sum_{t<i}e_{it}h_t\right),                 \tag{1.1}
\]
and every original intermediate quantity, including the output, is an affine combination of \(1,x_1,\ldots,x_N,h_1,\ldots,h_m\). At most one charged multiplication is used per displayed \(h_i\).

**Proof.** Proceed in the original product order. Suppose previous \(g_t\)'s have already been expressed in the indicated affine span. Hence \(u_i,v_i\) have such expressions. Put \(a_i=u_i(0)\), \(c_i=v_i(0)\), and replace the product by
\[
h_i=(u_i-a_i)(v_i-c_i).
\]
Both factors have zero constant term. Since previous \(h_t(0)=0\), they have exactly the form appearing in (1.1). The original product is recovered by free affine operations:
\[
g_i=h_i+a_i v_i+c_i u_i-a_i c_i.                         \tag{1.2}
\]
All quantities on the right other than \(h_i\) belong to the earlier affine span. Thus the induction and budget preservation are exact. If a factor is identically zero the corresponding product is redundant, which only reduces cost. No independence assumption is made on the operands; \(u_i=v_i\), and all other reuse, are allowed. \(\square\)

For \(d\ge2\), define the universal projected map
\[
\Psi_{m,N,d}(\ell,b,e,k)
=\left[\sum_{i=1}^{m} k_i h_i\right]_{[d]},             \tag{1.3}
\]
where \(L_i(x)=\ell_{i,+}\cdot x\), \(M_i(x)=\ell_{i,-}\cdot x\), and all displayed parameters are independent formal coordinates.

The parameter counts are
\[
2mN\quad\text{vector coordinates},\qquad
m(m-1)\quad\text{internal edge weights},\qquad
m\quad\text{output weights},
\]
so the total is \(r=2mN+m^2\). At \(m=0,d\ge2\), the map is zero. Degree \(d=1\) must be handled separately because arbitrary linear forms are free.

### Exact coverage versus homogeneous projection

Let \(\mathscr C^{\rm proj}_{m,N,d}\) be the set of degree-\(d\) homogeneous components of outputs of circuits of charged cost at most \(m\). Then
\[
\operatorname{im}\Psi_{m,N,d}=\mathscr C^{\rm proj}_{m,N,d}. \tag{1.4}
\]
The forward inclusion follows because each parameter specialization executes at most \(m\) products before extracting its component. The reverse inclusion follows from Theorem 1. In particular all *homogeneous outputs* of cost at most \(m\) are included. However, (1.4) does **not** say that every projected output itself has cost at most \(m\).

**Strict example.** \((1+x)^8\) uses three squarings, but its degree-seven component \(8x^7\) needs four products. With three products, the first has degree at most two. If the second has degree at most three, the third has degree at most six. If the second has degree four, it is the only available degree-four quantity, so each factor in the third product has degree either four or at most two. The product has degree eight or at most six, and the earlier outputs cannot cancel its unique degree-eight term. Thus no three-product output has degree seven. Four products suffice for \(x^7\): \(x^2,x^3,x^6,x^7\).

The projected class is a safe **supermodel** for lower bounds: an equation on it is an equation on every actual homogeneous small-circuit output. Membership in it does not give a same-budget homogeneous implementation. Ordinary circuit conversion and homogeneous extraction retain only polynomial overhead when \(N,d,m\) are polynomially bounded.

## 2. Exact parameter trigrading

**Theorem 2.** Every coefficient of \(\Psi_{m,N,d}\) is homogeneous of degrees
\[
\boxed{(d,\ d-2,\ 1)}                                \tag{2.1}
\]
in, respectively, the vector parameters \(\ell\), the internal scalar weights \((b,e)\), and the output weights \(k\). Thus its combined vector/scalar bidegree is \((d,d-1)\), and total parameter degree is \(2d-1\).

**Proof.** Unfold a term of \(h_i\) as a rooted full binary tree. At a factor port, either choose its linear form, giving one leaf, or choose an earlier \(h_t\), giving one scalar edge weight and another product vertex. A degree-\(d\) tree has exactly \(d\) linear leaves and \(d-1\) product vertices. Exactly \(d-2\) of the vertices are nonroot, and each is reached by one internal scalar edge. The output coefficient contributes one \(k_i\). Reuse repeats parameter labels; it does not change the counts. Specializing parameters may cause cancellation but cannot invalidate the universal homogeneous identity. \(\square\)

For the certificate lift \(F_D=\Psi^{\otimes D}\), all three degrees are multiplied by \(D\). In particular it has a unique polynomial linearization
\[
C_{m,d,D}:\operatorname{Sym}^{dD}(V\otimes\mathbb C^{2m})
\otimes\operatorname{Sym}^{(d-2)D}(\mathbb C^{m(m-1)})
\otimes\operatorname{Sym}^{D}(\mathbb C^m)
\longrightarrow\operatorname{Sym}^{D}(\operatorname{Sym}^{d}V), \tag{2.2}
\]
with the usual harmless factorial factors determined by the chosen polarization convention. Its image is exactly
\[
\mathcal S_{m,D}=\operatorname{span}\{q^{\otimes D}:q\in\mathscr C^{\rm proj}_{m,N,d}\}. \tag{2.3}
\]
Polynomial coefficient extraction and evaluation have the same linear span over an infinite field, proving (2.3). Equation (2.2) is \(GL(V)\)-equivariant: simultaneously rotate all vector parameters and all physical variables.

## 3. Exact common-parameter coefficient and Gaussian rules

Work in a single common polynomial ring \(\mathbb C[\theta]\), containing every vector and scalar parameter. For a vector-valued polynomial
\[
P(\theta)=\sum_\alpha P_\alpha\theta^\alpha,
\]
retain the full labeled coefficient array. If \(Q=\sum_\beta Q_\beta\theta^\beta\), and \(\mu\) is physical polynomial multiplication, then
\[
(PQ)_\gamma=\sum_{\alpha+\beta=\gamma}\mu(P_\alpha,Q_\beta). \tag{3.1}
\]
The sum is coherent. Replacing shared parameters by separate coordinates changes the equation.

For independent standard circular complex Gaussian parameters, \(h_\alpha(\theta)=\theta^\alpha/\sqrt{\alpha!}\) is an orthonormal Bargmann basis. If \(v_\alpha=\sqrt{\alpha!}P_\alpha\), then
\[
\Sigma_P=\mathbb E|P(\theta)\rangle\langle P(\theta)|
=\sum_\alpha|v_\alpha\rangle\langle v_\alpha|,
\quad\operatorname{ran}\Sigma_P=\operatorname{span}_\alpha P_\alpha. \tag{3.2}
\]
The normalized product rule is
\[
v^{PQ}_\gamma=\sum_{\alpha+\beta=\gamma}
\sqrt{\frac{\gamma!}{\alpha!\beta!}}\,\mu(v^P_\alpha,v^Q_\beta). \tag{3.3}
\]
With independent real Gaussian parameters, use the exact Hermite product formula
\[
\mathrm{He}_\alpha\mathrm{He}_\beta
=\sum_{r\le\min(\alpha,\beta)}
r!\binom\alpha r\binom\beta r\,
\mathrm{He}_{\alpha+\beta-2r}.                           \tag{3.4}
\]
The two bases give identical coefficient spans, but different nonzero Gram weights. The holomorphic version is simpler for exact circuit algebra. Under simultaneous \(U(N)\) rotations of the \(2m\) independent circular Gaussian vector parameters, their joint law is unchanged. Therefore the universal Gram is already \(U(N)\)-invariant; a further Haar twirl is unnecessary.

### Why marginal Grams do not close

Scalar random polynomials \(P=z,Q=z\) and \(P=z,Q=w\), with independent standard circular \(z,w\), have identical marginal second moments. Nevertheless
\(\mathbb E|z^2|^2=2\) and \(\mathbb E|zw|^2=1\). The common-parameter arrays, or equivalent joint lifts, are indispensable. Likewise, individual coefficient spans cannot distinguish two occurrences of the same intermediate result from independently chosen results in that span.

## 4. Exact finite joint recursion

Write \(h_{i,[a]}\) for the degree-\(a\) homogeneous component, zero for \(a<2\). The factor components are
\[
A_{i,[1]}=L_i,\qquad A_{i,[a]}=\sum_{t<i}b_{it}h_{t,[a]}\ (a\ge2),
\]
and similarly \(B_{i,[1]}=M_i\), \(B_{i,[a]}=\sum_{t<i}e_{it}h_{t,[a]}\). Then
\[
h_{i,[a]}=\sum_{u=1}^{a-1}\mu(A_{i,[u]},B_{i,[a-u]}).    \tag{4.1}
\]
All arrays in (4.1) use (3.1), so shared labels remain shared.

For a demand profile \(\kappa=(\kappa_{i,a},\kappa_p)\), also allowing the port linear forms \(\ell_p\cdot x\) as frontier vertices of degree one, define the joint lift
\[
J_\kappa(\theta)=\left(\bigotimes_{i,a}
h_{i,[a]}(\theta)^{\otimes\kappa_{i,a}}\right)
\otimes\left(\bigotimes_p(\ell_p\cdot x)^{\otimes\kappa_p}\right).
\]
The complete collection of labeled coefficient arrays of \(J_\kappa\) with
\[
\sum_{i,a}a\kappa_{i,a}+\sum_p\kappa_p\le dD            \tag{4.2}
\]
is closed under reverse substitution needed to compute \(F_D\). Expanding \(D\) copies of \(\sum_i k_i h_{i,[d]}\) first distributes output demands. Reverse (4.1) for every occurrence. Degree splits \(a=u+(a-u)\) preserve the weighted demand (4.2). Multiple references to the same \((i,a)\) add their demands. Copy splitting is a linear operation on the already lifted space:
\[
\Delta_{r,s}:\operatorname{Sym}^{r+s}W_a\to
\operatorname{Sym}^{r}W_a\otimes\operatorname{Sym}^{s}W_a,
\quad q^{\otimes(r+s)}\mapsto q^{\otimes r}\otimes q^{\otimes s}.
\]
No cloning map \(q\mapsto q\otimes q\) on the original space is asserted. Square reuse requires the higher joint demand from the beginning.

**Theorem 3 (exact joint closure).** Reverse substitution through the centered graph computes the universal lifted coefficient map by finite sums of \(GL(V)\)-equivariant linear maps and exact common-parameter fusion, using only joint demands satisfying (4.2). It retains every cancellation and every repeated intermediate quantity. It is not an efficient algorithm claim: the number and dimensions of the joint spaces can be very large, and taking marginal spans generally enlarges the admissible space.

## 5. Parse-flow conservation and its exact source

There are \(2m\) ports \(p=(i,+),(i,-)\). A parse tree chooses, at each occurrence of a port, either one leaf of color \(p\), or one scalar-weighted edge to an earlier gate \(t<i\).

For a forest of \(D\) output trees, let

* \(\alpha_p\): number of leaves of port color \(p\);
* \(\beta_{p,t}\): number of uses of scalar edge \(p\to t\);
* \(\rho_i\): number of output roots at gate \(i\);
* \(\nu_i\): number of gate-\(i\) occurrences.

Every forest satisfies
\[
\nu_i=\rho_i+\sum_{j>i,\epsilon}\beta_{(j,\epsilon),i},
\qquad
\alpha_{i,\epsilon}+\sum_{t<i}\beta_{(i,\epsilon),t}=\nu_i. \tag{5.1}
\]
In particular
\[
|\rho|=D,\quad |\alpha|=dD,\quad |\beta|=(d-2)D,
\quad\sum_i\nu_i=(d-1)D.                               \tag{5.2}
\]
The scalar occupation pair \((\beta,\rho)\) uniquely determines all port leaf degrees \(\alpha\).

### Crucial exactness condition: every root has degree d

An aggregate nonnegative solution of (5.1)-(5.2) is **not by itself** the exact feasible set. A forest could have roots with different leaf counts whose sum is \(dD\). For \(F_D=\Psi_d^{\otimes D}\), every root must separately have \(d\) leaves.

Define \(\mathfrak F_{m,d,D}\) as the aggregate flows admitting a decomposition into \(D\) nonnegative single-root flows, each with exactly \(d\) leaves. Equivalently, temporarily retain an output-copy label \(a=1,\ldots,D\), impose (5.1) per label with \(\sum_i\rho_{i,a}=1\) and \(\sum_p\alpha_{p,a}=d\), then add over \(a\). Given a single-root integral flow, one constructs a parse tree by decreasing gate order: distribute its \(\nu_i\) slots at each port among leaf choices and earlier-gate choices according to the prescribed counts. Acyclicity guarantees termination, and incoming multiplicities are exactly the new gate demands. Thus this definition is exact.

There is also a torus interpretation. Introduce port scales \(r_p\) and gate scales \(t_i=r_{i,+}r_{i,-}\). Set
\[
\ell_p\mapsto r_p\ell_p,\quad
b_{p,t}\mapsto r_p t_t^{-1}b_{p,t},\quad
k_i\mapsto t_i^{-1}k_i.
\]
Then \(h_i\mapsto t_i h_i\) and \(\Psi\) is unchanged. Equations (5.1) are exactly the zero-weight conditions for this port gauge torus. Gauge weight alone does not impose the per-root degree condition.

For each feasible scalar occupation pair \(f=(\beta,\rho)\), extract its coefficient in \(F_D\) and polarize the leaf vectors. This gives a natural equivariant map
\[
B_f:\bigotimes_{p}\operatorname{Sym}^{\alpha_p(f)}V
\longrightarrow\mathcal H_D=\operatorname{Sym}^{D}(\operatorname{Sym}^{d}V). \tag{5.3}
\]
The map sums **all** parse forests with the same scalar occupations, coherently. Different forests sharing a scalar monomial cannot generally be separated by scalar interpolation. Thus
\[
\boxed{\mathcal S_{m,D}=\sum_{f\in\mathfrak F_{m,d,D}}\operatorname{im}B_f.} \tag{5.4}
\]
This is an exact finite combinatorial description of the coefficient span, not merely a superset. Replacing \(B_f\) by separate images of each forest is generally an upper relaxation and may destroy genuine equations.

Let \(K_{\lambda,\alpha}\) denote the Kostka multiplicity of \(S_\lambda V\) in \(\bigotimes_p\operatorname{Sym}^{\alpha_p}V\). Schur decomposition of (5.4) gives exact multiplicity maps
\[
b_{\lambda,f}:(S_\lambda\mathbb C^{2m})_{\alpha(f)}\to M_{\lambda,d,D},
\qquad
\mathcal R_{\lambda,m,D}=\sum_f\operatorname{im}b_{\lambda,f}, \tag{5.5}
\]
and the rigorous capacity bound
\[
\dim\mathcal R_{\lambda,m,D}
\le\min\left\{\dim M_{\lambda,d,D},\sum_f K_{\lambda,\alpha(f)}\right\}. \tag{5.6}
\]
All \(\lambda\) have at most \(2m\) rows. This cutoff is the familiar essential-variable/Hessian restriction: every centered output depends on at most \(2m\) linear forms. For permanent with \(n\ge2\), whose first derivatives are linearly independent, it yields only \(m\ge n^2/2\). Once \(2m\ge N\), the row cutoff is vacuous. Scalar conservation alone does not yet give a stronger VP-scale restriction.

## 6. A precise failure of coarse flow capacity, and the missing automorphism

Take \(m=2,d=4,D=3,N=2\). The degree-four output is
\[
\Psi_{2,2,4}=k_2 b_{21}e_{21}(L_1M_1)^2.
\]
The unique scalar occupation is \(\rho_2=3\), \(\beta_{(2,+),1}=\beta_{(2,-),1}=3\), and the only leaf degrees are \(\alpha_{1,+}=\alpha_{1,-}=6\). Thus the coarse domain is
\[
\operatorname{Sym}^{6}V\otimes\operatorname{Sym}^{6}V
=\bigoplus_{r=0}^{6}S_{(12-r,r)}V.
\]
It contains every summand of \(\operatorname{Sym}^{3}(\operatorname{Sym}^{4}V)\), including \((9,3)\), so (5.6) alone misses the known annihilating channel.

However the actual \(B_f\) is invariant under \(L_1\leftrightarrow M_1\), so it factors through \(\operatorname{Sym}^{2}(\operatorname{Sym}^{6}V)\). The swap acts on the Clebsch-Gordan channel \((12-r,r)\) by \((-1)^r\): a highest-weight expression uses the alternating determinant \(r\) times. The odd channel \(r=3\), namely \((9,3)\), is therefore killed. This recovers the cubic Hessian-Jacobian certificate in the Round 1 full-budget example.

This isolates the next genuine structure question: can one classify automorphisms and coherent routing relations of the maps \(B_f\) at growing budget, and show a permanent direction violates their common image? Merely counting feasible flows or their input multiplicities is insufficient even in the first successful finite example.

## 7. A closed scalable but weak full-budget family

**Theorem 4 (maximum-degree outputs).** If \(d=2^m\), then the degree-\(d\) homogeneous outputs obtainable with at most \(m\) products, and their degree-\(d\) projected supermodel, are exactly
\[
\{c(LM)^{2^{m-1}}:c\in\mathbb C,\ L,M\text{ linear}\}.  \tag{7.1}
\]

**Proof.** Before gate \(i\), degree is at most \(2^{i-1}\). To attain degree \(2^m\), the last product must multiply two degree-\(2^{m-1}\) quantities. The only available source of that degree is the immediately preceding gate, so its leading form is squared up to a scalar. The same reasoning iterates backwards to the first product, whose leading form is \(LM\). Conversely compute \(LM\), then square \(m-1\) times. Lower-degree cancellation cannot change the unique degree-\(2^m\) leading term. \(\square\)

For binary forms \(p=u^t\), \(u\) quadratic and \(d=2t\), put \(H(p)=p_{xx}p_{yy}-p_{xy}^2\). The matrix adjugate identity gives
\[
H(u^t)=t^2(2t-1)\det(\operatorname{Hess}u)\,u^{2t-2}. \tag{7.2}
\]
Indeed \(\operatorname{Hess}(u^t)=t u^{t-2}[(t-1)\nabla u\nabla u^T+u\operatorname{Hess}u]\), and \(\nabla u^T\operatorname{adj}(\operatorname{Hess}u)\nabla u=2u\det(\operatorname{Hess}u)\). Hence the cubic coefficient covariant
\[
T(p)=p_x H(p)_y-p_y H(p)_x
\]
vanishes on all (7.1). But for \(p=x^d+y^d\),
\[
T(p)=d^3(d-1)^2(d-2)
\left(x^{2d-3}y^{d-3}-x^{d-3}y^{2d-3}\right)\ne0
\quad(d\ge4).                                         \tag{7.3}
\]
Consequently
\[
\operatorname{MC}(x^{2^m}+y^{2^m})\ge m+1\quad(m\ge2). \tag{7.4}
\]
The upper bound \(2m-1\) follows by computing \(a=x^{2^{m-1}}\), \(b=y^{2^{m-1}}\) in \(2m-2\) products and using \((a+ib)(a-ib)=a^2+b^2\) for the last product. Thus the lower and upper bounds agree for \(m=2\), but no equality is asserted for general \(m\).
Representation-theoretically, at \(D=3\) the target covariant is \(S_{(3d-3,3)}\). It occurs once in \(\operatorname{Sym}^{3}(\operatorname{Sym}^{d}\mathbb C^2)\) for \(d\ge3\) (the restricted partition multiplicities at weights two and three differ by one). The two-port source is symmetric under exchange, while this channel has odd determinant exponent three, so it is killed.

This is a genuine scalable full-budget classification and end-to-end FRO certificate family, but it gives only a logarithmic cost lower bound. Its degree \(d=2^m\) grows exponentially in the budget, exactly the opposite regime from the superpolynomial-budget VP objective. It is therefore a calibration of coherent-flow automorphism constraints, not progress towards a superpolynomial permanent lower bound by itself.

### A degree gap and an infinite projection caveat

For \(m\ge2\), every output of at most \(m\) products has total degree either \(2^m\) or at most \(3\cdot2^{m-2}\). Prove by induction: if the preceding maximum is below \(2^{m-1}\), the induction hypothesis bounds it by \(3\cdot2^{m-3}\); the last product then has degree at most \(3\cdot2^{m-2}\). If that maximum equals \(2^{m-1}\), only gate \(m-1\) has that degree, so each last operand has degree either \(2^{m-1}\) or at most \(2^{m-2}\). Their product is either degree \(2^m\) or at most \(3\cdot2^{m-2}\). The highest degree term cannot be canceled by earlier outputs. The base case \(m=2\) is immediate.

Thus for every integer \(d\) strictly between \(3\cdot2^{m-2}\) and \(2^m\), the degree-\(d\) component of \((1+x)^{2^m}\) lies in the projected \(m\)-product class but has actual multiplicative complexity greater than \(m\). This makes the projection distinction unavoidable, even for one variable.

## 8. Status for the main problem

The following are closed in this note: same-budget centering, low-degree universal coefficient map, exact common-parameter joint recursion, exact parse-flow source and range theorem, a finite demonstration that coarse flow support misses a true equation, and a weak scalable full-budget automorphism certificate.

The remaining central implication is not closed:
\[
\text{general growing product budget}\Rightarrow
\text{proper coherent-flow multiplicity subspace containing all outputs}
\Rightarrow\operatorname{per}_n^{\otimes D}\text{ lies outside}.
\]
At polynomial budgets \(m=n^k\), flow counting alone and fixed-degree probes do not establish this implication. Any purported gain must retain actual routing-map relations and be converted into an explicit lower bound as a function of \(n\).

## 9. Filtered prefix ideals: an exact scalable necessary condition

This section was independently obtained by the root and this agent. It strengthens the uncosted split-quadratic strength bound, but the cofactor-generation information remains indispensable.

Put \(q_i=L_iM_i\), and write the right factor of gate \(i\) as
\[
v_i=M_i+\sum_{t<i}e_{it}h_t.
\]
The following triangular identity is exact:
\[
h_i=q_i+\sum_{t<i}(b_{it}v_i+e_{it}L_i)h_t.              \tag{9.1}
\]
Let \(K_{it}=b_{it}v_i+e_{it}L_i\) for \(t<i\) and zero otherwise. Then
\[
H=Q+KH,\qquad H=(I-K)^{-1}Q=(I+K+\cdots+K^{m-1})Q.    \tag{9.2}
\]
The inverse exists over the ordinary commutative polynomial ring because \(K\) is strictly lower triangular. Its entries may depend on the already computed \(h_t\)'s; this causes no algebraic difficulty, but it records computational structure that must not be discarded.

For every prefix \(s\), equations (9.1)-(9.2) give equality of ideals
\[
I_s=(q_1,\ldots,q_s)=(h_1,\ldots,h_s).                  \tag{9.3}
\]
The ideal \(I_s\) is homogeneous in physical variables because the \(q_i\)'s are homogeneous split quadratics, even though the \(h_i\)'s may be nonhomogeneous.

**Theorem 5 (filtered prefix-ideal constraint).** For \(1\le s\le m\) and \(d\ge2\),
\[
\boxed{\Psi_{m,N,d}\in I_s^{r_s(d)},\qquad
r_s(d)=\max\left\{0,\left\lceil
\frac{d-2^{m-s}}{2^s-1}\right\rceil\right\}.}           \tag{9.4}
\]

**Proof.** Temporarily treat the first \(s\) gate outputs as formal atoms \(z_t\). The remaining \(m-s\) products generate an output of symbolic degree at most \(T=2^{m-s}\) in the original linear inputs and those atoms. Equivalently, cut a parse tree at its first encounters with prefix gates: the outside-prefix tree has depth at most \(m-s\), so at most \(T\) frontier atoms. A term using \(a\) prefix atoms and \(b\) linear atoms satisfies \(a+b\le T\). Upon restoring \(z_t=h_t\), every prefix atom has physical degree at most \(2^s\); the term therefore has physical degree at most
\[
a2^s+b\le T+a(2^s-1).
\]
If \(a<r_s(d)\), this upper bound is strictly less than \(d\), so the term contributes no degree-\(d\) component. Every remaining term contains at least \(r_s(d)\) prefix atoms and lies in \(I_s^{r_s(d)}\) by (9.3). Since the ideal power is homogeneous, taking the degree-\(d\) component preserves membership. Output roots in the prefix are single atoms and satisfy the same bound. \(\square\)

Taking \(r_s\ge1\) at \(s=m-\lceil\log_2d\rceil+1\) recovers
\[
\Psi_{m,N,d}\in(q_1,\ldots,q_{m-\lceil\log_2d\rceil+1})
\]
whenever \(m\ge\lceil\log_2d\rceil\). At \(s=1\), (9.4) says the explicit power
\[
(L_1M_1)^{\max\{0,d-2^{m-1}\}}\quad\text{divides }\Psi_{m,N,d}. \tag{9.5}
\]
For \(m=3,d=6\), this gives a square of a split quadratic as a factor; for \(m=3,d=8\), it gives its fourth power and recovers Theorem 4. The code checks the full universal skeleton using a formal marker \(\tau\) for each prefix occurrence, so the check retains all terms rather than testing sampled values.

### Why ideal flags alone cannot solve the VP-scale objective

For \(m\gg\log d\), early prefixes have \(2^{m-s}\ge d\) and hence \(r_s(d)=0\). The first nontrivial prefix is already almost the full budget. Its ideal may have enough generators to contain the target by elementary decompositions. Higher powers do not repair this if the earlier prefix is already much larger than \(\log d\).

More formally, suppose any target \(p\) lies in an ideal of \(R\) split quadratics. Choose \(m=R+\lceil\log_2d\rceil\), append zero split quadratics after the first \(R\), and assume \(2^R\ge d\). For \(s\le R\), one has \(2^{m-s}\ge d\), so (9.4) asks only \(r_s=0\). For \(s>R\), one has \(I_s=I_R\), and \(0\le r_s\le1\) because \(d-2^{m-s}\le d-1\le2^R-1<2^s-1\). Thus every constraint (9.4) is satisfied by this artificial flag. The flag does not furnish the cofactors as small circuits.

Permanent lies in an ideal of only polynomially many split quadratics, for example by two-row expansion
\[
\operatorname{per}_n(X)=\sum_{j\ne k}x_{1j}x_{2k}
\operatorname{per}_{n-2}(X_{\widehat{1,2},\widehat{j,k}}),
\]
with \(R=n(n-1)\). Therefore the pure ideal-power-flag relaxation admits permanent at \(m=O(n^2)\), regardless of its actual arithmetic circuit complexity. Any superpolynomial-budget use must preserve restrictions on the cofactors and their *joint generation* from (9.1)-(9.2), rather than retaining the ideals alone.

## 10. Exact cofactor-generation grammar, cubic flags, and quartic compatibility

The root proposed the cubic flag characterization below; this agent independently audited its converse and derived the full-degree recursion and local compatibility identity.

Define the strictly lower triangular matrix of linear forms
\[
A_{it}=e_{it}L_i+b_{it}M_i\quad(t<i),
\]
and the lower triangular bilinear operation
\[
\mathcal B_i(U,V)=\left(\sum_{t<i}b_{it}U_t\right)
                  \left(\sum_{t<i}e_{it}V_t\right).
\]
Let \(H_{[a]}=(h_{1,[a]},\ldots,h_{m,[a]})^T\). Directly expanding the two factors of a gate yields
\[
H_{[2]}=Q,\qquad
H_{[a]}=A H_{[a-1]}+
\sum_{u=2}^{a-2}\mathcal B(H_{[u]},H_{[a-u]})\quad(a\ge3). \tag{10.1}
\]
Equivalently, the physical-degree generating polynomial satisfies
\[
H(z)=z^2 Q+z A H(z)+\mathcal B(H(z),H(z)).                \tag{10.2}
\]
Triangular gate order makes this a finite polynomial construction, not a convergence assertion. The same arrays \((b,e)\) occur in both \(A\) and \(\mathcal B\).

Formula (10.1) reorganizes parse trees into leaves \(Q\), unary vertices \(A\), and ordered binary vertices \(\mathcal B\). A term with \(r\) quadratic leaves has \(d-2r\) unary vertices and \(r-1\) binary vertices. Thus its scalar internal degree is \((d-2r)+2(r-1)=d-2\), agreeing with Theorem 2. This is an exact costed grammar; treating each cofactor independently discards the common local coefficients.

### Exact cubic projected class at every budget

From \(H_{[3]}=AQ\),
\[
\Psi_{m,N,3}=\sum_{t<m}q_t C_t,
\qquad
C_t\in\operatorname{span}\{L_i,M_i:i>t\}.               \tag{10.3}
\]
Conversely, any data of the form (10.3) are realized by the projected universal \(m\)-product map: set all \(k_i=1\), express each \(C_t\) as a linear combination of the later \(L_i,M_i\), and choose the independent \(e_{it},b_{it}\) to be those coefficients. Degree-three components are linear in these weights, and the quadratic components remain exactly \(q_t\), so no additional compatibility is needed. Hence (10.3) is an exact characterization, retaining a triangular linear-space flag that ordinary split-quadratic strength does not record. It is a fixed-degree statement and does not by itself address VP versus VNP.

There is an explicit coefficient/Gram realization. Introduce a scalar coordinate \(c_{t,i,\epsilon}\) for each \(t<i\) and \(\epsilon\in\{+,-\}\), and set
\[
w_{t,i,\epsilon}(\ell)=L_tM_t\,\ell_{i,\epsilon},\qquad
T_\ell c=\sum_{t<i,\epsilon}c_{t,i,\epsilon}w_{t,i,\epsilon}.
\]
This parameterizes exactly (10.3). Its \(D\)-lift has the equivariant source
\[
\operatorname{Sym}^{3D}(V\otimes\mathbb C^{2m})
\otimes\operatorname{Sym}^{D}(\mathbb C^{m(m-1)}).
\]
For a scalar occupation multiset \(\beta\), let \(o_i=\sum_{j>i,\epsilon}\beta_{i,j,\epsilon}\). The port occupation is exactly
\[
\alpha_{i,\epsilon}=o_i+\sum_{t<i}\beta_{t,i,\epsilon}.  \tag{10.4}
\]
The corresponding range map symmetrizes the prescribed cubic products with repeated common leaf colors. This is a concrete flagged-Chow coefficient map, rather than merely a dimension bound.

For standard circular Gaussian \(c\), conditional on the linear vectors,
\[
\mathbb E_c|T_\ell c\rangle^{\otimes D}
\langle T_\ell c|^{\otimes D}
=D!\operatorname{Sym}^{D}(T_\ell T_\ell^\dagger),         \tag{10.5}
\]
where \(\operatorname{Sym}^D(S)\) means \(S^{\otimes D}\) restricted to the symmetric subspace. Expanding in scalar occupations verifies the normalization: both sides have weights \((D!)^2/\beta!\) on the symmetric tensors of the \(w\)'s. Integrating independent isotropic \(\ell\)'s gives an exact invariant Gram operator for the complete cubic model.

### Quartic recurrence and shared-coefficient identities

At degree four,
\[
H_{[4]}=A^2Q+\mathcal B(Q,Q),
\]
so
\[
\Psi_{m,N,4}
=\sum_{r<t<i}k_i A_{it}A_{tr}q_r
 +\sum_i\sum_{t,u<i}k_i b_{it}e_{iu}q_tq_u.              \tag{10.6}
\]
The first terms are length-two paths. The second terms are quadratic pairings of earlier generators. Their coefficients cannot be chosen independently.

For each gate \(i\), regard \(b_i,e_i\) as vectors indexed by \(t<i\), and define
\[
S_i=\frac{b_i e_i^T+e_i b_i^T}{2},\quad
A_i=L_i e_i+M_i b_i,\quad
D_i=L_i e_i-M_i b_i,\quad q_i=L_iM_i.
\]
Then the exact local polynomial identity is
\[
\boxed{A_iA_i^T-4q_iS_i=D_iD_i^T.}                       \tag{10.7}
\]
Consequently \(\operatorname{rank}S_i\le2\), and every two-by-two minor of \(A_iA_i^T-4q_iS_i\) vanishes. These statements hold even when \(L_i,M_i\) are dependent or zero and require no divisions. They are checked by expanding the two outer products. The factorization (10.7) is precisely the compatibility tying unary path coefficients, quadratic pair coefficients, and the split generator at the same gate.

This gives a concrete local polynomial system that a future output certificate must exploit. It is still an encoding of local multiplication, not a permanent-separating identity. Eliminating internal data while retaining a quantitatively useful constraint remains the unresolved step.

### Necessary and sufficient local matrix system

For a cleaner local converse, introduce independent formal variables \(z_1,\ldots,z_{i-1}\) for earlier gate outputs. The local gate polynomial is
\[
r_i(x,z)=q_i(x)+\sum_{t<i}A_{it}(x)z_t+z^TS_i z.
\]
This is a homogeneous quadratic form on \(E_i=\mathbb C^{N+i-1}\). Its full complex **symmetric** coefficient matrix \(\mathsf M_i\) has rank at most two exactly when \(r_i\) is a product of two linear forms. The forward implication is immediate from
\(\mathsf M_i=(u_i v_i^T+v_i u_i^T)/2\). Conversely, by congruence any complex symmetric form of rank two is \(y_1^2+y_2^2=(y_1+iy_2)(y_1-iy_2)\), and rank one or zero is even simpler. No Hermitian positivity is being required.

Consequently all three-by-three minors of \(\mathsf M_i\), for all gate indices \(i\), give an exact necessary-and-sufficient *local* system for the centered circuit tower. After substituting \(z_t=h_t(x)\), this recovers precisely the same product budget and shared intermediate quantities. The smaller identities (10.7) are useful explicit consequences, but are not asserted to be a complete local converse by themselves.

This local condition has a direct representation form:
\[
\operatorname{Sym}^3(\operatorname{Sym}^2 E_i)
=S_{(6)}E_i\oplus S_{(4,2)}E_i\oplus S_{(2,2,2)}E_i.
\]
A product of two linear forms has its three-copy vector in the image of
\(\operatorname{Sym}^2(\operatorname{Sym}^3 E_i)=S_{(6)}E_i\oplus S_{(4,2)}E_i\); thus its \(S_{(2,2,2)}\) projection vanishes. This is the three-by-three-minor module for rank-two symmetric forms. It gives a tower of exact local FRO annihilators. The unresolved global issue is their coherent propagation through the nonlinear shared substitutions \(z_t=h_t(x)\). Allowing the \(z_t\)'s to become independent branch data would change the circuit class.


