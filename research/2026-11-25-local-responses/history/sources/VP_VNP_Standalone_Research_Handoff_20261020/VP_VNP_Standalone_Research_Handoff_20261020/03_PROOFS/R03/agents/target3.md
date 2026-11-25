# Round 3 target audit: an explicit permanent coefficient certificate, a genuine multiplicity direction, and a critical-profile ceiling

Owner: `target3`. Date: 2026-10-16. Field: C. Affine operations are free and nonscalar products are counted. Arbitrary constants, sharing, cancellation and all DAGs are allowed. All new universal statements below concern the degree-d projected supermodel and hence safely contain exact homogeneous circuits. No VP/VNP separation or record permanent bound is claimed.

## 1. Independent audit of the maximum-degree tail lemma

Let the centered circuit be

\[
h_i=(L_i+\sum_{j<i}b_{ij}h_j)(M_i+\sum_{j<i}e_{ij}h_j),\quad q_i=L_iM_i.
\]

The triangular ideal identity gives `(h_1,...,h_s)=(q_1,...,q_s)=I_s`. All q_i are homogeneous, so I_s is a homogeneous ideal. Resetting the first s gate outputs to zero before evaluating the tail gives a circuit whose output differs from the original by I_s, even if the quotient has zero divisors.

Take d=2^a, m>=a, and s=m-a. In the reset a-gate tail the first gate is q=q_(s+1), a homogeneous quadratic. The only earlier gate capable of degree 2^(j-1) before tail gate j is its immediate predecessor. Consequently induction on j shows

\[
[\widetilde h_j]_{2^j}=c_j q^{2^{j-1}}.
\]

The final gate is the only output root capable of degree d. Hence

\[
p_d=cq^{d/2}+\sum_{i\le s}q_iG_i,\quad\deg G_i=d-2.
\tag{1}
\]

This is an identity in the original polynomial ring. Zero coefficients, dependent factors and cancellation are allowed.

For a>=2, Crit(p_d) contains the **linear** space

\[
L_i=M_i=0\ (i\le s),\qquad L_{s+1}=0.
\]

On that space q_i and dq_i vanish for i<=s, and the derivative of `(L_(s+1)M_(s+1))^(d/2)` vanishes because d/2>=2. Therefore

\[
\kappa(p_d)\le2s+1,
\qquad
\operatorname{MC}(p)\ge a+\left\lceil\frac{\kappa(p)-1}{2}\right\rceil
=a+\lfloor\kappa(p)/2\rfloor.
\tag{2}
\]

**Boundary:** a=1 is excluded. A rank-two quadratic in two variables has MC=1 and kappa=2, contradicting the proposed +a expression if applied to degree two.

The full mixed-prefix theorem of `shared_gluing3` strengthens (2), and is the preferred all-budget formulation.

## 2. A fully prescribed degree-220 output coefficient certificate

Consider a quartic p in four variables x,y,z,w. Let M(p) be a 220 by 220 matrix defined without any adaptive choice:

* Rows and columns are indexed by degree-nine monomials alpha and beta in four variables, in the composition order used by the code.
* For each alpha choose the first i with alpha_i>=3; such an i exists because 9>4*2.
* The row indexed by alpha is the coefficient vector of
  `x^(alpha-3e_i) partial_i p`.

Define

\[
F_{220}(p)=\det M(p).
\tag{3}
\]

Every matrix entry is linear in the output coefficients. Thus F_220 is a homogeneous coefficient metapolynomial of degree 220.

If p has a nonzero critical vector v, evaluation of degree-nine monomials at v is a nonzero right kernel vector of M(p): every row vanishes at v, and some degree-nine monomial is nonzero. Hence

\[
\operatorname{Crit}(p)\ne\{0\}\quad\Longrightarrow\quad F_{220}(p)=0.
\tag{4}
\]

At (m,d)=(3,4), (2), or the stronger shared quartic normal form, gives kappa<=3. In four variables Crit therefore has a nonzero point. It follows that

