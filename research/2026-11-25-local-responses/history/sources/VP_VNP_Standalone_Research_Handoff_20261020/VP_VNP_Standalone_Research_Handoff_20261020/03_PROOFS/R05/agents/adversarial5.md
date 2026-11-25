# Round 5 independent adversarial audit

Author role: adversarial5. Field: \(\mathbb C\). Date: 17 October 2026.

This report independently audits the root's band-critical-locus candidate and the subsequently proposed quadratic-state/adjoint bridge. It does not assert a VP/VNP separation or a novelty claim. Exact tests use Python standard-library rational arithmetic; the accompanying files are `code/adversarial5.py` and `results/adversarial5.json`.

## 1. Verdict and proposition ledger

| ID | Status | Statement and precise limitation |
|---|---|---|
| A5-01 | PASS | Every coherent tuple satisfies the band-ideal containment and \(\kappa(p)\le 2r_t\), for \(t\ge2\), \(2t-2<d\). |
| A5-02 | PASS | \(\mu(p)\ge\lceil\kappa(p)/2\rceil\lfloor\log_2(d-1)\rfloor\). The endpoint and number of bands are essential. |
| A5-03 | PASS after independent reconstruction | Xie 2609.27320v1's dimension induction yields \(\kappa(\operatorname{per}_n)=2n\), \(n\ge2\). This does not assert reducedness of the square critical ideal. |
| A5-04 | PASS | If \(H(x)=R\nabla p(B+Vx):\mathbb C^s\to\mathbb C^s\) is homogeneous of degree \(e\ge1\) with zero fiber \(\{0\}\), then \(e^s\le2^{\mu(p)}\binom{\mu(p)+s}{s}\). |
| A5-05 | PASS | The same bound holds with \(\mu\) replaced by \(m-1\) for a division-free multiplication-sequence realization of cost \(m\ge1\), by absorbing the last active product into the output. No homogeneous normalization is used. |
| A5-06 | PASS | For a polynomial \(p\) computed with \(m\) valid nonscalar multiplications/divisions in \(N\) ambient variables, the closed polynomial gradient graph satisfies \(\deg\Gamma_p\le2^m\binom{m+N}{N}\). Pole components do not invalidate the isolated-point argument. |
| A5-07 | PASS | The preceding graph bound can be combined with any origin-only affine gradient slice, giving \(e^s\le2^m\binom{m+N}{N}\). Retain \(N\), not \(s\), in this rational-circuit upper bound. |
| A5-08 | PROVED LIMITATION | First-gradient finite-slice certificates alone have a lower-bound ceiling \(O(N\log d)\) for an \(N\)-variable degree-\(d\) target. They cannot by themselves separate VP and VNP. |
| A5-09 | REFUTED | Critical schemes of permanents are always reduced: already \(\operatorname{Crit}(\operatorname{per}_3)\) has a nonzero square-zero class. |
| A5-10 | REFUTED | Naive multiplicative amplification of \(\rho\) or \(\mu\) under products, even on disjoint variables. |
| A5-11 | OPEN | A cost-sensitive invariant exceeding the polynomial ceiling while retaining all shared states, lifts, profiles, and cancellations. |

For all exact inequalities in this report, "PASS" means that the written derivation below survived an independent mathematical audit. It is not a claim that a formal proof assistant checked it.

## 2. The common band candidate is correct

Let \(p\ne0\) be homogeneous of degree \(d\ge3\). Take any legal coherent tuple \((U_e)\), normalize \(U_d=\mathbb Cp\), and set
\[
I_t=(\,U_t,U_{t+1},\ldots,U_{2t-2}\,),
\qquad r_t=\sum_{e=t}^{2t-2}\dim U_e,
\]
where \(t\ge2\) and \(2t-2<d\).

**Containment.** Every \(U_e\) with \(e\ge t\) lies in \(I_t\). The assertion is immediate in the defining band. Induct on \(e\ge2t-1\). Every split \(a+b=e\) has \(a\ge t\) or \(b\ge t\), since otherwise \(a+b\le2t-2\). Both children have smaller degree than \(e\). The induction hypothesis places one factor in the ideal, so every product in \(U_aU_b\), and hence \(U_e\), lies in it. This argument retains cancellations and arbitrary spans.

