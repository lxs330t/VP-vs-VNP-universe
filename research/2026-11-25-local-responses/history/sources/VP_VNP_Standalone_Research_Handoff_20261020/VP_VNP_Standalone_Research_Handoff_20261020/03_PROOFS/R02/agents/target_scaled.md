# Round 2: permanent target, the Hahn/gradient bridge, and its rigorous ceiling

Status: exact mathematical correspondences, elementary barriers, and finite
integer/rational checks. No new asymptotic arithmetic-circuit lower bound is
claimed. A recent relevant all-circuit lower bound was found in primary
literature; its input constructions are distinguished below from our checks.

## 1. What this agent was asked to establish

The desired SAME-certificate statement is

\[
B_{m,d,D}q^{\otimes D}=0\quad\text{for every admissible MC}\le m\text{ circuit},
\qquad
B_{m,d,D}\operatorname{per}_n^{\otimes D}\ne0.
\]

The Round 1 distinctions between determinant/permanent moments do not establish
the first assertion. Nothing below upgrades them into such a statement. I
coordinated with `scalable_constraint`: split-quadratic strength has the target
upper bound \(n(n-1)\), so this scalar measure cannot alone prove a
superpolynomial permanent lower bound. The useful new branch is a precise
connection between a known scalable target construction and the FRO dictionary,
together with a proof of the branch's polynomial-strength ceiling.

## 2. Primary-literature update: a genuine all-circuit construction already exists

Jizhou Guo, *An n² log log n Lower Bound for Permanent Circuits with Valid
Division*, arXiv:2609.29568v2 (8 October 2026), states

\[
\liminf_{n\to\infty}
\frac{L_{\mathrm{div}}(\operatorname{per}_n)}{n^2\log_2\log_2 n}\ge\frac1{12}.
\]

The model counts nonscalar multiplication/division, with affine scalar
operations free. The proof uses a root-of-unity affine permanent specialization,
matching-minor critical-locus dimension, and classical gradient-graph bounds.
The paper attributes the underlying block/critical-locus construction to
OpenAI's *Ten Advances*. Its Section 6 gives stronger logarithmic claims using
separately identified smooth-slice inputs; the larger slice is explicitly
conditional. Those statements have not been independently fully audited here.

Primary URLs:

- https://arxiv.org/html/2609.29568v2
- https://arxiv.org/pdf/2609.29568

Retrieval refs: `turn229view0`, `turn230view0`, `turn233view0`–`turn233view3`.
The v2 attribution and conditional-input distinctions matter. Do not describe
this published construction as a new result of this research round.

## 3. Exact FRO realization of its shared coefficient map

This section independently derives the spectral dictionary; the underlying
subset representation theory is standard. Let

\[
\Omega_r=\{I\subseteq[t]:|I|=r\},\quad
\mathcal F_r=\ell^2(\Omega_r)
\]

with counting inner product. For \(h+k\le t\), define the disjointness operator

\[
(D_{h,k}f)(S)=\sum_{I\in\Omega_k:I\cap S=\varnothing}f(I),
\quad S\in\Omega_h.
\]

It is an \(S_t\)-intertwiner. The multiplicity-free slice decomposition is

\[
\mathcal F_r=\bigoplus_{j=0}^{\min(r,t-r)}\mathcal H_{r,j},
\qquad
\mathcal H_{r,j}\simeq[\,t-j,j\,],
\quad
\dim\mathcal H_{r,j}=\binom tj-\binom t{j-1}.
\]

Here \(\binom t{-1}=0\). If \(Q_{r,j}\) is its orthogonal projector, then

\[
\boxed{D_{h,k}Q_{k,j}=Q_{h,j}D_{h,k}.}
\]

For \(j\le\min(h,k)\), its squared singular value is exactly

\[
\boxed{
\sigma_j^2
=\binom{t-h-j}{k-j}\binom{t-k-j}{h-j}.
}
\tag{3.1}
\]

For source summands with \(j>h\), the image is zero. Thus

\[
\boxed{\operatorname{rank}_{\mathbb C}D_{h,k}
=\min\{\binom th,\binom tk\}.}
\tag{3.2}
\]

### Direct proof of the scalar in (3.1)