\[
F_{220}(q)=0\quad\text{for every projected-MC<=3 quaternary quartic }q.
\tag{5}
\]

This is a concrete output coefficient certificate, not merely the existence of an elimination ideal. It is a global degree-220 certificate, not a bounded-copy-local operator.

### 2.1 Actual permanent target with a nonzero exact value

Use the linear specialization

\[
A=\begin{pmatrix}
x&y&z&w\\
2y&x&2w&-2z\\
z&2w&2x&-2y\\
w&2z&-2y&-2x
\end{pmatrix}.
\]

Exact permutation expansion gives

\[
\begin{split}
p=\operatorname{per}A={}&-4x^4+8y^4-4z^4+4w^4-4x^2y^2-10x^2z^2\\
&-6x^2w^2-4y^2z^2-12y^2w^2-12xyzw.
\end{split}
\tag{6}
\]

The exact determinant calculation gives

\[
\boxed{F_{220}(p)\equiv115117\pmod{1000003}.}
\tag{7}
\]

The modulus is prime (trial division is checked). A nonzero modular determinant certifies a nonzero integer determinant, so p is smooth over C and (5) detects this **same** actual permanent restriction. Therefore MC(per_4)>=4. This is weaker than the already available Hessian bound 8 and is explicitly a finite calibration.

An independent first target is

\[
A_0=\begin{pmatrix}
x&y&z&w\\
-y&-2x&-w&-z\\
z&w&-2x&-2y\\
2w&-2z&-y&-x
\end{pmatrix}.
\]

Its quartic is

\[
-4x^4-2y^4+2z^4-2w^4-6x^2y^2-2x^2z^2+9x^2w^2-3y^2z^2+5y^2w^2+9xyzw.
\]

The full 220 by 336 degree-nine gradient Macaulay map has full rank. Its selected 220 by 220 minor equals 325131 modulo 1000003. The selection list is in the JSON. Its canonical minor (3) is zero, illustrating the extraneous factors in a single Macaulay minor: smoothness does not imply that every chosen minor is nonzero. The main displayed target (6) was chosen to make the fully prescribed F_220 nonzero. Another agent independently found a third smooth permanent slice.

### 2.2 Relation to the more intrinsic discriminant

The resultant of the four cubic partials, a scalar multiple of the quaternary quartic discriminant, has coefficient degree 4*3^3=108. It vanishes on every projected-MC3 quartic and is nonzero on (6), since (7) proves smoothness. Thus a degree-108 certificate exists by an explicit standard resultant definition, even though its huge expanded coefficient formula is not printed. Under variable substitution g it transforms by det(g)^108 (up to the dual convention).

The concrete determinant F_220 and the intrinsic discriminant serve different presentation purposes: (3) has a short reproducible matrix rule and a recorded exact nonzero target residue; the degree-108 discriminant has a clean single determinant-character representation.

## 3. The finite witness is a multiplicity obstruction, not a missing Young diagram

This distinction can be certified explicitly, rather than left as a warning.

Let T(p) be the fourth derivative symmetric tensor, so

\[
T_{i_1i_2i_3i_4}(p)=\partial_{i_1}\partial_{i_2}\partial_{i_3}\partial_{i_4}p.
\]

Define the degree-four invariant

\[
I_4(p)=\sum_{\sigma_1,\ldots,\sigma_4\in S_4}
\left(\prod_{b=1}^4\operatorname{sgn}\sigma_b\right)
\prod_{a=1}^4 T_{\sigma_1(a),\ldots,\sigma_4(a)}(p).
\tag{8}
\]

The four epsilon contractions show directly

\[
I_4(p\circ g)=\det(g)^4 I_4(p).
\]

For p=xyzw (an exact three-product output), T is one exactly when its four indices are all distinct and zero otherwise. The surviving terms in (8) are the 576 Latin squares of size four; direct integer enumeration gives column-sign product +1 for every surviving term. Hence

