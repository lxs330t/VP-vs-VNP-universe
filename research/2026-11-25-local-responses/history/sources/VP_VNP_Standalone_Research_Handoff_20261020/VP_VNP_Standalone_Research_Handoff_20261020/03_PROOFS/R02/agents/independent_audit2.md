# Round 2: independent adversarial and asymptotic audit

Date: 2026-10-16. Field: complex numbers unless explicitly stated otherwise.
Scope: arithmetic DAGs with arbitrary complex constants, free affine operations,
arbitrary topology, cancellations, and genuine shared subcircuits. Count only
nonscalar multiplication gates. No VP/VNP separation is asserted.

## Executive findings

1. The centered multiplication map is budget preserving. Its degree-d output
   component is exactly bihomogeneous of degrees `(d,d-1)` in, respectively,
   `2mN` linear-port coefficients and `m^2` scalar incidence/output coefficients.
2. A useful universal ideal lemma holds without homogenization overhead:
   `S_(d-2,1,1)(p_[d]) <= MC(p)` for `d>=3`. It follows directly from the
   nonlinear Taylor remainders of every multiplication gate. This improves
   the homogenization-based constant in the presently inspected
   arXiv:2607.02241v2 theorem, but novelty is NOT established.
   The scalable-constraint agent's stronger prefix version has also been
   independently verified: for a nonzero degree-d component,
   `S_(d-2,1,1)(p_[d]) <= m-ceil(log_2 d)+1`.
3. That ideal relaxation has a finite capacity: every degree-d form in N
   variables has two-slice strength at most `binom(N+1,2)` in characteristic
   zero. It cannot by itself prove superpolynomial general circuit bounds.
4. A stronger bounded-color obstruction holds even with arbitrarily many
   output copies: a linear sum of terms supported on at most k colors cannot
   be an exact universal vanishing witness once `m >= k ell(d)`, where
   `ell(d)` is any addition-chain cost for a d-th power. Positivity is NOT
   required in this theorem. Occupation-balanced F-words of length at most r
   have support at most r colors and are subject to it. Global representation
   projectors do not satisfy this locality hypothesis.
5. Keeping only the number `2m` of linear ports and discarding tree incidence
   loses all restrictions at `2m>=N`; the resulting subspace-variety
   enlargement is the entire space of forms. This statement concerns the
   port-count/length relaxation, not every possible source multiplicity bound.

## 1. Model and centered normal form

Let the original multiplication sequence be

    g_i = u_i v_i,
    u_i,v_i in span_C{1,x_1,...,x_N,g_1,...,g_(i-1)}.

An output is an arbitrary affine combination of these quantities. The
inductive invariant for centering is that the affine spans of
`1,x,g_1,...,g_i` and `1,x,h_1,...,h_i` coincide. Express `u_i,v_i` in the
second span, write their constants as `a_i,b_i`, and set

    h_i=(u_i-a_i)(v_i-b_i).

Both operands have zero constant term. Moreover

    g_i=h_i+a_i v_i+b_i u_i-a_i b_i,

so the two affine spans remain equal. The correction is free; exactly one
new multiplication is used. Thus every m-multiplication sequence admits

    h_i=(L_i+sum_(j<i) b_ij h_j)
        (M_i+sum_(j<i) e_ij h_j),                         (1)

where `L_i,M_i` are homogeneous linear forms. This holds despite arbitrary
constants, fanout, and cancellation in the original sequence. No division
or restriction to a generic parameter set is used.

There are `2mN` linear-form coefficients, `m(m-1)` internal coefficients,
and m output coefficients `k_i`, for total `2mN+m^2`. For `d>=2`, put

    Psi_(m,d)=[sum_i k_i h_i]_[d].                       (2)

**Crucial model distinction.** The image of (2) comprises degree-d
components of m-multiplication outputs. It upper-covers every homogeneous
form having exact multiplicative complexity at most m. An arbitrary image
point need not itself have exact homogeneous multiplicative complexity m:
computing a homogeneous component can require extra gates. Proving a
lower bound against this larger component class is safe; replacing the
class by the smaller exact-output class without proof is not safe.

### Exact parameter bidegree

