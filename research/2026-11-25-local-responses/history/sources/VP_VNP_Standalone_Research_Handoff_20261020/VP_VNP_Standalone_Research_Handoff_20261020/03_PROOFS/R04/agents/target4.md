# Round 4 — Target formulas, growing singleton strength, and the Gaussian reuse obstruction

Status: internal derivations with complete proofs and exact regressions; no novelty claim. The Gaussian full-catalecticant ingredient is classical (Reznick; see the modern references below). The all-parameter singleton-strength bound below is the consequence needed for this project. The lower-bound proof was independently audited by audit4, including `k>a` and endpoint cases. Nothing here establishes VP != VNP.

## 1. Objects and conventions

Work over C, and let `V=C^N` be the space of linear forms. For a homogeneous polynomial `f` of degree `d` and `1<=k<=d-1`, define

\[
S_{d-k,1^k}(f)=\min\left\{R:f=\sum_{t=1}^R A_tL_{t,1}\cdots L_{t,k},\quad
\deg A_t=d-k,\quad \deg L_{t,j}=1\right\}.
\]

Scalars can be absorbed into `A_t`; zero summands are ignored. If `d-k=1`, this is the ordinary Chow/product rank of `f`. Products are counted with repetitions allowed. `HMC` counts nonscalar products in homogeneous circuits; scalar operations and fan-out are free.

For `0<=r<=d`, let

\[
\partial^r f=\operatorname{span}\{\partial^\alpha f:|\alpha|=r\},\qquad
\operatorname{Cat}_r(f):\operatorname{Sym}^rV^*\longrightarrow\operatorname{Sym}^{d-r}V
\]

be the derivative span and catalecticant. Its rank equals `dim ∂^r f`. Using derivatives instead of normalized divided derivatives changes bases, not rank.

## 2. Main capacity theorem: growing singleton strength is already superpolynomial on a cheap reused quadratic

Let

\[
q_N(x)=x_1^2+\cdots+x_N^2,\qquad f_{N,a}=q_N^a,
\quad a\ge1,\quad 1\le k\le2a-1,\quad c=\lceil k/2\rceil.
\]

Then

\[
\boxed{
S_{2a-k,1^k}(q_N^a)\ge
\frac{\binom{N+a-1}{a}}
{2^k\binom{N+a-c-1}{a-c}}
\ge \frac{(N/a)^c}{2^k}.
}
\tag{T1}
\]

This remains valid for `k>a`; the derivative terms that would have negative remaining degree are simply absent. Meanwhile,

\[
\boxed{\operatorname{HMC}(q_N^a)\le \lceil N/2\rceil+\ell(a),}
\tag{T2}
\]

where `ell(a)` is addition-chain length, with `ell(1)=0`. Pair the squares as
`x_(2j-1)^2+x_(2j)^2=(x_(2j-1)+i x_(2j))(x_(2j-1)-i x_(2j))`, and use one square for a leftover variable. Add the results freely and reuse `q_N` along an addition chain. Every intermediate is homogeneous.

### 2.1 Exact function–representation–operator realization of the middle catalecticant

Equip the degree-`a` polynomial space `A_a` with the Fischer inner product

\[
\langle u,v\rangle_F=\sum_{|\alpha|=a}\alpha!\,\overline{u_\alpha}v_\alpha.
\]

Define the operator

\[
C_a:A_a\to A_a,\qquad C_af=f(\partial)q_N^a.
\]

For multi-indices `|alpha|=|beta|=a`, put `M_(alpha,beta)=∂^(alpha+beta)q_N^a`. If `alpha+beta=2gamma`, `|gamma|=a`, then

\[
M_{\alpha\beta}=a!\prod_{j=1}^N\frac{(2\gamma_j)!}{\gamma_j!};
\]

if any coordinate of `alpha+beta` is odd, the entry is zero. For a standard real Gaussian vector `G~N(0,I_N)`, its moments therefore give the exact identity

\[
M_{\alpha\beta}=a!2^a\mathbb E[G^\alpha G^\beta].
\tag{T3}
\]

Consequently,

\[
\boxed{
\langle u,C_av\rangle_F=a!2^a\mathbb E[\overline{u(G)}v(G)].
}
\tag{T4}
\]

This is positive definite: a nonzero complex polynomial cannot vanish almost everywhere under a full-support real Gaussian measure. If `E:A_a->L²(gamma_N)` is `Ef=sqrt(a!2^a) f`, with evaluation on real Gaussian space, then