\[
\boxed{I_4(xyzw)=576\ne0.}
\tag{9}
\]

It follows that I_4^27 is a degree-108 coefficient semiinvariant with exactly the **same** determinant character det^108 as the discriminant. Yet it is nonzero on the projected-MC3 class, whereas the discriminant vanishes there. In particular:

\[
\lambda=(108,108,108,108)
\]

has a nonzero small-circuit image and a nonzero annihilating direction in its multiplicity space. The discriminant and I_4^27 are independent since their restrictions to xyzw differ. Thus the multiplicity is at least two, the pullback rank is at least one, and the pullback kernel is at least one. The target has a nonzero component in the discriminant direction.

Under Riesz/Fischer identification the discriminant gives a rank-one PSD global operator A with

\[
\langle p^{\otimes108},A p^{\otimes108}\rangle=|\operatorname{Disc}(p)|^2.
\]

This realizes a genuine finite function–representation–operator chain inside an isotypic block that already occurs for small circuits. No normalized overlap or asymptotic spectral gap is asserted.

Exact checks also give I_4(sum x_i^4)=24^5=7962624 and I_4(p)=8066580480 for target (6). These values are calibrations, not separate lower bounds.

## 4. Rigorous target capacity of the new critical profile

The shared-gluing profile is

\[
g_m(d)=\max\{2u+t:u,t\ge0,\ u+t\le m,\ 2^u+2^t\le d\},
\]

and its safe inverted lower bound is

\[
B(\kappa,d)=\min\{m\ge\lceil\log_2d\rceil:\kappa\le2m-g_m(d)\}.
\]

Put A=floor(log_2(d-1)). Every admissible u,t is at most A, so g_m(d)<=3A for every m. Therefore, without any large-budget assumption,

\[
\boxed{B(\kappa,d)\le
\max\left\{\lceil\log_2d\rceil,
\left\lceil\frac{\kappa+3\lfloor\log_2(d-1)\rfloor}{2}\right\rceil\right\}.}
\tag{10}
\]

Indeed the m on the right passes the defining test since `2m-g_m(d)>=2m-3A>=kappa`.

For the original permanent, the subspace with two zero rows is contained in Crit(per_n), so kappa(per_n)<=2n. Equation (10) implies the entire critical-codimension implementation of this profile has capacity at most

\[
n+\left\lceil\tfrac32\lfloor\log_2(n-1)\rfloor\right\rceil.
\tag{11}
\]

No recent theorem is needed for this ceiling. It is O(n+log n), below the quadratic Hessian bound.

For an affine specialization per_n(B+Vx) which is **already homogeneous** of degree e>=2, its effective variable dimension is at most rank V<=n^2 and e<=n. Therefore the same profile has capacity at most n^2/2+O(log n), still polynomial. Arbitrary extraction of a homogeneous component is not assumed free.

An invariant-independent warning for all scalar critical-codimension approaches is furnished by the easy smooth family

\[
F_{N,d}=\sum_{i=1}^N x_i^d,\qquad
\kappa(F_{N,d})=N,\qquad
\operatorname{MC}(F_{N,d})\le N\ell(d).
\]

Since ell(d)=O(log d), critical codimension alone, even with a stronger unknown universal relation, cannot force superpolynomial complexity in polynomial N,d. The new linear-space condition can contain more information than kappa, but a permanent target already contains a critical linear space of codimension 2n; the scalar implementation here discards any further arrangement geometry.

## 5. Primary-literature update and audit scope

Ying Xie, *Dimensions of permanental varieties in arbitrary size*, arXiv:2609.27320v1 (23 Sep 2026), states

\[
\dim V_h(a,b)=\max(a,b)(h-1),\qquad
\kappa(\operatorname{per}_n)=2n.
\]

Primary full text: https://arxiv.org/html/2609.27320v1 and https://arxiv.org/pdf/2609.27320. Retrieval refs: turn259view0, turn259view1, turn261view0. Author affiliation in the paper: Kennesaw State University.

