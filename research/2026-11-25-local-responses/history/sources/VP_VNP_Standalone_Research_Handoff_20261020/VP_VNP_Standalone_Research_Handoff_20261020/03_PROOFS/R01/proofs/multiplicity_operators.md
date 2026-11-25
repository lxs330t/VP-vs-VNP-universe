# Colored-oscillator multiplicity constraints: exact restricted witness and its failure frontier

Status: rigorous finite-dimensional identities, exact rational verification, and a complete restricted-family separation. No unrestricted arithmetic-circuit lower bound is claimed. The complexity of the restricted family is Waring summand count, not general DAG gate count.

## 1. Main result

Let
\[
W=\operatorname{Sym}^4\mathbb C^2,\qquad
\mathcal H=\operatorname{Sym}^4(W),\qquad \dim\mathcal H=70.
\]
Realize this in polynomials in four colored pairs \((x_a,y_a)\), homogeneous of degree four in each color and invariant under color permutations. Use the Fischer inner product, with the norm of a monomial equal to the product of its exponent factorials. Define
\[
F_{ab}=x_a\partial_{x_b}+y_a\partial_{y_b},\qquad F_{ab}^{\dagger}=F_{ba}.
\]
All operator products below act right to left. Set
\[
\begin{aligned}
O&=\sum_{a\ne b}F_{ab}^{2}F_{ba}^{2},\\
Q&=\sum_{a,b,c\text{ pairwise distinct}}
 F_{ab}F_{ba}F_{ac}F_{ca},\\
K&=32I+\sum_{a\ne b}F_{ab}F_{ba}.
\end{aligned}
\]
Each is balanced in color degree, permutation invariant, and commutes with the physical \(GL_2\) action. Both \(O\) and \(Q\) are Hermitian; the adjoint of a summand of \(Q\) is another summand obtained by exchanging \(b,c\).

Let
\[
\pi_{140}(K)=
\prod_{c\in\{272,212,188,168,128\}}
\frac{K-cI}{140-c}.
\]
Then the explicit operator
\[
\boxed{
A=\pi_{140}(K)\frac{O+2Q-3984I}{768}
}
\]
is an orthogonal projector of rank five. Its image is one copy of the irreducible \(S_{(10,6)}\mathbb C^2\) inside an ambient multiplicity-two sector.

Write a quartic using the binomial convention
\[
p=ax^4+4bx^3y+6cx^2y^2+4dxy^3+ey^4,
\]
and define its cubic catalecticant invariant
\[
J(p)=\det\begin{pmatrix}a&b&c\\b&c&d\\c&d&e\end{pmatrix}
=ace+2bcd-ad^2-b^2e-c^3.
\]
The exact normalization identity is
\[
\boxed{
\langle p^{\otimes4},A p^{\otimes4}\rangle_F
=\frac{2985984}{7}|J(p)|^2\,\|p\|_F^2.
}
\]
Therefore \(A\) annihilates all quartics of border Waring rank at most two, including arbitrary complex coefficients, cancellation, and coincident summands. It detects every quartic with \(J(p)\ne0\).

For
\[
q=(x+y)^2(x-y)^2=x^4-2x^2y^2+y^4,
\]
we obtain
\[
J(q)=-\frac8{27},\quad \|q\|_F^2=64,
\quad
\frac{\langle q^{\otimes4},Aq^{\otimes4}\rangle}
{\|q\|_F^8}=\frac17.
\]
This is a completely closed function–representation–operator prototype with a noncentral multiplicity direction.

**Sharp failure frontier:** \(q\) has a two-multiplication-gate DAG:
\[
u=(x+y)(x-y),\qquad q=u\cdot u.
\]
Thus this Waring obstruction already fails for the class of general circuits with only two multiplication gates and free linear leaves. The equation is not forced by general small-circuit size. A generic sum of two fourth powers uses four multiplication gates plus one addition, so enlarging from the restricted shape to all equally small DAGs destroys this certificate immediately.

## 2. Why the restricted family has precisely this equation

Let \(X\) be the affine closure of
\[
\{\ell^4+m^4:\ell,m\in\mathbb C^2\}.
\]
For a fourth power \((ux+vy)^4\), the Hankel catalecticant above has rank one. A sum of two fourth powers has rank at most two, so \(J=0\).