\[
\boxed{C_a=E^\dagger E.}
\]

The symmetry here is the compact real orthogonal group `O(N)`, not `U(N)`: the selected form `q_N` determines that group. The finite-dimensional domain is the space of ordinary homogeneous polynomials, which is not a single Gaussian Hermite-chaos sector.

For completeness write `G=RU`, with `U` uniform on `S^(N-1)` and independent radius `R`. Since

\[
\mathbb E R^{2a}=2^a(N/2)_a,
\]

where `(z)_a=z(z+1)...(z+a-1)`, (T4) also reads

\[
\langle u,C_av\rangle_F
=a!4^a(N/2)_a\int_{S^{N-1}}\overline{u(\omega)}v(\omega)\,d\omega.
\tag{T5}
\]

Thus `rank Cat_a(q_N^a)=dim A_a=binom(N+a-1,a)`.

There is also a complete spectrum. Let `H_l=ker(Delta)∩A_l` denote harmonic homogeneous polynomials. The Fischer orthogonal decomposition is

\[
A_a=\bigoplus_{j=0}^{\lfloor a/2\rfloor}q_N^jH_{a-2j}.
\]

On this sector,

\[
\boxed{
C_a\big|_{q_N^jH_{a-2j}}
=\lambda_{a,j}I,\qquad
\lambda_{a,j}=2^aa!\frac{(N/2+a-j)_j}{j!}>0.
}
\tag{T6}
\]

Here the harmonic identity can be proved without an unquoted spectral assertion. If `h_l` is harmonic, then

\[
h_l(\partial_x)e^{u q_N(x)}=(2u)^lh_l(x)e^{u q_N(x)}.
\]

To see this, translate `x` by `t`; differentiating `e^{2u x·t+u q_N(t)}` by `h_l(∂_t)` leaves only the term without a quadratic `t` contraction, because every such contraction applies a Laplacian to `h_l`. Comparing coefficients of `u^a` gives

\[
h_l(\partial)q_N^a=2^l\frac{a!}{(a-l)!}q_N^{a-l}h_l.
\]

Also direct differentiation gives

\[
\Delta(q_N^bh_l)=4b(l+N/2+b-1)q_N^{b-1}h_l.
\]

For `l=a-2j`, applying `Delta^j` to the preceding formula proves (T6). The derivative operators commute. Fischer decomposition itself follows by successively subtracting the `q_N`-multiple that cancels the Laplacian; the displayed nonzero factors show that this subtraction works in every degree. The adjoint relation `q_N^dagger=Delta` proves orthogonality. Thus all positivity, intertwining, and rank claims have explicit formulas.

### 2.2 Upper bound for one split term

Let `g=A L_1...L_k`, `deg A=2a-k`. By the product rule, an order-`a` derivative of `g` belongs to

\[
\sum_{J\subseteq[k]}
\left(\prod_{i\notin J}L_i\right)\partial^{a-|J|}A.
\]

Only
`max(0,k-a)<=j=|J|<=min(k,a)` occur. The derivative space of `A` has both a domain bound and a codomain bound:

\[
\dim\partial^{a-j}A\le
\min\!\left\{
\binom{N+a-j-1}{a-j},
\binom{N+a-k+j-1}{a-k+j}
\right\}.
\]

For every valid `j`, this minimum equals

\[
\binom{N+a-\max(j,k-j)-1}{a-\max(j,k-j)}
\le\binom{N+a-c-1}{a-c}.
\]

Multiplication by a fixed product of linear forms cannot increase the dimension of a space. Hence the sharper bound is

\[
\operatorname{rank}\operatorname{Cat}_a(g)
\le\sum_{j=\max(0,k-a)}^{\min(k,a)}\binom kj
\binom{N+a-\max(j,k-j)-1}{a-\max(j,k-j)}
\le2^k\binom{N+a-c-1}{a-c}.
\tag{T7}
\]

Catalecticant rank is subadditive in the polynomial. Applying (T7) to `R` summands and using (T3) yields the first inequality in (T1). The binomial ratio is

\[
\frac{\binom{N+a-1}{a}}{\binom{N+a-c-1}{a-c}}
=\prod_{t=0}^{c-1}\frac{N+a-1-t}{a-t}\ge(N/a)^c,
\]

because `a(a-1-t)+Nt>=0` for `0<=t<c<=a`. This proves (T1).

### 2.3 Consequences for the proposed growing-k strategy

Suppose a proposed uniform transfer has the form

