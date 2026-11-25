# Strengthened local-jet claim: final independent audit

Date: 2026-11-25. Scope: the transfer to complex general formal border circuits, conditional only on the stated external Euclidean tensor-price theorem and the already audited historical Hom-to-rook identity. This is not an independent proof of the external price-existence theorem.

## 1. A quantitative price inequality with explicit constants

Let G have d vertices, D edges, no isolated vertices, maximum degree at most Δ, and at least γd crossing edges at every cut C with d/3 < |C| ≤ 2d/3. Thus D ≤ Δd/2. Each edge label has q = 2^m values. Split the table indices at every vertex into its incident q-dimensional indices, in the specified table basis.

For each edge choose its own orthogonal coordinate axis. Put its two endpoint indices at opposite unit vectors. The common terminal set is

$$
P=\{\pm e_i:1\le i\le D\}.
$$

The target tensor A(g) is a product of D equality wires, so its Euclidean price is exactly 2Dm. The normalized Gaussian mean width obeys

$$
W(P)=\sqrt{2\pi}\,\mathbb E\max_{i\le D}|G_i|
\le 2\sqrt{\pi\ln(2D)}.
$$

The inequality follows by applying the Gaussian exponential moment bound to the 2D centered Gaussian variables ±G_i. Independence among these 2D variables is unnecessary.

Let T have rank at most R across one balanced vertex cut C. Write T = Σ_{a≤R} U_a ⊗ V_a. Put

$$
w_C=\sum_{\text{terminals at vertices in }C}u,
\qquad \|w_C\|^2=|\partial C|\ge\gamma d,
\qquad t=\frac{\sqrt\gamma}{\Delta\sqrt d}.
$$

Use two supply hubs at ±t w_C/||w_C||. A single R-dimensional equality wire between the hubs supplies the common rank label a. At the hubs arbitrary local linear maps prepare U_a and V_a. Each output index is then transmitted to its fixed terminal along a q-dimensional equality wire.

This network exactly supplies T, including arbitrary complex coefficients and cancellations. Preparing an arbitrary tensor at a hub is a permitted local linear map in the price invariant. Its coefficient complexity is intentionally unrestricted; this strengthens the allowed supply model and cannot invalidate the lower bound. No claim is made that this preparation is a small arithmetic circuit.

For a unit terminal u and displacement z,

$$
\|u-z\|\le 1-\langle u,z\rangle+\frac{\|z\|^2}{2}.
$$

The terminal transmissions therefore cost at most

$$
2Dm-2mt\sqrt{\gamma d}+Dmt^2.
$$

The shared rank label costs 2t log₂R. If

$$
\log_2 R\le\frac{\sqrt\gamma}{4}m\sqrt d,
$$

then the total price is bounded by

$$
\begin{aligned}
H(T)
&\le2Dm-\frac{2\gamma}{\Delta}m
    +\frac{\gamma}{2\Delta}m
    +\frac{\gamma}{2\Delta}m\\
&=2Dm-\frac{\gamma}{\Delta}m.
\end{aligned}
$$

If there are at most J ≤ 2^d cut groups, the ordinary-sum price penalty is at most

$$
W(P)\log_2J\le2d\sqrt{\pi\ln(2D)}.
$$

Consequently the explicit sufficient condition

$$
\boxed{m\ge\frac{4\Delta\sqrt\pi}{\gamma}\,d\sqrt{\ln(2D)}}
$$

puts every such sum in the price sublevel H ≤ 2Dm − γm/(2Δ). The target has price 2Dm. The same contradiction applies to the Zariski closure of these sums.

The two-hub sites depend only on the cut, not on the tensor coefficients. All cuts' hubs and the common terminals belong to one finite-dimensional Euclidean space. The compatible price theorem therefore provides one invariant throughout, and adding these auxiliary sites does not increase the selector penalty at the output terminals.

## 2. The circuit-to-rank compiler has the asserted cost

H Lemma 4.2, pp8–9, gives the following statement for a general size-s commutative arithmetic circuit, even with free affine-linear inputs:

$$
A(f)=\sum_{d/3<|U|\le2d/3}T_U,
\qquad
\operatorname{rank}_{U\mid U^c}(T_U)
\le C(s+1)(d+1)^2.
$$

I reread its complete proof in `grid.tex` for this final audit. It has three relevant steps.

1. Compute homogeneous components through total degree d at every gate. Product convolution costs O((d+1)²) per gate. The count includes splitting the O(s+1) affine inputs actually used into constant and linear parts; it has no uncharged dependence on their coefficient descriptions.
2. Process the homogeneous DAG in reverse topological order, accumulating the multipliers of each gate before processing it. At a product, follow the input of larger homogeneous degree and multiply the other input into its multiplier. Stop at a gate with degree at most 2d/3. Such a retained gate has degree greater than d/3. Every retained gate contributes one product P_v Q_v, not one term per path.
3. Extract coefficients having one variable from every slot. For a fixed U, each retained gate of degree |U| contributes one outer product A_U(P_v) ⊗ A_{U^c}(Q_v). The number of such gates is at most C(s+1)(d+1)².