Choose a homogeneous basis \(q_1,\ldots,q_{r_t}\) of the band spaces. Since \(p\in I_t\), taking the degree-\(d\) part of any ideal expression gives
\[
p=\sum_{i=1}^{r_t}q_i g_i,
\qquad \deg g_i=d-\deg q_i\ge1.
\]
Zero cofactors can be omitted. Differentiation gives
\[
\nabla p=\sum_i(g_i\nabla q_i+q_i\nabla g_i).
\]
Therefore
\[
V(q_1,\ldots,q_{r_t},g_1,\ldots,g_{r_t})
\subseteq\operatorname{Crit}(p).
\]
All factors have positive degree; the zero set on the left contains the origin. The height theorem bounds its codimension by \(2r_t\), without any radicalness assumption. Consequently
\[
\boxed{\kappa(p):=\operatorname{codim}\operatorname{Crit}(p)\le2r_t.}
\]

For
\[
L=\lfloor\log_2(d-1)\rfloor,
\qquad t_j=2^j+1\quad(0\le j<L),
\]
the bands are exactly
\[
[t_j,2t_j-2]=[2^j+1,2^{j+1}].
\]
They are pairwise disjoint, contained in the internal grades \(2,\ldots,d-1\), and their union is \(2,\ldots,2^L\). Hence
\[
\boxed{
\mu(p)\ge
\left\lceil\frac{\kappa(p)}2\right\rceil
\lfloor\log_2(d-1)\rfloor.
}
\]

The proof applies to **every** coherent tuple. It thus bounds the minimum over all nonassociative lifts by the accepted equality \(\eta=\rho\). There is no canonical-lift assumption and no set-multilinearization.

### 2.1 Sharp endpoints and false strengthenings

1. **Do not use \(\lfloor\log_2d\rfloor\) internal bands.** For \(p=x^4\), \(\mu=1\), \(\kappa=1\); the incorrect replacement would give \(\mu\ge2\). Its last band includes the output grade.
2. **Do not shorten the band endpoint.** For \(t=3\), the proposed narrower band \([3,3]\) misses the tuple \(U_1=\mathbb Cx,U_2=\mathbb Cx^2,U_4=\mathbb Cx^4\). Its band is zero while the nonzero output is not in the zero ideal.
3. **Do not replace \(\kappa/2\) by \(\kappa\) band by band.** For the smooth binary cubic \(x^3+y^3=(x+y)(x^2-xy+y^2)\), \(\kappa=2\), \(\mu=1\), and the only band has dimension one.
4. The full multiband bound is exactly attained by \(q_N^{2^h}\), \(q_N=\sum_i x_i^2\), \(h\ge1\). Its degree is \(2^{h+1}\), \(\kappa=1\), and \(\mu=h\). Thus no uniform multiplicative improvement is possible without using additional target structure.

## 3. Independent audit of Xie's permanent critical codimension

Primary source: Ying Xie, *Dimensions of permanental varieties in arbitrary size*, arXiv:2609.27320v1, Sections 2--3 and Corollary 1.2. I checked the square dimension induction directly, rather than importing the statement from the abstract. The proof passes.

The exact numerical checks in the induction are as follows. With a normalized nonzero pivot, interior size \(m=n-1\), subpermanent size \(h\), and
\[
r=h-2,\qquad k=n-h+1=m-r,
\]
the first highest-part comparison places the interior in \(V_{h-1}(m,m)\). On a nonzero \(r\)-permanent chart, a second highest-part comparison bounds the remaining border fiber by \(k\); restoring \(2r\) fixed border coordinates gives \(2r+k=2m-k\). The resulting codimension is
\[
mk+k=nk.
\]
On the exceptional base \(V_{h-2}(m,m)\), even a free border suffices because
\[
m(k+1)-nk=m-k=h-2\ge0.
\]
Matrices supported on \(h-1\) rows attain dimension \(n(h-1)\). For \(h=n-1\), this yields
\[
\dim\operatorname{Crit}(\operatorname{per}_n)=n(n-2),
\qquad\boxed{\kappa(\operatorname{per}_n)=2n.}
\]

