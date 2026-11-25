# Exact target calibrations for coherent graded-state rank

Status: complete elementary derivations; independently cross-checked with audit4. These are calibrations of the exact state-rank interface introduced by root/model4/audit4, not permanent superpolynomial lower bounds. All statements are over C and assume a nonzero homogeneous polynomial of degree at least two.

## 1. Define the state model and essential dimension

Let `V` be the space of linear forms. A graded state for a degree-`d` polynomial `p` is a collection of finite-dimensional subspaces

\[
U_e\subseteq\operatorname{Sym}^eV,\quad1\le e\le d,
\qquad p\in U_d,
\qquad U_e\subseteq\sum_{a+b=e}U_aU_b\quad(e\ge2).
\tag{SR1}
\]

Here `U_aU_b` means the *linear span of all products* `uv`, with `u∈U_a,v∈U_b`. Its elements may be arbitrary sums of such products. The same subspaces are used at every subsequent occurrence, so the model retains coherent sharing.

Define

\[
\rho(p)=\min_{(U_e)}\sum_{e=1}^d\dim U_e.
\tag{SR2}
\]

Let `E(p)` be the least dimension of a linear space `W⊂V` such that `p∈Sym^dW`, equivalently the number of essential variables of `p`. In characteristic zero it is also the dimension of the span of the first partial derivatives. Let

\[
\kappa(p)=\operatorname{codim}\operatorname{Crit}(p),\qquad
\operatorname{Crit}(p)=\{x:\nabla p(x)=0\}.
\]

The codimension does not change on adding inessential variables: the critical variety acquires a Cartesian affine-space factor.

Induction in (SR1) gives `U_e⊂Sym^eU_1`, hence `dim U_1>=E(p)`. Conversely take the essential space `W` and a linear projection `V->W` equal to identity on `W`. Applying it to every `U_e` preserves (SR1), fixes `p`, and cannot increase any dimension. Thus an optimal state can be taken with `U_1=W` and `dim U_1=E(p)`. Also `U_d` can always be reduced to `span(p)`, because it has no later uses.

For orientation, the direct cost comparisons are

\[
\rho(p)\le E(p)+\operatorname{HMC}(p),\qquad
\operatorname{HMC}(p)\le\frac{\rho(p)(\rho(p)+1)}2.
\tag{SR3}
\]

For the first inequality, project a homogeneous circuit to the essential space and let each `U_e` be the span of its degree-`e` registers. For the second, take bases of the `U_e`, and compute each unordered product of two lower-degree basis vectors once. Their free linear span contains every required basis vector by (SR1). There are at most `rho(rho+1)/2` pairs. Thus a superpolynomial lower bound for `rho` on a polynomial-variable family would imply one for homogeneous multiplication complexity. These comparisons alone provide no such lower bound.

## 2. A general degree-support lower bound

Let the degrees with nonzero states be

\[
1=e_0<e_1<\cdots<e_t=d.
\]

For each `j>=1`, condition (SR1) and `U_(e_j)≠0` imply that at least one summand `U_aU_b` is nonzero, with `a+b=e_j` and both `a,b` earlier nonzero degrees. Therefore the sequence of supported degrees is an addition chain. If `ell(d)` is minimum addition-chain length, then

\[
t\ge\ell(d)\ge\lceil\log_2d\rceil.
\]

Since every supported higher state has dimension at least one,

\[
\boxed{\rho(p)\ge E(p)+\ell(d).}
\tag{SR4}
\]

The conclusion uses *support* of graded spaces, not any assumption that individual basis vectors multiply without sums.

## 3. Exact cubic formula

For a cubic `p`, let `S_(2,1)(p)` denote its slice strength:

\[
S_{2,1}(p)=\min\left\{r:p=\sum_{i=1}^r\ell_iQ_i,\quad
\deg\ell_i=1,\ \deg Q_i=2\right\}.
\]

Then

\[
\boxed{\rho(p)=E(p)+S_{2,1}(p)+1.}
\tag{SR5}
\]

Proof: set `r=dim U_2`, choose a basis `Q_1,...,Q_r`, and reduce `U_3` to `span(p)`. Since `U_3⊂U_1U_2`, one has `p=Σ_(i=1)^r ell_iQ_i`; hence `r>=S_(2,1)(p)`. Together with `dimU_1>=E(p)` and `dimU_3>=1`, this proves the lower bound. For the upper bound choose a minimum slice decomposition and project it into the essential space. Set `U_1=W`, `U_2=span(Q_i)`, `U_3=span(p)`. Arbitrary quadratics are allowed in `U_2⊂Sym²W`; its dimension is at most the number of terms. This gives the matching upper bound.

### 3.1 Fermat cubics

For `F_(N,3)=Σ_(i=1)^N x_i³`, its essential dimension and critical codimension are both `N`. A slice decomposition with `r` terms has

\[
V(\ell_1,\ldots,\ell_r,Q_1,\ldots,Q_r)
\subseteq\operatorname{Crit}(p),
\]

because differentiating each `ell_i Q_i` gives `ell_i dQ_i+Q_i d ell_i`. The common zero set is nonempty (it contains the origin), and Krull's height bound gives its codimension at most `2r`. Therefore

\[
N=\kappa(F_{N,3})\le2r,
\qquad S_{2,1}(F_{N,3})\ge\lceil N/2\rceil.
\]

Pairing variables attains the bound:

\[
x^3+y^3=(x+y)(x^2-xy+y^2),
\]

with a leftover cube written as `x*x²` if `N` is odd. Consequently