\[
S_{d-k,1^k}(f)\le C(d,k)(\operatorname{HMC}(f)+1)^{b(k)}
\tag{T8}
\]

for all `N` and homogeneous `f`, with an arbitrary finite prefactor `C(d,k)`. Fix `k`, choose `a=k`, and let `N->infinity`. Equations (T1)-(T2) force

\[
\boxed{b(k)\ge\lceil k/2\rceil.}
\tag{T9}
\]

Thus the exponent of a cost-only transfer must grow at least linearly with the number of singleton factors. This does not rule out `m^{O(k)}`-type estimates; it rules out a polynomial exponent uniform in `k`.

The obstruction occurs even at the same variable/degree scales as permanent. Take even `n`, `N=n²`, `a=n/2`, and `k=ceil(log_2 n)` (for `n` large enough). Then

\[
\operatorname{HMC}(q_{n^2}^{n/2})\le\lceil n²/2\rceil+O(\log n),
\qquad
S_{n-k,1^k}(q_{n^2}^{n/2})\ge
\frac{(2n)^{\lceil k/2\rceil}}{2^k}=n^{\Omega(\log n)}.
\tag{T10}
\]

This is a VP family with superpolynomial growing-singleton strength. An independent rank measure has converted cheap reuse into large rank. A useful new method therefore has to retain the reuse relations (joint coefficient algebra, compatible multiplicity image), rather than merely increase `k` in this strength hierarchy.

## 3. A general Walsh upper bound for permanent

For `1<=k<=n`, use the first `k` rows, and for `s∈{±1}^n` define

\[
Q_s=\prod_{r=1}^k\left(\sum_{j=1}^ns_jx_{rj}\right).
\]

For a subset `T⊂[n]`, let

\[
Q_T=2^{-n}\sum_s\left(\prod_{j\in T}s_j\right)Q_s.
\]

Expanding the product shows that `Q_T` is the sum of exactly those monomials `prod_r x_(r,j_r)` for which the set of columns appearing an odd number of times is `T`. Consequently:

1. `Q_T=0` unless `|T|<=k` and `|T|≡k mod2`.
2. Every such `Q_T` is nonzero: assign one row to each member of `T` and fill the remaining even number of rows in pairs in any column.
3. Different `T` have disjoint monomial supports, so they are linearly independent.
4. Walsh inversion gives `Q_s=sum_T (prod_(j∈T)s_j)Q_T`.

Therefore

\[
\boxed{\dim\operatorname{span}\{Q_s\}
=R_k(n):=\sum_{\substack{0\le j\le k\\j\equiv k\pmod2}}\binom nj.}
\tag{T11}
\]

If `|T|=k`, each of its columns must appear exactly once, and hence

\[
Q_T=\operatorname{per}(X_{[k],T}).
\]

The generalized Laplace expansion of permanent now gives

\[
\operatorname{per}_n(X)=\sum_{|T|=k}
Q_T(X_{[k],*})\operatorname{per}(X_{[k]^c,T^c}).
\]

Select `R_k(n)` independent `Q_s` as a basis and express each `Q_T` in it. This proves that permanent belongs to an ideal generated by `R_k(n)` products of `k` linear forms, with arbitrary degree-`n-k` cofactors. For `k<=n-1`,

\[
\boxed{S_{n-k,1^k}(\operatorname{per}_n)\le R_k(n).}
\tag{T12}
\]

For `k=2`, this recovers `1+binom(n,2)`. Fixed `k` gives a polynomial cap. For growing `k`, (T12) by itself can become superpolynomial, but (T9)-(T10) show why no uniform polynomial complexity transfer is available for this hierarchy. These observations do not estimate the *exact* strength of permanent; they give an explicit upper bound and a transfer obstruction.

## 4. Closed rank profiles of permanent and determinant

### 4.1 Every derivative order agrees

For `0<=r<=n`,

\[
\boxed{
\dim\partial^r\operatorname{per}_n
=\dim\partial^r\det_n
=\binom nr^2.
}
\tag{T13}
\]

A nonzero derivative must select `r` entries in distinct rows and columns. It equals, up to a sign in the determinant case, the permanent/determinant of the complementary `(n-r)×(n-r)` submatrix. Every complementary row/column pair occurs. Different pairs have disjoint monomial supports, since each surviving monomial records its precise row and column sets. Hence these `binom(n,r)^2` minors are independent. All other derivatives vanish. This proves both the upper and lower bounds exactly.