The parameterization has differential rank four at \((\ell,m)=(x,y)\): the tangent directions are \(x^4,x^3y,xy^3,y^4\). Thus \(X\subset\mathbb C^5\) is irreducible of codimension one. The polynomial \(J\) is irreducible: it is linear in \(e\), the coefficient \(ac-b^2\) is irreducible, and this coefficient does not divide \(2bcd-ad^2-c^3\). For example, the latter becomes \(-(d-1)^2\) on \(a=b=c=1\). Gauss's lemma proves irreducibility. Consequently
\[
I(X)=(J),\qquad I_4(X)=J\cdot W^*.
\]
The degree-four ideal is five dimensional, and, after Fischer Riesz identification, transforms as \(S_{(10,6)}\mathbb C^2\).

This is the familiar binary-quartic secant equation. The content of this finite exercise is its explicit balanced-color realization and the demonstration that the original spectral probe misses its orientation. No new Waring lower bound is claimed.

## 3. Exact orbit-average basis and operator matrices

For a sorted tuple \(k=(k_1,k_2,k_3,k_4)\), \(0\le k_a\le4\), let
\[
e_k=\frac1{|\operatorname{Orb}(k)|}
\sum_{\text{distinct permutations }t\text{ of }k}
\prod_{a=1}^{4}x_a^{4-t_a}y_a^{t_a}.
\]
There are 70 such vectors and they are mutually orthogonal. Their exact metric is
\[
\|e_k\|^2_F=
\frac{\prod_a (4-k_a)!k_a!}{|\operatorname{Orb}(k)|}.
\]
The transfer action on a raw monomial is
\[
F_{ab}\,\prod_j x_j^{r_j}y_j^{s_j}
=r_b\frac{x_a}{x_b}\prod_j x_j^{r_j}y_j^{s_j}
+s_b\frac{y_a}{y_b}\prod_j x_j^{r_j}y_j^{s_j}.
\]
A color-symmetric balanced word can therefore be applied to a single orbit representative, with all output coefficients aggregated by their sorted orbit. This formula is all that is required by the exact script.

On the weight \((10,6)\) highest-weight space, let
\[
v=e_{0024}+2e_{0123}-e_{0033}-e_{0114}-e_{0222},
\qquad
u=\frac{(O-1188I)v}{36}.
\]
Both are killed by the physical raising operator \(\sum_a x_a\partial_{y_a}\). Direct application gives
\[
\|v\|_F^2=10752,\qquad
\langle v,u\rangle_F=0,\qquad
\|u\|_F^2=11\cdot10752.
\]
For clarity, the coefficients of \(u\) on the seven weight-six orbit tuples are
\[
\begin{array}{c|rrrrrrr}
k&0024&0033&0114&0123&0222&1113&1122\\\hline
u_k&5/3&1&-5/3&-38/3&9&32/3&-8.
\end{array}
\]
The ordered basis is \((v,u)\), with matrices acting on coefficient columns:
\[
O=\begin{pmatrix}1188&396\\36&1548\end{pmatrix},\qquad
Q=\begin{pmatrix}1782&-198\\-18&1218\end{pmatrix}.
\]
Their apparent asymmetry is exactly accounted for by the metric \(\operatorname{diag}(1,11)\). In particular, they are Hermitian in the Fischer inner product and
\[
\frac{O+2Q-3984I}{768}
=\begin{pmatrix}1&0\\0&0\end{pmatrix}.
\]
This proves the desired orientation within the multiplicity plane.

The physical \(GL_2\) quadratic Casimir has eigenvalue
\[
c_2(\lambda)=\lambda_1(\lambda_1+1)+\lambda_2(\lambda_2-1).
\]
The full plethysm is
\[
\mathcal H\cong
S_{(16)}\oplus S_{(14,2)}\oplus S_{(13,3)}
\oplus2S_{(12,4)}\oplus2S_{(10,6)}\oplus S_{(8,8)},
\]
with Casimir eigenvalues \(272,212,188,168,140,128\). The colored Casimir equals the physical Casimir plus 32: in general their difference on total degree \(L\) is \((D-N)L\). Thus the physical Casimir here is precisely \(K\) defined above. This proves that \(\pi_{140}\) isolates the required entire isotypic block, and that the displayed \(A\) vanishes on all other blocks. Equivariance extends its two-dimensional highest-weight action to the entire multiplicity-two block.

