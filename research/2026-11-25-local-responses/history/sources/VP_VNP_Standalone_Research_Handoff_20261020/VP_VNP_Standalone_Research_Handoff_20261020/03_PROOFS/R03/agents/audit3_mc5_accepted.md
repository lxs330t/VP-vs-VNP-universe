# Accepted and independently audited addendum: exact five-product quartics

Proof construction: representation3. Canonical audit and coverage clarifications: audit3. The complete case proof below was independently rederived and accepted by audit3. Root has separately reviewed the algebra; symbolic checks support the three high-degree identities but do not replace the proof. No literature novelty claim. Scope is EXACT homogeneous output with arbitrary nonhomogeneous intermediate registers, not projected output. Any border conclusion is only for closure of the exactly homogeneous-output class; ordinary full-output approximation is not covered.

**Theorem.** Every exactly homogeneous quartic p in N variables computed over C by at most five nonscalar products satisfies codim Crit(p)<=3. In particular every such quartic in four variables is projectively singular. Thus MC(x1^4+x2^4+x3^4+x4^4)=6: the six-product upper bound computes four squares q_i and the two products (q1+iq2)(q1-iq2), (q3+iq4)(q3-iq4).

We allow all nonhomogeneous intermediates, arbitrary constants, reuse, and cancellation. Center the circuit. Write F_r for physical polynomials of degree at most r and suppress constants/linears from registers. All register orders are at least two.

## A. Quadratic-extension lemma

Let q be a split homogeneous quadratic. Let P be a centered single product of operands in span(linears,q). Let R be ANY polynomial of order at least two that is a quadratic expression in span(linears,q,P), not necessarily a product. Suppose an exactly homogeneous quartic p is a quadratic expression in span(linears,q,P,R). Then p is singular in four variables.

When P or q is redundant, discard it; degeneracies below only reduce the spaces. By rescaling registers freely, the three cases for P are:

1. degree P=4: P=(q+l)(q+m)=q^2+S q+r, S=l+m, r=lm.
2. degree P=3: P=m(q+l)=m q+r, r=ml.
3. degree P<=2: P is homogeneous quadratic.

We may change R by any affine combination of earlier registers without changing the quadratic outer expression space. Write the outer expression as A R^2+R U+R0, where U is affine in linears,q,P and R0 is quadratic in those quantities.

### A1. High R

If deg R>4, then A=0 because 2 deg R exceeds every competing degree; the P coefficient in U is also zero because deg R+deg P>2 deg P. A constant multiple of R can be absorbed into R0. Thus p=R(bq+K)+R0 with K linear. The only nontrivial degree triples are (deg P,deg R,deg U)=(4,6,2),(4,5,1),(3,5,1). Degrees 8 for R when P has degree4 and degree6 when P has degree3 force U=0, reducing to R0, whose quartic is a product of two quadrics by elementary highest-degree cancellation.

For degree P=4 and degree R=6, after scaling,

R=P(q+L)+Cq^2+qM+Q,
U=q+K,
R0=A0 P^2+B Pq+P H+C0 q^2+qI+J+lower,

with L,M,K,H,I linear and Q,J quadratic. Degrees 8 and 7 force A0=-1 and K=S-L. Hence U(q+L)=P+T with T=L(S-L)-r. The degree6 equation forces T=-(B+C)q. Combining those exact relations, degree5 forces H=CL-M. The quartic component then is

p=q(CLS-ML-Cr+Q+C0 q),

and factors. Here additions to the lower coefficients of R0 only add another multiple of q to the displayed quartic; constant multiples of P have quartic q^2 and are included in C0.

For degree P=4 and degree R=5,

R=P L+Cq^2+qM+Q,
U=K.

The P^2 coefficient of R0 is zero; degree6 forces LK+Bq=0, and degree5 forces H=-CK. Therefore the quartic is

p=q(-CKS+MK+C0q),

and factors.

For degree P=3 and degree R=5,

R=P(q+L)+Cq^2+qM+Q.

Degree6 forces U=-m after a nonzero overall scaling, with the P^2 coefficient of R0 equal to one. Degree5 gives m(l-L)=kappa q and B=C-kappa. Exact substitution leaves quartic