The cubic border identities underlying the two comparisons were expanded and checked exactly at \(h=2,3,4\). These checks support the identity, while the general argument, not finite extrapolation, establishes the dimension calculation.

**Scope:** characteristic different from two is essential in this source's border argument. We work over \(\mathbb C\). Its rectangular reduced-complete-intersection theorem does **not** imply that the square gradient ideal is radical.

## 4. A square-zero element in the permanent critical scheme

Write
\[
X=\begin{pmatrix}a&b&c\\d&e&f\\g&h&i\end{pmatrix},
\qquad I=I_2(3,3),\qquad m=aei.
\]
The ideal \(I\) is the gradient ideal of \(\operatorname{per}_3\). Modulo its quadratic generators,
\[
m\equiv-bdi\equiv bfg=:P,
\qquad
m\equiv-ceg\equiv cdh=:Q.
\]
On the other hand,
\[
m^2=(ae)(ei)(ai)
\equiv(-bd)(-fh)(-cg)
=-PQ\equiv-m^2.
\]
Since \(2\ne0\), \(m^2\in I\).

To prove \(m\notin I\), define a degree-three linear functional by
\[
\mathcal L\!\left(\prod_{j=1}^3x_{j,\sigma(j)}\right)=\operatorname{sgn}\sigma,
\]
and set it to zero on all other monomials. A quadratic permanent times a linear form either contributes no full matching or contributes two matchings of opposite parity. Thus \(\mathcal L(I_3)=0\), whereas \(\mathcal L(m)=1\).

Hence \(m+I\) is a nonzero square-zero class. Exact degree-three and degree-six binomial-relation calculations reproduce the conclusion. The test uses parity union-find on the monomial relation graph, so it requires no numerical rank tolerance or unavailable CAS package.

**Consequence:** dimensions and set inclusions can ignore nilpotents; finite-fiber degree arguments must use the scheme length or a generic reduced fiber. Counting only the geometric zero-fiber points would give one rather than \(e^s\).

## 5. Quadratic-state/adjoint bridge: complete independent proof

### 5.1 Statement

Suppose \(p\) is represented by a coherent tuple with \(\mu\) internal scalar basis states. Let
\[
H(x)=R\nabla_zp(B+Vx):\mathbb C^s\longrightarrow\mathbb C^s
\]
be homogeneous of degree \(e\ge1\), with \(H^{-1}(0)=\{0\}\). Derivatives are taken in the **ambient physical variables \(z\)** before the affine substitution. Then
\[
\boxed{e^s\le2^{\mu}\binom{\mu+s}{s}.}
\tag{5.1}
\]
The hypotheses allow any constant \(R,B,V\) of the indicated dimensions. No claim of same-budget affine monotonicity of \(\rho\) is used.

### 5.2 Quadratic realization

Order the internal basis states \(y_1,\ldots,y_\mu\) by their physical homogeneous degree. The coherent product inclusions give ordinary quadratic polynomials
\[
y_j=Q_j(z,y_1,\ldots,y_{j-1}),\qquad
p(z)=Q_0(z,y_1,\ldots,y_\mu).
\tag{5.2}
\]
The \(Q_j\) may be sums of many products: they are not being charged as single multiplication gates. Their ordinary degree is at most two, while their physical weighted degree is the appropriate state grade. The output also has ordinary degree at most two. Acyclicity follows because both operand grades are positive and smaller than the output grade.

### 5.3 Reverse adjoints

Define, in decreasing order of \(j\),
\[
\lambda_j=
\frac{\partial Q_0}{\partial y_j}
+\sum_{k>j}\lambda_k\frac{\partial Q_k}{\partial y_j}.
\tag{5.3}
\]
After substituting the forward states, these are well-defined polynomials in \(z\). Repeated chain rule gives, for every physical input index \(a\),
\[
\frac{\partial p}{\partial z_a}=
\frac{\partial Q_0}{\partial z_a}
+\sum_j\lambda_j\frac{\partial Q_j}{\partial z_a}.
\tag{5.4}
\]

