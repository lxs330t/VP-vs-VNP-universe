# Round 3: mixed-prefix ideals, critical linear spaces, and an exact stronger consequence of shared ordered gluing

Owner: `shared_gluing3`. Date: 2026-10-16. Field: complex numbers. All affine operations are free; only nonscalar products are charged. These statements cover the degree-d **projected** supermodel, hence all exact homogeneous outputs. No VP/VNP separation, superpolynomial permanent lower bound, or priority claim is made.

## 1. Shared objects and what is actually new in this branch

Use the budget-preserving centered circuit
\[
h_i=(L_i+\sum_{j<i}b_{ij}h_j)(M_i+\sum_{j<i}e_{ij}h_j),
\quad q_i=L_iM_i,
\quad p_d=[\sum_i k_i h_i]_d.
\]
The previous-round triangular identity gives
\[
I_s=(q_1,\ldots,q_s)=(h_1,\ldots,h_s).
\tag{1}
\]
Each ideal on the left is homogeneous, although the individual h_i need not be homogeneous. Let
\[
\operatorname{Crit}(p)=\{x:\partial_1p(x)=\cdots=\partial_Np(x)=0\},
\qquad \kappa(p)=\operatorname{codim}\operatorname{Crit}(p).
\]

The new consequence is a family of **mixed** ideal conditions. They preserve a prefix reset followed by a separate tail cut. They are strictly stronger than the entire uncosted prefix-power flag from Round 2. Their complete collection nevertheless saturates at polynomial budget and cannot by itself solve VP versus VNP.

## 2. Reset lemma: no quotient-domain or genericity assumption

**Lemma 1.** Fix s, and set the first s formal gate outputs to zero before evaluating the remaining gates. This produces an ordinary centered (m-s)-product circuit \(\widetilde h\) over \(\mathbb C[x]\). Its split generators are exactly the original \(q_{s+1},\ldots,q_m\). If \(\widetilde p_d\) is its projected degree-d output, then
\[
p_d-\widetilde p_d\in I_s.
\tag{2}
\]

**Proof.** Treat \(h_1,\ldots,h_s\) first as independent formal atoms z_1,...,z_s. The tail output P(x,z) is a polynomial. Subtracting P(x,0) gives an element of (z_1,...,z_s). Restoring z_j=h_j gives an element of (h_1,...,h_s)=I_s. Because I_s is homogeneous, taking degree-d parts preserves membership. The reset tail has precisely the original tail recurrence with the prefix references omitted. In particular each new local split generator remains L_i M_i. This proof occurs in the polynomial ring before quotienting and is valid even if the quotient by I_s has zero divisors, or some factors are dependent or zero. It retains all arbitrary complex constants, cancellations, fan-out, and DAG topologies already covered by centering. ∎

## 3. The complete mixed-prefix-power theorem

Take integers s,u,t≥0 with s+u+t=m. For t≥1 put
\[
J_{s,t}=(q_{s+1},\ldots,q_{s+t}),\qquad
r_{u,t}(d)=\max\left\{0,\left\lceil\frac{d-2^u}{2^t-1}\right\rceil\right\}.
\]

**Theorem 2.** Every projected degree-d output of the centered m-product circuit satisfies
\[
\boxed{p_d\in I_s+J_{s,t}^{\,r_{u,t}(d)}.}
\tag{3}
\]
For t=0, the corresponding statement is
\[
d>2^u\quad\Longrightarrow\quad p_d\in I_s.
\tag{4}
\]
Exponent zero in (3) imposes no restriction.

**Proof.** Apply Lemma 1. In the reset tail, cut the first t gate outputs and regard them as formal atoms z. There are u products after this cut. The complete output, including output roots in the cut, has symbolic total degree at most 2^u in x,z. After restoring the cut outputs, each z has physical degree at most 2^t and lies in J_{s,t}, by the tail version of (1). A monomial with a atoms z and b physical linear factors has a+b≤2^u, so its physical degree is at most
\[
a2^t+b\le 2^u+a(2^t-1).
\]
If a<r_{u,t}(d), it cannot contribute to physical degree d. All remaining terms lie in J_{s,t}^r. That ideal is homogeneous, so selecting degree d preserves membership. Restore the reset difference from (2). For t=0 there are no cut atoms and the reset tail has degree at most 2^u, proving (4). ∎

In particular,
\[
d\ge 2^u+2^t\quad\Longrightarrow\quad
\boxed{p_d\in I_s+J_{s,t}^{,2}}\qquad(t\ge1).
\tag{5}
\]
This gives a constructive decomposition
\[
p_d=\sum_{j\le s}q_jG_j+
\sum_{s<i\le j\le s+t}q_iq_jG_{ij},
\tag{6}
\]
with homogeneous G_j of degree d-2 and G_ij of degree d-4. The proof generates these cofactors by one common tail expression. Permitting arbitrary cofactors is a relaxation; Theorem 2 does not make their generation cost free.

## 4. Critical linear spaces and the all-budget inequality

