# Round 4 synthesis: exact objects, operator convention, and the remaining quantifier

This note supplies the common conventions used in the final report. Claims are
internal elementary derivations unless a source is explicitly named. It is not
a claim of a VP/VNP separation or of novelty.

## 1. The two degrees and the actual image

Let V be the space of N linear forms, W_d=Sym^d V the space of physical
degree-d polynomials, and A_D=Sym^D(W_d^*) the space of coefficient equations
of degree D. Write H_D=Sym^D W_d for its algebraic dual. Do not identify A_D
and H_D linearly using a Hermitian metric: the Riesz identification is
antilinear. The physical degree d and coefficient/copy degree D are separate.

For each legal homogeneous multiplication type tau of cost at most m, let
Psi_tau:Theta_tau -> W_d be the actual common-parameter map. Then

    Phi_D: A_D -> direct_sum_tau C[Theta_tau],
    Phi_D(F)=(F(Psi_tau))_tau.

Its kernel is the intersection of the type kernels. This is the degree-D
part of the ideal of the Zariski closure of the union of the actual images.
The union is finite: specify at most m gate degrees and operand splits, with
all connections encoded by free same-degree coefficient vectors. Each
individual kernel is prime, whereas the intersection is only asserted
radical. These are output equations, and therefore separate closures.

## 2. A positive moment operator without a dual-space ambiguity

Choose the natural U(N)-invariant Fischer metric on W_d and its induced
metric on H_D. On every vector-valued linear-operand parameter block choose
an isotropic complex Gaussian; scalar edge and output weights can have
independent complex Gaussians. These probability measures have full support
and all moments. They are invariant under U(N), not under all of GL_N(C).
Let w_tau>0 and define

    M_D = sum_tau w_tau integral
          |Psi_tau(theta)^tensorD><Psi_tau(theta)^tensorD| d gamma_tau.

For every v in H_D,

    <v,M_D v> = sum_tau w_tau integral
               |<v,Psi_tau(theta)^tensorD>|^2 d gamma_tau >= 0.

A polynomial in theta with zero Gaussian L2 norm is the zero polynomial:
if nonzero at one point it is nonzero on an open set, which has positive
Gaussian measure. Consequently

    ker M_D = span{Psi_tau(theta)^tensorD : tau,theta}^perp.

For a target p, put z_D(p)=p^tensorD. The following are equivalent:
(i) some F in ker Phi_D has F(p)!=0;
(ii) z_D(p) is not in the coherent-image span;
(iii) Pi_ker(M_D) z_D(p)!=0.
The equivalence is algebraic duality, with the Fischer Riesz convention used
only to represent a functional as a vector. Summing over D gives

    p outside closure(C_m^hom)
    iff there exists D>=1 with Pi_ker(M_D) z_D(p)!=0.

The measures may be changed to any positive full-support measures with the
necessary moments without changing the kernel. Gaussian normalization
changes nonzero eigenvalues, not the exact equation space.

Equivalently, work on A_D directly with Phi_D and its invariant finite
Fischer source space: Phi_D^dagger Phi_D is positive and has kernel
ker Phi_D. This is the convention behind E=Phi_D^dagger and Sigma=EE^dagger.
It acts on A_D, not on H_D, unless the antilinear Riesz translation is stated.

## 3. Symmetry versus actual multiplicity rank

Because every Psi_tau is U(N)-equivariant and the measures are invariant,
M_D commutes with U(N). Thus, under the polynomial Schur decomposition,

    H_D = direct_sum_{lambda partitions dD} S_lambda(V) tensor M_lambda,
    M_D = direct_sum_lambda I_{S_lambda(V)} tensor sigma_lambda.

Here dim M_lambda is a plethysm multiplicity; sigma_lambda is the ACTUAL
common-parameter moment matrix. Plethysm dimensions do not determine its
rank. A target is detected only if its component has nonzero projection onto
S_lambda(V) tensor ker sigma_lambda for some lambda. Mere occurrence of a
diagram or a target component does not imply detection.

Schur--Weyl makes the two permutation levels explicit:

    H_D = (V^tensor(dD))^(S_d wreath S_D),
    M_lambda = [lambda]^(S_d wreath S_D).

S_d^D symmetrizes each physical-degree block, and S_D permutes the D whole
blocks. The wreath product accounts for their interaction. This should not
be confused with the separate row/column subgroup S_n x S_n acting on the
n^2 variables of the permanent.

## 4. Row capacity of the universal circuit ideal

Suppose every degree-d form in r variables has HMC at most B(r,d). For
N>=r and m>=B(r,d), no degree-D equation of the all-type cost-m circuit
image has a nonzero isotypic part of length at most r, for ANY D.

Proof. Choose a highest-weight vector F of any proposed nonzero equation
submodule of type lambda with length(lambda)<=r. With the positive weight
convention on coefficient monomials (or the corresponding opposite Borel
on the dual), its weight is supported on the first r physical coordinates.
Each coefficient variable has nonnegative physical multidegree. Therefore
F uses only coefficients indexed by monomials in those r variables, and
its restriction to W_d(C^r) is a nonzero coefficient polynomial. But that
entire space is contained in the cost-m image, a contradiction. This is
also the standard Schur-functor restriction proof of the subspace-variety
ideal description; no claim of novelty is made.

One explicit capacity is

    B(r,d) <= ell(d) binom(r+d-1,d),

because pure dth powers span W_d, a basis of them can be fixed once, and
each can be computed by an addition chain of length ell(d). Output linear
combinations are free. For r=2, factorization over C improves this to
B(2,d)<=d-1. Thus m>=d-1 kills every two-row equation at every D.