Choose \(2j\) distinct labels \(a_1,b_1,\ldots,a_j,b_j\), and set

\[
\phi_{r,j}(I)=\prod_{\ell=1}^j
(\mathbf1[a_\ell\in I]-\mathbf1[b_\ell\in I]).
\]

This is a nonzero slice-harmonic vector of order \(j\). In summing over
\(I\cap S=\varnothing\), any pair with neither member in \(S\) cancels by the
transposition \(a_\ell\leftrightarrow b_\ell\); a pair with both in \(S\)
contributes zero. When exactly one member of every pair is in \(S\), the other
member is forced into \(I\), with the opposite sign. Therefore

\[
D_{h,k}\phi_{k,j}
=(-1)^j\binom{t-h-j}{k-j}\phi_{h,j}.
\]

Also,

\[
\|\phi_{r,j}\|^2=2^j\binom{t-2j}{r-j}.
\]

Taking the norm ratio yields (3.1); irreducibility makes the scalar valid on
the entire summand. Every scalar in its stated range is nonzero, proving
(3.2).

### Generator and Hahn structure

The Johnson Laplacian is

\[
(L_rf)(I)=\sum_{a\in I,b\notin I}
[f(I)-f(I\setminus\{a\}\cup\{b\})].
\]

It has eigenvalue \(j(t-j+1)\) on \(\mathcal H_{r,j}\). Hence

\[
L_hD_{h,k}=D_{h,k}L_k,
\qquad
D_{h,k}^\dagger D_{h,k}=\sum_j\sigma_j^2Q_{k,j}.
\]

After choosing a reference subset and radializing by its intersection size,
these are the standard Johnson-scheme difference operators and Hahn/Eberlein
orthogonal polynomial modes. This is an exact spectral compatibility, not a
Gaussian approximation. For primary background on the slice harmonic basis:
Yuval Filmus, https://arxiv.org/pdf/1406.0142 (`turn246view0`).

### How it enters the permanent target

Let \(M_{t,s,d}\) be the sum of all size-\(d\) matching weights in a
\(t\times s\) variable matrix. If \(w_I\) denotes the sum of matching weights
with row set \(I\), \(|I|=k=d-h\), its deletion coefficient is

\[
A_S=M_k(X_{\widehat S})
=\sum_{I\cap S=\varnothing}w_I,
\qquad A=D_{h,k}w.
\]

Thus the finite shared coefficient space used in the critical equations is
precisely the image of this FRO intertwiner. The natural parameter count is

\[
R_{t,d}=\sum_{h=1}^{d-1}\min\{\binom th,\binom t{d-h}\}.
\]

Equation (3.2) shows this count is sharp for the abstract linear coefficient
maps. A further reduction cannot come merely from diagonalizing the same
disjointness matrices more accurately. It would have to use nonlinear
compatibility between coefficients at different deletion levels, or a new
target construction.

## 4. Exact permanent affine block checks

This independently verifies the finite algebra behind the root-of-unity
projection, without claiming a complete independent audit of all asymptotic
geometric inputs. Take \(d=3\), \(\zeta^2+\zeta+1=0\), \(r=bt\), and row
blocks \(R_1,\ldots,R_b\) of size \(t\). A constant \(r\times(r-3)\) matrix
\(U\) has \(t-3\) copies of each block indicator, and for each \(h\ge2\)
the three columns

\[
\mathbf1_{R_1\cup\cdots\cup R_{h-1}}+2\zeta^j\mathbf1_{R_h},
\quad j=0,1,2.
\]

For every three-subset \(I\subset[r]\), exact calculation gives

\[
\operatorname{per}U_{I^c,[r-3]}=0
\quad\text{unless }I\subset R_h\text{ for one }h.
\]

In that case the value is
\((t-3)!(t!)^{b-1}\lambda_h\), with

\[
\lambda_1=8^{b-1},\qquad
\lambda_h=8^{b-h}9^{h-2}\quad(h\ge2).
\]

The script checks all 160 minors in these cases:

| \((b,t,d)\) | nonzero values | zero minors |
|---|---|---:|
| \((2,3,3)\) | \(48,6\), once each | 18 |
| \((3,3,3)\) | \(2304,288,324\), once each | 81 |
| \((2,4,3)\) | \(192,24\), four times each | 48 |