## 4. Exact proof of the normalization constant

In raw coefficient coordinates
\[
p=c_0x^4+c_1x^3y+c_2x^2y^2+c_3xy^3+c_4y^4,
\]
we have \(a=c_0,b=c_1/4,c=c_2/6,d=c_3/4,e=c_4\). The orbit metric gives directly
\[
\langle v,p^{\otimes4}\rangle_F=331776\,aJ(p).
\]
Consequently the Fischer Riesz vector of the functional \(aJ\) is \(v/331776\), with squared norm
\[
\frac{10752}{331776^2}.
\]
Polarization defines the linear covariant
\[
T:\operatorname{Sym}^4(W)\longrightarrow
\det^6\otimes W,
\qquad T(p^{\otimes4})=J(p)p.
\]
The target is irreducible of highest weight \((10,6)\), and \(\operatorname{ran}T^\dagger\) is the ideal copy generated by \(v\). The Fischer norm of \(x^4\) is 24 and
\[
T^\dagger x^4=\frac{24}{331776}v.
\]
Schur's lemma yields \(TT^\dagger=\kappa I\), with
\[
\kappa=
\frac{\|T^\dagger x^4\|^2}{\|x^4\|^2}
=\frac{24\cdot10752}{331776^2}
=\frac7{2985984}.
\]
Since \(A\) is the orthogonal projector onto \(\operatorname{ran}T^\dagger\),
\[
A=\kappa^{-1}T^\dagger T,
\]
which proves the normalization formula for all complex quartics, including arbitrary phases.

## 5. Equivalent disjoint-pair formula and its interpretation

Put \(B_{ab}=F_{ab}F_{ba}\). On the equal-occupation sector, \(B_{ab}=B_{ba}\). Define
\[
R=2(B_{12}B_{34}+B_{13}B_{24}+B_{14}B_{23}),
\qquad C=\sum_{a\ne b}B_{ab}=K-32I.
\]
The elementary \(\mathfrak{sl}_2\) relation gives
\[
F_{ab}^2F_{ba}^2=B_{ab}^2-2B_{ab}.
\]
Expanding \(C^2\) and sorting pairs of edges into identical, adjacent, and disjoint cases yields
\[
C^2=2O+4C+4Q+4R.
\]
On \(K=140\), \(C=108\), hence
\[
O+2Q=5616I-2R.
\]
Therefore
\[
\boxed{A=\pi_{140}(K)\frac{816I-R}{384}.}
\]
In \((v,u)\), \(R=\operatorname{diag}(432,816)\).

Do not interpret the raw expectation of \(R\) as a new connected four-copy statistic. Each of its three terms factors into two disjoint pair expectations on \(p^{\otimes4}\). The global isotypic projector is essential to the displayed obstruction and introduces the needed joint structure. The example does not distinguish permanent from determinant: the same diagonal restriction produces \(q\) from both.

## 6. Why the original spectral probe fails

The eigenvalues of \(O\) in this multiplicity plane are 1152 and 1584. The ideal direction \(v\), normalized to norm one, has spectral masses
\[
\frac{11}{12},\quad\frac1{12}
\]
in these two eigenspaces. The allowed Waring-span direction \(u\), being orthogonal to \(v\), likewise has nonzero components in both.

Thus a scalar spectral function \(f(O)\) that annihilates the entire allowed direction must satisfy \(f(1152)=f(1584)=0\). It then annihilates the whole block, including the forbidden direction. This is an exact example where multiplicity-resolving eigenvalues exist, an actual ideal direction exists, but their relative orientation prevents a single commuting spectral calculus from producing the certificate.