**Theorem 3.** Under the conditions of (5), Crit(p_d) contains the linear subspace
\[
W=\{L_j=M_j=0\ (j\le s),\quad L_i=0\ (s<i\le s+t)\}.
\tag{7}
\]
Consequently
\[
\kappa(p_d)\le2s+t=2m-(2u+t).
\tag{8}
\]
For t=0 and d>2^u the same conclusion holds with only the first 2s equations.

**Proof.** On W, every q_j and its entire gradient vanish for j≤s. Every generator q_i of J_{s,t} vanishes on W. Differentiate (6): all terms from I_s vanish because both q_j and ∇q_j vanish, and every derivative of a product q_i q_j still contains at least one vanishing J-generator. Thus the full gradient of p_d is zero on W. Its codimension is at most the number 2s+t of displayed linear equations; no independence is assumed. The t=0 case follows identically from (4). ∎

**Corollary 4 (explicit finite optimization).** Define
\[
g_m(d)=\max\{2u+t:u,t\in\mathbb Z_{\ge0},\ u+t\le m,
\ 2^u+2^t\le d\}.
\tag{9}
\]
For d≥2 the admissible set is nonempty. Every projected degree-d output satisfies
\[
\boxed{\kappa(p_d)\le2m-g_m(d).}
\tag{10}
\]
The t=0 terms are essential: they encode d>2^u, giving p_d∈I_{m-u} and the stronger codimension bound 2(m-u). In particular the u=0,t>0 edge need not be handled separately, because swapping it to (u,t)=(t,0) gives a stronger term in the same maximum.

For a nonzero d-th degree output, one also has m≥⌈log₂d⌉. A fully valid inverted lower bound is therefore
\[
\operatorname{MC}(p)\ge
\min\{m\ge\lceil\log_2d\rceil:\kappa(p)\le2m-g_m(d)\}.
\tag{11}
\]
This formulation has no hidden assumption about m being large enough for a chosen cut.

For a fixed admissible pair (u,t), it is valid to use
\[
m\ge\left\lceil\frac{\kappa+2u+t}{2}\right\rceil
\tag{12}
\]
provided m≥u+t. One sufficient condition that makes this automatic is κ≥2(u+t)-1, because the basic bound κ≤2m already gives m≥⌈κ/2⌉.

For d=2^a, a≥2,
\[
g_\infty(2^a)=3a-3,
\]
achieved by u=t=a-1. Indeed each of u,t is at most a-1 under the power-sum condition. Thus, if κ≥4a-5,
\[
\boxed{\operatorname{MC}(p)\ge
\left\lceil\frac{\kappa+3a-3}{2}\right\rceil.}
\tag{13}
\]
The κ condition must not be dropped. For small κ the maximizing pair may use more gates than the budget being excluded; (11) remains the safe formulation.

### Maximum-tail special case

If d=2^a and m≥a, resetting s=m-a gates leaves a tail whose top form is
\[
\widetilde p_d=c(L_{s+1}M_{s+1})^{2^{a-1}}.
\]
For a≥2, this immediately gives κ≤2s+1 and
\[
m\ge\lfloor\kappa/2\rfloor+a.
\]
This special case has a shorter proof but is not always the strongest cut. It should not replace the full optimization (9).

### Border stability

When 2m-g_m(d)<N, the conclusion asserts that Crit(p_d) contains a linear space of a prescribed positive dimension. The corresponding incidence condition on the projective Grassmannian is closed. Therefore the linear-space conclusion, and in particular (10), persist on the coefficient-wise Zariski closure of the projected class. This is a border-safe necessary condition.

## 5. Strict improvement over all previous prefix-power flags

Take N=4,d=4,m=3 and the rational smooth quartic
\[
p=x_1^4-x_2^4+x_3^4-x_4^4.
\tag{14}
\]
Its gradient is (4x_1³,-4x_2³,4x_3³,-4x_4³), so Crit(p)={0} and κ=4.

All the Round 2 prefix-power flags accept it. Choose
\[
q_1=(x_1-x_2)(x_1+x_2),\quad
q_2=(x_3-x_4)(x_3+x_4),\quad q_3=0.
\]
Then
\[
p=q_1(x_1^2+x_2^2)+q_2(x_3^2+x_4^2).
\]
For the old exponents at m=3,d=4, the requirements are r_1=0 and r_2=r_3=1. All are satisfied.

But the new cut s=u=t=1 forces
\[
p\in(q_1)+(q_2)^2,
\quad\text{i.e.}\quad p=q_1R_2+cq_2^2,
\tag{15}
\]
for some split q_1,q_2. Theorem 3 would imply κ≤3, contradicting κ=4. This proves **strictness of the existential mixed condition against the entire old flag relaxation**, not merely strictness for a chosen parameter specialization. It gives MC(p)≥4 in the general projected-supermodel argument.

