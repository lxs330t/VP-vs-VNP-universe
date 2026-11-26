# Exact modular parity interfaces for binary complementarity

Date: 2026-11-26. Status: proved constructions, exact implementation, and
independent finite verification. General deterministic polynomial-time binary
complementarity with an odd functional, and P versus NP, remain unresolved. Directed modular decomposition
is established prior work; the project lift here is an explicit target-aware
interface, its constructive composition, and the refined twin-span theorem.

## 1. Target and the missing information in a parity quotient

For a binary matrix A, write

\[
K(A)=\{x\in\mathbb F_2^n:x_i(Ax)_i=0\ \text{for every }i\},
\qquad S(A)=\operatorname{span}_{\mathbb F_2}K(A).
\tag{1}
\]

The decision target is whether e^T x=1 for some x in K(A), equivalently whether
e annihilates S(A). A basis of S(A) consisting of actual complementary points
therefore solves every target e: if e is nonzero on the span, it is nonzero on
at least one member of that actual basis. A generic reduced linear combination
of complementary points need not itself be complementary.

The prior seven-cycle blowup has a short group-parity description. However,
nonuniform e inside a group does not descend to a single functional of its
parity. For example, on two coordinates with A=0 and e=(0,1), the vectors
(0,0) and (1,1) have the same group parity but different target values. This
is the first information that an exact quotient must retain.

## 2. An eight-entry interface for an arbitrary directed module

A nonempty vertex set M is a directed module if, for every j outside M,
both A_ij and A_ji are independent of i in M. Diagonal entries are unrestricted.
This is the standard module definition applied to the off-diagonal directed
graph of A. Consequently, all external coordinates influence every coordinate
of M by the same bit h. Inside M the equations become

\[
x_i\bigl((A[M]x)_i+h\bigr)=0.
\tag{2}
\]

Because x_i^2=x_i over F2, these equations define K(A[M]+hI).
For a prescribed target vector e, define the exact integer table

\[
T_M(h,p,t)
=\#\{x\in K(A[M]+hI):\mathbf1_M^Tx=p,\ e_M^Tx=t\},
\quad h,p,t\in\mathbb F_2.
\tag{3}
\]

Thus every module has eight boundary entries, even when its internal matrix is
large, nonsymmetric, or has arbitrary diagonal. Each nonzero entry also stores
one actual vector realizing it. Constructing these entries is charged below;
their constant number is not by itself an efficient algorithm.

### Composition theorem

Suppose M is partitioned into module children M_1,...,M_k. For a != b, let
C_ab be the common entry A_ij for i in M_a and j in M_b, and put C_aa=0.
Fix the incoming field h and child parities z=(z_1,...,z_k). The child fields are

\[
h_a=h+\sum_{b\ne a}C_{ab}z_b.
\tag{4}
\]

Then

\[
\boxed{
T_M(h,p,t)
=\sum_{\substack{z\in\mathbb F_2^k\\\sum_a z_a=p}}
\ \sum_{\substack{t_1,\ldots,t_k\in\mathbb F_2\\\sum_a t_a=t}}
\prod_{a=1}^k T_{M_a}(h_a,z_a,t_a).
}
\tag{5}
\]

**Proof.** An assignment on M has a unique tuple of child assignments and
parities z. Module uniformity makes the external contribution to child a
exactly (4). Conditional on z, the children have no remaining constraints
linking their internal assignments. Their counts multiply; the total support
parity and target parity are sums of the child values. Conversely, every tuple
counted in the right side satisfies all original equations. These maps are
inverse, so there is neither overcounting nor a lost multiplicity. A nonzero
term gives an actual witness by concatenating its stored child witnesses. □

For each fixed z, the inner sum is a two-state parity convolution, costing
O(k) arithmetic operations, not 2^k additional target cases. At a leaf i,
x_i=0 always contributes (p,t)=(0,0), and x_i=1 contributes
(p,t)=(1,e_i) exactly when h=A_ii.

### Cost and exact readout

Let w be the largest number of children at an internal node of a supplied
module substitution tree. The bottom-up computation uses

\[
O\!\left(\sum_{M\text{ internal}} |\mathrm{children}(M)|
                  2^{|\mathrm{children}(M)|}\right)
=O(n2^w)
\tag{6}
\]

integer additions and multiplications. Each count is at most 2^n, hence has
O(n) bits. All discovery, bit operations and stored witnesses contribute a
polynomial factor. The total bit complexity is therefore 2^w poly(n).
At the root V, the desired exact count is