Substitute \(z=B+Vx\) into the coefficients of the following system. Its variables are \(x\in\mathbb C^s,y\in\mathbb C^\mu,\lambda\in\mathbb C^\mu\):
\[
\begin{aligned}
y_j-Q_j&=0 &&(j=1,\ldots,\mu),\\
\lambda_j-Q_{0,y_j}-\sum_{k>j}\lambda_kQ_{k,y_j}&=0
&&(j=1,\ldots,\mu),\\
R\left(Q_{0,z}+\sum_j\lambda_jQ_{j,z}\right)-b&=0
&&(s\text{ equations}).
\end{aligned}
\tag{5.5}
\]

For every \(x\), the forward equations have exactly one \(y\), and the reverse equations exactly one \(\lambda\). This is a polynomial statement globally, not merely on a dense open set. Triangular elimination therefore identifies the quotient algebra of (5.5) with
\[
\mathbb C[x_1,\ldots,x_s]/(H_1(x)-b_1,\ldots,H_s(x)-b_s).
\tag{5.6}
\]
All lifts and cancellations remain represented because (5.2) began with an arbitrary coherent tuple.

### 5.4 Fiber cardinality and nilpotents

At \(b=0\), the ideal \((H_1,\ldots,H_s)\) has height \(s\). The polynomial ring is Cohen--Macaulay, so these \(s\) forms are a regular sequence. Their quotient has Hilbert series
\[
\frac{(1-t^e)^s}{(1-t)^s}
\]
and length \(e^s\).

Equivalently, homogeneous lifts of a basis of that quotient generate \(\mathbb C[x]\) over \(\mathbb C[H]\), by induction on degree. Dimension implies algebraic independence of the \(H_i\); comparison of Hilbert series makes this a free module of rank \(e^s\). Thus \(H\) is finite flat of degree \(e^s\). In characteristic zero a generic fiber has exactly \(e^s\) reduced points.

One can use either the isolated local intersection multiplicity \(e^s\) at the zero fiber or those generic reduced points. Using the latter makes the argument depend only on an isolated-point version of multihomogeneous Bézout.

### 5.5 Bidegrees and the correct Bézout number

Group the variables as
\[
X=(x,y)\quad(\dim X=s+\mu),
\qquad \Lambda=\lambda\quad(\dim\Lambda=\mu).
\]
The forward equations have bidegree at most \((2,0)\). Every reverse or output equation has bidegree at most \((1,1)\): derivatives of quadratic \(Q_j\) are affine linear in \(X\), and each adjoint occurs linearly.

After separate homogenization, isolated affine solutions are bounded by
\[
[u^{s+\mu}v^\mu](2u)^\mu(u+v)^{s+\mu}
=2^\mu\binom{s+\mu}{s}.
\]
This yields (5.1).

**Important:** the full multiprojective zero set need not be finite or a complete intersection. Components at infinity are allowed. The theorem being used bounds the isolated affine solutions. A primary author-hosted source explicitly stating that scope is Jan Verschelde's MCS563 Lecture 7 (29 January 2014), Theorem 4.1, `https://homepages.math.uic.edu/~jan/mcs563s14/lec07.pdf`.

A weaker total-degree count gives \(e^s\le2^{2\mu+s}\), also valid. It throws away the forward/adjoint bidegree structure and should not replace the stronger estimate.

### 5.6 Why the full physical gradient matters

For
\[
p(z,x)=\sum_{i=1}^s z_i x_i^e,
\]
take the slice \(z=0\) and let \(R\) select the normal derivatives \(\partial_{z_i}\). Then
\[
p|_{z=0}=0,
\qquad \nabla(p|_{z=0})=0,
\qquad H(x)=(x_1^e,\ldots,x_s^e).
\]
Thus replacing the full physical gradient by the gradient of the restricted polynomial would lose exactly the useful map. The accompanying exact test uses \(s=2,e=4\), four internal squaring states, and checks every physical-gradient identity before substitution.