Thus no 3^d overhead is required in this particular compiler. The local maps at the two hubs are subsequently applied to the combined rank-R tensor for each U. Charging the rank label once, as an R-dimensional wire, is legitimate: Σ_a U_a ⊗ V_a is exactly the contraction of that wire with the two linear maps e_a ↦ U_a and e_a ↦ V_a. This is not an assumption that the individual summands are positive or that their coefficients have small complexity.

Combining the compiler with §1 gives, for all sufficiently large admissible d,m,

$$
\log_2(s+1)
\ge\frac{\sqrt\gamma}{4}m\sqrt d
   -\log_2C-2\log_2(d+1)
=\Omega(m\sqrt d).
$$

## 3. General formal border and arbitrary intermediate degrees

The price closure statement is G Lemma 2.1, p9. Its proof is short and directly applicable. In a fixed finite tensor space of dimension M₀, every closure point T has T^⊗n in the linear span of actual U^⊗n from the set being closed. The span has dimension at most binom(n+M₀−1,M₀−1). The ordinary-sum inequality adds only O(log n) to price. Dividing by n and using tensor-product additivity proves that every fixed price sublevel is Zariski closed.

For a circuit with constants in C((ε)), first take the target degree-d component of its output. Its finite coefficient vector is regular at ε=0 under the degree-component border hypothesis. Every polynomial equation vanishing on all exact size-s coefficient vectors also vanishes after substituting the finitely many formal scalar parameters of this circuit, and hence vanishes at ε=0. The limit vector therefore lies in the required Zariski closure.

This argument permits arbitrary complex constants, negative coefficients, cancellations, Laurent poles in internal gates, and arbitrarily large intermediate degrees. Homogeneous truncation through degree d is an algebraic gatewise construction and has cost depending on d, not on the maximum untruncated degree. The model used in H, which only constrains the degree-d output component, is at least as permissive as the general border model in the local-jet problem.

The historical Hom-to-rook identity, padding, affine substitutions, and coefficient interpolation are finite polynomial identities over C. They commute with these formal limits. This audit does not extend the clone/interpolation argument unchanged to small positive characteristic.

## 4. All-N parameter selection

Fix A>0 and put x = log₂N and h = ceil(x^A). Choose constants c₀ and a sufficiently small, depending only on the chosen bounded-degree expander constants, with

$$
0<c_0<\frac1{4\Delta},\qquad
m=\lfloor c_0x\rfloor,\qquad
d\asymp a\min\{x^A,x/\sqrt{\log x}\}.
$$

Choose an admissible expander size within a fixed constant factor of this d. For example, using existence of bounded-degree expanders at every sufficiently large even size only requires rounding d to an even integer. The required projection need not be uniformly constructed to prove the nonuniform circuit lower bound for the fixed rook polynomial.

For 0<A<1, d√log d = o(x); for A≥1, d√log d = O(a x). Therefore the explicit m-condition from §1 holds for all sufficiently large N after a is chosen small enough. This is an all-N statement, not merely a subsequence statement.

The incidence Hom pattern has h₀=2D≤Δd edges. Taking a small enough ensures h₀≤h. The label counts are at most q^Δ at each original vertex and q at each original edge. The clone identity uses exp(O(d)) queries, each on a host of size

$$
M\le\operatorname{poly}(d)2^{\Delta m}
\le\operatorname{poly}(x)N^{\Delta c_0}<N/4
$$

eventually. The extra h−h₀ isolated edges used for degree padding also fit inside N, since h is polylogarithmic. The number of evaluations for padding is polynomial in h. The total logarithmic cost of the arithmetic reduction can safely be bounded by O(d+x+log h), which is o(x√d) for every fixed A>0.

The resulting lower bound is

$$
\boxed{
\log_2\underline L_{\mathbb C}
 (R_{N,\lceil(\log_2N)^A\rceil})
\ge
\begin{cases}
c_A(\log_2N)^{1+A/2},&0<A<1,\\[1mm]
c_A(\log_2N)^{3/2}/(\log\log N)^{1/4},&A\ge1,
\end{cases}}
$$

for every sufficiently large N. In particular A=1/2 is explicit and gives exponent 5/4. For any fixed A>0 the exponent divided by log N tends to infinity.

## 5. What this does not establish about the old graph problem

