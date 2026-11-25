# Audit addendum: implementation, certified affine hulls, and the sharpened resource bound

Date: 2026-11-25. This is an independent review of `affine_symmetry.py` and the root's proposed certificate interface. It extends `INDEPENDENT_AUDIT.md`; no universal certificate-size bound is asserted.

## 1. Implementation verdict

**`affine_symmetry.py` implements the stated conditional theorem correctly.** Its extraction routine uses polynomial-time linear algebra, once a basis of a sound affine support is supplied. Enumeration occurs only in its finite verification driver.

The inspected routines have the following properties.

- `basis` constructs a binary echelon basis using the highest nonzero bit as pivot.
- `nullspace` solves pivot variables in increasing pivot order. This is correct because a row with highest pivot `p` depends only on coordinates at most `p`; setting a later, higher pivot cannot change an already satisfied lower-pivot row. The free-coordinate basis is independent and spans the nullspace.
- `support_periods` constructs all common-polar equations on the supplied support basis, computes their kernel, and then imposes zero constant derivative. Its actual constant term is `q(a+v)+q(a)`, so it correctly allows an affine anchor `a` that is not itself a satisfying assignment.
- With exact support `A=aff(S)`, the returned vectors span all translations preserving `S`. For a merely sound outer affine support containing `S`, they still give sound translations, but completeness is not promised.
- `split_support` is correct under its intended preconditions: `V` and `T` are bases, and `T⊆span(V)`. These are satisfied by the routine's current caller. This helper does not independently validate arbitrary external malformed bases.

The module checks that the supplied support vectors are independent and the input equations have Boolean degree at most two. As with the rest of the bit-mask representation, nonnegative integer masks and valid ambient-coordinate indices are input-format assumptions.

I reran the script. All 295 nonempty-system stabilizer checks, 295 quotient/reconstruction checks, and 295 sound-outer-hull checks passed. Its hidden-symmetry example also passed. These are finite checks of the implementation, distinct from the general proof in the first audit note.

## 2. A polynomially checkable exact-affine-hull certificate

Let

\[
S=\{x\in\mathbb F_2^n:q_i(x)=0\text{ for }i=1,\ldots,m\}
\]

be nonempty. A certificate contains:

1. Points `a_0,...,a_d∈F_2^n`.
2. Affine equations `ell_j(x)=0` defining a candidate affine space `A`.
3. Explicit sparse-ANF multiplier polynomials `h_{ji}` satisfying, in the Boolean ring,

\[
\ell_j=\sum_{i=1}^{m}h_{ji}q_i.
\tag{1}
\]

The verifier must check all of the following, rather than trusting the word “spanning.”

- Every point `a_k` satisfies every original quadratic equation.
- The differences `a_1+a_0,...,a_d+a_0` are linearly independent.
- The supplied affine equations are consistent, all supplied points satisfy them, and their linear coefficient matrix has rank exactly `n-d`. Equivalently, compute the affine span of the points and compare it to the supplied affine solution space by Gaussian elimination.
- Every identity (1) is exact in `F_2[x]/(x_i^2+x_i)`.

The rank check is necessary. Merely requiring the supplied points to lie in the proposed affine space would not establish equality of those spaces.

### Soundness

The polynomial identities imply `S⊆A`: every `q_i` vanishes on `S`, so every `ell_j` does too. Conversely, the verified satisfying points give

\[
A=\operatorname{aff}\{a_0,\ldots,a_d\}
\subseteq\operatorname{aff}(S).
\]

Taking affine hulls of `S⊆A` proves the reverse inclusion. Therefore

\[
\boxed{A=\operatorname{aff}(S).}
\]

The translation-stabilizer extraction and exact quotient are then polynomial-time computations in the input plus certificate size.

### Verification cost and representation convention

Every multiplier is supplied as an **expanded list of square-free monomials**, with coefficients in `F_2`. Multiplication of monomial masks is bitwise union; duplicate products cancel modulo two. If a multiplier has `H` monomials and an input polynomial has `Q` monomials, expanding their product takes at most `HQ` monomial products before cancellation. Summing all such products, and Gaussian elimination on the points and affine equations, takes time polynomial in the total explicit input and certificate length. All intermediate expansion costs are charged.

This conclusion is not automatic if the multipliers are supplied only by succinct arithmetic/Boolean circuits: verifying equality as a Boolean function can be coNP-hard, and symbolic expansion can be exponential. The sparse expanded convention is essential to the claimed deterministic verification bound.

### Existence versus short existence

Every valid affine consequence has some identity of the form (1), because the Boolean ring is the full ring of functions on the cube and the ideal generated by the `q_i` is exactly the ideal of functions vanishing on `S`. Concretely, if `ell|S=0`, then the first-failing-equation decomposition gives

\[
\ell=\sum_i
\left[\ell\prod_{r<i}(1+q_r)\right]q_i.
\]

Expanding these multipliers may require exponentially many monomials. The certificate interface therefore proves verifiability and finite completeness; it gives no polynomial universal size bound.