The arithmetic is in \(\mathbb Q(\zeta)\), with integer pair coordinates,
not floating point. Expanding the surrounding permanent along the fixed
lower rows then leaves weighted sums of disjoint matching-minor blocks.

An important target-side distinction: this uses an **affine substitution**
\(X\mapsto B+VX\) for which the resulting polynomial is already homogeneous
of lower degree. It does not assume that extracting an arbitrary homogeneous
part of an arbitrary circuit is free. Original homogeneous
\(\operatorname{per}_n\) has a critical set containing matrices with two zero
rows, so its critical codimension is at most \(2n\). Affine cancellation can
therefore matter substantially for this geometric invariant.

## 5. A finite-gradient algebra has an exact nonlinear-oscillator realization

Let \(H_1,\ldots,H_k\in\mathbb C[z_1,\ldots,z_k]_e\) have only the origin
as a common zero, with \(e\ge1\). Put \(I=(H_1,\ldots,H_k)\). Since this is
a homogeneous complete intersection,

\[
\operatorname{Hilb}_{\mathbb C[z]/I}(t)
=(1+t+\cdots+t^{e-1})^k,
\qquad
\dim\mathbb C[z]/I=e^k.
\tag{5.1}
\]

Use the Fischer inner product, so multiplication by \(z_i\) is adjoint to
\(\partial_i\). Write

\[
C_i=H_i(a^\dagger),\qquad
C_i^\dagger=\overline{H_i}(a),\qquad
\mathscr K_H=\sum_i C_iC_i^\dagger\succeq0.
\]

All identities first hold on the dense polynomial domain. On a number sector
\(\mathcal F_q=\operatorname{Sym}^q\mathbb C^k\),

\[
\boxed{
\ker(\mathscr K_H|_{\mathcal F_q})
=I_q^\perp\simeq(\mathbb C[z]/I)_q^*.
}
\tag{5.2}
\]

Indeed, the quadratic form is \(\sum_i\|C_i^\dagger f\|^2\), so the kernel
is the joint annihilator; adjointness identifies this with the orthogonal
complement of \(\sum_iH_i\mathbb C[z]_{q-e}\). Thus (5.1) is exactly the
ground-space counting polynomial of a nonlinear annihilator Hamiltonian.
There are \(e^k\) polynomial zero modes in total, supported in number sectors
\(q\le k(e-1)\).

This is a function–operator correspondence with exact metric and kernel.
It does not itself prove an arithmetic lower bound. If one uses the classical
gradient-graph criterion, a circuit cost bound limits the same finite algebra
length; that extra circuit theorem is essential.

### Explicit regular/singular calibration

Take the Hesse pencil

\[
G_\lambda=\tfrac13(x^3+y^3+z^3)+\lambda xyz,
\qquad
H=\nabla G_\lambda
=(x^2+\lambda yz,\ y^2+\lambda xz,\ z^2+\lambda xy).
\]

For \(\lambda=0\), the only common zero is the origin. For \(\lambda\ne0\),
a nonzero common zero must have all three coordinates nonzero; multiplying
the equations gives \(\lambda^3=-1\). Conversely, at such a value nonzero
common zeros exist. Therefore the complete-intersection condition is exactly
\(\lambda^3\ne-1\).

For \(\lambda=0,1\), the kernel dimensions by number sector are

\[
(1,3,3,1,0,0,\ldots),\quad \text{total }8.
\]

At \(\lambda=1\), degree-two zero modes include

\[
yz-\tfrac12x^2,\quad xz-\tfrac12y^2,\quad xy-\tfrac12z^2,
\]

and the degree-three zero mode is
\(x^3+y^3+z^3-6xyz\).
At \(\lambda=-1\), there are three nonzero zero modes in every positive
number sector, hence an infinite-dimensional joint annihilator. The code
checks sectors 0 through 8 by exact rational elimination. To see this for
all degrees, a Fourier linear change takes the ideal to
\((w_0w_1,w_0w_2,w_1w_2)\); its quotient has basis
\(w_0^q,w_1^q,w_2^q\) in every degree \(q\ge1\). This illustrates
why a finite-gradient-slice hypothesis cannot be replaced by a soft norm or
an approximate spectral assertion.