I read Sections 2–3 in full and checked the pivot identities, the two weighted highest-degree comparisons and their dimension accounting. The first comparison imposes the smaller permanental base together with cubic border relations. Above a nonzero (h-2)-permanent the second comparison reduces each fixed border fiber to a coordinate-support model; its dimension bound is for every fixed base point, not an unjustified generic fiber. The exceptional base has the required stronger codimension. No gap was found in this dimension proof. This is an ordinary mathematical audit, not a formal verification of the complete preprint. Reducedness is not needed here and is not independently re-proved in this report.

Consequences, if using this cited theorem, include product-count strength(per_n)=n and, for n=2^a, the mixed-profile lower bound n+ceil(3(a-1)/2) in its valid parameter range. These do not exceed the Hessian baseline and are not new target breakthroughs.

There is also an exact geometric ceiling for homogeneous **linear** smooth slices: no such slice of per_n can have more than 2n effective variables. If its vector subspace has dimension >2n, the projective dimension theorem forces a nonzero intersection with the critical cone (whose codimension is at most 2n by two zero rows), yielding a singular point of the restriction. Using the cited equality and Bertini, a generic 2n-variable linear restriction is smooth. Affine cancellation slices are not subject to this homogeneous-linear argument.

## 6. Reproducibility and status

* `code/target3_smooth_slice.py`: exact permanent expansions, prime check, gradient Macaulay ranks, selected determinant 325131 and canonical determinant 115117 modulo 1000003. Ten additional projected-MC3 circuit regressions give determinant zero. Random search chooses examples only; the determinant and universal vanishing proofs are exact.
* `results/target3_smooth_slice.json`: all target polynomials, weights, selected multiplier indices, ranks and residues.
* `code/target3_multiplicity.py`: direct 24^4 epsilon contractions, exact integer values and the Latin-square support check.
* `results/target3_multiplicity.json`: complete contraction counts and integer values.

The finite output certificate and its multiplicity interpretation are closed. The universal asymptotic goal remains open: no budget-growing coefficient certificate detected permanent beyond existing polynomial bounds. The explicit critical-profile ceiling shows that an eventual VP-scale candidate must preserve information beyond scalar singular codimension.

## 7. Additional exact algebra audit for the provisional MC5 argument

At the root's request I checked the three difficult A1 reductions in
`representation3_mc5_provisional.md`, using a new standard-library sparse
polynomial ring with exact integer coefficients. This verifies the algebra
**after the displayed assumptions**, not the exhaustiveness of the proposed
five-product proof.

For the (P4,R6,U2) case, substitute K=S-L, r=LK+(B+C)q and H=CL-M.
Weighted degrees five through eight cancel identically, and the quartic is
exactly q(CLS-ML-Cr+Q+C0q).

For the (P4,R5,U1) case, put f=LK+Bq. The exact unreduced identity is

\[
E=P f+q(-CKS+MK+C_0q)-CKr+QK.
\]

Its degree-six and degree-five components are q^2 f and Sq f; modulo f=0
the quartic is the claimed expression.

For the (P3,R5,U1) case put f=m(l-L)-kappa q, r=ml, B=C-kappa and U=-m.
The exact identity is

\[
E=P f+q(Cml-mM+mH+C_0q)+rH-mQ.
\]

Degree six is identically zero and degree five is mq f; modulo f=0 the
quartic is again the claimed expression. No discrepancy was found.

The six-product upper bound for Fermat4 is also checked exactly:
q_i=x_i^2 use four products, followed by
(q1+i q2)(q1-i q2) and (q3+i q4)(q3-i q4). Over the integer polynomial
ring, the output minus Fermat4 is exactly
-(i^2+1)(x2^4+x4^4), so it is zero over Q(i).

Files: `code/target3_mc5_high_identities.py` and
`results/target3_mc5_high_identities.json`. All four checks passed. The
decision on the universal MC5 statement remains with the full independent
case-coverage audit.