More generally, the raw transfer sum of squares
\[
O_r=\sum_{a\ne b}F_{ab}^rF_{ba}^r
\]
cannot itself give a zero-versus-nonzero obstruction. For every nonzero homogeneous \(p\) of degree \(d\) and \(1\le r\le d\),
\[
F_{ba}^r\prod_c p(z_c)
=p(z_b)(z_b\cdot\nabla_{z_a})^rp(z_a)
\prod_{c\ne a,b}p(z_c)
\ne0.
\]
The last assertion follows because the \(r\)-th derivative tensor of a nonzero degree-\(d\) form is not identically zero. Therefore every summand has strictly positive squared norm, so
\[
\langle p^{\otimes D},O_rp^{\otimes D}\rangle>0.
\]
If \(r>d\), the transfer operator is zero on the entire equal-degree sector. These probes can resolve spectra but cannot annihilate precisely an easy class without taking suitable combinations or projections.

## 7. Exact copy-partition span for a whole cost-indexed Waring hierarchy

Let
\[
X_r=\overline{\{\ell_1^d+\cdots+\ell_r^d\}}
\subset\operatorname{Sym}^dV.
\]
For every \(m\), let
\[
\iota_m:\operatorname{Sym}^{dm}V\longrightarrow
\operatorname{Sym}^{m}(\operatorname{Sym}^dV)
\]
be the canonical linear map characterized by
\(\iota_m(\ell^{dm})=(\ell^d)^{\otimes m}\). It exists because pure powers span \(\operatorname{Sym}^{dm}V\); equivalently it is the transpose of multiplication with the standard polarization normalization.

For a partition \(\mu\vdash D\), define
\[
U_\mu=operatorname{Sym}_{D}\circ
\bigotimes_{j=1}^{\ell(\mu)}\iota_{\mu_j}:
\bigotimes_j\operatorname{Sym}^{d\mu_j}V
\longrightarrow\operatorname{Sym}^{D}(\operatorname{Sym}^dV).
\]
Then the following equality is exact:
\[
\boxed{
\operatorname{span}\{p^{\otimes D}:p\in X_r\}
=\sum_{\mu\vdash D,\ \ell(\mu)\le r}\operatorname{im}U_\mu.
}
\]
Proof: expand \((\sum_j t_j\ell_j^d)^{\otimes D}\) and collect monomials in the independent scalar parameters \(t_j\). Their coefficients give all mixed-copy tensors with occupancy partition \(\mu\). Varying the linear forms and polarizing each \(\ell_j^{d\mu_j}\) gives precisely \(\operatorname{im}U_\mu\). Conversely, every power of a sum expands in this space. Zariski closure does not change the finite-dimensional span.

A full-support Gaussian parameterization and exact Hermite expansion yield the same span because they preserve the coefficient-vector span. Thus this is an explicit exact Hermite-to-representation dictionary for a cost-indexed restricted family, with no independent-branch approximation.

When \(r\ge D\), the partition \((1,\ldots,1)\) occurs and its map is surjective onto the whole plethysm. Hence no nonzero homogeneous degree-\(D\) certificate can vanish on all Waring-rank-\(r\) forms if \(D\le r\). This recovers the strongest simple saturation statement for the Waring hierarchy.

The same scheme extends to sums of products of linear forms (secants of the Chow variety). There the individual-summand pullback is the Foulkes–Howe map
\[
\operatorname{Sym}^{m}(\operatorname{Sym}^dV^*)
\longrightarrow\operatorname{Sym}^{d}(\operatorname{Sym}^{m}V^*),
\]
and the secant pullback combines these maps with the coproduct indexed by copy occupancies. Its kernel is exactly the degree-\(D\) ideal of the restricted family. This is a known geometric interpretation, and it immediately shows where complicated plethysm/multiplicity problems enter.

Importantly, one cannot assume that the canonical Foulkes–Howe map is injective whenever \(m\le d\): degree-five equations of the fifth Chow variety already give counterexamples at \(m=d=5\). Abstract Foulkes multiplicity inclusion and injectivity of this particular canonical map are distinct statements.

## 8. Pulling the restricted witness back to a permanent

Define the linear substitution \(S:\operatorname{Sym}^4\mathbb C^{16}\to W\) by putting
\[
X=\operatorname{diag}(x+y,x+y,x-y,x-y)
\]
and setting all off-diagonal entries to zero. Then
\[
S(\operatorname{per}_4)=q,
\qquad S(\operatorname{det}_4)=q.
\]
A sum of two fourth powers remains a sum of two fourth powers under every linear substitution. Therefore
\[
\widetilde A=(S^{\otimes4})^\dagger A S^{\otimes4}\succeq0
\]
vanishes on every Waring-rank-two form in 16 variables, but has strictly positive expectation on \(\operatorname{per}_4^{\otimes4}\). This is a genuine permanent-family violation of a restricted-family multiplicity equation.