Let A denote all linear-port coefficients, B all internal coefficients,
and k all output coefficients. By induction each nonzero `h_i,[a]` for
`a>=2` has degree a in A and degree `a-2` in B. In the product (1):

* a linear-linear term has degrees `(2,0)`;
* a linear times an internal-degree-a term has degrees
  `(a+1,1+(a-2))=(a+1,a-1)`;
* two internal terms of degrees a,b have degrees
  `(a+b,2+(a-2)+(b-2))=(a+b,a+b-2)`.

After the output weight k, every coefficient of Psi has degrees

    deg_A=d,   deg_(B,k)=d-1.                           (3)

Equivalently a parse tree has d linear leaves and d-1 multiplication
vertices; all d-2 non-root internal connections and its output weight
contribute one scalar each. Shared gate labels stay shared when the tree
is unrolled. If the map is zero (for example d>2^m), the homogeneous
degree assertion is interpreted in the usual vacuous way.

This is an exact, low-parameter-degree upper-cover. Raz's universal maps
also have parameter degree `2d-1`; the distinct benefit here is exact
preservation of the multiplication budget in the affine-free component
model, not a claim that low parameter degree itself is new.

## 2. New-to-this-project universal nonlinear-ideal lemma

The following proof does not rely on a homogeneous circuit transformation.
It works over every field, before taking characteristic-sensitive
corollaries such as Euler identities.

Fix any expansion point a and write the displacement variable as y.
For a polynomial f, let

    f(a+y)=f_0+ell_f(y)+R_f(y),

where ell_f is its linear Taylor part and R_f has no terms of degree 0 or 1.
For each multiplication gate `g_i=u_i v_i`, define the split quadratic

    Q_i=ell_(u_i) ell_(v_i).

**Theorem 1 (common nonlinear ideal).** Every computed nonlinear Taylor
remainder lies in the ideal generated by the split quadratics of the
preceding multiplication gates. In particular

    R_out in (Q_1,...,Q_m).                              (4)

**Proof.** Affine operations preserve ideal membership of the remainders.
At a multiplication gate, direct expansion gives

    R_(uv)=ell_u ell_v +(u_0+ell_u)R_v
                         +(v_0+ell_v)R_u+R_u R_v.         (5)

The final three terms lie in the previous ideal by induction, and the
first is Q_i. Fanout changes coefficients in the affine expressions but
does not invalidate any step. QED.

Since each Q_i is homogeneous of degree two in y, taking degree d gives

    [f(a+y)]_[d] = sum_(i=1)^m Q_i G_(i,d-2),             (6)

with homogeneous multipliers of degree d-2. Therefore, for `d>=3`,

    S_(d-2,1,1)([f(a+y)]_[d]) <= m.                     (7)

This is simultaneous: one set of split quadratics controls every
nonlinear output and every Taylor degree at the chosen expansion point.
It is stronger than proving isolated membership statements with unrelated
quadratic factors for different degrees.

### Independently audited strengthening: prefix ideal plus degree growth

The scalable-constraint agent proposed the following stronger statement,
which I independently checked. Put `a_d=ceil(log_2 d)` and suppose the
degree-d output component is nonzero. The usual degree-doubling argument
forces m>=a_d. For each prefix j, let

    I_j=(Q_1,...,Q_j).

The ideal is homogeneous. Every one of the first j gate outputs has an
affine representative modulo I_j, by Theorem 1. After that prefix, t
remaining multiplications give representatives of degree at most 2^t:
arbitrary affine combinations do not increase the maximum degree and a
product at most doubles it. Thus the final output has a representative of
degree at most `2^(m-j)` in the graded quotient `C[y]/I_j`.

If d>`2^(m-j)`, its degree-d quotient component is zero. Therefore

    [f(a+y)]_[d] in I_j.

Choose `j=m-a_d+1`, so `m-j=a_d-1` and `2^(a_d-1)<d`. The result is

    S_(d-2,1,1)([f(a+y)]_[d]) <= m-a_d+1,                (7a)

or for an exact homogeneous output

    MC(f) >= S_(d-2,1,1)(f)+ceil(log_2 d)-1.             (7b)