## 6. A rigorous method ceiling for higher-jet graph degree

**Proposition (elementary).** Let \(F:\mathbb A^N\to\mathbb A^M\) be any
polynomial map of coordinate degree at most \(\delta\ge1\). Then

\[
\boxed{\deg\Gamma_F\le\delta^N,}
\qquad
\Gamma_F=\{(x,F(x)):x\in\mathbb A^N\}.
\tag{6.1}
\]

**Proof.** A general affine linear section of complementary codimension
\(N\) of the graph pulls back to \(N\) polynomial equations of degree at
most \(\delta\) in \(N\) variables. The graph is closed and parametrized
isomorphically by \(x\), so a general such section is a reduced finite set
with cardinality equal to the graph degree. Bézout bounds that cardinality by
\(\delta^N\). This argument is independent of the number \(M\) of outputs.

For any finite collection of derivatives of a degree-\(d\) polynomial, use
\(\delta\le d\), or \(\delta\le d-1\) if all derivatives have positive
order. Therefore

\[
\log_2\deg\Gamma_{Jf}\le N\log_2d.
\]

Consequently, a method that derives a cost lower bound only from
\(\deg\Gamma_{Jf}\le2^{C m}\), with fixed \(C>0\), has logarithmic capacity
at most \(N\log_2d/C\). For permanent, this is \(O(n^2\log n)\). More
derivative outputs, by themselves, do not overcome the ceiling.

This statement does **not** rule out every local-jet invariant or every FRO
certificate. It rules out this particular graph-degree invariant with an
exponential-in-cost upper bound.

### The ceiling is already saturated by an easy family

For
\[
F_{N,d}(x)=\sum_{i=1}^N x_i^d,
\]
the gradient map is \(x\mapsto d(x_i^{d-1})_i\). Its generic fiber has
\((d-1)^N\) distinct points. Equations fixing the gradient outputs are an
affine linear section of the graph; hence

\[
\deg\Gamma_{\nabla F_{N,d}}=(d-1)^N.
\]

The upper bound follows from (6.1), and the fiber supplies the matching lower
bound. Yet \(\operatorname{MC}(F_{N,d})\le N\ell(d)=O(N\log d)\), using
addition chains and free affine operations. Its annihilator Hamiltonian also
has exactly \((d-1)^N\) zero modes. Thus an exponentially large finite
quotient or Fock kernel is compatible with VP, at precisely this scale.

## 7. A stronger negative result: prefix ideal powers saturate at polynomial budget

The main thread asked for an independent target audit of the new filtered
prefix hierarchy. Let \(q_1,\ldots,q_m\) be split quadrics and

\[
I_s=(q_1,\ldots,q_s),\qquad
r_s=\max\left\{0,
\left\lceil\frac{d-2^{m-s}}{2^s-1}\right\rceil\right\},
\quad 1\le s\le m.
\]

Suppose the retained constraints are precisely \(p_d\in I_s^{r_s}\), with
arbitrary-degree, uncosted cofactors. These conditions alone cannot yield
superpolynomial permanent complexity. They are simultaneously satisfied at
the following explicit polynomial budget.

### 7.1 Permanent-specific ceiling: O(n²) gates in this relaxation

For \(n\ge2\), put

\[
R=\binom n2+1,\qquad h=\lceil\log_2n\rceil,
\qquad m=R-1+h.
\]

Write \(u_j=x_{1j},v_j=x_{2j}\),

\[
Q_0=\sum_j u_jv_j,\qquad
Q_{jk}=u_jv_k+u_kv_j\quad(j<k).
\]

For each sign vector \(\epsilon\in\{\pm1\}^n\), the split quadric

\[
q_\epsilon=(\sum_j\epsilon_ju_j)(\sum_j\epsilon_jv_j)
=Q_0+\sum_{j<k}\epsilon_j\epsilon_kQ_{jk}
\]

belongs to their \(R\)-dimensional span. Conversely, the constant and pair
characters on the sign cube are independent, and averaging \(q_\epsilon\)
against them recovers each \(Q\). Hence one can choose \(R\) of the split
quadrics as a basis. Explicit choices are given just below. Enumerate these
as the first \(R\) generators and repeat the first generator afterwards.
Two-row Laplace expansion gives the exact identity