For an explicit universal quartic computation, write
\[
h_1=q_1,\quad h_2=q_2+A_{21}h_1+S_{21}h_1^2,
\]
\[
h_3=q_3+A_{31}h_1+A_{32}h_2+
S_{311}h_1^2+2S_{312}h_1h_2+S_{322}h_2^2.
\]
Here A-coefficients are linear physical forms and S-coefficients are scalars. Direct extraction gives
\[
p_4=q_1\big[k_2S_{21}q_1+
k_3(A_{32}A_{21}+S_{311}q_1+2S_{312}q_2)\big]
+k_3S_{322}q_2^2.
\tag{16}
\]
The actual gate compatibility imposes further conditions on A,S; (16) is valid even in the larger independent-A,S grammar.

### An explicit output equation

Every projected m=3 quaternary quartic is singular. Therefore the raw gradient resultant
\[
F(p)=\operatorname{Res}(\partial_1p,\ldots,\partial_4p)
\]
is an explicit output-coefficient equation on this full-budget class. Its coefficient degree is 4·3³=108. For (14), its raw resultant is 4^108≠0 (standard monomial resultant normalization). This gives a genuine, but weak, global output certificate. It does not give a low-degree local-minor decomposition HΔ by itself, nor a growing permanent lower-bound family.

## 6. Complete saturation of all mixed powers

The stronger mixed conditions still discard cofactor-generation cost. Their entire family has a polynomial ceiling.

Define
\[
B(d)=\max\{u+t:u,t\ge0,\ 2^u+2^t\le d\}.
\tag{17}
\]
Then B(d)=O(log d), and it includes the t=0 maximum ⌊log₂(d-1)⌋. By the arithmetic-geometric mean inequality, B(d)≤2log₂d-2.

**Theorem 5 (all mixed-power flags saturate).** Suppose a degree-d target p lies in an ideal generated by R split quadratics q_1,...,q_R. Choose
\[
m=R+B(d)
\]
and append zero split quadratics through gate m. Then p satisfies **every** condition (3) and (4), for every cut s+u+t=m, simultaneously.

**Proof.** If t≥1 and r=0 the condition is vacuous. If r=1, (3) is simply p∈I_{s+t}=I_{m-u}. Since d>2^u, u≤⌊log₂(d-1)⌋≤B(d), hence m-u≥R, and the ideal contains p. If r≥2, then d≥2^u+2^t, so u+t≤B(d). Thus s=m-u-t≥R, and p already belongs to I_s; any higher power of J is irrelevant. Finally, if t=0 and d>2^u, the same logarithmic bound gives s=m-u≥R, proving (4). This covers every exponent r, not just the square case. ∎

The existing two-row expansion places permanent in an ideal of R=n(n-1) split quadratics, giving saturation at O(n²). The root's improved paired-columns/Walsh construction gives R=binom(n,2) and hence saturation at
\[
m=\binom n2+B(n).
\]
The sharper R construction is owned by the root/previous round; it is not reproved here. In either case, **these are flag-relaxation budgets, never permanent circuit upper bounds**.

## 7. Relation to the actual VP/VNP objective

The mixed-prefix theorem is a genuine stronger consequence of ordered shared gluing, with an exact strictness witness and all-budget critical-codimension inequality. It also sharpens some finite smooth-form calibrations.

It does not yet use the full compatibility tying A and the binary pairings S to the same local rank-two matrix. The support proof remains valid when those coefficients are independent. Consequently it does not solve the central problem: eliminating internal data while retaining a quantitatively decisive common-generation constraint.

Critical codimension is at most N, so the bound (10) has a dimension ceiling. Known gradient-graph degree arguments can already give order κ log(d-1) in suitable smooth finite-gradient settings and are often stronger than the additive logarithmic corrections here. No optimality or record is claimed. For permanent, the elementary two-zero-rows construction gives κ≤2n, so this homogeneous-critical-locus branch has scale O(n+log n), weaker than the already available quadratic Hessian lower bound. A newly located primary paper claiming κ(per_n)=2n is being independently audited by the target agent; none of the proofs here depend on that claim.

The next nontrivial goal remains a shared-parameter output equation that is not implied by this saturated family, with the same equation shown nonzero on a target family. In particular one must charge or constrain the **joint generation of all cofactors** rather than just their ideal membership.

## 8. Exact computations and status

Run `python vp_round3/code/shared_gluing3_mixed_prefix.py` (Python standard library only). The script performs:

1. Generic ordered unary/binary gate support checks for 35 cuts through seven gates: 825 nonzero physical-degree cases in the square regime, and 1,510 cases for the complete power exponent. This grammar is a safe enlargement, so a proved absence survives the actual local compatibility.
2. Exact polynomial verification of (16).
3. Exact derivative restriction verification of the critical linear space in the quartic model.
4. Exact rational decomposition and gradient verification of the strict witness (14).
5. Integer optimization checks of g_infinity(2^a)=3a-3 through a=10.
6. Complete mixed-power saturation index checks at 21,435 cuts, for 2≤d≤64 and 1≤R≤5.

The full results are in `vp_round3/results/shared_gluing3_mixed_prefix.json`. Finite checks support but do not replace the self-contained proofs above. Priority is unverified. The main asymptotic VP/VNP implication remains open.