There is no quotient-degree subtlety: one constructs explicit polynomial
representatives of the bounded degree by evaluating the remaining gate
recurrence with the first j affine representatives. Homogeneity of I_j is
what permits passing to degree d. Cancellation can reduce these degrees
and cannot violate the upper bound. Reuse is already accounted for in
degree doubling. For d=2 use split-quadratic strength directly, since a
partition with zero part `(0,1,1)` is not the paper's notation.

The bound is additive in two-slice strength and log degree. Its capacity
ceiling remains O(N^2)+O(log d); the prefix statement by itself does not
prove a superpolynomial bound.

### Relation to the inspected recent paper

Brand–Kaski–Wang, arXiv:2607.02241v2, Lemma 3 proves

    S_(d-2,1,1)(f) <= H(f),

where H is homogeneous multiplicative complexity, and combines it with
`H(f)<=(d+1)^2 L(f)` to derive their main tensor bound. Theorem 1 yields
directly

    S_(d-2,1,1)(f) <= L(f)                               (8)

for a homogeneous output in the unrestricted multiplication-sequence
model. Their Lemma 6 gives `R_lambda <= d!/lambda! S_lambda` for
set-multilinear tensors, hence the corresponding direct corollary

    L(f) >= R_(d-2,1,1)(f)/(d(d-1)).                    (9)

This removes the `(d+1)^2` homogenization factor from the bound printed in
the inspected version. It is a rigorous elementary corollary of (5), but
there is no claim here of novelty in the wider literature. It does not
contradict the paper. Its definition of multiplication sequence is the
same as used here. For d=3 one may combine it with the usual cubic tensor
rank conversion; the improved constant is not a VP/VNP separation.

### Capacity ceiling

For characteristic zero and homogeneous p of degree d>=2, Euler twice gives

    p=1/[d(d-1)] sum_(i,j) x_i x_j partial_i partial_j p.

Combining symmetric terms implies

    S_(d-2,1,1)(p) <= N(N+1)/2.                          (10)

Consequently an argument whose entire content is the scalar inequality
`S<=m` can never exclude m beyond that polynomial threshold. This is a
ceiling for this relaxation, not for the full joint recursive ideal
structure: the latter constrains the multipliers G_i as well.

For permanent another direct decomposition along two specified rows gives

    per_n = sum_(j!=k) x_(1j) x_(2k) per_(remaining rows,cols),

so `S_(n-2,1,1)(per_n)<=n(n-1)` for n>=3. Its actual two-slice strength is
not determined here. The upper bound alone already shows that this scalar
invariant cannot prove superpolynomial multiplicative complexity.

## 3. An exact locality barrier, independent of total copy number

Write `W=Sym^d V`, `H_D=Sym^D W`. A k-color-local operator on H_D means
the orthogonal compression of an operator on W^tensor D that is a linear
sum of terms, each acting nontrivially on at most k output copies. There
can be arbitrarily many terms. Coefficients can depend on D. This is a
locality condition in output-copy colors, NOT in the N physical modes.

Let ell(d) be the multiplication count in any valid addition chain for d;
binary exponentiation gives `ell(d)<=2 floor(log_2 d)`.

**Lemma 2 (mixed-polynomial information completeness).** Suppose a
holomorphic polynomial map Gamma(theta) into W has

    span{Gamma(theta)^tensor k}=H_k.

If an arbitrary linear B on H_k satisfies

    <Gamma(theta)^k,B Gamma(theta)^k>=0 for every complex theta,

then B=0.

**Proof.** Write `Gamma(theta)^k=sum_alpha theta^alpha v_alpha`. The
coefficient vectors v_alpha span H_k. The displayed expectation is

    sum_(alpha,beta) theta^alpha conjugate(theta)^beta
                     <v_beta,B v_alpha>.

The monomials in theta and conjugate(theta) are linearly independent as
functions on complex parameter space: substitute `theta=x+iy` and use
the invertible complex-linear change between `(theta,bar theta)` and
`(x,y)`. Thus every matrix entry `<v_beta,B v_alpha>` vanishes, proving
B=0. No Hermiticity or positivity was used. QED.