\[
\boxed{
\operatorname{per}_n(X)
=\sum_{j<k}Q_{jk}
\operatorname{per}_{n-2}
\left(X_{\{3,\ldots,n\},[n]\setminus\{j,k\}}\right).
}
\tag{7.1}
\]

Thus \(\operatorname{per}_n\in I_R\). For \(s<R\),
\(m-s\ge h\), so \(r_s=0\). For \(s\ge R\),
\(2^s-1\ge n-1\), whereas the numerator is at most \(n-1\), giving
\(0\le r_s\le1\). Also \(I_s=I_R\) in this range. Hence

\[
\boxed{
\operatorname{per}_n\in I_s^{r_s}\quad\text{for every }1\le s\le m,
\qquad m=\binom n2+\lceil\log_2 n\rceil.
}
\tag{7.2}
\]

The independent-audit agent supplied this particularly simple explicit basis:
fix \(\epsilon_1=1\) and take the negative sign sets
\(S\subseteq\{2,\ldots,n\}\), \(|S|\le2\). There are exactly \(R\)
such quadrics. For \(i,j>1\),

\[
Q_{ij}=(q_{\{i,j\}}-q_{\{i\}}-q_{\{j\}}+q_\varnothing)/4,
\]

and

\[
Q_{1i}=(q_\varnothing-q_{\{i\}})/2
-\sum_{j>1,j\ne i}Q_{ij}.
\]

Finally recover \(Q_0\) from \(q_\varnothing=Q_0+\sum_{i<j}Q_{ij}\).
These formulas exhibit every cofactor combination explicitly. Equivalently,
the feature matrix is the degree-at-most-two Walsh evaluation matrix on
Hamming-weight-at-most-two inputs; its determinant has absolute value
\(2^{(n-1)^2}\), by the triangular transformation from \(\epsilon_i\)
to bits \((1-\epsilon_i)/2\). The matrix ranks and reconstruction formulas
are checked exactly for \(2\le n\le20\).

The convention \(\operatorname{per}_0=1\) covers \(n=2\). The difficult
residual permanent minors remain in the unrestricted cofactors in (7.1).
Thus (7.2) is explicitly **not a circuit upper bound**; it pinpoints the
information discarded by the relaxation. It satisfies one nested sequence
of ideals and all powers simultaneously, rather than choosing an unrelated
ideal for each prefix. In fact the relaxed budget is already below
\(n^2/2\) for some sizes (for example \(n=7\) gives \(m=24\)), whereas
the genuine general-MC Hessian bound requires \(m\ge25\). This directly
shows that the uncosted hierarchy alone can be weaker than the basic
essential-variable/Hessian constraint. If one also imposes that all variables
occur in the linear input-port span, add enough unused split quadrics on the
remaining rows to span those variables, and retain the earlier ideal. This
changes the relaxed budget only by O(n²), so polynomial saturation persists.

### 7.2 Universal ceiling: every homogeneous polynomial passes at O(N²+log d)

In \(N\) variables, enumerate all
\(M=N(N+1)/2\) quadratic monomials as the first generators, so
\(I_M=(x_1,\ldots,x_N)^2\). Set

\[
m=M-1+\lceil\log_2d\rceil,
\]

and repeat one generator after \(M\). Again \(r_s=0\) for \(s<M\).
For \(s\ge M\) and \(s\ge2\),

\[
r_s\le\left\lceil\frac{d-1}{3}\right\rceil\le\lfloor d/2\rfloor.
\]

The only remaining case is \(M=s=1\); here
\(r_1=\max(0,d-2^{\lceil\log_2d\rceil-1})\le\lfloor d/2\rfloor\).
Therefore every homogeneous degree-\(d\) polynomial satisfies

\[
p_d\in(x_1,\ldots,x_N)^{2r_s}=I_s^{r_s}
\quad(s\ge M).
\]

This universal relaxation ceiling applies even to polynomials whose actual
arithmetic complexity is huge. It proves that any successful strengthening
must control the cofactors, joint prefix compatibility beyond ideal
membership, or a quantity not implied by these memberships.

