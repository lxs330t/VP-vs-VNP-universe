# Independent audit: Rounds 4–6 and semantic compression

Date: 2026-11-25. Auditor role: independent adversarial review. This note does not claim a resolution of P versus NP or global priority for the elementary reductions below. It distinguishes a proof check from finite enumeration and from a literature survey.

## 1. Audit of the previous dependency chain

### 1.1 Round 4 deterministic approximate counting under P = NP

**Verdict: the argument is sound, with its stated nonemptiness and uniformity assumptions.** It uses a deterministic polynomial-hierarchy oracle; it does not infer deterministic computation merely by deleting the random coins from a randomized Stockmeyer algorithm.

Let a nonempty polynomial-time recognizable set be `S ⊆ {0,1}^d`, with `M = |S|`. For `0 ≤ k ≤ d`, define `ell = d+2` and the property

\[
\exists h_1,\ldots,h_\ell\quad
\forall b\in\mathbb F_2^k\quad
\exists j,x\quad [x\in S\ \wedge\ h_j(x)=b],
\]

where each map is affine from `F_2^d` to `F_2^k`. This is a uniform `Σ_3^P` predicate: the map descriptions and all quantified strings have polynomial length. If `M ≥ 2^k`, pairwise independence gives, for a random map and a fixed target, a bucket count `X` with

\[
\mathbb E X=\mu=M2^{-k}\ge1,\qquad
\mathbb E X^2\le\mu^2+\mu.
\]

Cauchy–Schwarz implies `Pr(X>0) ≥ μ/(1+μ) ≥ 1/2`. Independent maps miss one fixed target with probability at most `2^{-ell}`. A union bound over `2^k` targets is less than one, proving existence of a cover. Conversely a cover implies `2^k ≤ ell M`.

The largest accepted `k` therefore lies between `floor(log_2 M)` and `log_2 M + log_2 ell`. No monotonicity of the predicate is needed: examine all `d+1` possibilities. Apply the argument to `S^p`, dimension `D=pd`, with `p=100(d+2)^2`. Dividing the resulting `k` by `p` gives absolute logarithmic error at most

\[
\max\{1,\log_2(pd+2)\}/p<1/10.
\]

All dimensions and quantified descriptions remain polynomial in the original input. If `P=NP`, the polynomial hierarchy collapses to `P`, giving the claimed deterministic approximation. The construction with a dyadic Boltzmann factor counts exactly `2^{Br}Z`; subtraction of `Br log 2` requires only polynomial numerical precision.

Stockmeyer's original deterministic upper bound is stronger than the oracle level used here: *On Approximation Algorithms for #P*, SIAM J. Comput. 14(4), 849–861 (1985), states constant-factor approximation in `Δ_3^P`. Primary source: https://epubs.siam.org/doi/10.1137/0214060 . This corroborates the conclusion, while the self-contained covering proof avoids relying on an imprecise recollection of randomized approximate counting.

**Scope:** this does not show exact counting is in `FP` under `P=NP`. A constant-error logarithmic estimate is much weaker than exact recovery of an exponentially large integer.

### 1.2 Round 5 selector-spin reduction

**Verdict: no fatal mathematical error found in the majority-rounding and component-flip proof.** The following details were checked independently.

1. For the literal-conflict graph, `alpha(G)` is the maximum number of satisfiable clauses, and `min H_G=N-alpha(G)`. Deleting a conflicted occupied vertex lowers `H_G` by at least one.
2. With `b=N-m+floor(delta m/2)` and `m≥4/delta`, the two homogeneous selector sectors differ by at least `delta m/4`, in the claimed direction. Also `0≤b≤N`, so the unary bit fields exist.
3. Rounding a minority set `U` to its majority value removes `K|∂U|` disagreement energy, and changes the two incident local terms by at most `2|U|`. Hence the energy falls by at least `(Kh-2)|U|`.
4. Ties assigned to zero cause no problem. Flipping a connected minority component keeps the configuration in the same majority sector, including when the initial configuration is tied.
5. For a specified component `U`, the flip map is injective. Thus the conditional event weight is at most `exp(-beta a|U|)` times the whole sector partition function. No independence between defects is assumed.
6. A canonical spanning-tree depth-first traversal encodes a connected `k`-vertex subset containing a specified vertex by a walk of length `2(k-1)`, proving the bound `D^{2(k-1)}`. This is valid for bounded-degree multigraphs as well, by counting edge choices.
7. The system size bound `N+M≤15m` makes a fixed sufficiently large dyadic inverse temperature enough. The result is an explicit mixed-coupling, nonplanar, bounded-degree family; it is not a theorem about pure ferromagnetic planar Ising models.