Take `Gamma=sum_(a=1)^k ell_a^d`. Polarization shows

    span{Gamma^k}=H_k:                                    (11)

if a symmetric k-linear functional vanishes diagonally on sums of k powers,
extract the coefficient of `t_1...t_k` after inserting
`sum t_a ell_a^d`. Powers span W, so the functional is zero. Complex
amplitudes t_a may be absorbed into d-th roots or included as extra
parameters. All these forms cost at most `k ell(d)` multiplications.

**Theorem 3 (bounded-color universal-witness obstruction).** Let
`1<=k<=D`, and let O be k-color-local on H_D. Suppose

    <q^D,O q^D>=0

for every homogeneous q computable with at most m multiplications. If

    m >= k ell(d),                                        (12)

then O=0 on H_D. The same conclusion holds if the tested circuit class is
the larger component class from Section 1.

**Proof.** A term supported on r<=k colors contributes

    ||q||^(2(D-r)) <q^r,B_r q^r>.

Pad B_r with identities up to k colors and compress to H_k. Summing the
padded terms yields a B such that

    <q^D,O q^D>=||q||^(2(D-k)) <q^k,B q^k>.               (13)

For `q=Gamma(theta)` from (11), circuit cost is at most k ell(d), so the
left side vanishes. Except where Gamma=0 the norm factor can be divided
out; continuity handles its zero set. Lemma 2 and (11) give B=0. Hence
the O coherent diagonal is zero for EVERY q in W. Applying Lemma 2 once
more to the identity parameterization Gamma(q)=q, whose D-th powers span
H_D, gives O=0. QED.

An operator that annihilates all permitted q^D certainly has zero diagonal,
so the theorem applies to annihilators as well as PSD expectation
witnesses. Unlike the simple spanning argument in Round 1, indefiniteness
does not provide an escape here, because holomorphic parameterization
forces mixed coefficient matrices to vanish.

### Balanced oscillator words

Let

    F_ab=sum_i z_(ia) partial_(ib).

A word of length r is supported only on colors occurring as endpoints of
its r directed edges b->a. If the word is occupation balanced, every
occurring vertex has equal incoming and outgoing degree. Each such vertex
has at least one outgoing edge, so the total number of occurring colors is
at most r (loops count as edges). Thus a linear combination, including a
full S_D symmetrization, of individually balanced words of lengths at
most r is r-color-local. For r<=D, Theorem 3 implies

    m >= r ell(d)  =>  every universal vanishing such O is zero.     (14)

Taking arbitrarily many colors D does not repair bounded r. In particular
for permanent d=n and budget m=n^c, a witness of this form requires
`r>n^c/ell(n)`, on the order of `n^c/log n` for the binary upper-bound
choice of ell(n). A stronger threshold using the shortest addition chain
is also valid.

**Precise exceptions and limitations.**

* A global isotypic projector P_lambda is generally not bounded-color-local.
  Multiplying a short word by it does NOT satisfy the premise. The
  projector may carry the essential high-order structure, and that must be
  stated and analyzed explicitly.
* Products of overlapping pair terms increase support. A sum of pair terms
  and a polynomial or square of that sum are different locality classes.
* B^dagger B for a sum of r-local terms is at most 2r-local, not generally
  r-local. If B itself preserves H_D and annihilates the circuit class,
  one may apply Theorem 3 directly to B.
* Approximate small expectation, signed inequalities, norm-normalized
  spectral gaps, and nonpolynomial observables are not covered by this
  exact-vanishing theorem. Their usefulness for exact circuit lower bounds
  requires a separate implication, rather than being presumed.
* This is a barrier to a specified bounded-word ansatz. It is not a barrier
  to arbitrary FRO witnesses, multiplicity obstructions, or circuit lower
  bounds generally.

## 4. Port-count and Cauchy-length relaxation

### Independently audited intrinsic locality theorem

The exact-operators agent proposed a useful exact reformulation. For a
nonempty complex cone X containing a nonzero vector, let a(X) be the
least degree of a nonzero homogeneous polynomial vanishing on X, with
a(X)=infinity if X is Zariski dense. Then for D>=a(X), the least possible
copy locality of a nonzero operator B on H_D satisfying

    B q^D=0 for all q in X