### 5.7 Explicit inversion

Let \(a=\mu/s\) and \(L=\log_2e\). The elementary bound
\[
\binom{\mu+s}{s}\le[\mathrm e(1+a)]^s
\]
implies
\[
L\le a+\log_2[\mathrm e(1+a)].
\]
If \(a\ge L\), the following bound is automatic; otherwise substitute \(a<L\) into the logarithm. Hence
\[
\boxed{
\mu\ge s\max\{0,\,
L-\log_2(1+L)-\log_2\mathrm e\}.
}
\tag{5.7}
\]
Here \(\mathrm e\) is Euler's number, distinct from the integer gradient degree \(e\). The sharper entropy bound uses
\[
L\le a+(a+1)\log_2(a+1)-a\log_2a.
\]
The right side is strictly increasing in \(a>0\), with derivative \(1+\log_2(1+1/a)\). In particular
\[
\mu\ge s\bigl(\log_2e-\log_2\log_2e-O(1)\bigr).
\]

### 5.8 Near-sharp easy family

For \(p_{s,h}=\sum_{i=1}^s z_i x_i^{2^h}\), one can use the \(sh\) internal states \(x_i^{2^j}\), \(1\le j\le h\). Thus
\[
\mu(p_{s,h})\le sh.
\]
The normal-gradient slice above has degree \(e=2^h\) and dimension \(s\), so (5.7) gives
\[
s\{h-\log_2(1+h)-\log_2\mathrm e\}
\le\mu(p_{s,h})\le sh.
\]
The leading coefficient one is therefore asymptotically sharp for the general state/adjoint theorem. This is a cheap-family calibration, not a permanent lower bound.

## 6. Two consequences and a firm ceiling

### 6.1 Critical-codimension version

For a homogeneous degree-\(d\) target, let \(k=\kappa(p)\). A generic linear \(k\)-plane avoids the projectivized critical locus. The restricted full gradient then has no projective zero; its projective image has dimension at most \(k-1\). A generic projection of the ambient gradient space to \(\mathbb C^k\) has projective kernel disjoint from this image. It produces an origin-only map of degree \(d-1\). Therefore
\[
\boxed{(d-1)^k\le2^{\mu(p)}\binom{\mu(p)+k}{k}.}
\]
Combining this with Xie's independently checked \(k=2n\) gives a permanent internal-state lower bound of order \(n\log n\). It remains smaller than the \(n^2\) essential-input contribution to \(\rho\).

### 6.2 The first-gradient ceiling

If \(H=R\nabla p(B+Vx)\) is origin-only, then \(V\) is injective: \(Vv=0\) implies \(H(v)=H(0)=0\), hence \(v=0\). Thus \(s\le N\). Also \(e\le d-1\), since taking derivatives and affine substitutions does not increase degree.

For \(\mu=\lceil s\log_2e\rceil\), the right side of (5.1) is already at least \(e^s\), even without the binomial factor. Consequently no inequality of this form can force
\[
\mu>\lceil N\log_2(d-1)\rceil.
\]
This is an intrinsic ceiling on this **certificate**, not an upper bound on the true complexity. When \(N,d\) are polynomially bounded, it is polynomial. Higher actual multiplicity data, a different incidence geometry, or another cost-sensitive invariant is needed for superpolynomial separation.

## 7. Ordinary multiplication sequences

Let \(m\ge1\) be the cost of a division-free multiplication sequence computing a polynomial \(p\), with affine combinations free. After pruning inactive registers, choose the final active product register. Its coefficient in the free output combination is nonzero. Absorb this product and that output combination into one quadratic \(Q_0\), leaving \(m-1\) internal product registers.

The preceding proof is unaffected by nonhomogeneous intermediates: each product of affine combinations is still quadratic in input/register coordinates. Therefore
\[
\boxed{e^s\le2^{m-1}\binom{m-1+s}{s}.}
\]
No affine specialization of a circuit with division and no homogeneous conversion is invoked. For homogeneous circuits, \(\mu(p)\) can be strictly smaller than \(m-1\), because one coherent state may be an arbitrary quadratic span combination. The models must not be identified at exact budgets.