The inverse implication under `P=NP` follows from 1.1 and the `1/4` Lipschitz bound for the logistic function. Thus the deterministic equivalence survives this audit. A randomized local estimator would place SAT in BPP; amplification, SAT self-reduction and final witness verification give the stated one-sided consequence `NP=RP`.

### 1.3 Round 5 quadratic derivative-fiber elimination

**Verdict: the algebraic identity, preservation of degree two, and rank-budget upper bound are correct.** Let `x=z+tv`, with `z` in a complement of `v`. For quadratic `q_i`,

\[
q_i(z+tv)=q_i(z)+t d_i(z),
\]

and `d=(d_i)` is affine. If its linear rank is `r`, it has exactly `2^r` attained values; each nonempty fiber has dimension `n-1-r`. On `d=c≠0`, choosing `c_j=1` gives `t=q_j(z)` and residual equations `q_i+c_iq_j=0`. Since `c_i` are constants on that fiber, no cubic term appears. On `c=0`, `t` is free; one value suffices for decision, while two lifts recover all witnesses.

If the maximum sum of branch ranks on a root-to-leaf path is `B_*`, assigning probability `2^{-r}` to each child gives each leaf probability at least `2^{-B_*}`. Therefore there are at most `2^{B_*}` leaves and at most `O(n2^{B_*})` nodes. The direction-selection procedure and any branch-merging oracle must be charged separately. The previous note already states the first requirement; this round should emphasize the second.

### 1.4 Other checked dependencies

The Round 4 analytic tube lemma is internally consistent: the logarithmic derivative bound, initial vanishing-order estimate, three-circle exponent halving, and choice `delta=C/log L` all have the asserted directions. The resulting upper bound on zero distance does not itself imply a computational lower bound.

The Round 5 dual-code control correctly distinguishes easy zero-energy feasibility from potentially hard weighted counting or closest-codeword optimization. Its far right-hand side is existential, not efficiently constructed. The stated affine coherent-state Schmidt decomposition and affine elimination formula are correct.

## 2. The actual complexity of a semantic merge

All systems below are lists of degree-at-most-two polynomial equations over `F_2`. Boolean circuits have linear-size encodings by such equations, with a unique internal gate assignment for every input.

### 2.1 Equality before projection is coNP-complete

For two systems on the same variables, inequivalence has a polynomial countercertificate: an assignment satisfying exactly one system. Thus equality belongs to coNP. It is coNP-hard by comparing an arbitrary quadratic system with the inconsistent equation `1=0`: equality holds precisely when the first system is unsatisfiable.

This remains a useful warning even if one wishes to exclude empty inputs. Given a circuit with output `o`, its gate equations always have solutions. Compare its full graph with the graph plus `o=0`; equality is equivalent to the circuit being identically zero. Both systems can be made explicitly satisfiable using an additional selector, while preserving the coNP hardness of a suitable affine consequence.

Primary background: Boehler, Hemaspaandra, Reith and Vollmer, *Equivalence and Isomorphism for Boolean Constraint Satisfaction*, https://arxiv.org/abs/cs/0202036 . The elementary quadratic reduction above is sufficient for this project's claim and does not need their full dichotomy theorem.

### 2.2 Equality after projection is Π₂ᵖ-complete

Let

\[
R_Q(x)\iff\exists y\ Q(x,y)=0,
\qquad R_P(x)\iff\exists z\ P(x,z)=0.
\]

Equality can be written as