is exactly a(X). For D<a(X), there is no nonzero annihilator at all.

The proof is correct, with the following detail needed for reducible X.
Replace X by its Zariski closure. For an r-local B, its algebraic coherent
kernel factors as

    <z^D,B q^D>=z(q)^(D-r) b(z,q),

where b has degree r in both z and q. If r<a(X), choose generic dual z
whose linear form is not identically zero on any nonzero irreducible
component of X. There are finitely many such components. On each
component its coordinate ring is a domain, so vanishing of the product
forces b(z,q)=0 on that component. Therefore b(z,.) lies in I_r(X)=0.
This holds for generic z and hence all z. All coherent matrix elements
are zero, so B=0.

For the upper bound, choose a nonzero degree-a equation with Riesz vector
v in H_a. Lift the PSD operator |v><v| to all a-subsets of the D copies,
tensor with identities on their complements, sum, and compress to H_D.
It kills q^D for every q in X. It is nonzero because its coherent
expectation at a q with Phi(q)!=0 is

    binom(D,a) |Phi(q)|^2 ||q||^(2(D-a)) >0.

Thus allowing arbitrarily many copies does not lower the exact local
order needed by an annihilator: that order is precisely the least
equation degree. This is an exact dictionary, not an automatic way to
find such an equation or a new target lower bound.

**Do not extend the claim to arbitrary indefinite zero-expectation
witnesses on a reducible cone.** For X equal to the union of the two
coordinate axes in C^2, a(X)=2 (equation xy), while the off-diagonal
Hermitian 1-local matrix has zero expectation on X. It does not
annihilate X. Positivity removes this distinction. The stronger
zero-expectation version of Theorem 3 is safe because its cheap-secant
test family has a holomorphic polynomial parameterization, and its
coefficient vectors span H_k; that is the hypothesis actually used.

Every centered output is a polynomial in the 2m input-port linear forms
L_1,M_1,...,L_m,M_m. If only this fact is retained, the safe enlargement is

    Sub_(2m)(Sym^d V)
      = union_(U subset V, dim U<=2m) Sym^d U.

It equals ALL Sym^d V when `2m>=N`. Thus its D-th Veronese span is all H_D,
and no coefficient equation or exact PSD witness can survive this
relaxation. On the Cauchy source this corresponds to the mere row-length
condition `length(lambda)<=2m`, which imposes no restriction on GL_N
partitions once 2m>=N.

This DOES NOT prove that the full bihomogeneous parameter-source
multiplicity bound is vacuous at the same threshold. Such a bound can
also retain the scalar source dimension and the particular evaluation
tensor. The theorem only identifies what is lost when replacing the
actual parse incidence map by arbitrary dependence on the port forms.

## 5. Consequences for a scalable proof chain

The full exact model should retain three distinct levels:

1. Linear ports and their GL_N representation: fully controlled, but
   source-length alone saturates at 2m>=N.
2. Split-quadratic ideal generators: a universal MC restriction, with an
   explicit scalar two-slice ceiling of O(N^2).
3. Allowed joint multipliers/parse incidence across gates and copies:
   not eliminated by either preceding relaxation, and the remaining place
   a genuinely stronger general circuit restriction must live.

The immediate high-value question is therefore whether one can preserve
the common ideal multipliers and their shared-parameter dependencies in a
closed representation-level recursion, and prove a target-sensitive
restriction stronger than merely bounding S_(d-2,1,1).

### Full I-adic prefix hierarchy: independent audit and saturation

The root and centered-joint agents supplied a stronger hierarchy, which
is also correct. Let `I_s=(Q_1,...,Q_s)`. In the centered model
`I_s=(h_1,...,h_s)` as polynomial ideals: the relation between Q and h is
unitriangular with polynomial coefficients. Treat h_1,...,h_s as formal
atoms t_1,...,t_s of degree one. The remaining m-s products produce a
polynomial in x,t of total degree at most

    T_s=2^(m-s).

Each prefix atom has actual x-degree at most `2^s`. Thus a formal monomial
with a prefix atoms has actual x-degree at most

    T_s+a(2^s-1).