## 8. Valid-division extension through the closed gradient graph

This section audits the root's extension; it is not needed for the pure-state theorem.

Let a rational straight-line program compute a polynomial \(p(z)\), with \(N\) input variables and \(m\) nonscalar products/divisions. Introduce one register \(y_j\) per charged operation, written as
\[
F_j(z,y)=
\begin{cases}
y_j-A_jB_j,&\text{multiplication},\\
y_j A_j-B_j,&\text{division},
\end{cases}
\]
where \(A_j,B_j\) are affine in \(z,y_{<j}\). Each \(F_j\) has total degree at most two. Write the free output as an affine polynomial \(o(z,y)\).

On a nonempty pole-free input open set \(\Omega\), register values are unique. The matrix \(F_y\) is triangular with diagonal entries one or the nonzero denominator operand \(A_j\). It is invertible there. Define adjoints by
\[
F_y^{\mathsf T}\lambda=o_y,
\qquad
w=o_z-F_z^{\mathsf T}\lambda.
\]
Implicit differentiation shows \(w=\nabla p(z)\) on \(\Omega\).

Let \(\Gamma_p=\{(z,\nabla p(z))\}\subset\mathbb A^{2N}\) be the **closed polynomial gradient graph**. It is isomorphic to \(\mathbb A^N\). Its part over \(\mathbb A^N\setminus\Omega\) has dimension at most \(N-1\); its projective boundary at infinity also has dimension at most \(N-1\). A generic affine linear section of codimension \(N\) avoids both and meets \(\Gamma_p\) in \(\deg\Gamma_p\) distinct points.

Every one of these points has a unique register/adjoint lift, isolated in the affine lifted system. Other components above pole inputs do not pass through these points. In groups \(X=(z,y)\) and \(\Lambda=\lambda\), the equations are:

- \(m\) forward equations of bidegree at most \((2,0)\);
- \(m\) adjoint equations of bidegree at most \((1,1)\);
- \(N\) section equations, after replacing \(w\), also of bidegree at most \((1,1)\).

Hence isolated-point multihomogeneous Bézout gives
\[
\boxed{
\deg\Gamma_p\le
[u^{N+m}v^m](2u)^m(u+v)^{m+N}
=2^m\binom{m+N}{N}.
}
\tag{8.1}
\]

If \(H=R\nabla p(B+Vx)\) is an origin-only degree-\(e\) map in \(s\) variables, a generic fiber \(H^{-1}(b)\) is a finite affine linear section of the closed \(\Gamma_p\), through the conditions \(z\in B+\operatorname{im}V\), \(Rw=b\). It follows that
\[
\boxed{e^s\le\deg\Gamma_p\le2^m\binom{m+N}{N}.}
\tag{8.2}
\]
The special lower-bound slice may consist of pole inputs. This does not harm (8.2), because circuit equations are used only in the generic upper-bound section, while the lower section belongs to the full closed polynomial graph.

**Do not replace \(N\) by \(s\) in the right side of (8.2).** Such a replacement would require a separate pole-safe restricted-circuit argument. The current proof intentionally avoids that specialization.

## 9. False amplification and global-group shortcuts

### 9.1 Products on disjoint variables

For \(h\ge1\),
\[
\rho(x^{2^h})=h+1,
\qquad \rho(y^{2^h})=h+1.
\]
Yet
\[
x^{2^h}y^{2^h}=(xy)^{2^h},
\qquad \rho((xy)^{2^h})=h+3.
\]
Thus \(\rho\) is not supermultiplicative. Moreover each factor has \(\mu=h-1\), while the product has \(\mu=h\); for \(h\ge3\), \(h<(h-1)^2\). This refutes the corresponding amplification for \(\mu\).