Thus large derivative or catalecticant ranks alone do not distinguish permanent from determinant. This is a calibration of the measure, not a claim that no refinement of partial derivatives can be useful.

### 4.2 Every row bipartition agrees

For a set `I` of `r` rows, view the row-multilinear polynomial as an `n`-way tensor and flatten across `I|I^c`. Then

\[
\boxed{
\rho_{I|I^c}(\operatorname{per}_n)
=\rho_{I|I^c}(\det_n)=\binom nr.
}
\tag{T14}
\]

The Laplace expansion decomposes each into `binom(n,r)` separated terms indexed by the column subset assigned to `I`, with the usual determinant signs. Different column subsets have disjoint left supports and disjoint right supports. Each block is an outer product of two nonzero coefficient vectors, so every block has rank one. This proves (T14). No assumption that a circuit computing the target is set-multilinear is used or licensed by this identity.

### 4.3 A cheap family with true reuse and exponential cut rank

For `B=Σ_(i=1)^r x_i y_i`,

\[
B^a=\sum_{|\alpha|=a}\binom a\alpha x^\alpha y^\alpha.
\]

Across the `x|y` coefficient flattening this matrix is diagonal, with every displayed diagonal coefficient nonzero, so

\[
\boxed{\rho_{x|y}(B^a)=\binom{r+a-1}{a},\qquad
\operatorname{HMC}(B^a)\le r+\ell(a).}
\tag{T15}
\]

This is literal reuse of a previously computed `B`, not independent copies. For `r≈a`, its rank is exponential in its polynomial circuit cost. A cut-rank interface must charge or retain this coherent substitution structure.

### 4.4 Iterated matrix multiplication depends on transitions, not only balanced cut size

Let `IMM_(w,d)=(X_1...X_d)_(1,1)`, with independent `w×w` variable matrices and `d>=2`. A row-vector computation gives

\[
\operatorname{HMC}(\operatorname{IMM}_{w,d})\le(d-2)w^2+w.
\]

Color each matrix layer `A` or `B`, and let `c` be the number of color transitions between successive layers. The coefficient flattening across those layer groups satisfies

\[
\boxed{\rho_{A|B}(\operatorname{IMM}_{w,d})=w^c.}
\tag{T16}
\]

For the upper bound, cut the `c` contraction indices; each has `w` values, giving `w^c` separated terms. For the lower bound, fix the cut indices. Within each monochromatic run, the corresponding polynomial is the specified entry of a product of its matrices (or the specified initial/final vector entry). Different pairs of run endpoints have disjoint monomial supports. Therefore the products over all runs on each side are independent as the `c` cut indices vary. The separated expression has independent vectors on both sides, hence rank exactly `w^c`. This covers a constant coloring (`c=0`, rank one) as well. A contiguous cut has rank `w`, whereas alternating layers give `w^(d-1)` in the same cheap family.

## 5. Same-witness nonvanishing for the binary covariant candidate

Let `C_n` be a cyclic permutation matrix for a single `n`-cycle, with `n>=3`. The matrix `xI+yC_n` has only two perfect matchings: if a matching takes a shifted edge in one row, bijectivity forces a shifted edge in the next row and then around the whole cycle. Otherwise all diagonal edges are selected. Thus

\[
\boxed{
\operatorname{per}_n(xI+yC_n)=x^n+y^n,
\qquad \det_n(xI+yC_n)=x^n+(-1)^{n-1}y^n.
}
\tag{T17}
\]

The latter two pencils are `GL_2(C)` equivalent, by rescaling `y`.

Representation4 supplies the explicitly checked binary degree-`2s` covariant, for `s>=3`,

\[
K_s(p)=(2s-1)(p,(p,p)_{2s-2})_2-s(s+1)^2p(p,p)_{2s},
\]

where the transvectants use that branch's unnormalized derivative convention. Their formula is

\[
K_s(x^{2s}+y^{2s})
=6s^2(s-2)((2s)!)^2(x^{2s}+y^{2s})\ne0.
\]

Equation (T17) proves nonvanishing on an explicit restriction of `per_(2s)` for all `s>=3`. It equally detects determinant. The binary pencil itself has HMC at most `2 ell(n)`, so this target test is a small-budget calibration, not an asymptotic complexity separation. The candidate's coefficient identity is owned and audited by representation4; this branch proves only its target substitution.

## 6. Minimal scalar invariant: exact formula and limitation

For a symmetric order-`d` tensor `T` on `C^N`, define