\[
\forall x,y,z\ \exists y',z'\quad
\bigl(Q(x,y)=0\Rightarrow P(x,z')=0\bigr)
\wedge
\bigl(P(x,z)=0\Rightarrow Q(x,y')=0\bigr).
\]

This proves membership in `Π_2^P`. For hardness, encode a quantified Boolean circuit `forall x exists y C(x,y)=1` by quadratic gate equations `Q(x,y,w)=0`, including output equal to one. Compare its projection with the unrestricted relation on `x`. Equality holds exactly when the quantified circuit is true. This is a direct reduction from the canonical `Π_2^P` problem.

Thus unrestricted exact merging of boundary relations can ask a strictly higher-level question than deciding one SAT instance. The conclusion is a completeness statement; no separation between PH levels is assumed or proved.

### 2.3 If only the final feasibility bit is retained

It is important not to misapply the preceding `Π_2^P` result. With no free boundary variables, asking whether two systems have the same satisfiability status is **coDP-complete**.

The complement is the XOR of two NP predicates. It equals

\[
(\mathrm{SAT}(F)\vee\mathrm{SAT}(G))
\wedge\neg(\mathrm{SAT}(F)\wedge\mathrm{SAT}(G)),
\]

which lies in DP. DP-hardness follows from SAT–UNSAT: map `(F,G)` to `(F,F∧G)`, with disjoint copies of variables where necessary. Their feasibility bits differ exactly when `F` is satisfiable and `G` is not.

For a proposed solver, therefore, one must specify whether a merge preserves all boundary assignments, all full witnesses, or only the final yes/no answer.

### 2.4 A witness map does not automatically solve verification

Suppose a polynomial-size circuit `T` is supplied, claiming to transport solutions from `Q` to `P`. Soundness asks

\[
\forall x,y\quad Q(x,y)=0\Rightarrow P(x,T(x,y))=0.
\]

This is coNP-complete in general. Membership follows from an assignment violating the claim. Hardness already holds with a trivial source, target equation `o=0`, and `T` an arbitrary Boolean circuit output. Even an identity map can be hard to certify if its source is an arbitrary quadratic system and its target is `1=0`.

There are polynomially checkable *syntactic* subclasses: explicit low-degree ideal-membership certificates, linear consequences of affine systems, or algebraic identities whose expanded representation remains polynomial. These are valuable sound certificates. Their universal completeness with polynomially bounded size would be an additional theorem, not a free consequence of the map's short description.

Cook–Reckhow's original Proposition 1.4 explains the relevant boundary: a language has polynomially bounded polynomial-time-checkable proofs exactly when it lies in NP. Hence polynomial certificates for every true unprojected equivalence would imply `NP=coNP`; polynomial certificates for every true projected equivalence would imply `PH=NP`. These consequences do **not** show that a chosen certificate language is impossible, and lower bounds for one particular language do not alone prove `P≠NP`.

Primary source: Cook and Reckhow, *The Relative Efficiency of Propositional Proof Systems* (1979), https://www.cs.utoronto.ca/~sacook/homepage/cook_reckhow.pdf , Proposition 1.4 and following paragraph.

## 3. Independent check of the translation-stabilizer theorem

This theorem was proposed by the root during this audit.

Let `S={x:q_i(x)=0 for all i}` be nonempty, let `a∈S`, and assume its **exact** affine hull `A=a+V` is supplied. Let `B_i` be the polar forms of `q_i`, and put

\[
K=\{v\in V:B_i(v,u)=0\text{ for every }u\in V,i\},
\qquad L_i(v)=q_i(a+v)\quad(v\in K).
\]

Then each `L_i` is linear on `K`, and the full translation stabilizer is

\[
T(S)=\{v:S+v=S\}=K\cap\bigcap_i\ker L_i.
\]

**Proof of necessity.** If `v` preserves `S`, then `a+v∈S`, so `v∈V`. The derivative `D_vq_i(x)=q_i(x+v)+q_i(x)` is affine and vanishes on `S`. It therefore vanishes on `aff(S)=A`. Its value at `a` is `L_i(v)=0`; its linear difference between `a+u` and `a` is `B_i(v,u)=0` for every `u∈V`.

**Sufficiency.** The same affine derivative is zero throughout `A`, by its constant and linear parts. Therefore each equation has the same value at `x` and `x+v` for `x∈A`, proving `S+v=S`.

**Linearity.** For `v,w∈K`, polarization gives

\[
q_i(a+v+w)+q_i(a+v)+q_i(a+w)+q_i(a)=B_i(v,w)=0,
\]

and `q_i(a)=0`. Hence `L_i(v+w)=L_i(v)+L_i(w)`.

All required kernels can be computed by linear algebra once `A` is supplied. Choosing a complement `V=T⊕W` yields

\[
S=a+(T\oplus S_{\rm red}),\qquad
|S|=2^{\dim T}|S_{\rm red}|.
\]

A global reversible affine change of bit coordinates maps the normalized uniform witness state to

\[
|0\rangle^{\otimes(n-\dim V)}
\otimes|+\rangle^{\otimes\dim T}
\otimes|\psi_{\rm red}\rangle.
\]

The change can cross a previously fixed bipartition, so fixed-cut Schmidt spectra need not be preserved.

**Nontrivial input cost.** Even with a satisfying assignment supplied, deciding whether a specified direction belongs to `T(S)` is coNP-complete. Encode a Boolean circuit `F` with output `o`, add a bit `t` and the quadratic equation `t(1+o)=0`, and take the candidate direction `e_t`. The `t=0` slice contains the circuit graph for every input, so a satisfying assignment is easy to provide. Translation by `e_t` preserves the solution set exactly when `F` is identically one. A counterexample to a proposed translation is an ordinary polynomial witness, proving membership in coNP.

The same construction makes affine-hull implication hard: the exact hull obeys `t=0` iff `F` has no satisfying input. The theorem is consequently a conditional polynomial-time extraction result, not an unconditional polynomial-time stabilizer algorithm.

Classical background is the theory of linear structures of Boolean functions, where a direction has constant derivative. See Claude Carlet's author-hosted book, p.120 and the quadratic-function section: https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf . The semantic zero-fiber use of an exact affine hull is the project-specific adaptation checked here.

## 4. Independent check and extension of the witness–degree product bound

This theorem was proposed by the root during this audit.

Suppose

\[
\mathbb F_2^k\setminus\{a\}
=\{x:\exists y\in\mathbb F_2^s,\ p_j(x,y)=0\text{ for all }j\},
\qquad\deg p_j\le d.
\]

For each fixed `y`, choose an index `j_y` with `p_{j_y}(a,y)=1`; such an index exists because `a` has no witness. The Boolean polynomial

\[
P(x)=\prod_{y\in\mathbb F_2^s}p_{j_y}(x,y)
\]

equals one at `a`. At every other `x`, a satisfying witness makes one factor zero. Thus `P` is exactly the delta function at `a`, whose unique multilinear polynomial has degree `k`. Substitution and multilinearization do not increase degree, so

\[
k\le d2^s.
\]

For a union of `r` equation systems with degrees `d_i` and hidden-variable counts `s_i`, the same proof gives

\[
k\le\sum_{i=1}^r d_i2^{s_i}.
\]

In particular, with no hidden variables and common degree `d`, one needs `dr≥k`.

### General rejected-set bound

Let a projected relation reject a nonempty set `T⊆F_2^n`, with `|T|=t`. Fix any `a∈T` and repeat the selected-factor product. It is nonzero, is supported entirely in `T`, and has degree at most `d2^s`.

A nonzero Boolean polynomial of degree `D` has support size at least `2^{n-D}`. One elementary proof chooses a degree-`D` monomial with variable set `I`. Under every fixing of the `n-D` other variables, that monomial survives with coefficient one, so the restriction is nonzero and contributes at least one support point. Hence

\[
d2^s\ge n-\log_2 t.
\]

The mixed-branch version replaces the left side by `sum_i d_i2^{s_i}`. If `T` is an affine subspace of codimension `c`, the bound is `c≤d2^s`; at `s=0` the indicator of `T` has degree exactly `c`, showing sharpness of this special case.

The support bound is the minimum-distance theorem for Reed–Muller codes. Carlet's book cited above gives it as Theorem 7 in the Reed–Muller section.

### Attribution and scope

The product-over-auxiliary-assignments mechanism has a direct precedent, not just a loose analogy: Boros, Crama and Rodríguez-Heck, *Compact quadratizations for pseudo-Boolean functions*, J. Combin. Optim. 39 (2020), 687–707, Theorem 3, defines `r(x)=prod_y g(x,y)` and bounds its degree by `2·2^m` to obtain a logarithmic auxiliary-variable lower bound. Author preprint: https://orbi.uliege.be/bitstream/2268/229971/1/article_quadrat_bounds%20ORBI.pdf . The model there uses real minimization, whereas the current formulation uses conjunctions of `F_2` equations and selected failing equations. Present the result as an elementary adaptation and extension of the product method; global novelty is not established.

These are representation tradeoffs. The punctured cube is computationally trivial. Moreover, an excluded point at zero has a delta polynomial with `2^n` expanded monomials, but a bit translation can move it to all ones, where the delta is a single monomial. The degree lower bound survives invertible affine changes; the expanded-monomial count does not survive arbitrary affine translation. A factored circuit represents either delta with linear size.

## 5. Finite independent checks

The reproducible script `audit_round6.py` uses seed `2026112506` and exact bit arithmetic.

- 503 nonempty random quadratic systems, over dimensions 1 through 6: computed the exact solution set and affine hull; compared all genuine translation symmetries with the polar-radical formula. All passed.
- 476 random systems with hidden variables: built the selected-factor separator at a rejected point, computed its ANF degree, and checked its support, degree bound, Reed–Muller bound, and singleton degree equality when applicable. All passed.

The output is `audit_round6_results.json`. These checks support implementation confidence and catch small edge cases. The general statements rest on the proofs above.

## 6. Audit conclusion

No fatal error was found in the three prioritized previous dependencies. The new translation-stabilizer and witness-product claims are valid with the scopes explicitly recorded above. The most important research correction is to charge the semantic input: exact affine hulls, projected equivalence, and witness-map soundness are not supplied for free by a small algebraic description. There is a usable positive closure theorem once that information is certified, and a precise complexity barrier to assuming universal efficient certification. Neither is an unrestricted Boolean circuit lower bound.