## 3. Sound outer hulls require less information

To certify only `S⊆A`, it suffices to give the affine equations and the identities (1). The spanning points are unnecessary. Provided `S` is known nonempty, Gaussian elimination on those equations supplies an anchor and direction space for `A`.

The `support_periods` routine then finds a subgroup of genuine translation symmetries of `S`, since it enforces zero derivatives throughout all of `A`. It may miss translations that become visible only after the outer hull is tightened. This is a sound incremental mechanism: additional certified affine consequences can shrink the support and reveal further periods without requiring an oracle for exact semantic equivalence.

If no satisfying assignment or nonemptiness premise is supplied, an inconsistent affine system together with valid identities is instead a refutation of the original system. That case should be handled separately from the nonempty quotient theorem.

## 4. Universal polynomial-size certificates would imply NP = coNP

Suppose there were a polynomial `p` such that **every nonempty quadratic Boolean system** had a certificate of the preceding exact-affine-hull type of total length at most `p(input length)`.

Given a Boolean circuit `F`, introduce its gate variables and output `o`, using quadratic gate equations. Append a new bit `t` and the equation

\[
t(1+o)=0.
\]

Call the resulting solution set `S_F`. It is nonempty for every input circuit: choose any circuit input, evaluate all gates, and set `t=0`. Thus a known satisfying assignment is available without deciding SAT. Furthermore,

\[
F\text{ is unsatisfiable}
\iff S_F\subseteq\{t=0\}
\iff\operatorname{aff}(S_F)\subseteq\{t=0\}.
\]

An NP procedure for UNSAT can guess a purported polynomial-size affine-hull certificate, verify it as in Section 2, and use linear algebra to test whether its affine space lies in `t=0`. If `F` is satisfiable, a solution with `t=1` prevents any sound certificate from passing this final test. If `F` is unsatisfiable, the assumed polynomial-size certificate exists. Hence UNSAT belongs to NP, and

\[
\boxed{\text{universal polynomial-size certificates of this type}
\ \Longrightarrow\ NP=coNP.}
\]

This is a one-way implication. It does not establish that `NP=coNP` would make this particular expanded algebraic certificate system polynomially bounded. Nor does a lower bound for this particular certificate system alone prove `P≠NP`.

Even the points alone have polynomial total length: an affine hull in `n` dimensions has an affine basis of at most `n+1` points. The nontrivial certificate-size issue lies in certifying that no further solution escapes the claimed hull.

## 5. Sharpened combined degree–auxiliary–branch bound

Let `k≥1`, and let

\[
R_k=\mathbb F_2^k\setminus\{\mathbf 1\}
=\bigcup_{j=1}^{r} R_j,
\]

where branch `j` is an existential conjunction of Boolean polynomial equations, with `s_j` hidden bits and maximum **total Boolean degree across visible and hidden variables** at most `d_j≥1`.

The proposed bound

\[
\boxed{k\le\sum_{j=1}^{r}\left[1+(d_j-1)2^{s_j}\right]}
\tag{2}
\]

is valid.

For one variable, write `p_i=a_i t+b_i`. Exact elimination is given by `b_i(1+a_i)=0` and `a_i b_l+a_l b_i=0`. If the original total degree is at most `D≥1`, the coefficient polynomials have degrees at most `D-1` and `D`, respectively; therefore the eliminated degrees are at most `2D-1`. After `s_j` eliminations the degree bound is

\[
D_j=1+(d_j-1)2^{s_j}.
\]

Since the forbidden point belongs to no branch, choose one equation `g_j` from the eliminated branch that takes value one there. At every allowed point, at least one branch accepts, so its chosen equation vanishes. Thus `prod_j g_j` equals the singleton indicator, whose Boolean degree is `k`. Its degree is at most `sum_j D_j`, proving (2).

### Edge cases and scope

- Empty branches are harmless: an eliminated empty branch contains an equation failing at the forbidden point, possibly the constant one. Such a branch can also simply be removed.
- A branch with no effective equations would accept the entire cube and is incompatible with the representation premise.
- The assumption `d_j≥1` must be retained. Substitution of `d_j=0` into the recurrence would be meaningless; constant-only branches are either empty or the entire cube and should be handled separately.
- The theorem needs a total-degree bound in all variables. A bound only on visible-variable degree does not justify `deg a_i≤D-1`.
- The minus-one recurrence uses the Boolean ring over `F_2`. The weaker product bound `k≤sum_j d_j2^{s_j}` works over arbitrary coefficient fields on a Boolean domain; the strengthened recurrence is not asserted there.
- No efficiency claim is made for enumerating all equations produced by repeated elimination. Their number can grow rapidly; only their degrees enter this representation lower bound.
- All branches must describe relations on the same visible cube. Affine branch-dependent coordinate changes preserve the degree bound after pullback. Arbitrary nonlinear branch-dependent encodings require an additional composition-degree analysis.

The same argument plus the Reed–Muller support bound strengthens the rejected-set extension in the first audit note: if the union rejects a nonempty set `T`, then

