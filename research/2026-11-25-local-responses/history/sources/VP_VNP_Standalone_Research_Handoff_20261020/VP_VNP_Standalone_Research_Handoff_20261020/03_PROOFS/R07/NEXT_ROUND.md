# Round 8 research handoff: one conjecture, five independent proof obligations

Field C, characteristic zero; division-free nonuniform arithmetic complexity. No VP/VNP separation or superpolynomial lower bound is assumed. Preserve the exact distinction between MC, homogeneous shared-state count mu, complete critical-value size nu, and finite-jet image Gamma.

## Established starting point

Read `README_zh.md`, the integrated report Sections 4–6, and `agents/model.md` M5–M8. For all normalized cubic actions

    A_Y(0,0)=0, A_YY(0,0)=I,

there is a unique zero-seed formal branch and a global polynomial map Gamma_{N,M,d}=H_d A(X,Y(X)). Parameter count

    P=binom(N+M+3,3)-M-M(M+1)/2.

Coordinate parameter degree <=2d-2 for d>=2, sharp. Every <=m-product homogeneous circuit output lies in Gamma_{N,2m,d}; a whole polynomial circuit-parameter family factors polynomially through Gamma. Every image point has specialized MC O(N^2+M^2(d+1)^2); the universal output polynomial has ordinary circuit size O((N+M+1)^3(d+1)^2).

The recursion is

    A=a(X)+b(X)^T Y+Y^T Y/2+Y^T H(X)Y/2+C(Y,Y,Y)/6,
    Y_1=-b_1,
    Y_r=-1_(r=2)b_2-HY_(r-1)-(1/2)sum_(u+v=r)C(Y_u,Y_v).

The target is N=n^2,d=n. Physical GL_N acts equivariantly. Auxiliary orthogonal changes preserve normalization; independent quadratic dummy auxiliaries pad M. A general unnormalized regular-action family need not admit polynomial global normalization; circuit lifts do because their Hessians are hyperbolic with unit-triangular block.

## Central research target

Find one explicit relation/invariant of this PARTICULAR Gamma image with a proved all-parameter budget bound. First obtain and audit an exact theorem for controlled M,d. State what scaling, target nonvanishing and closure hypothesis would be needed to turn it into a lower bound. A counterexample or no-go theorem is a complete outcome.

Do not replace the shared cubic recursion by arbitrary independent derivative factors. Do not count the full derivative algebra as the auxiliary witness. Do not assume the desired low-complexity controller or choose only convenient topologies.

## Necessary adverse controls

1. determinant, with a polynomial shared lift;
2. powers of a nondegenerate quadratic: maximal catalecticants at logarithmic mu;
3. disjoint determinant products: beta_2,4=Theta(n^8), larger than permanent;
4. h_n=sum_r prod_i X_(i,i+r)+2det_n: concise/full matching support, same square-zero dimension and top components as permanent;
5. cancellations, zero/redundant slots, dense normalized cubic tensors;
6. auxiliary coordinate changes and quadratic stabilization.

The permanent-only nonlinear first apolar class is Koszul. Removing all Koszul classes removes the known distinction. Strength-only conditions cannot exclude per_n at budgets >=n, because str(per_n)<=n. Canonical jets are split linear re-encodings at fixed degree and do not evade coefficient-degree saturation.

## Literature connection to check before new elusiveness claims

Raz2010 and Narayanan2026 (TR26-138/arXiv2607.15848) give elusive-map and sumset methods. But weighted-per coefficient map Psi:C^(n^2)->W_n itself has degree n. It is NOT (P,2n-2)-elusive for P>=n^2, by padding Psi itself as a competing map. Only evading the PARTICULAR Gamma map can help directly at these budgets. Do not infer a useful structured rank bound from its generic parameter-dimension upper bound alone.

## Suggested division of work

Model/elimination: select a tractable restriction or filtration of Gamma; prove coverage and exact costs; identify image versus closure.

Operators: construct one explicit joint operator/matrix from the recursion or mixed Hessian blocks; prove an all-action bound, not a pointwise observation.

Representation: organize that SAME object into physical GL_N modules and multiplicity data; determine what auxiliary invariance requires.

Targets: evaluate the SAME candidate exactly on per/det and all controls; seek a formula with growing parameters rather than one finite exception.

Audit: try to falsify universality by cheap examples, gauge, stabilization and closure; isolate the earliest unproved implication. Agreement is not proof.

Each proposition card must state hypotheses, conclusion, parameter range, detailed proof, dependencies, computational cost, target evaluation, counterexamples, exact/border scope, and novelty status. Use exact rational or symbolic identities; label finite-field ranks only as corroboration unless characteristic transfer is justified. Do not spawn additional agents beyond the agreed team without reason.

## What would count as progress toward the large theorem

A genuine all-circuit inequality with target violation is required. If F vanishes on Gamma_{n^2,M,n} and F(per_n)!=0, then MC(per_n)>M/2. A fixed polynomial M supplies only that fixed lower bound. VP!=VNP requires ruling out every polynomial budget (with correct asymptotic quantifiers), or an equivalent superpolynomial nu lower bound. A vanishing polynomial separates a closure; exact nonmembership alone does not ensure such a polynomial exists.

Historical scalar saturation and support-quotient results remain in the preceding archive. They are inherited checkpoints, not newly proved here. Do not silently promote them to stronger border or universality statements.
