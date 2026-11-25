# First equation degree equals minimum output-copy interaction order

## Definitions

Work over C. Let W be a finite-dimensional complex Hilbert space, H_D=Sym^D(W) embedded in W^tensor D, and P_D the orthogonal symmetrizer. Let X be a complex algebraic cone in W. Define

\[
a(X)=\min\{r\ge1:I_r(X)\ne0\},
\]

with a(X)=infinity if I(X)=0. Here I_r(X) consists of holomorphic homogeneous coefficient polynomials of degree r that vanish at every point of X.

For 0<=r<=D, define the compressed r-copy-local operator space by

\[
\mathfrak L_{r,D}=\left\{P_D\left[\sum_{I\subseteq[D],\ |I|\le r}T_I\otimes I_{I^c}\right]P_D\big|_{H_D}\right\}.
\]

The local matrix T_I is completely arbitrary on W^tensor|I|. Locality is measured in the D complete output copies W, not in input variables, individual bosons, or multiplication gates. The definition allows arbitrary sums and arbitrary local matrix complexity. In particular it is stronger than restricting to a chosen oscillator-word basis.

A right annihilator of X at copy number D is an operator B on H_D with

\[
Bq^{\otimes D}=0\quad\text{for every }q\in X.
\]

## Theorem

1. If D<a(X), there is no nonzero right annihilator, of any interaction order.
2. If a(X)<infinity and D>=a(X), the minimum interaction order among all nonzero right annihilators is exactly a(X).
3. If a(X)=infinity, there is no nonzero right annihilator for any finite D.

The statement includes non-Hermitian operators in its lower bound. Its attaining upper construction is positive semidefinite.

## Lower-bound proof

For u in W^* and q in W, define the coherent kernel

\[
K_B(u,q)=u^{\otimes D}(Bq^{\otimes D}).
\]

If B is r-copy-local, each k-copy-supported term contributes

\[
u(q)^{D-k}\,u^{\otimes k}(T_Iq^{\otimes k}).
\]

Therefore

\[
\boxed{K_B(u,q)=u(q)^{D-r}\,b_B(u,q),}
\]

where b_B is bihomogeneous of degree r in u and r in q. Terms supported on fewer than r copies are incorporated by an extra factor u(q)^(r-k).

Assume r<a(X), and B is a right annihilator. Fix a generic covector u which is not identically zero on any nonzero irreducible component of X. Such covectors form a nonempty Zariski open set: an algebraic set has only finitely many irreducible components. On each component, the locus u(q)!=0 is dense. Since K_B(u,q)=0 on X, division by u(q)^(D-r) on this dense locus and polynomial continuity imply

\[
b_B(u,\cdot)\in I_r(X)=0.
\]

The isolated component {0}, if present, causes no problem because b_B has positive q-degree. Polynomiality in u extends b_B=0 from generic u to all u. Hence K_B=0. Coherent powers span H_D and its dual, so B=0.

For D<a(X), there is an even simpler argument: the annihilator of span{q^D:q in X} is I_D(X)=0. Thus that span is all of H_D and any right annihilator vanishes. This also establishes the a=infinity case.

## Attaining positive upper construction

Let a=a(X), choose a nonzero Phi in I_a(X), and choose its Riesz vector v in H_a so that Phi(q)=<v,q^a>. For any D>=a define

\[
\boxed{
A_{\Phi,D}=\binom Da^{-1}P_D
\left[\sum_{I\subseteq[D],\ |I|=a}
(|v\rangle\langle v|)_I\otimes I_{I^c}\right]P_D\big|_{H_D}.
}
\]

This is positive semidefinite and a-copy-local. Every summand annihilates q^D for q in X. For arbitrary q in W,

\[
\boxed{
\langle q^D,A_{\Phi,D}q^D\rangle
=\|q\|^{2(D-a)}|\Phi(q)|^2.
}
\]

Since Phi is nonzero, A is nonzero. This gives the matching upper bound. On H_D all compressed placements are identical, so one fixed placement followed by compression would give the same operator; the averaged formula displays permutation symmetry explicitly.

## Circuit-cost corollary

Let d>=2, W=Sym^d(C^N), and let X_m be the Zariski closure of the degree-d outputs or degree-d components of circuits using at most m multiplication gates with arbitrary free affine operations. Let ell(d) be the addition-chain length of d. A sum of r dth powers lies in X_m whenever r ell(d)<=m.

There is no degree-r equation on that Waring-r family. Indeed the coefficient of t_1...t_r in

\[
\Phi\left(\sum_{j=1}^r t_j\ell_j^d\right)
\]

is r! times the polarized form at ell_1^d,...,ell_r^d. Since pure dth powers span W, all degree-r equations vanish identically. Consequently

\[
\boxed{
a(X_m)\ge\left\lfloor\frac{m}{\ell(d)}\right\rfloor+1.
}
\]

Thus, irrespective of the available copy count D,

\[
m\ge r\ell(d),\qquad B\in\mathfrak L_{r,D},\qquad
Bq^D=0\ (q\in X_m)
\quad\Longrightarrow\quad B=0.
\]

If D<=floor(m/ell(d)), there is no nonzero annihilator of any kind. If a nonzero annihilator exists at larger D, its interaction order must be at least floor(m/ell(d))+1.

## Oscillator-word implication and the projector distinction

In the colored Bargmann realization, F_ab=sum_i z_ia partial_z_ib transfers one unit from b to a. For a word of length L that preserves every color occupation, its transfer multigraph is balanced. Every used color has at least one incoming and one outgoing edge, so the number of used colors is at most L. Therefore a sum of balanced words of length at most L, compressed to the fixed-degree symmetric-copy space, is L-copy-local. A nonzero such annihilator requires L ell(d)>m.

An arbitrary word without balance can touch 2L colors; a projection onto equal occupations eliminates nonbalanced output components but must be treated explicitly. A global isotypic projector P_lambda can have unbounded copy interaction order. The theorem does not permit treating P_lambda times a short word as still short-local.

## Exact calibrations

For ternary product cubics, X=Chow_3(C^3), the operator computations in this round prove no equations at degree3, hence none at lower degrees, and a35-dimensional degree4 equation space. Thus a(X)=4. The projector from B(p)=p wedge det Hess(p) is a genuinely four-copy operator; lifting it to arbitrarily many copies does not reduce this minimum order.

For binary-quartic quadratic squares, the direct pair-commutant computation in operator_locality_quartic.py independently proves that P_(9,3) is not two-copy-local on Sym^3(Sym^4 C^2). Its three-copy formula is therefore genuinely global at that copy number.

## Scope

This theorem classifies the interaction order needed to represent an exact annihilator. It is not a computational complexity lower bound for describing or evaluating that operator. A short global spectral formula may have large copy interaction order. It also supplies no proof that permanent has a nonzero component in any of the circuit annihilator spaces.