\[
N_e(A)=T_V(0,0,1)+T_V(0,1,1).
\tag{7}
\]

The implementation returns a stored original-coordinate witness if this is
positive. It also computes #K(A) by summing the four h=0 entries. The method
preserves full counts of the given matrix problem, unlike preprocessing steps
that merely preserve existence. It does not assert that an earlier SAT-to-core
normalization preserves counting multiplicities.

This is a closed interface: arbitrary diagonal entries, both field values,
nonuniform target coordinates, counts and source witnesses survive each merge.
The exponential resource is the quotient arity w, which remains explicit.

## 3. Polynomial discovery without a hidden partition oracle

The reference code implements an elementary splitter-closure decomposition,
rather than claiming to implement the sharper classical linear-time algorithm.

For two distinct current vertices u,v, initialize M={u,v}. If a vertex j
outside M has either incoming entries A_ji or outgoing entries A_ij that are
not constant as i ranges over M, add j to M. Repeat until no such splitter
exists. The resulting set is the smallest directed module containing u,v.

Indeed, every module containing the current M must contain any splitter j;
otherwise its defining uniformity condition fails. Induction proves that the
closure is contained in every module containing the initial pair. At termination
the set itself is a module, proving minimality.

Compute such closures for all pairs. If any closure is proper and nontrivial,
collapse one such module to a representative vertex, saving its internal
quotient and its children. Repeat on the quotient. A two-vertex module can be
recognized directly and used immediately, which speeds up repeated blowups.
If no pair has a proper closure, no nontrivial proper module exists: any such
module would contain a pair whose closure is proper. Finish by making the
remaining quotient the root.

Each merge reduces the vertex count, and all splitters and closures are found
by polynomially many matrix-entry tests. A loose polynomial bound, such as
O(n^6) elementary bit operations for the straightforward implementation,
suffices here; we do not claim its implementation is linear-time. Every saved
tree is additionally checkable by reconstructing the entire input matrix.

The reported w is the width of this actually discovered tree. No claim that
the greedy procedure minimizes width is needed for (6). Supplying a different
verified substitution tree with smaller width improves the same exact solver.
If a width cap is exceeded, the program returns UNKNOWN.

## 4. A sharper span theorem for genuine uniform twins

The eight-entry table works for arbitrary modules. A more precise linear span
formula is available for a uniform twin partition.

Let the disjoint nonempty cells be V_1,...,V_q and let P be their indicator
matrix, P_ia=1 iff i is in V_a. Suppose

\[
A=D+PCP^T,
\qquad D_{ii}=d_a\quad(i\in V_a).
\tag{8}
\]

The quotient is

\[
B=C+\operatorname{diag}(d_1,\ldots,d_q).
\tag{9}
\]

Choosing one representative in each cell makes B precisely the corresponding
principal submatrix of A. Let L place a quotient vector on those representatives,
and let E_a be the subspace of vectors supported on V_a with even parity.
For x with z=P^T x, the local equation at i in V_a is

\[
x_i\bigl(d_a+(Cz)_a\bigr)=0.
\tag{10}
\]

If z_a=1, some x_i in the cell is one; hence (Cz)_a=d_a and
z_a(Bz)_a=0. Conversely, for every z in K(B), the canonical lift Lz satisfies
(10). Thus P^T maps K(A) onto K(B), with an explicit linear section.

Call a cell active if

\[
a\in\mathcal A
\quad\Longleftrightarrow\quad
d_a=0\quad\text{or}\quad
C_a\notin S(B)^\perp.
\tag{11}
\]

### Twin-span theorem

\[
\boxed{
S(A)=L S(B)\ \oplus\!
\bigoplus_{a\in\mathcal A}E_a,
\qquad
\dim S(A)=\dim S(B)+\sum_{a\in\mathcal A}(|V_a|-1).
}
\tag{12}
\]

**Upper inclusion.** For x in K(A), z=P^T x lies in K(B), and x+Lz has even
parity in every cell. If d_a=1 and the cell is inactive, (Cz)_a=0 for every
quotient solution. Equation (10) forces the entire cell of x to be zero.
It also forces z_a=0. Thus only the active E_a can occur in x+Lz.

**Lower inclusion and actual generators.** Canonical lifts of quotient
solutions belong to K(A). If d_a=0, every two-point vector within V_a belongs
to K(A), since its group parity is zero and its D action is zero. These vectors
generate E_a. If d_a=1 and the cell is active, some actual quotient basis vector
z has (Cz)_a=1: a linear functional nonzero on the span must be nonzero on a
member of its spanning list. Both Lz and Lz+u_i+u_j are actual solutions of A
for every two-point vector u_i+u_j within the cell. Their difference generates
E_a. Store those actual solutions, then select an independent sublist by
Gaussian elimination; do not replace them by arbitrary reduced combinations.