\[
P_{d,N}(T)=\sum_{\sigma_1,\ldots,\sigma_d\in S_N}
\left(\prod_{j=1}^d\operatorname{sgn}\sigma_j\right)
\prod_{r=1}^N T_{\sigma_1(r),\ldots,\sigma_d(r)}.
\tag{T18}
\]

It transforms by `det(g)^d`. If `d` is odd, a common transposition of the row labels pairs terms with opposite signs, so it is identically zero. For even `d`, the Fermat tensor `F=Σ_i e_i^⊗d` has a nonzero summand only when all `sigma_j` agree. Hence

\[
\boxed{P_{d,N}(F)=N!\ne0.}
\tag{T19}
\]

The Howe theorem recalled by Bürgisser–Ikenmeyer says the coefficient-degree-`N` scalar invariant space is one-dimensional for even `d`, and there are no scalar invariants of smaller coefficient degree. Consequently, the minimal scalar invariant cannot be an annihilator of all circuits once their budget includes this cheap Fermat family (`HMC<=N ell(d)`). Powers of the same invariant have the same problem. This does not rule out higher-degree multiplicity combinations.

For `d=n,N=n²`, (T18) on `per_n` is `(n!)^(-N)` times the signed sum over `N×n` arrays of coordinate pairs in `[n]²`: every column is a bijection of `[n]²`, and the two coordinate lists of every row are permutations of `[n]`. The sign is the product of the column-permutation signs. The determinant additionally weights by the product of row permutation signs. This follows by substituting the symmetric coefficient tensor into (T18), and matches BI Proposition 3.28 up to tensor normalization. No all-even-`n` nonvanishing theorem is asserted. In particular, it is not legitimate to assume that a large signed combinatorial sum is nonzero.

## 7. Primary-source search and exact scope

The branch searched arithmetic complexity, invariant theory, rank/strength, additive-combinatorial elusiveness, and apolarity. Sources are supplied so the root can reopen them before citing. Existing results are distinguished from the internally proved capacity consequences above.

1. Brand–Kaski–Wang, **Partition Rank and Algebraic Circuit Lower Bounds**, arXiv:2607.02241v2, ESA 2026. https://arxiv.org/html/2607.02241v2 ; main Theorem 2 and Lemma 3 give
   \[
   R_{d-2,1,1}(f)\le(d+1)^2d(d-1)\operatorname{MC}(f),\qquad S_{d-2,1,1}(f)\le\operatorname{HMC}(f).
   \]
   These constants are explicit even for growing `d`. For the row tensor of `per_n`, expansion in two fixed rows gives the independent cap `R_(n-2,1,1)<=n(n-1)`. Their theorem therefore cannot yield a superpolynomial permanent bound through this rank alone. Root refs: `turn279view0`, `turn282view0`.

2. Bürgisser–Ikenmeyer, **Fundamental invariants of orbit closures**, arXiv:1511.02927v2. https://arxiv.org/pdf/1511.02927 . Relevant locations: Howe Theorem 3.14; Theorems 3.15 and 3.18; Proposition 3.28; stabilizer Theorems 2.5-2.6. This supplies the existing invariant background for (T18)-(T19), with permanent nonvanishing represented by signed matching-table counts. Root refs `turn279view1`, `turn282view3`, `turn288view0`, `turn288view1`.

3. Lampert–Moshkovitz, **Slice rank and partition rank of the determinant**, arXiv:2509.06294, ITCS 2026. https://arxiv.org/html/2509.06294v1 . Their Theorem 2.6 rigidly classifies minimal determinant slice decompositions (including arbitrary homogeneous cofactors). Theorems 3.2 and 3.5 give partition-rank lower bound `log_2 n+1` and `prk(det_4)=3`. These are decomposition statements, not general arithmetic-circuit lower bounds. Root ref `turn295view0`.

4. Ran Raz, **Elusive Functions and Lower Bounds for Arithmetic Circuits**, Theory of Computing 6 (2010). https://theoryofcomputing.org/articles/v006a007/ . The target is eluding low-degree parameter maps, rather than merely obtaining a large image dimension. Root ref `turn288view3`.

5. Anand Kumar Narayanan, **Arithmetic circuit lower bounds from sumset expansion**, arXiv:2607.15848; ECCC TR26-138. https://eccc.weizmann.ac.il/report/2026/138/download . Theorem 1 constructs an exponentially high-degree elusive curve; the degree is an explicit obstruction to deriving VP != VNP. Theorem 2 gives a conditional sufficient sumset-expander construction, not an achieved separation. This is relevant because exponent collisions can encode actual shared parameter-image ranks. Root refs `turn295view1`, `turn302view0`, `turn302view3`.

