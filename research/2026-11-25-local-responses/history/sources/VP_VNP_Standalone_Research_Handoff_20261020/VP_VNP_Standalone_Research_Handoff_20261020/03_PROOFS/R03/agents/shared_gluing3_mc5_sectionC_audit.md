# Independent audit of Section C of the provisional exact-five-product quartic proof

Owner `shared_gluing3`. Scope: only Section C of `representation3_mc5_provisional.md`, where every centered product register has degree at most four. No audit of Sections A/B is asserted here. Conclusion: Section C validates the claimed critical-codimension bound κ≤3, including the exceptional (q,c,t)=(1,2,1) branch and a last gate that contributes no quartic part.

## 1. Precise filtered dimensions

Let S=span(linears,h_1,...,h_4), with linears denoting the complete space of physical degree-one forms. Define U_j to be the homogeneous leading-image of S∩F_j in physical degree j, for j=2,3,4. Write q=dim U_2,c=dim U_3,t=dim U_4. Then q+c+t≤4 and q≥1 after deleting a zero first gate. These dimensions are monotone as registers are appended: an existing nonzero leading form cannot disappear by enlarging S.

A degree-four last product has leading operand degrees 2+2 or 3+1. No operand can have degree four because the other nonzero centered operand has degree at least one. If the last gate has degree less than four, set its quartic contribution to zero throughout: the final quartic is already in U_4, so every argument below still applies.

If t=0, a nonzero quartic output is the leading product of the last gate. It factors into positive-degree homogeneous forms, and κ≤2.

## 2. q≥3

The only case with t>0 is q=3,c=0,t=1. No cubic leading space existed at any earlier step. Every earlier quartic head therefore arose from quadratic-by-quadratic leading operands and belongs to Sym²(U_2). The last gate cannot have a cubic operand, so its quartic head belongs to the same space. Hence p is a quadratic form in three homogeneous quadratics Q_1,Q_2,Q_3. Their common zero set is critical, so κ≤3 by the height theorem.

## 3. q=2

If c=0, all quartic heads belong to Sym²(U_2). The output is a binary quadratic in two quadratic forms, and factors over C.

The remaining pattern is q=2,c=1,t=1. Let C be a generator of U_3. At its first creation:

1. An ordinary cubic product has a degree-two operand whose leading part is in U_2, so C∈(Q_1,Q_2).
2. Alternatively a new quartic register has a head proportional to an existing quartic head, and subtracting that pivot creates the first cubic. Before any cubic exists, every quartic product has operand degrees 2+2. Its cubic component is a quadratic leading form times a linear form, summed twice; it therefore belongs to (Q_1,Q_2). Their difference does also.

The unique quartic head was first generated either by a quadratic product or by C times a linear form. Every earlier quartic head is its scalar multiple. The last quartic product is likewise a quadratic product or C times a linear form. Thus

\[
p=\operatorname{quadform}(Q_1,Q_2)+LC,
\qquad C\in(Q_1,Q_2).
\]

On Q_1=Q_2=L=0, all derivatives vanish. Hence κ≤3. No assumption is needed that Q_1,Q_2 are themselves original degree-two registers: they are homogeneous degree-two polynomials selected from the filtered span, which suffices.

## 4. q=1,c≤1

Write Q for the unique quadratic leading direction. At the first cubic creation, an ordinary cubic product has head Q times a linear form. If the first cubic is exposed by quartic-head cancellation, the two quartic products occurred before any cubic was available; their cubic components are again Q times linear forms. Hence every cubic head in this one-dimensional cubic space is divisible by Q.

Every subsequently generated quartic head is either Q² times a scalar or a cubic head times a linear form. Thus all earlier quartic heads, and the last quartic product if present, are divisible by Q. The output factors, giving κ≤2.

## 5. q=1,c=2,t=1: exhaustive verification

Here q+c+t=4, so the first four registers are independent modulo linears. In particular h_2 cannot be redundant or create a new quadratic direction. It is cubic or quartic.

### 5.1 h_2 is cubic

After scalar normalization,
\[
h_2=QM+H,\qquad H=M\ell,
\]
because one operand of a degree-three product in span(linears,Q) must be linear. If h_3 creates an ordinary cubic, its head is Q times a linear form, and the fourth register's quartic head and all final products are divisible by Q.

Otherwise h_3 is quartic. Its head is either a nonzero multiple of Q² (type 2+2), or QM L (type 3+1). The fourth gate must create the second cubic direction, ordinarily or by cancelling its quartic head against h_3's. An ordinary cubic still has head Q times a linear form. For the cancellation case, the fourth gate cannot use the unique quartic register h_3 inside an operand; that would force degree at least five. Both quartic products therefore use only linears,Q,h_2.

- If both products have type 2+2, their cubic parts are divisible by Q.
- If both have type 3+1, proportional quartic heads force their scalar-weighted linear multipliers of h_2 to be proportional. The corresponding H contributions cancel. The remaining cubic residual is divisible by Q.
- In the mixed case, proportionality requires ML to be proportional to Q. Since H=Mℓ, the extra term HL is then divisible by Q.

Thus both cubic directions and the quartic head are divisible by Q. So is the final output, whether the fifth gate has a quartic component or only cancels lower output degrees.

### 5.2 h_2 is quartic and h_3 is ordinary cubic

The quartic head of h_2 is a scalar multiple of Q², and its cubic component is Q times a linear form. The ordinary cubic h_3 has head QM and quadratic part Mℓ. The same three cancellation types above apply to h_4 versus h_2. In the mixed type 2+2 / 3+1 case, ML∝Q ensures MℓL is divisible by Q. All cubic and quartic heads remain divisible by Q.

### 5.3 h_2 and h_3 are quartic

Both have proportional heads Q²; otherwise t would already be two and the final dimension pattern would be impossible. Neither can use the other's unique quartic head in a product of degree at most four. Their cubic components are Q times linear forms. Subtract the proportional heads:
\[
R=h_3-\alpha h_2=QM+H,
\]
where M is nonzero and H is an arbitrary homogeneous quadratic. A zero cubic residual would either create a second quadratic direction or be redundant, contradicting q+c+t=4 with only one prefix register left.

The fourth register must create the second cubic direction. An ordinary cubic, or the residual from two type-2+2 quartics, has head Q times a linear form. The only exceptional case is a type-3+1 product with cubic operand αR+βQ+linear and linear operand L, whose quartic head cancels Q². The cancellation forces
\[
ML=\gamma Q,\qquad\gamma\ne0.
\]
Its new cubic head is
\[
\alpha HL+QA
\]
for a linear A. Consequently the two available cubic heads QM and αHL+QA, the only quadratic direction Q, and the quartic head Q² all share the nonzero linear factor L.

The last quartic product has type 2+2 or 3+1 and therefore shares L; every earlier quartic head does too. If the fifth register has degree less than four, only the earlier quartic-head contribution remains and still shares L. The final p factors, so κ≤2.

This exhausts the exceptional pattern. It supplies the detailed justification for the brief mixed-cancellation sentences in Section C.

## 6. Audit conclusion and limits

Under the hypothesis that all five register degrees are at most four, the exact homogeneous quartic output always satisfies κ≤3. Thus it is singular in four variables. No gap was found in Section C after making the filtration and last-gate cases explicit.

This audit does not validate the separate high-register reduction or the quadratic-extension lemma. Those require the independent audits assigned elsewhere. It also does not apply to projected quartic components of higher-degree outputs.