\[
\boxed{
S_{2,1}(F_{N,3})=\lceil N/2\rceil,
\qquad\rho(F_{N,3})=N+\lceil N/2\rceil+1.
}
\tag{SR6}
\]

These are state-rank/slice-strength formulas, not claims that the homogeneous gate count equals the state rank.

## 4. Quartic critical-set bound retaining both quadratic and cubic states

For every homogeneous quartic,

\[
\boxed{\rho(p)\ge E(p)+\kappa(p)+1.}
\tag{SR7}
\]

Proof: in any state take bases `q_1,...,q_r` of `U_2` and `C_1,...,C_t` of `U_3`. Then

\[
C_i\in U_1U_2,\qquad
p\in U_2U_2+U_1U_3.
\]

Thus for a scalar symmetric matrix `A` and linear forms `ell_i∈U_1`,

\[
p=q^TAq+\sum_{i=1}^t\ell_iC_i.
\tag{SR8}
\]

Let

\[
Z=V(q_1,\ldots,q_r,\ell_1,\ldots,\ell_t).
\]

Every `C_i` vanishes on `Z`, since it is a linear combination of the `q_j` with linear coefficients. On this same set,

\[
dp=2q^TA\,dq+\sum_i(\ell_i\,dC_i+C_i\,d\ell_i)=0.
\]

Therefore `Z⊂Crit(p)`. The ideal defining `Z` has `r+t` homogeneous generators and is proper; height is at most `r+t`. It follows that

\[
\kappa(p)\le\operatorname{codim}Z\le r+t.
\]

Finally

\[
\sum_{e=1}^4\dim U_e
\ge E(p)+(r+t)+1
\ge E(p)+\kappa(p)+1.
\]

This proof allows arbitrary sums in the generated spaces, cancellations, and reuse. It never replaces a cubic state by an independently chosen polynomial: the containment `C_i∈U_1U_2` is essential to make `C_i` vanish when `q=0`.

### 4.1 Fermat quartics

For `F_(N,4)=Σ_i x_i⁴`, `E=κ=N`. Take

\[
U_1=\operatorname{span}(x_1,\ldots,x_N),\quad
U_2=\operatorname{span}(x_1²,\ldots,x_N²),\quad
U_3=0,\quad U_4=\operatorname{span}(F_{N,4}).
\]

Since `F_(N,4)=Σ_i(x_i²)²`, this is a legal state with total dimension `2N+1`. The matching lower bound is (SR7), hence

\[
\boxed{\rho(F_{N,4})=2N+1.}
\tag{SR9}
\]

The previously proved homogeneous gate cost is `N+ceil(N/2)`. This difference is expected: state rank records the dimension of the shared intermediate polynomial spaces, while gate count also charges constructing their basis elements from products.

## 5. Exact dyadic quadratic-power rank and comparison with marginal strength

Fix the explicit indexing convention

\[
p_{N,h}=q_N^{2^h},\qquad q_N=\sum_i x_i²,
\qquad h\ge0,\qquad\deg p_{N,h}=2^{h+1}.
\]

Then

\[
\boxed{\rho(p_{N,h})=N+h+1.}
\tag{SR10}
\]

Its essential dimension is `N`: the first derivatives are nonzero scalar multiples of `x_i q_N^(2^h-1)`, which are independent because the polynomial ring is a domain. The degree-support lower bound (SR4) is `N+ell(2^(h+1))=N+h+1`. Equality is attained by

\[
U_1=V,\quad U_{2^{j+1}}=\operatorname{span}(q_N^{2^j})
\quad(0\le j\le h),
\]

and all other states zero. Each higher state is the square of the preceding one, so sharing is coherent and exact.

This precisely repairs the false reading of growing-singleton strength as cost. For `n=2^s`, `N=n²`, `a=n/2=2^(s-1)`, the polynomial from the target4 Gaussian no-go has

\[
\boxed{\rho(q_{n²}^{n/2})=n²+s,}
\]

whereas `S_(n-k,1^k)` is `n^(Omega(log n))` for `k≈log n`. The exact interface retains one scalar state at every squaring level; the marginal split decomposition unfolds those shared squarings into many terms.

## 6. Exact tree-Hankel regressions and scope

The code `code/target4_state_rank.py` uses the root/audit4 established equivalence between (SR2) and minimum nonassociative-lift Hankel rank only to furnish finite *upper witnesses*. Its direct lower bounds are (SR5), (SR7), and (SR4), proved above.

- Fermat cubic lifts use the paired factorization `Q(x,y)*(x+y)`, where `Q` is lifted as `(x*x)-(x*y)+(y*y)`. Abelianization is exactly `x³+y³`; the nonassociative trees retain their separate coefficients. Their grade ranks are `(N,ceil(N/2),1)`.
- Fermat quartic lifts use `Σ_i((x_i*x_i)*(x_i*x_i))`. Their grade ranks are `N` in degree one, `N` in degree two, and one in degree four.
- Dyadic quadratic-power lifts repeatedly square `Σ_i(x_i*x_i)`. Their grade ranks are `N` in degree one and one in each degree `2,4,...,2^(h+1)`.

The finite checks cover `N=1..8` for cubics and quartics, and `N=1..4,h=0..2` plus `N=2,h=3` for quadratic powers: 29 cases. Exact Fraction elimination is used. These are regressions of the general proof, not a brute-force proof of optimality. Results are in `results/target4_state_rank.json`.

What remains unknown is any superpolynomial estimate of `rho(per_n)`. The fourth-degree exact formulas cannot alone address VP vs VNP; the value of this step is an exact coherent interface that passes both hard-target transfer and cheap-reuse calibrations.