Set

    r_s=max(0,ceil((d-T_s)/(2^s-1))).

Only terms with a>=r_s can contribute to degree d. They lie in I_s^r_s;
this power is homogeneous because its split-quadratic generators are
homogeneous. Taking the degree-d component preserves ideal membership:

    p_[d] in I_s^r_s,   1<=s<=m.                        (15)

This argument retains arbitrary products of shared prefix atoms. There
is no probabilistic or typical-parameter qualification.

**Homogeneity caution.** An attempted refinement that assigns different
weights `2^i` to the individual h_i atoms needs an additional argument:
the resulting weighted monomial ideal in the generally nonhomogeneous
h_i is not automatically homogeneous. One cannot take a degree-d
component of membership in that ideal by the argument above. I_s^r is
homogeneous because I_s equals an ideal of homogeneous Q_i; that special
fact must not be discarded.

**Theorem 4 (simultaneous saturation of this ideal relaxation).** Put

    Q=dim Sym^2 V=N(N+1)/2,
    a_d=ceil(log_2 d).

If `m>=Q+a_d-1`, then the existence of split-quadratic prefixes satisfying
ALL memberships (15) places no restriction on a degree-d form.

**Proof.** Choose the first Q gates to compute all monomial quadratics
`x_i x_j`, i<=j, directly. These are valid split quadratics, with no need
to use prior gates. Then for every s>=Q,

    I_s=(x_1,...,x_N)^2,
    I_s^r=(x_1,...,x_N)^(2r),                            (16)

by retaining those generators; later generators may be set to zero.

For s<Q, the budget hypothesis gives `m-s>=a_d`, hence
`T_s>=2^a_d>=d` and r_s=0. For s>=Q, we have
`r_s<=floor(d/2)`. To see the latter for s>=2, use `2^s-1>=3`, T_s>=1,
and `d-1<=3 floor(d/2)`. For s=1, the global degree feasibility
`d<=2^m` implies `d-2^(m-1)<=floor(d/2)`. Thus (16) contains every
degree-d form. These choices satisfy all prefix requirements at once.
QED.

This theorem does NOT exhibit an m-gate circuit computing an arbitrary
target. It proves that replacing the actual common resolvent cofactors
by arbitrary ideal multipliers makes this particular relaxation
uninformative beyond a polynomial budget. All dependence on exact
recursion of those multipliers remains potentially significant.

Consequently even the full prefix-power hierarchy (15), considered only
as an existential ideal-membership condition, cannot on its own settle
VP versus VNP. This is a precise ceiling, not a general claim against
continuous variables or representation theory.

### Permanent-specific saturation at or below the Hessian budget

The target agent proposed, and I independently verified, a sharper
permanent-specific split-quadratic ideal. Write

    u_j=x_(1j), v_j=x_(2j),
    Q_0=sum_j u_j v_j,
    Q_jk=u_j v_k+u_k v_j, j<k.

Expansion along the first two rows gives

    per_n=sum_(j<k) Q_jk per_(remaining rows,columns).      (17)

For sign vectors epsilon, the split quadratics

    q_epsilon=(sum_j epsilon_j u_j)(sum_j epsilon_j v_j)
             =Q_0+sum_(j<k) epsilon_j epsilon_k Q_jk       (18)

span a space of dimension R=`1+binom(n,2)`. All monomial supports of the
Q's are disjoint, and constant/pair Walsh characters are independent.

An explicit basis needs only R, rather than 2^n, choices: fix epsilon_1=1
and flip a subset S of `{2,...,n}` of size zero, one, or two. Let q_S be
the resulting split quadratic. Then for i,j>1,

    Q_ij=(q_{i,j}-q_i-q_j+q_empty)/4,
    Q_1i=(q_empty-q_i)/2-sum_(j>1,j!=i) Q_ij.             (19)

Hence (17) belongs to the ideal of these R actual split quadratics. The
square feature-evaluation matrix has determinant of absolute value
`2^((n-1)^2)`: changing from signs to Boolean flip indicators makes it
the degree-at-most-two subset evaluation matrix, with diagonal scaling
2 on the n-1 linear terms and 4 on the `binom(n-1,2)` pair terms.