6. Cosimo Flavi, **Border rank of powers of ternary quadratic forms**, arXiv:2208.07921. https://arxiv.org/abs/2208.07921 . The full-rank catalecticants of powers of full-rank quadrics are attributed to Reznick. The present report gives its own Gaussian proof to fix conventions and derive the singleton-strength obstruction. Root search refs `turn311academia38`, `turn311search1`.

7. **Partial Derivative Complexity of a Product of Linearly Independent Quadratics**, ICALP 2026 / ECCC TR26-065. https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2026.152 . Relevant as a separate modern example of high derivative complexity produced by easy product circuits; no theorem from it is a dependency of (T1). Root search refs `turn311search13`, `turn311search16`.

## 8. Complementary positive target transfer: the paired-row tail retains permanent

This construction is owned and proved by shared4 (`agents/shared4.md`, Section 4), and fits the capacity result above. Let `n=2s` and introduce formal degree-one variables `z_(i,j,k)` with `1<=i<=s`, `1<=j,k<=2s`. Define

\[
P_s(z)=\sum_{\sigma\in S_{2s}}\prod_{i=1}^s
z_{i,\sigma(2i-1),\sigma(2i)}.
\]

The shared prefix

\[
q_{i,j,k}=x_{2i-1,j}x_{2i,k}
\]

costs at most `s(2s)^2=4s³` products, and `P_s(q)=per_(2s)`. Conversely specialize

\[
z_{i,j,s+i}=y_{ij}\quad(1\le j\le s),\qquad z_{i,j,k}=0\text{ otherwise}.
\]

Every nonzero term then has even-position labels `s+i`, and its odd-position labels are an arbitrary permutation of `[s]`. There is exactly one surviving `sigma` for each such permutation. Thus this specialization is `per_s`. Linear specialization costs no products. Therefore, separately for MC and HMC,

\[
\boxed{
\operatorname{HMC}(\operatorname{per}_s)\le\operatorname{HMC}(P_s),\qquad
\operatorname{HMC}(\operatorname{per}_{2s})\le4s³+\operatorname{HMC}(P_s).
}
\tag{T20}
\]

In the second inequality the original formal degree-`j` homogeneous registers of a tail circuit become physical degree `2j`, so homogeneous legality is retained. Arbitrary scalar specialization works for MC as well. These two inequalities exhibit an explicit permanent-hard tail with an inexpensive realization of `per_(2s)` after substitution; they alone do not show the reverse projection `P_s<=per_poly`. Shared4 separately establishes VNP membership and invokes Valiant completeness for that reverse polynomial-size projection. No lower bound is obtained. The direct inequalities already show why replacing the tail by a free polynomial algebra does not solve the missing complexity: that tail contains permanent as a linear projection.

Equations (T10) and (T20) identify two distinct pitfalls. Marginal ranks can be large because a cheap prefix is reused coherently; alternatively, apparently simple generators can be followed by a tail carrying the entire target hardness. A useful interface has to retain the cost and compatibility of both ends.

## 9. Exact verification files and remaining task

`code/target4_exact_checks.py` has no third-party dependencies. It passes:

- 36 permanent/determinant derivative-rank cases (`n=2..5`, every order);
- 30 row-flattening cases (`n=2..6`, every nontrivial row prefix, both targets);
- 14 Walsh-span/Fourier-extraction cases (`n=2..5`, all `k`);
- 16 Gaussian middle catalecticants (`N=2..5,a=1..4`) and exact harmonic eigenvector/eigenvalue identities; all valid `k`, including `k>a`, are checked in the bounds;
- 124 IMM flattenings (`w=2,d=2..6`, all layer colorings);
- 6 cyclic permanent/determinant pencils (`n=3..8`).

Ranks are computed modulo prime 1000003, certifying nonzero rational minors, and structural upper bounds above close the exact-rank claims. Eigenvectors and moment constants use exact integer/Fraction arithmetic. Results: `results/target4_exact_checks.json`.

The next useful target question is not whether a marginal rank can grow. Equations (T10), (T15), and (T16) show it already grows in VP. The missing result is a *joint*, budget-sensitive obstruction retaining the polynomial relations among reused registers, followed by a nonzero permanent evaluation of the same obstruction. No normalization lower bound is required for exact algebraic nonmembership.