If a globally \(U(16)\)-invariant probe is desired, average the conjugates of \(\widetilde A\). All Waring-two forms still have zero expectation. The expectation on permanent is positive because the integrand is continuous, nonnegative, and positive at the identity, hence positive on an open neighborhood of positive Haar measure.

This proves only \(\underline R_W(\operatorname{per}_4)>2\), far weaker than standard known catalecticant bounds (36 in this case). Its purpose is to verify the entire framework on a noncentral multiplicity example. Its failure on a two-gate easy polynomial prevents any claim of progress to unrestricted VP from this example alone.

## 9. Verification and sources

Files:

- `repr_binary_quartic.py`: standard-library Python, exact `fractions.Fraction` arithmetic, including all 70 columns of the projector.
- `repr_binary_quartic_summary.json`: machine-readable exact constants and assertion summary.
- Independent audit by the model-chain agent: `model_chain_quartic_audit.py` constructs the five Riesz vectors of \(Jc_j\) directly and checks that their orthogonal projector equals the balanced-word projector in every column. It does not depend on the chosen \(v,u\) matrices.

Checks completed:

1. Raising-operator kernel dimension two and displayed vectors lie in it.
2. Exact Fischer metric, matrices, noncommutation, and spectral masses.
3. Full 70-dimensional self-adjointness, idempotence, trace/rank five.
4. Both balanced-word formulas agree in every column.
5. Four two-power points, including negative coefficients and rational weights, map to exactly zero.
6. Symbolic covariant proof covers all complex two-power inputs, not merely the test points.
7. Target expectation is exactly \(1/7\) after normalization.

Relevant primary literature, read to check context and avoid incorrect claims:

- J. M. Landsberg and G. Ottaviani, *Equations for secant varieties of Veronese and other varieties*, arXiv:1111.4567. Secant equations and non-Abelian/generalized catalecticants. General background, not a source for the new finite oscillator expression.
- M.-W. Cheung, C. Ikenmeyer, S. Mkrtchyan, *Symmetrizing Tableaux and the 5th case of the Foulkes Conjecture*, arXiv:1509.03944. The abstract explicitly reports degree-five equations for the fifth Chow variety and no degree-five equations for the sixth. Web source `turn220view1`.
- M. Y. Lim, *The number of irreducibles in the plethysm s_lambda[s_m]*, arXiv:2503.21108. Gives the multiplicity-free example \(s_3[s_3]=s_9+s_{72}+s_{63}+s_{522}+s_{441}\). Sources `turn208academia9`, `turn220view2`; this explains why the permanent-3 sixth-moment distinction lives in a multiplicity-free sector rather than a first noncentral example.
- J. I. Han, *The border Waring rank of x_1...x_n is 2^{n-1}*, arXiv:2609.09141 (September 2026). Abstract read, proof not audited. It reports exponential border-Waring rank for a monomial with a linear-size multiplication circuit, strengthening the conceptual warning against inferring general arithmetic lower bounds from Waring/Gaussian decomposition size. Do not confuse its symmetric 'permanent tensor' terminology with the \(n^2\)-variable permanent polynomial. Web source `turn220view3`.

## 10. What remains for VP versus VNP

The successful object is an orientation-sensitive ideal projector for a restricted parameterization. The missing theorem is a gate-budget-dependent constraint that survives all allowed arithmetic DAG topologies. The current example shows explicitly why extending a restricted ansatz without checking closure under multiplication and reuse is invalid.

A defensible next test is to enlarge the input family from sums of powers to a class closed under a prescribed number of additional products, recompute the exact copy-partition/Hermite span, and locate when this particular ideal direction disappears. The relevant output is a proved family of disappearing/persisting multiplicity directions, with gate costs and certificate degree tracked. Any scalable lower-bound claim must then give a permanent component outside the resulting space at asymptotically sufficient size.

# 11. Additional result: a complete all-topology two-multiplication calibration