Finally, P^T L is the identity while P^T E_a=0. The sum is therefore direct,
proving the dimension formula. □

This gives a polynomial span-and-witness lift from any complete actual-solution
basis of S(B). The standalone `twin_span` routine establishes the quotient
basis by exhaustive enumeration of 2^q points, with a charged cap. The lift
itself does not enumerate any of the larger cells.

### Discovery of the exact twin partition

Two distinct vertices i,j are equivalent when:

1. A_ii=A_jj and A_ij=A_ji;
2. A_ik=A_jk and A_ki=A_kj for every k outside {i,j}.

The relation is transitive. If i is equivalent to j and j to k, external
equalities give A_ij=A_ik=A_jk=A_ji=A_ki=A_kj; all other row/column entries
and the diagonal agree as required. Hence equivalence classes are discoverable
by pair tests and union-find. Each class has a common internal off-diagonal
entry c_a and common diagonal delta_a. Set C_aa=c_a and d_a=delta_a+c_a;
for a singleton choose C_aa=0. Cross-class entries are constant by the row and
column tests, proving (8). The code verifies (8) entry by entry.

An arbitrary directed two-point module need not satisfy these stronger twin
conditions. Such modules are still supported by the general eight-entry DP.

### Two failed shortcuts

- Nonuniform e cannot simply be replaced by its value on a representative:
  A=0 on two twins, e=(0,1), has a YES witness that this replacement loses.
- Even-parity directions cannot be added for every twin cell: for A=I_2,
  K(A)={0}. Its single d=1 twin cell is inactive, and its even vector (1,1)
  is not a solution or a member of the solution span.

## 5. Complete arbitrary-target solution for the cyclic blowup family

Let C be the seven-by-seven matrix with C_i,i+1=C_i,i+2=1, cyclically modulo
seven. Replace its seven vertices by cells of arbitrary positive sizes
m_0,...,m_6, set N=sum_a m_a, and let

\[
A=I_N+PCP^T.
\tag{13}
\]

The quotient is B=I_7+C. This includes the previous equal-cell family
I_(7m)+C tensor J_m, but now handles arbitrary target coefficients and unequal
cell sizes. The base cyclic obstruction is established prior work in
Aaronson--Groenland--Johnston; its independent proof was recorded in Round 9.

### Base solution space and activation

The nonzero vectors in K(B) are exactly the seven cyclic rotations of
z=(1,1,0,1,0,1,0). They have no cyclic 00 or 111 substring, hence have
three zeros and four ones. Every rotation satisfies the local equations.
For this representative Cz=(1,1,1,1,1,1,0); its rotations therefore have
exactly one zero external field.

These seven rotations span the six-dimensional even-parity subspace. One
algebraic check identifies z with

\[
f(u)=1+u+u^3+u^5=(u+1)(u^4+u^3+1).
\]

Since

\[
u^7+1=(u+1)(u^3+u+1)(u^3+u^2+1)
\]

and u^4+u^3+1 has respective nonzero remainders u^2 and u+1 modulo the two
irreducible cubic factors, gcd(f,u^7+1)=u+1. The span of its cyclic shifts
therefore has dimension 7-1=6. Equivalently, this is directly certified by
the rank-six matrix of six rotations.

Each row C_a has weight two, so it is neither zero nor the all-ones vector.
It does not annihilate the even-parity quotient span. All cells are active
in (11), and (12) gives

\[
\boxed{S(A)=\ker\mathbf1_N^T.}
\tag{14}
\]

Consequently the complete arbitrary-target classification is

\[
\boxed{
\exists x\in K(A):e^Tx=1
\quad\Longleftrightarrow\quad
e\notin\{0,\mathbf1_N\}.
}
\tag{15}
\]

Every YES instance has a constructive witness from the lifted actual basis.
For a mixed target cell, pick a quotient solution activating that cell and
toggle a pair of coordinates with different e values if needed. For a target
constant on each cell but nonconstant globally, one of the seven base rotations
already has odd target parity. All constructions are polynomial in N.

### Exact full counts and target counts

The zero quotient vector has only the zero lift. For a nonzero quotient vector,
let a be its unique zero-field cell. That cell is forced to zero; the six
remaining cells each have one prescribed parity and otherwise arbitrary bits.
The fiber size is 2^(N-m_a-6). Therefore

