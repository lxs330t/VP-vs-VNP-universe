# Smooth quartics: exact homogeneous multiplication complexity, including linear–cubic paths

Final status note: this report proves the all-N homogeneous-gate theorem. The separate final addendum `audit3_mc5_accepted.md` also proves unrestricted exact MC<=5 implies critical codimension<=3, hence unrestricted MC(Fermat_4 quartic)=6. It does not establish the unrestricted all-N formula. Read that accepted addendum for the later mixed-degree cancellation result.

Owner: `shared_gluing3`; root supplied the depth-two candidate. Independently audited by `audit3`. Date: 2026-10-16. Work over C, free linear combinations and scalar operations, charge only nonscalar products. No novelty or unrestricted-circuit claim is made.

## 1. Models and theorem

A **homogeneous circuit** here means that every nonzero intermediate register is a homogeneous polynomial, and free combinations combine registers of the same degree. Scalar operations are free. This is stricter than merely requiring the final output to be homogeneous. Gates of degree greater than four cannot contribute to a degree-four output and can be deleted; gates computing scalar multiples can also be deleted.

Let HMC(p) be the minimum number of nonscalar products in this model. Let κ(p)=codim Crit(p), with the affine critical locus defined by all first partial derivatives. For a projectively smooth degree-four form in N variables, κ=N.

**Theorem.** Every homogeneous quartic p satisfies
\[
\boxed{\operatorname{HMC}(p)\ge
\kappa(p)+\left\lceil\frac{\kappa(p)}2\right\rceil.}
\tag{1}
\]
In particular every projectively smooth quartic in N variables requires at least N+⌈N/2⌉ homogeneous products. The Fermat form
\[
F_N=x_1^4+\cdots+x_N^4
\]
attains this bound:
\[
\boxed{\operatorname{HMC}(F_N)=N+\lceil N/2\rceil.}
\tag{2}
\]
The theorem allows arbitrary sharing, free homogeneous linear combinations, all DAG topologies, and all cancellation within a degree. In particular it allows **linear times cubic** gates. It does not assume a cost-preserving reduction to quadratic–quartic depth two.

## 2. Depth-two theorem and the rank argument requested by the root

First consider k quadratic product generators q_1,...,q_k and T quartic gates, each multiplying two linear combinations of these q's. The output has the form
\[
p=q^TAq,\qquad
A=\sum_{b=1}^T\frac{u_bv_b^T+v_bu_b^T}{2},
\quad\operatorname{rank}A\le2T.
\tag{3}
\]
No uniqueness of A is assumed: polynomial relations among the q_i can make different matrices represent the same p, but the matrix supplied by the actual circuit always has this rank bound.

By complex symmetric congruence, if r=rank A, there exist homogeneous quadratics Q_1,...,Q_r in the linear span of the q_i such that
\[
p=Q_1^2+\cdots+Q_r^2.
\]
Consequently
\[
\nabla p=2\sum_{j=1}^r Q_j\nabla Q_j,
\quad V(Q_1,...,Q_r)\subseteq\operatorname{Crit}(p).
\tag{4}
\]
The height theorem gives codim V(Q_1,...,Q_r)≤r. Therefore κ≤r≤2T. Also V(q_1,...,q_k)⊂Crit(p), giving κ≤k. Thus k+T≥κ+⌈κ/2⌉.

For smooth p these conditions can equivalently be stated projectively: fewer than N positive-degree homogeneous equations have a nonzero common zero over C. Such a zero would be critical by (4), so r≥N and hence 2T≥N. This proves the second constraint without assuming the map x↦q(x) is surjective or finite.

## 3. Full homogeneous quartic theorem with linear–cubic reuse

Partition the charged gates of a pruned homogeneous circuit by physical degree:

- k gates of degree two;
- ℓ gates of degree three;
- T gates of degree four.

Thus its cost is m=k+ℓ+T. Let q_1,...,q_k denote the quadratic product outputs. Every degree-two register belongs to their linear span, because only products of two degree-one forms can create a charged degree-two gate.

Every cubic product is necessarily
\[
c_a=L_aQ_a,\qquad Q_a\in\operatorname{span}(q_1,...,q_k),
\quad a=1,...,\ell,
\tag{5}
\]
with L_a linear. Reuse of cubic registers does not create new types of cubic products: all degree-three free combinations remain in span(c_1,...,c_ell).