Quantifier caution: for any FIXED r, B(r,d) is polynomial in d. This rules
out one bounded-row family handling ALL polynomial budget exponents. It
does not prove that row depth must grow with n for each fixed exponent c;
a different constant row depth depending on c is not ruled out.

## 5. The sufficient VP/VNP statement and its precise missing part

Over C, polynomial nonscalar complexity is polynomially equivalent to
ordinary arithmetic circuit size (at most two dense operand combinations
per product, each of length O(N+m)). Homogenization has overhead binom(d,2).
The permanent has N=n^2,d=n and is VNP-complete in characteristic zero.

Sufficient statement: for every integer c>=1, arbitrarily large n admit
D and F with F in I(closure(C_(n^c)^hom))_D and F(per_n)!=0.
Then HMC(per_n) is not polynomially bounded. If MC(per_n) were polynomial,
HMC(per_n)<=binom(n,2) MC(per_n) would be polynomial as well; contradiction.
Hence permanent is not in VP and VP!=VNP. A lower bound eventually holding
for all large n is stronger than this sufficient quantifier and is not
assumed. D need not be polynomially bounded for the logical implication.

The current round proves several exact restrictions and saturation
theorems, but does not construct this common F for arbitrary polynomial
budgets. In particular, an equation of one restricted power family need
not lie in the INTERSECTION over all circuit types. The one-extra-gate
binary saturation theorem gives an explicit failure of precisely this
implication.

Output equations are a stronger route than exact nonmembership: if a target
belongs to the relevant closure, no output polynomial can separate it,
although an exact-fiber inconsistency could still prove exact complexity.
Retain this alternative; do not assert border separation is necessary for
ordinary VP!=VNP.

## 6. An explicit continuous-variable intertwiner and the special-function ODE

This section is a classical bridge, proved here to fix normalizations; it is
not a new lower-bound theorem. It explains the natural special functions in
target4's Gaussian counterexample. Write Q for multiplication by q=sum x_i²,
Delta for the Laplacian, and Euler=sum x_i partial_i. Direct differentiation
gives

    [Delta,Q]=4 Euler+2N, [Euler,Q]=2Q, [Euler,Delta]=-2Delta.

Thus K+=Q/2, K-=Delta/2 and K0=(Euler+N/2)/2 obey
[K0,K+]=K+, [K0,K-]=-K-, [K-,K+]=2K0 (standard sl2 e=K+, f=-K-, h=2K0),
and they commute with the real orthogonal symmetry. Fischer decomposition is
the decomposition into harmonic lowest-weight ladders q^j H_l. This is the
O(N)/sl2 oscillator dual-pair picture, not GL_N invariance of q.

On finite polynomials define the invertible triangular Wick map

    W=exp(-Delta/2)=sum_{r>=0} (-Delta/2)^r/r!.

The sum terminates on each polynomial. The positive Ornstein--Uhlenbeck
operator L=-Delta+Euler satisfies the exact intertwining

    L W = W Euler.

Indeed Euler W=W(Euler+Delta), by the displayed commutator; Delta commutes
with W. Thus a homogeneous polynomial of degree a is sent to a Gaussian
Hermite-chaos eigenfunction of eigenvalue a. W is a linear identification,
not an algebra homomorphism. Transporting source ordinary multiplication
defines the Wick product (Wf) diamond (Wg)=W(fg). The TARGET ORDINARY product
instead obeys Wf * Wg = W(sum_alpha (partial^alpha f)(partial^alpha g)/alpha!).
In one variable He_i He_j=sum_{r<=min(i,j)} r! binom(i,r) binom(j,r)
He_{i+j-2r}; the multivariable formula is its coordinatewise product.
W also gives an isometry from the degree-a Fischer space to Gaussian chaos_a;
raw Gaussian evaluation in target4's catalecticant identity is a different
map and therefore has a nonconstant positive Gram spectrum.

Let h_l be harmonic homogeneous and t=q/2, alpha=l+N/2-1. Successive use of
Delta(q^j h_l)=4j(l+N/2+j-1)q^(j-1)h_l gives

    W(q^j h_l)=(-2)^j j! h_l L_j^alpha(q/2).

This equality can alternatively define the normalization of the generalized
Laguerre polynomial. With R(t)=L_j^alpha(t), direct differentiation gives

    L(h_l R(t))
      =h_l[-2t R''+(2t-2l-N)R'+l R].

The Laguerre equation tR''+(alpha+1-t)R'+jR=0 therefore gives eigenvalue
l+2j. This is a precise instance of generator intertwining, rather than a
similarity of names. These are standard differential equations tabulated
by NIST DLMF18.8; the O(N)/sl2 oscillator perspective is discussed by
Basile--Joung--Mkrtchyan--Mojaza, arXiv:2006.07102.

The sphere angular operator has eigenvalues l(l+N-2), in N=3 giving l(l+1).
This is the angular-momentum Casimir that also occurs in the hydrogen
problem. The hydrogen bound-state energies instead scale as -1/n_principal²;
one must not identify the angular eigenvalue with the full energy spectrum.

The relevance to VP/VNP is the paired lesson in target4: continuous Gaussian
analysis gives exact positive spectra and sharp ranks, but q^a has a small
reused arithmetic circuit. A separate, budget-sensitive joint-image theorem
is required to turn these analytic ranks into a general-circuit lower bound.

Exact normalization regressions: code/root_wick_bridge.py checks 144
rational cases of the Laguerre formula, sl2 commutator and OU intertwining.