Taking powers also destroys a naive critical-codimension amplification: for nonconstant homogeneous \(p\) and \(r\ge2\), Euler's identity gives \(\operatorname{Crit}(p)\subseteq V(p)\), hence
\[
\operatorname{Crit}(p^r)=V(p),\qquad\kappa(p^r)=1.
\]

### 9.2 Physical GL and row grading are distinct

For \(p=ad+bc\), row multidegree \((1,1)\) refers to rows \((a,b)\) and \((c,d)\). The invertible shear \(a\mapsto a+c\) sends it to
\[
ad+cd+bc,
\]
which contains row multidegree \((0,2)\). Therefore a row-multilinear subspace is not stable under the full physical \(\mathrm{GL}_{n^2}\). One may use that structure for the target, but cannot impose it on every globally transformed legal circuit or declare it an invariant module of the full physical group.

The critical codimension itself is invariant under invertible physical linear substitutions; averaging or rotating it does not multiply independent lower bounds. State gauge groups, physical GL, and row/column permutation groups remain separate actions.

## 10. Cross-field prior-work connection

Jiawang Nie and Kristian Ranestad, *Algebraic Degree of Polynomial Optimization*, SIAM Journal on Optimization 20(1), 485--502 (2009), arXiv:0802.1233, give in Section 3.2 equation (3.1) the QCQP algebraic-degree bound
\[
2^m\binom{n}{m}.
\]
Taking \(n=N+m\) gives exactly the coefficient in (8.1). Their Corollary 2.5 also discusses nongeneric data with a zero-dimensional KKT system. The circuit adjoints above are KKT-like multipliers on the quadratic register incidence variety. This is a direct methodological antecedent, not evidence that the exact circuit application is already published.

Author-hosted primary PDF:
`https://mathweb.ucsd.edu/~njw/PUBLICPAPERS/polyoptdeg_siopt5.pdf`.

Other checked primary sources:

- Xie 2609.27320v1: dimension proof independently reconstructed; do not transfer its rectangular radical statement to the square gradient ideal.
- Guo 2609.29568v2, Sections 2 and 6: its classical criterion concerns the ambient closed gradient graph; the strongest printed smooth-slice claim is explicitly conditional there. Its formal-declaration slice depends on a specified external Lean development; that development was not rebuilt by this audit.
- Boralevi--Carlini--Michałek--Ventura 2402.17839v2: the older maximal-permanental codimension theorem covered sizes through five, with a general conjecture. It should not be cited as already proving Xie's all-size result.
- Verschelde Lecture 7, Theorem 4.1: isolated affine point scope for multihomogeneous Bézout.

No claim of novelty follows from this search. Generic equivariant dimensions, QCQP algebraic degree, and circuit-graph actual ranks are related but different statements.

## 11. Recommended use in the main report

The state/adjoint theorem is a real bridge from a target-side finite gradient map to a lower bound valid over every coherent profile, preserving reuse and cancellation. Its proof is stronger and more informative than repeating the band-strength estimate alone. The valid-division graph version removes a real affine-specialization loophole.

For VP/VNP strategy, report the ceiling explicitly. This round can establish quantitative state constraints and improve/reconstruct constants in known gradient-slice consequences. A superpolynomial permanent lower bound still requires a new mechanism whose quantitative capacity exceeds the \(N\log d\) gradient-slice ceiling. Passing the easy families and preserving all profiles are necessary checks, not evidence that such a mechanism already exists.

## 12. Exact verification record

`python vp_round5/code/adversarial5.py` passes with:

- 1,538 valid band/degree cases for \(3\le d\le256\);
- full symbolic cubic border identities at \(h=2,3,4\);
- exact nilpotent membership/nonmembership via 165 degree-three and 3,003 degree-six monomials;
- exact forward/reverse recovery of all four ambient physical derivatives for \(z_1x_1^4+z_2x_2^4\);
- a slice with zero restricted polynomial but nonzero finite normal-gradient map;
- 96 integer checks for the asymptotically matching \(\sum z_i x_i^{2^h}\) family.

The tests verify identities and counterexamples. General conclusions are established by the arguments above, not by finite numerical extrapolation.