`target_prefix_ceiling.py` checks every prefix for permanent sizes 2–60,
the full two-row expansion supports for sizes 2–7, and 504 universal
\((N,d)\) instances, all with exact integer arithmetic.

### 7.3 Fixed-flag certificates of degree D also have an explicit saturation budget

This extends the circuit-side agent's ordinary linear-span obstruction.
Fix the first \(R\) split quadrics above, with actual intermediate outputs
\(h_i=q_i\), and fix all later split-quadratic *initial linear-part products*
to zero. Let \(U=I_R[d]\). The atoms

\[
\mathcal A=\{q_i\ell^{d-2}:1\le i\le R,\ \ell\text{ linear}\}
\]

span \(U\), by polarization of degree-\((d-2)\) homogeneous forms. Any sum
of at most \(D\) atoms can be computed at total multiplicative budget
\(R+D(d-2)\): first compute the fixed quadrics, then multiply each chosen
quadric by its linear form \(d-2\) times and sum freely. Every suffix
product has one input with zero linear part, so its recorded split quadric
is zero, independently of the chosen linear form and branch coefficients.
Unused gates can be padded to equalize the budget and preserve the flag.

Polarization of the \(D\)-th symmetric power now implies

\[
\boxed{
\operatorname{span}\{q^{\otimes D}:
q\text{ in this fixed-flag circuit family}\}
=\operatorname{Sym}^D(U).
}
\]

For the containment from right to left, polarize any product of \(D\) atoms;
every term is the \(D\)-th power of a sum of at most \(D\) atoms. For the
opposite containment, all those outputs belong to \(U\). In particular,
\(\operatorname{per}_n^{\otimes D}\) lies in the span. Thus any degree-D
coefficient certificate conditioned only on that split-quad flag becomes
vacuous for permanent by this budget. This is a degree-dependent saturation
statement, not a theorem excluding all higher-degree certificates. Fixing
the individual suffix linear forms as well as their products is a stronger
data model and is not covered by this particular fixed-flag assertion.

## 8. Implication for the main proof programme

1. The matching-minor/Hahn map gives a particularly concrete example of the
   user's function–representation–operator methodology acting inside a
   scale-indexed, all-circuit lower-bound argument. It is a calibration
   branch already supported by literature, not the missing VP theorem.
2. It identifies two different kernels. The annihilator kernel in (5.2)
   represents a quotient of the *input-variable* polynomial ring. The desired
   small-circuit Gram kernel lives in the *coefficient metapolynomial* space
   \(\operatorname{Sym}^D(W^*)\). These must not be conflated.
3. The graph-degree ceiling proves that replacing Hessians with arbitrarily
   many higher jets while retaining this single invariant is insufficient.
   A scalable VP attack needs a constraint using additional coefficient/
   multiplicity compatibility, with more than \(O(N\log d)\) usable capacity.
4. The same disjointness maps already have full rank on all shared harmonic
   sectors. Further target compression needs cross-level algebraic relations,
   not another diagonalization of those maps.
5. The newly tested prefix-ideal hierarchy, even when every prefix is retained,
   has the explicit O(n²) permanent saturation in (7.2). Its missing cofactor
   generation costs are therefore essential, rather than a minor technical
   refinement.
6. In coordination with the circuit-side agent, no uniform annihilating
   coefficient certificate for permanent beyond the established baseline
   has been proved this round. This open step is explicitly retained.

## 9. Reproducibility

- Code: `vp_round2/code/target_slice_hahn.py`.
- Results: `vp_round2/results/target_slice_hahn.json`.
- 84 slice-intertwiner instances, exact integer spectral/vector identities.
- Full matrix ranks certified over Q by maximal modular rank of integer
  matrices, plus the trivial matching dimension upper bound.
- 160 constant minors over Q(zeta_3), checking the root-of-unity filter.
- Hesse-gradient annihilator kernels in sectors 0–8 by Fraction elimination.
- `target_prefix_ceiling.py` and `target_prefix_ceiling.json`: exact prefix
  saturation and Laplace support checks described in Section 7.

All assertions passed under the standard-library Python runtime. No floating
point eigensolver was used.