A quartic gate has type 2+2 or 1+3. Collect all type 2+2 contributions into q^TAq. Group all type 1+3 contributions by the actual cubic register c_a. The scalar coefficients and the linear operand of each quartic gate combine freely into one linear form M_a. This gives the exact identity
\[
p=q^TAq+\sum_{a=1}^{\ell}M_a c_a
 =q^TAq+\sum_{a=1}^{\ell}L_aM_aQ_a.
\tag{6}
\]
This grouping does **not** create a new circuit or assume the M_a are independent. It is only an exact polynomial identity used for a necessary-condition proof.

Define the homogeneous ideal
\[
J=(q_1,...,q_k,L_1,...,L_\ell).
\]
Every term in (6) belongs to J², because Q_a∈(q_1,...,q_k). Hence
\[
p\in J^2,\qquad V(J)\subseteq\operatorname{Crit}(p),
\quad\kappa\le k+\ell.
\tag{7}
\]
This is the key step missing from a naive depth-two normalization: cubic paths are charged once through their selected linear factors L_a. The common-zero set uses k+ℓ equations, so the height theorem gives the bound even if they are dependent or some are zero.

Independently, the final output is a free linear combination of the T quartic product gates:
\[
p=\sum_{b=1}^T\alpha_b U_bV_b,
\]
where U_b,V_b are positive-degree homogeneous polynomials (their degrees are 2+2 or 1+3). Every point in V(U_1,V_1,...,U_T,V_T) is critical. Again the height theorem gives
\[
\kappa\le2T.
\tag{8}
\]
Adding (7) to T≥⌈κ/2⌉ proves (1). No optimization algorithm or sampled circuits enter the proof. ∎

## 4. Matching Fermat construction over C

Compute q_i=x_i² in N products. For each pair (q_(2j-1),q_(2j)), use one product
\[
(q_{2j-1}+i q_{2j})(q_{2j-1}-i q_{2j})
=q_{2j-1}^2+q_{2j}^2.
\]
If N is odd, one last product squares q_N. The sum of these outputs is F_N. This costs N+⌈N/2⌉ products and is homogeneous. Its critical locus is {0}, since ∂_iF_N=4x_i³. This proves (2) for every N≥1.

The complex field matters: the paired-square factorization uses i. No equality over R is asserted.

## 5. Optional extension to homogeneous degree d≥4

The same proof gives the weaker degree-independent bound (1) for every homogeneous output of degree d≥4. Let q_j be all degree-two gates, and L_a one linear factor of every degree-three gate. Then every degree-two register lies in J, every degree-three register lies in J², and an induction on degree shows that every gate of degree at least three lies in J²: a 1+(d-1) product with d≥4 inherits J² from its second operand, and a product of two degrees at least two has both operands in J.

Hence κ≤k_2+k_3. The T_d gates of degree d again give κ≤2T_d. Since these two gate sets are disjoint for d≥4,
\[
\operatorname{HMC}(p)\ge\kappa+\lceil\kappa/2\rceil.
\]
For large d this is often weaker than existing gradient-graph or other geometric lower bounds; no record is claimed.

## 6. Exact versus homogeneous: what remains open here

Nothing above proves a same-budget homogeneous normalization for an arbitrary circuit whose output happens to be quartic. Nonhomogeneous intermediate registers can contain several physical-degree components, and the projected universal map can even be dense at a budget where the exact homogeneous-output set is much smaller.

The independent audit proves that **unrestricted exact-output quartics of cost at most four** factor into two quadrics. This gives MC(F_3)=5, agreeing with the homogeneous formula for N=3. For general N, the equality MC(F_N)=N+⌈N/2⌉ is not established by the present argument. Do not silently replace HMC by MC in (1) or (2).

The precise additional theorem that would be needed for such a transfer is either:

1. a cost-preserving homogeneous normalization for quartic outputs, or
2. a direct arbitrary-intermediate bound κ(p)≤(2/3)MC(p), with appropriate integer rounding.

Neither is proved here. The grouping (6) already handles all homogeneous linear–cubic paths, so those paths are no longer an unresolved issue. The unresolved issue is **mixed-degree registers and terminal cancellations**.

## 7. Exact checks and scope

`code/shared_gluing3_homogeneous_quartics.py` verifies the matching Fermat circuits for N=1,...,10 using integer polynomial arithmetic and the formal relation i²=-1. The proof of smoothness and the lower bound are symbolic for all N. Its JSON output records the exact costs.

This result is an all-N exact calibration in the homogeneous circuit model and a useful separation of assumptions. The degree is fixed, so it does not supply VP versus VNP. No literature priority is asserted; a focused primary-source search did not establish priority, and absence from those search results is not evidence of novelty.