The original historical edge-party graph tensor is a product of vertex GHZ factors. The new state-sum coefficient tensor has vertex parties and is a product of edge EPR factors. They exchange the two roles of the incidence structure and are not generally locally isomorphic in the original party format.

Moreover the new invariant is applied after splitting each known table index into half-edge indices at distinct Euclidean sites. It is invariant under GL at each new price site; it is not invariant under arbitrary GL mixing all half-edges of an original coarse party. A low-rank cut term is handled by an explicit supply network whose transmissions are charged. This does not contradict the November 5 no-go for coarse-party universal-spectrum target/atom ratios.

The new proof also exploits a common rank label within each cut group. It is stronger than evaluating a common worst price for each individual rank-one balanced atom and then paying for their ordinary sum. None of these operations automatically transports to the old β or image/kernel certificate.

Finally the audited expander parameter window requires log q ≥ C d√log d. The old window d=Θ(log n), q=n does not satisfy it. The rook transfer chooses a smaller expander precisely to fit this condition; it must not be cited as closing that old parameter window unchanged.

## 6. Fixed primary-source URLs

All new external sources below are pinned to OpenAI commit `3344da59991ed94f9ba711217b29c1d760badfa6`.

- [G paper, Theorem 1.1 and Lemma 2.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)
- [G complete price-calculus and closure proof](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/prices.tex)
- [H paper, Theorem 3.1, Lemmas 3.2 and 4.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf)
- [H price and cut-group supply proof](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/cuts.tex)
- [H complete general-circuit decomposition proof](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/grid.tex)
- [Declared formalization scope](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/379.md)

The strengthened expander parameter calculation and its rook/Taylor transfer are derived in this project. The cited papers supply the price theorem and circuit compiler; this audit does not identify the new corollary as a theorem printed in those papers, does not establish worldwide priority, and does not independently certify their full price-existence proof.

## 7. Final uniform extension: every diverging h up to N/2

The same calculation gives a stronger uniform formulation than the fixed-A specialization. There are fixed positive constants c,C,H₀,N₀ such that for every integer N≥N₀ and every integer H₀≤h≤N/2,

$$
\boxed{
\log_2\underline L_{\mathbb C}(R_{N,h})
\ge c x\sqrt{\min\{h,x/\sqrt{\log x}\}}-Cx,
\qquad x=\log_2N.}
$$

Here all constants are independent of h and of any subsequently chosen function h(N).

Take m=floor(c₀x) as before and an admissible even expander size

$$
d\asymp a\min\{h,x/\sqrt{\log x}\}.
$$

The condition m≥C₀d√log(2d) now holds uniformly because d never exceeds a x/√log x. Taking H₀ sufficiently large accommodates the fixed minimum expander size and rounding, while a≤1/(2Δ) ensures h₀=2D≤Δd≤h. The clone host bound remains poly(d)N^{Δc₀}<N/4. The color inclusion-exclusion is performed at the small order h₀, so its number of terms is 2^{O(d)}, not 2^{O(h)}.

For clarity, the exact padding identity uses r=h−h₀ isolated edges. For a clone query on an M×M matrix Y, put

$$
Q(\zeta)=R_{N,h}
\bigl(\operatorname{diag}(Y,\zeta I_r,0_{N-M-r})\bigr).
$$

Its degree in ζ is at most r, and

$$
Q(\zeta)=\sum_j R_{M,j}(Y)
\binom{r}{h-j}\zeta^{h-j},
\qquad
[\zeta^r]Q=R_{M,h_0}(Y).
$$

Thus r+1≤h+1≤N evaluations suffice over C. The interpolation coefficients are scalar constants; the additional gate count is O(h), and every substituted matrix entry is an input variable or scalar. The required matrix fits because M+r<N/4+N/2<N. The logarithmic padding overhead is O(log h)≤O(x), even when h is proportional to N.

Consequently the composite arithmetic reduction loses only O(d+x+log h)=O(x) in log complexity. Since d is within fixed factors of the displayed minimum, this proves the boxed inequality. The same finite identities commute with general formal border limits. If one starts from a degree-component border circuit at degree h, homogenizing through h incurs an extra polynomial-in-h overhead; its logarithm is still O(x) in this range.

For any integer-valued function h(N)→∞ with h(N)≤N/2, both h(N) and x/√log x tend to infinity. The lower bound divided by log N therefore tends to infinity, proving superpolynomial complexity for every such function, without a monotonicity or growth-rate assumption. In particular,

$$
h=\lceil\log\log N\rceil
\quad\Longrightarrow\quad
\underline L(R_{N,h})
\ge N^{\Omega(\sqrt{\log\log N})}.
$$

This uniform extension was independently checked after the fixed-A audit. It uses no additional external theorem and does not change the old edge-party limitations discussed in §5.