This subsection supersedes the purely Waring-cost limitation for the finite calibration: we can also give an exact general-DAG multiplication-cost obstruction, at a much smaller finite scale. It is still not an asymptotic circuit lower bound.

## 11.1 Precisely specified cost model

Allow arbitrary complex linear combinations and constants for free. Count binary multiplication gates. Permit arbitrary DAG reuse, cancellations, inhomogeneous intermediate computations, and any topology. Require the final output to be a homogeneous quartic in two variables. Let this output class with at most \(s\) multiplication gates be \(\mathcal C_s^{(2,4)}\).

Then
\[
\boxed{
\mathcal C_2^{(2,4)}
=\{u(x,y)^2:u\in\operatorname{Sym}^2\mathbb C^2\}.
}
\]
Proof covering all topologies: before the first multiplication, every available expression is affine linear. Its output is \(g_1=\ell_1\ell_2\), with homogeneous quadratic part \(u=\ell_1^{[1]}\ell_2^{[1]}\). Before a second multiplication, every expression is of the form \(\alpha g_1+\ell\), with \(\ell\) affine linear. Thus
\[
g_2=(\alpha g_1+\ell)(\beta g_1+m),
\]
and the final free linear combination has quartic part \(\gamma\alpha\beta u^2\). Homogeneity of the output forces its quartic part to be the entire output; cancellations of lower degrees do not change this conclusion. Complex scalars can be absorbed into \(u\). Conversely every binary quadratic factors over \(\mathbb C\), so compute \(u\) with one multiplication and square it with the second.

Every binary quartic factors into four linear forms, so
\[
\boxed{\mathcal C_3^{(2,4)}=\operatorname{Sym}^4\mathbb C^2.}
\]
This gives an exact and fully understood finite cost transition, not just a topology-specific restriction.

## 11.2 Three copies and the missing representation

Now use three copies, not the four copies in the Waring example:
\[
\mathcal H^{(3)}=\operatorname{Sym}^3(\operatorname{Sym}^4\mathbb C^2),
\qquad \dim\mathcal H^{(3)}=35.
\]
Its irreducible decomposition is
\[
\mathcal H^{(3)}
=S_{(12)}\oplus S_{(10,2)}\oplus S_{(9,3)}
\oplus S_{(8,4)}\oplus S_{(6,6)}.
\]
Dimensions are \(13,9,7,5,1\), respectively. The physical quadratic Casimir \(K_3\) has eigenvalues
\[
156,\quad112,\quad96,\quad84,\quad72.
\]
In three-color variables of degree four per color,
\[
K_3=36I+\sum_{a\ne b}F_{ab}F_{ba}.
\]
The exact orthogonal projector
\[
\boxed{
B=P_{(9,3)}=
\prod_{c\in\{156,112,84,72\}}
\frac{K_3-cI}{96-c}
}
\]
has rank seven.

The square parameterization gives a linear map
\[
L:\operatorname{Sym}^6(\operatorname{Sym}^2\mathbb C^2)
\longrightarrow \mathcal H^{(3)},
\qquad L(u^{\otimes6})=(u^2)^{\otimes3}.
\]
The source dimension is 28. Exact expansion of \((ax^2+bxy+cy^2)^2\) in three copies gives all 28 degree-six parameter coefficient vectors. Fraction Gaussian elimination gives rank exactly 28, and \(B\) annihilates every one of these vectors. Therefore
\[
\boxed{
\operatorname{span}\{p^{\otimes3}:p\in\mathcal C_2^{(2,4)}\}
=\ker B,
}
\]
so the absent \(S_{(9,3)}\) is precisely the complete degree-three certificate space for this actual all-topology cost class.

## 11.3 Classical covariant and exact operator normalization

Define the Hessian with no scalar normalization,
\[
H(p)=p_{xx}p_{yy}-p_{xy}^{2},
\]
and the sextic covariant
\[
T(p)=\operatorname{Jac}(p,H(p))
=p_xH(p)_y-p_yH(p)_x.
\]
It is cubic in the quartic coefficients. Polarization defines a linear map
\[
T:\mathcal H^{(3)}\to
\operatorname{Sym}^6\mathbb C^2\otimes\det^3,
\]
whose target is exactly \(S_{(9,3)}\).