\[
n-\log_2|T|\le
\sum_j\left[1+(d_j-1)2^{s_j}\right].
\]

## 6. Final addendum assessment

The proposed certificate interface is sound and polynomially verifiable in its explicitly stated expanded representation. It provides a concrete certified route to exact affine support and semantic translation quotienting, while exposing the genuinely difficult completeness/size question. The sharpened resource bound is correct with the total-degree, field, and branch-coordinate assumptions above. No remaining mathematical repair was identified in these audited claims.

## 7. Final targeted audit: radical implementation, nonlinear orbit quotient, and composite cost

I inspected `quadratic_radical_solver.py`, `test_quadratic_radical_solver.py`, the required routines in `quadratic_fourier_solver.py`, `NONLINEAR_MERGING.md`, and Sections 5–6 of the staged `ROUND6_REPORT.md`. No correction was required.

### Radical quotient, counts, and witness recovery

The implementation computes the common polar radical `R` by a homogeneous linear system. Its output-image columns are exactly `Q(r)+Q(0)` on a basis of `R`; the constant correction is necessary and is present. Its `quotient_rows` form a basis of the annihilator of the output image `L`, so the reduced equations are equivalent to `Q(w)∈L` on a complementary input space `W`.

The stored echelon image basis carries valid preimages in radical coordinates. `RadicalStep.lift` reduces `Q(w)` against that basis, obtains an `r` satisfying `ell(r)=Q(w)`, and returns `w+r`. Therefore `Q(w+r)=0`. A failed image-membership reduction is rejected. Every reduced solution has exactly `2^(dim R-dim L)` original completions, including constants and free variables. The accumulated count factor in `solve_with_radical` is thus exact, and the reverse list of affine and radical lifts returns a witness in the original coordinates. The returned witness is checked against every original equation.

Every nontrivial radical quotient removes at least one variable. Every strict nonempty ElimLin step also removes variables. Consequently the alternation terminates after at most `n` nontrivial dimension reductions. Zero-variable, empty-equation, and inconsistent systems have the correct behavior. After termination, the inherited Fourier method uses `2^d_*` scalar quadratic sums for counting; witness self-reduction costs at most an additional polynomial factor. All preprocessing dimensions are bounded by the original input dimensions, and the multiplicity exponent is at most the original variable count. This validates the stated `2^d_* poly(n,m)` bound. Inverse maps are composed as a list or circuit; their fully expanded degrees are not claimed to remain quadratic.

I reran the specified test once. It passed all 10 listed edge cases, 100 random systems, and 629 checked quotient lifts. The separate 150-variable graph family `z_i+x_i y_i=0` returned exactly `2^100` solutions, reduced to a zero-variable residual system, and returned a verified original-coordinate witness. Its expected count comes from choosing `(x,y)` freely, independently of the implementation. These finite checks support the implementation review; the general correctness argument is the linear-image fiber identity above.

### Affine orbit normalization and its nonuniform fibers

For one coordinate pair, the two generators act as claimed:

- `T` sends `00` to `10`.
- `S` sends `01` to `10`.
- `10` and `11` already equal the chosen representative `(1,xy)`.

Both generators preserve the product, fix `11`, and act as two distinct transpositions on `{00,01,10}`. They generate the full `S_3` action on that three-point fiber. Independent actions on the `n` pairs have exactly the product fibers as their orbits, and the point-dependent normalizing word has length at most `n`. Thus the canonical section is `(x,y)=(1,s)` and every orbit with product label `s` has size `3^(n-|s|)`.

For `A(x⊙y)=b`, these facts justify the exact decision quotient `As=b` and its direct witness lift. They also justify the weighted count

\[
\#\{(x,y):A(x\odot y)=b\}
=\sum_{s:As=b}3^{n-|s|}.
\]

The addendum explicitly retains these nonuniform weights and makes no polynomial-time counting claim for arbitrary `A,b`. If every column of `A` is nonzero, testing the polar form against individual input basis vectors forces both components of every radical vector to vanish; the asserted zero-radical obstruction is correct. In the homogeneous control, zero and all input unit vectors are solutions, proving full affine hull as stated. Checking a supplied affine scrambling requires only quadratic coefficient identities; discovering such a scrambling is not assumed free.

### Agreement with the main report

In report equation (5.3), the shear changes only the `R_1` coordinate by `JP(Q(w)+b)`. Its `W` coordinate is fixed, so applying the same shift twice is the identity. Equation (5.1) then gives

\[
Q(\Phi_b(w,u,r))+b
=(I+P)(Q(w)+b)+\ell(r),
\]

whose two terms lie in complementary output spaces. Hence the transformed zero condition is precisely the residual quotient equation together with `r=0`, leaving `u∈ker ell` free. This proves the nonlinear change-of-coordinates and coherent-register statements in Section 5. Section 6 charges the polynomial preprocessing, residual Fourier enumeration, witness self-reduction, and composed inverse maps consistently with the actual implementation. No inconsistency was found between the formulas, executable solver, and stated computational scope.