p=q(Cml-mM+mH+C0q),

which factors. If the P^2 coefficient was zero, U=0 and the simpler earlier-space case applies.

### A2. P has degree4 and R has degree at most4

The general quadratic expression R with degree<=4 is alpha P+cq^2+qM+Q, up to earlier affine terms. Subtract (alpha+c)P to obtain

R'=qK+Q', deg R'<=3.

The coefficient of P^2 in p vanishes by degree8. If R' has degree3, the coefficient of P R' vanishes by degree7. If R' is quadratic independent of q, the degree6 equation likewise kills P R' and Pq simultaneously; if proportional to q it is redundant. In every case quartic extraction gives

p=qG+c0 (Q')^2.

The common zeros q=G=Q'=0 are critical points. Three homogeneous equations in four variables have a nonzero common zero over C, so p is singular.

### A3. P has degree3 and R has degree4

After removing earlier affine terms,

P=m(q+l), r=ml,
R=P L+cq^2+qM+Q.

The R^2 and RP coefficients vanish by degrees8 and7. Thus p=R(aq+K)+A P^2+B Pq+P H+Cq^2+lower. Quartic extraction is

p=qG+rLK+A r^2.

The degree6 equation is

a(mL+cq)+A m^2=0.

If a is nonzero and c nonzero, m divides q, and the entire displayed quartic has linear factor m. If a is nonzero and c=0, L is a scalar multiple of m, so p=qG+m^2 G'; the common zeros q=G=m=0 are critical. If a=0 then A=0, and degree5 reads

mLK+q(cK+Bm)=0.

If m divides q, the quartic again has factor m. Otherwise gcd(m,q)=1, so LK=lambda q. If c=0, B=-lambda and the terms rLK+B rq cancel, leaving a multiple of q. If c is nonzero, K is proportional to m; either K=0 or L=0 (since q cannot divide m times a nonzero linear form when m does not divide q). Again p is a multiple of q. All cases are singular.

### A4. P has degree3 and R has degree at most3

The same form for R applies, with mL+cq=0. If c is nonzero, m divides q. The cubic parts of both P and R are then divisible by m; letting Q be R's quadratic component, quartic extraction from ANY quadratic outer expression gives p=mG+c0 Q^2. Its common zeros m=G=Q=0 are critical.

If c=0 and m divides q, the equation gives L=0. Then q and r=ml are divisible by m, the cubic heads of P and R are divisible by m, and every quartic term of the outer quadratic expression except a scalar multiple of R_2^2 is divisible by m. Thus the same normal form p=mG+c0 Q^2 and the same three-equation critical locus apply. This explicitly includes the branch omitted in the initial provisional text.

If m does not divide q, the equation forces c=L=0 and R=qM+Q. If m and M are independent linear forms, the degree6 equation for the quadratic expression in P,R forces all coefficients of P^2,PR,R^2 to zero, since their top is q^2 times a binary quadratic in independent m,M. The quartic is then a multiple of q. If M=kappa m, replace R by Q'=R-kappa P, which is quadratic. The degree6/5 equations kill P^2 and P Q' (unless Q' is a redundant multiple of q). Quartic extraction gives p=qG+c0(Q')^2. The degree<=2 case for R is the same argument.

### A5. P is quadratic

Let Q1=q,Q2=P be independent, or reduce to one. If R has degree4, its quartic head is a binary quadratic in Q1,Q2; the R^2,RQ_i,R times linear coefficients are killed by degrees8,6,5. Thus p is a binary quadratic in Q1,Q2 and factors. If R has degree3, write R3=Q1 A+Q2 B. The R^2 and RQ_i coefficients are killed by degrees6 and5. Then

p=quadratic_form(Q1,Q2)+L(Q1 A+Q2 B).

The common zeros Q1=Q2=L=0 are critical. If R is quadratic, p is a quadratic form in three quadratics and is critical on their common zero set. This completes the lemma.

## B. Any high register in a five-product exact quartic reduces to the lemma

Use q=h1,P=h2. If h3 has degree>4 and h4 uses h3, then deg h4>deg h3 and h4 is the unique highest-degree register. Gate5 cannot use h4, since its product degree would exceed all earlier degrees and could not cancel in the final exact quartic. Thus p is a quadratic expression in span(linears,q,P,h3), and h3 is a quadratic expression in the earlier span: apply Lemma A.

If h3 has degree>4 and h4 does not use it, both h3 and h4 are quadratic expressions in span(linears,q,P). If their highest degrees differ, gate5 cannot use the unique higher register, and p is a quadratic expression in the earlier span plus the lower register: apply A. If their highest degrees agree but their top forms are independent, gate5 cannot use either high register; the output is quadratic in the earlier span. If their top forms are proportional, replace them by the unique high register Z and the residual R=h4-kappa h3. Gate5 cannot use Z. Since both Z and R are quadratic in the earlier span, the entire output is quadratic in span(linears,q,P,R): apply A.

If h3 has degree<=4 but h4 has degree>4, gate5 cannot use h4, so p is quadratic in span(linears,q,P,h3), and A applies. A high gate5 cannot appear in an exact quartic if all earlier degrees are<=4. Therefore it remains only to handle circuits where all five register degrees are<=4.

## C. All registers have degree at most4

Let S=span(linears,h1,h2,h3,h4), and let q,c,t be dimensions of its quadratic, cubic, and quartic leading spaces, respectively. Then q>=1 and q+c+t<=4. Each of these leading spaces grows monotonically as registers are added. The final gate, if it contributes a quartic, has operand leading degrees (2,2) or (3,1); no degree4 operand can occur because the other centered operand has degree>=1.

If t=0, there is no earlier quartic, so p is the product of two quadrics or a cubic and a linear, hence singular in four variables. Thus suppose t>=1.

### C1. q>=3

The only nontrivial pattern is (q,c,t)=(3,0,1); q=4 implies t=0. Because no cubic leading space ever existed, the unique earlier quartic head was generated by a product of two available quadratics. Both it and the final quartic product belong to the quadratic algebra of three available quadratics. Their common zero set is critical and nonzero in four variables.

### C2. q=2

If c=0, all earlier quartic heads and the last product are binary quadratic forms in the two available quadratics Q1,Q2, so p factors. The only case with c>0,t>0 is (2,1,1). Let C3 be the unique cubic head. At its first appearance, either an actual cubic product creates it, or a cancellation between quartic heads creates it. Since there was no earlier cubic head, those earlier quartic heads came from quadratic-by-quadratic products. In either event C3 belongs to (Q1,Q2). The unique earlier quartic head was first created either by a quadratic product or by C3 times a linear. The final quartic therefore has form

p=quadratic_form(Q1,Q2)+L C3.

It is critical on Q1=Q2=L=0.

### C3. q=1

Write Q for the unique quadratic head. If c<=1, every cubic head is Q times a linear (at first cubic creation, quadratic operands have only the Q direction); every quartic head and the last quartic product is consequently divisible by Q. The only remaining dimension pattern is (q,c,t)=(1,2,1).

There are four independent prefix registers. Hence h2 is cubic or quartic; it cannot be a new quadratic or a redundant register.

If h2 is cubic, it has form h2=QM+H2 where its quadratic component H2 is divisible by the linear M. A second ordinary cubic head is divisible by Q. A second cubic head created by canceling quartic heads is also divisible by Q: two quadratic-by-quadratic products have cubic parts divisible by Q; two cubic-by-linear products with proportional quartic heads have proportional linear multipliers, so their H2 contributions cancel; in the mixed case, equality QM L proportional to Q^2 forces ML proportional to Q, and H2 L is divisible by Q. Thus all cubic and quartic heads are divisible by Q.

If h2 is quartic, its quartic head is proportional to Q^2. If h3 is an ordinary cubic, reduce to the preceding argument, since its quadratic component has the relevant linear factor. Otherwise h3 has the same quartic head, and R=h3-kappa h2 has form R3=QM with arbitrary quadratic part H2. Gate4 must create the second cubic head. An ordinary cubic or a cancellation of two quadratic-by-quadratic products is divisible by Q. The only other case is a cubic-by-linear product using R, whose quartic head QM L cancels Q^2. Then ML is proportional to Q, and the new cubic head has form H2 L+Q A. All available cubic heads and the quartic head Q^2 share the linear factor L. The final quartic output therefore shares that factor L.

Every outcome in C3 is reducible, hence singular in four variables. This completes the exhaustive proof. Every singular-locus construction used at most three homogeneous equations (or fewer in a factorization case), so it proves codim Crit(p)<=3 in arbitrary N, not only singularity in N=4.

## Independent audit clarifications

### Coverage of the high-degree branches

After centering, h_2 has degree at most4. Thus the first high register is h_3 or h_4. If a high register is the unique largest-degree available register, a nonzero coefficient of that register in a final multiplicative operand would force a new degree larger than every earlier degree; no earlier output could cancel it. The register may still occur as an output summand and cancel the last product. Lemma A deliberately includes that possibility by allowing R to be an arbitrary quadratic expression in the earlier span.

When two high registers have unequal degrees, remove only the higher one from the final operands; retain the lower one in R. Their output summands remain quadratic expressions in the earlier span. When two high heads have equal degree and are proportional, replace one by the head-cancelled residual; the unique remaining high register is removed only from the final operands. This supplies all cases of B without an invalid wholesale-discard shortcut.

### The filtration count in C

For the nested physical polynomial spaces S_j=span(linears,h_1,...,h_j), each added independent register increases exactly one of the quadratic, cubic or quartic leading-space dimensions by one. All three dimensions are monotone. The final prefix has at most four independent nonlinear registers, so q+c+t<=4. A redundant register or zero gate reduces this total and cannot create an omitted pattern. The case q=1,c=2,t=1 therefore uses four independent prefix registers and forces the chronological alternatives enumerated in C3.

For C2, the first cubic head either comes from a genuine cubic product QL or from cancellation of quartic heads. Before that first cubic head there are no cubic operands, so all quartic products are quadratic-by-quadratic. Their cubic parts lie in the ideal generated by the available PURE quadratic leading parts. Those parts inject into the final span(Q1,Q2), even when a later head cancellation reveals another quadratic. Thus the unique cubic head is in (Q1,Q2), which is exactly what the three-equation critical-locus argument requires.

For C3 with first cubic h_2=QM+H2, H2 is divisible by M. A later cubic created by cancellation of two cubic-by-linear quartic products has proportional final linear multipliers, so its H2 terms cancel; cancellation against Q^2 forces ML proportional Q, making H2 L divisible by Q. With first quartic h_2 and a cubic residual R=QM+H2 from two quartic registers, H2 need not divide M. The only exceptional cancellation instead forces ML proportional Q; all existing and newly created heads then share the LINEAR factor L. This distinction is necessary, and the proof uses it rather than incorrectly claiming divisibility by Q in every branch.

### Why three equations imply the result

Every normal form in A or C has a critical locus containing the common zero set of at most three homogeneous positive-degree polynomials: for example p=qG+cQ^2 uses (q,G,Q), p=mG+cQ^2 uses (m,G,Q), and p=quadratic_form(Q1,Q2)+L C3 with C3 in (Q1,Q2) uses (Q1,Q2,L). In N affine variables the height theorem gives codimension at most3. If a displayed equation vanishes identically or factors dependently, the common zero set only grows. Products p=AB have Crit containing V(A,B), so have codimension at most2. These arguments handle all degenerate coefficients without genericity assumptions.

### Arithmetic and operator audits

- `target3_mc5_high_identities.py` checks the three hard A1 polynomial reductions over the integers after clearing denominators; the corrected P4/R6 term includes -Cr.
- `audit3_aronhold_metric.py` independently expands the sparse Aronhold S,T JSON and verifies the Riesz Gram, idempotent G-self-adjoint projector and Fermat weight22/88515. No code from the producing agent is imported.
- These checks corroborate explicit identities; the all-circuit theorem follows from the case proof and coverage above.

No asymptotic VP/VNP separation follows. The result is a finite sharp nonscalar multiplication count and a useful calibration of exact-output versus projected models. The proof does not provide a same-budget homogenization theorem for arbitrary circuits.