Let `a_n=ceil(log_2 n)` and choose

    m=R+a_n-1=binom(n,2)+ceil(log_2 n).                  (20)

Use those R quadratics as the first R gate-prefix generators. For s<R,
`T_s>=2^a_n>=n` so r_s=0. For s>=R, `2^s-1>=n-1`, hence r_s<=1. Since
per_n lies in I_R, every prefix-power constraint is satisfied at once.

This is a statement about the existential membership relaxation, NOT an
arithmetic circuit of cost (20) for permanent. The difference from the
known Hessian lower bound is

    m-ceil(n^2/2)=ceil(log_2 n)-ceil(n/2).                (21)

It is zero for n=2,...,6 and strictly negative for every n>=7. Thus the
entire prefix-power membership relaxation is already satisfied by the
permanent at or before the known Hessian lower-bound budget. Any eventual
improvement through this framework must use actual common cofactors,
resolvent identities, or equivalent joint routing compatibility.

**Combined-constraint caveat.** The below-Hessian comparison is for the
ideal-membership relaxation ALONE. Its chosen Walsh factors use only the
first two rows, so their particular port span has dimension 2n and cannot
contain all n^2 essential variables of permanent. If the port-span
requirement is retained in addition, append
`ceil((n^2-2n)/2)` split quadratics whose two factors span the missing
variables. Increase m by the same amount. Every nontrivial prefix still
contains I_R and has r_s<=1, while all earlier prefixes have r_s=0. Thus
the combined port-count plus prefix-membership relaxation still saturates
at O(n^2), but the claim that it saturates below the Hessian threshold
should not be made for this combined relaxation.

For VP!=VNP the quantifier remains: for every fixed c, exclude budget
m=n^c for infinitely many n. A finite classification, or a lower bound
m>=F(n) for a fixed polynomial F, does not meet it. The component model
is a safe upper-cover. Polynomial coefficient equations prove border
nonmembership, which is stronger than exact nonmembership. Arbitrary
norm differences or Gaussian spectral tails do not imply such an equation.

## 6. Exact checks

`audit_exact_checks.py` uses integer polynomial dictionaries, Fraction
elimination, and Bareiss determinants only.

* Ten random 4-multiplication DAGs with constants, affine combinations,
  reuse, and cancellations were expanded exactly; output degrees ranged
  from 7 to 16. Every nonlinear-ideal identity and every homogeneous
  component identity was checked coefficient by coefficient.
  Additionally every prefix quotient and every degree above its
  `2^(m-j)` ceiling was reconstructed with exact ideal multipliers.
* For binary `(d,k)=(3,1),(3,2),(4,2)`, the coefficient matrices of Gamma^k
  have exact ranks 4,10,15. Explicit nonzero square integer minors are
  9,-3779136,801543976648704. The mixed outer coefficient ranks are
  16,100,225, respectively, verifying the finite information-completeness
  mechanism used in Theorem 3.

These computations verify instances of fully stated proofs; they are not
used as evidence that an unproved asymptotic target separation holds.

## 7. Primary sources inspected

* Cornelius Brand, Petteri Kaski, Jiaheng Wang, *Partition Rank and Algebraic
  Circuit Lower Bounds*, arXiv:2607.02241v2, 5 Aug 2026. Definitions of
  multiplication sequences, Lemmas 3 and 6, Theorem 2.
  https://arxiv.org/pdf/2607.02241
  Search ref `turn232view0`; detailed lemma extraction `turn235view0`.
* Ran Raz, *Elusive Functions and Lower Bounds for Arithmetic Circuits*,
  Theory of Computing 6 (2010), 135–177. Universal maps and the distinction
  between their nonexplicit geometric obstruction and explicit targets.
  https://www.theoryofcomputing.org/articles/v006a007/v006a007.pdf
  Search ref `turn231view1`.

Searches for wider prior art on two-slice strength and nonhomogeneous
multiplication sequences were not exhaustive. Therefore no novelty claim
is made for Theorem 1, its improved constant, or the locality theorem.