\[
\boxed{\#K(A)=1+\sum_{a=0}^{6}2^{N-m_a-6}.}
\tag{16}
\]

For equal sizes m this is 1+7*2^(6(m-1)); it gives 449 at m=2, matching the
earlier exact check. The sizes are recovered by the twin discovery routine;
the modular solver also works after arbitrary vertex permutations without
being supplied the group labels.

There is an equally explicit arbitrary-target count. Let z^(a) be the unique
base vector whose zero-field cell is a. If e is nonconstant on any active
cell b != a, exactly half of that fiber has e^T x=1, contributing
2^(N-m_a-7). This exponent is nonnegative because such a mixed cell has at
least two coordinates. Otherwise e is constant c_b on each b != a, and the
whole fiber contributes precisely when sum_{b!=a} c_b z_b^(a)=1. Summing
these seven contributions gives N_e(A), with O(N)-bit integer arithmetic.

The strong component grows with N and remains nonsymmetric. Nonetheless it
has a discovered width-seven module interface, a complete target classification,
and exact polynomial counting. Its growing SCC size or high-order joint
constraints therefore do not constitute intrinsic decision hardness.

## 6. A growing prime family: the seven-cycle obstruction is exceptional

The modular parameter is itself not an intrinsic difficulty measure. This can
be demonstrated within the same seed family, without adding twin blowups.
Let P_n shift a cyclic n-vector forward and define

\[
A_n=I_n+P_n+P_n^2,\qquad n\ge3.
\tag{17}
\]

### 6.1 Direct classification of the solution span

The local equation is x_i(x_i+x_{i+1}+x_{i+2})=0. A nonzero cyclic solution
has no 00 substring: otherwise the equation at a preceding one would fail,
so zeros propagate backwards around the whole cycle. It also has no 111.
Conversely, these two forbidden substrings make the next two bits differ
after any selected bit, which is exactly the local equation. Thus nonzero
solutions are cyclic concatenations of the tiles 10 and 110.

Compare two cyclic tiled words beginning with

\[
110\,10\,R\quad\text{and}\quad10\,110\,R.
\tag{18}
\]

They differ in exactly two adjacent coordinates. A tiled remainder R of
length n-5 exists precisely for n=5 or n>=7. Rotating (18) produces every
adjacent two-point difference. These differences span the full even-parity
subspace, so

\[
\ker\mathbf1^T\subseteq S(A_n),\qquad n=5\text{ or }n\ge7.
\tag{19}
\]

A tiling with a tiles 10 and b tiles 110 has length 2a+3b and weight a+2b.
It has odd weight exactly when a is odd. For every n>=8 choose

\[
b=\begin{cases}
2,&n\equiv0\pmod4,\\
1,&n\equiv1\pmod4,\\
0,&n\equiv2\pmod4,\\
3,&n\equiv3\pmod4,
\end{cases}
\qquad a=(n-3b)/2.
\tag{20}
\]

In every case a is a positive odd integer. This also works at n=5. Combining
an odd solution with (19) proves

\[
\boxed{S(A_n)=\mathbb F_2^n\quad(n=5\text{ or }n\ge8).}
\tag{21}
\]

At n=7 every nonzero tiled word has a=2,b=1 and even weight, recovering
S(A_7)=ker(1^T). The remaining n=3,4,6 are constant-size exceptions; their
solution-span dimensions are respectively 2,2,4 and are explicitly checked.

The proof produces a witness in polynomial time. If e is nonconstant, choose
adjacent positions with different e coefficients and rotate (18) so its two
changed coordinates occupy those positions. The two actual solutions have
different target values, so one is an odd-e witness. If e is all ones and
n>=8 (or n=5), use (20). The zero target is always NO. Thus the general-target
problem is completely solved for this growing family, including arbitrary
nonuniform e.

### 6.2 These directed matrices are modular-prime

For n>=4, suppose M is a proper module with at least two vertices. There is
a cyclic boundary i in M with i+1 outside M. Vertex i+1 receives an edge
from i, so module uniformity forces every member of M to be an incoming
neighbor of i+1. Its only incoming neighbors are i and i-1. Hence
M={i-1,i}. But the outside vertex i+2 receives an edge from i and none from
i-1 (the latter displacement is three, not one or two). This contradicts
uniformity. No proper nontrivial module exists.

The module solver therefore has a root of arity n on these inputs, yet (21)
gives a direct polynomial decision and witness algorithm. Primeness and large
module width do not establish intrinsic hardness. This is a growing control,
not merely a single constant-size exception.

### 6.3 Exact arbitrary-target counts from a three-state transfer matrix

For completeness, let the three states describe a zero, a first consecutive
one, and a second consecutive one. Allowed transitions have integer adjacency
matrix

\[
T=\begin{pmatrix}0&1&0\\1&0&1\\1&0&0\end{pmatrix},
\qquad D_i=\operatorname{diag}(1,(-1)^{e_i},(-1)^{e_i}).
\tag{22}
\]

Every nonzero complementary cyclic word has a unique state labeling. Therefore

\[
\#K(A_n)=1+\operatorname{tr}(T^n),
\qquad
\sum_{x\in K(A_n)}(-1)^{e^Tx}
=1+\operatorname{tr}(D_0T D_1T\cdots D_{n-1}T),
\tag{23}
\]

and the exact target count is

\[
\boxed{
N_e(A_n)=\frac{\operatorname{tr}(T^n)
-\operatorname{tr}(D_0T D_1T\cdots D_{n-1}T)}2.
\tag{24}
\]

The additive one in both expressions is the zero solution. The matrix has
characteristic polynomial lambda^3-lambda-1, so p_n=tr(T^n) satisfies
p_n=p_(n-2)+p_(n-3), with p_0=3,p_1=0,p_2=2. Formula (24) costs O(n)
constant-size integer matrix multiplications; all integers have O(n) bits.
This is an ordinary exact transfer-matrix method, not a new general counting
principle. Its value here is to keep the target-specific global correlation
in a fixed three-state representation while retaining actual witness recovery.

## 7. Verification and the remaining general gap

Files:

- `structure_quotients.py`: splitter-closure discovery, exact eight-entry DP,
  source witnesses, twin-span lift, and cyclic count formulas.
- `verify_structure_quotients.py`: an independent coordinate-wise enumerator
  and exact controls.
- `structure_quotients_results.json`: actual run record.

The verification run passed 687 matrix cases, 7,713 matrix-target table checks,
2,432 pair-closure comparisons, and 687 full twin-span comparisons. It includes
all binary matrices through dimension three, arbitrary nonsymmetric matrices
of larger small dimensions, nested modules, unequal cyclic blowups, 20 random
vertex relabelings, and a 161-variable unequal blowup with exact full and
nonuniform-target counts. Width-cap refusal was separately checked as UNKNOWN.
The cyclic-band extension is additionally tested for all targets through
length ten and seeded targets through length eighteen, against exhaustive
original solutions, as well as a length-1001 exact transfer/witness control.

For a prime directed matrix the discovered root can still have n children.
Thus (6) can remain exponential, and this algorithm does not decide every
isolated nonsymmetric component in polynomial time. The seven-cycle base
itself is prime for this module decomposition. Section 6 supplies a separate
direct solution for its entire growing cycle family; growing prime matrices
beyond that family remain unresolved. The remaining target is a broader method
for prime quotients, or another exact interface whose construction and readout
are provably cheap. No bridge from bounded module width to arbitrary SAT is
claimed.

## 8. Primary antecedents and scope

1. Ross M. McConnell and Fabien de Montgolfier, *Linear-time modular
   decomposition of directed graphs*, Discrete Applied Mathematics 145 (2005),
   198--209. DOI: https://doi.org/10.1016/j.dam.2004.02.017 .
   Author PDF retrieved and read:
   https://www.cs.colostate.edu/~rmm/digraphDecomp.pdf .
   This supplies the established directed module/quotient framework and a
   sharper general discovery algorithm. Our code uses the elementary slower
   splitter construction proved above; the linear-time implementation is not
   imported or claimed.
2. Raphael Steiner and Sebastian Wiederrecht, *Parametrised Algorithms for
   Directed Modular Width*, arXiv:1905.13203 (2019),
   https://arxiv.org/abs/1905.13203 . The abstract was read to check that using
   modular width for directed algorithmic problems is established methodology.
   No theorem from that paper is needed for the recurrence or its proof.
3. James Aaronson, Carla Groenland and Tom Johnston, *Cyclically covering
   subspaces in F_2^n*, primary PDF:
   https://tomjohnston.co.uk/papers/cyclically-covering-subspaces.pdf .
   The seven-cycle seed and its prior provenance are recorded in the Round 9
   source audit. This round's refined contribution is the arbitrary-target
   span and count lift, with discoverable unequal-cell and nested interfaces.

The recurrence is a specific constructive use of established decomposition
ideas. Global novelty of the assembled result is not asserted. None of these
claims is a proof-assistant certificate or a resolution of P versus NP.