For \(u=ax^2+2bxy+cy^2\), direct differentiation gives
\[
H(u^2)=48(ac-b^2)u^2,
\]
hence \(T(u^2)=0\), including all degenerate quadratics.

The normalization is
\[
\boxed{T^\dagger T=14400\,B.}
\]
Here is an exact highest-weight proof. In raw quartic coefficients \(c_0,\ldots,c_4\), the coefficient of \(x^6\) in \(T(p)\) is
\[
288c_0^2c_3-144c_0c_1c_2+36c_1^3.
\]
Its Fischer Riesz vector in the three-color orbit-average basis is
\[
h=\frac1{12}e_{003}-\frac14e_{012}+\frac16e_{111}.
\]
The basis norms are \(1152,96,216\), so
\[
\|h\|^2=20.
\]
Since \(\|x^6\|^2=720\), we have \(T^\dagger x^6=720h\). Schur's lemma gives
\[
TT^\dagger=\kappa I,
\qquad
\kappa=\frac{720^2\cdot20}{720}=14400.
\]
The target occurs once, proving the identity. It was additionally checked by independently constructing all seven polynomial coefficients of \(T\), their Fischer Riesz vectors, and all 35 columns of \(T^\dagger T\).

Thus the exact cost obstruction can be written as
\[
\boxed{
\langle p^{\otimes3},Bp^{\otimes3}\rangle
=\frac{\|\operatorname{Jac}(p,H(p))\|_F^2}{14400}.
}
\]
The function side is a classical differential covariant, the representation side is a specified missing irreducible, and the operator side is an explicit balanced-color Casimir projector.

## 11.4 Target and exact cost separation

For
\[
p_*=x^4+y^4,
\]
we have
\[
H(p_*)=144x^2y^2,\qquad
T(p_*)=1152xy(x^4-y^4)\ne0.
\]
The Fischer norms are
\[
\|p_*\|_F^2=48,\qquad
\|p_*^{\otimes3}\|_F^2=48^3=110592,
\]
\[
\|T(p_*)\|_F^2
=1152^2(5!1!+1!5!)=318504960.
\]
Therefore
\[
\boxed{
\langle p_*^{\otimes3},Bp_*^{\otimes3}\rangle
=\frac{110592}{5},\qquad
\frac{\langle p_*^{\otimes3},Bp_*^{\otimes3}\rangle}{\|p_*\|_F^6}
=\frac15.
}
\]
This proves its exact minimum multiplication count is three: two gates are excluded, three suffice by factorization.

Let \(\zeta=e^{i\pi/4}\). The diagonal entries
\[
x+\zeta y,\quad x-\zeta y,\quad
x+\zeta^{-1}y,\quad x-\zeta^{-1}y
\]
have product \(x^4+y^4\). Thus a linear substitution of \(\operatorname{per}_4\) gives \(p_*\), and the adjoint pullback of \(B\) excludes every general 16-variable quartic with two multiplication gates while detecting permanent. This proves the weak but actual all-topology bound \(\operatorname{MC}(\operatorname{per}_4)\ge3\). The same statement holds for determinant and is weaker than standard derivative/Hessian lower bounds. It is a finite proof of the methodology's consistency, not an improvement on known complexity lower bounds.

The distinction between the two examples is essential:

| Probe | Output family annihilated | Copies | Target | Exact limit |
|---|---|---:|---|---|
| \(A\), noncentral multiplicity projector | Quartic Waring border rank \(\le2\) | 4 | \((x^2-y^2)^2\), expectation \(1/7\) | Target itself has two multiplication gates |
| \(B=P_{(9,3)}\), missing-irrep projector | All homogeneous binary quartics with \(\le2\) multiplication gates, every topology | 3 | \(x^4+y^4\), expectation \(1/5\) | Three gates already compute every binary quartic |

Code and data: `repr_cost2.py`, `repr_cost2_summary.json`. All calculations use exact `Fraction` arithmetic. The computation closes the full finite span, not just a list of examples. Extending the cost bound from two to three annihilates the entire certificate space in this binary-quartic model, so asymptotic progress requires growing variable/degree/cost families rather than extrapolation from this finite transition.
