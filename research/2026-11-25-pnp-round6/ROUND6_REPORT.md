# Round 6: certified quadratic compression, nonlinear fiber rectification, and its limits

Date: 2026-11-25. Project: VP-vs-VNP-universe, continuing the Boolean decision line.

**Status.** This round proves and implements exact reductions for Boolean quadratic systems, audits the cost of discovering their certificates, and records representation tradeoffs. It does not resolve P versus NP or unrestricted VP versus VNP. Several central ingredients are established mathematics; project-specific formulations and combinations are identified below without a claim of global priority. The analytic arguments, independent reviews, and finite computational checks have different evidentiary roles. No Lean formalization was performed.

## 1. The precise question carried forward

The previous rounds moved from nonnegative coefficient extraction to partition functions, then to existential decision and exact Boolean elimination. Round 5 gave a quadratic derivative-fiber rule: for a chosen direction, branch on its joint affine derivative, then eliminate one bit without increasing degree. Its running time depends on the accumulated branching ranks. A general small-rank bound was not proved, and easy systems already defeat several proposed universal rank measures.

The question in this round is more concrete: **which collections of branches can be merged by an explicitly constructible transformation, with a checkable correctness argument and a polynomial-time witness lift?** We study four different operations:

1. Eliminate a bit on the original visible coordinates, paying in polynomial degree.
2. Identify translation periods of the actual solution set, paying for the affine-support information needed to discover them.
3. Change coordinates by a reversible quadratic shear and eliminate a whole block, paying neither exponential branching nor increased residual degree when a common-radical condition holds.
4. Pass to a nonlinear orbit label with an explicit section, discarding multiplicities when only existence is required.

The third operation supplies a positive algorithmic lift beyond global translations. The fourth explicitly separates the information needed for decision from that needed for counting. Fourier evaluation of the residual system supplies an executable exact fallback. None of these reductions is assumed to compress every SAT instance efficiently.

### Conventions and input model

All algebra in Sections 2–8 is over the Boolean function ring

\[
\mathcal B_n=\mathbb F_2[x_1,\ldots,x_n]/(x_i^2+x_i:i\in[n]).
\]

Degree means the degree of the unique multilinear representative. A quadratic system is an explicitly supplied list of degree-at-most-two polynomials; its dense coefficient representation has polynomial size in the number of variables and equations. Linear algebra is over \(\mathbb F_2\). Boolean circuits admit polynomial-size quadratic gate encodings, but their internal gate variables remain part of the input unless explicitly eliminated.

An equivalence of zero sets need not preserve the finite-temperature Hamiltonian \(H(x)=\sum_i q_i(x)\), where each bit value is interpreted as a nonnegative integer. Equation mixing, in particular, can change this energy. The reductions here preserve the specified existential relation or the unweighted zero-energy count; they are not automatically identities for every thermal observable.

## 2. Exact projection: branches can be merged by allowing degree growth

Write

\[
q_i(z,t)=a_i(z)t+b_i(z),\qquad i=1,\ldots,m.
\]

Then the projected relation is exactly

\[
\exists t\ \bigwedge_i[q_i(z,t)=0]
\quad\Longleftrightarrow\quad
\begin{cases}
b_i(1+a_i)=0&\text{for all }i,\\
a_i b_j+a_j b_i=0&\text{for all }i<j.
\end{cases}
\tag{2.1}
\]

To prove the forward direction, substitute \(b_i=t a_i\). Conversely, if all \(a_i(z)\) vanish, the first family forces all \(b_i(z)\) to vanish. Otherwise choose \(j\) with \(a_j(z)=1\); the second family gives \(b_i=a_i b_j\), so \(t=b_j\) is a witness. This includes degenerate and inconsistent rows.

The forward implications have explicit ideal identities:

\[
b_i(1+a_i)=(1+a_i)q_i,\qquad
a_i b_j+a_j b_i=a_iq_j+a_jq_i.
\tag{2.2}
\]

This is established Boolean elimination theory: Greve, Raddum, Fløystad and Ytrehus, *Eliminating Variables in Boolean Equation Systems*, Theorem 7 of the 2017 ePrint version. Our use is a self-contained witness-recovering formulation, not a new elimination theorem. See [the detailed projection note](PROJECTION_TRADEOFF.md).

If the input degree is at most \(D\), the output degree is at most \(2D-1\), and at most \(m(m+1)/2\) equations are generated before simplification. In particular, quadratic input produces cubic output. Repetition can increase both degree and equation count; the one-step polynomial construction does not imply a polynomial total algorithm.

The degree increase is unavoidable in this representation. The two equations

\[
t+x_1x_2=0,\qquad tx_3=0
\]

project to \(x_1x_2x_3=0\). Every equation in an exact conjunction on the three original variables must vanish on seven points. Any nonzero such Boolean function is the indicator of the excluded point \(111\), which has degree three. No number of quadratic equations on just these three variables can define that projection.

### A combined resource bound

Let \(R_k=\mathbb F_2^k\setminus\{\mathbf1\}\). Suppose it is a union of \(r\) branches, where branch \(j\) is an existential conjunction of degree-at-most-\(d_j\) equations with \(s_j\) hidden bits, \(d_j\ge1\). Then

\[
\boxed{\quad k\le\sum_{j=1}^r\left[1+(d_j-1)2^{s_j}\right].\quad}
\tag{2.3}
\]

Indeed, iterate (2.1) within branch \(j\). Its degree is at most \(D_j=1+(d_j-1)2^{s_j}\). Because the branch excludes \(\mathbf1\), one resulting equation \(g_j\) is one there. Every allowed point belongs to some branch and makes that branch's \(g_j\) zero. Therefore \(\prod_jg_j\) is exactly the singleton indicator \(\prod_i x_i\), whose degree is \(k\). This proves (2.3).

The bound permits different branch equations and different affine coordinates: pull each branch back to the same visible space. It is sharp with no hidden variables, and the one-hidden-bit degree bound is sharp. Optimality with two or more hidden bits is not established. The product method has an explicit antecedent in Boros–Crama–Rodríguez-Heck's quadratization lower bounds. Our Boolean conjunction model differs from their real minimization model.

The predicate \(R_k\) is easy. Thus (2.3) is a representation theorem, including an example on which a rigid representation wastes resources. It cannot be used as a general decision lower bound. Factored circuits, retained gates, and nonlinear transformations require their own resource accounting.

## 3. Exact translation symmetry from the affine support

Let

\[
S=\{x:q_i(x)=0\text{ for all }i\}\ne\varnothing,
\qquad A=\operatorname{aff}(S)=a+V.
\]

The offset \(a\) may be any point of \(A\); it need not itself satisfy the equations. Define the polar forms

\[
B_i(u,v)=q_i(u+v)+q_i(u)+q_i(v)+q_i(0),
\]

and the common radical on the support direction space

\[
K=\{v\in V:B_i(v,u)=0\ \text{for every }u\in V,i\}.
\]

For \(v\in K\), put

\[
L_i(v)=q_i(a+v)+q_i(a).
\]

**Theorem 3.1 (full translation group, given the exact affine hull).** Each \(L_i\) is linear on \(K\), and

\[
\boxed{T(S):=\{v:S+v=S\}=K\cap\bigcap_i\ker L_i.}
\tag{3.1}
\]

The right side, a basis for it, and a complementary coordinate space are polynomial-time computable from the equations and the supplied affine hull.

**Proof.** A translation preserving a nonempty \(S\) belongs to \(V\), since it is a difference of two points in \(A\). For quadratic \(q_i\), the derivative \(D_vq_i(x)=q_i(x+v)+q_i(x)\) is affine in \(x\). If \(v\) preserves \(S\), this derivative vanishes on \(S\), hence on its affine hull. At \(a\) its value is \(L_i(v)\), and its difference along \(u\in V\) is \(B_i(v,u)\). Both must vanish. Conversely, these constant and linear conditions make every derivative vanish throughout \(A\), so translating by \(v\) preserves all equations on \(A\) and hence preserves \(S\). Finally,

\[
L_i(v+w)+L_i(v)+L_i(w)=B_i(v,w)=0\quad(v,w\in K),
\]

so the final kernels are linear. This proves the formula and its effective construction.

Choosing \(V=T(S)\oplus W\) gives the exact quotient

\[
S=a+\bigl(T(S)\oplus S_{\mathrm{red}}\bigr),\qquad
S_{\mathrm{red}}=\{w\in W:q_i(a+w)=0\ \forall i\},
\]

and therefore

\[
|S|=2^{\dim T(S)}|S_{\mathrm{red}}|.
\tag{3.2}
\]

The theorem is an application of classical linear-structure theory to the semantic zero fiber, using the affine hull to recover directions invisible to a literal global-map test. For example, \(q_1=x_1\), \(q_2=x_1x_2\) have no nonzero common period as functions on the full cube, yet their solution set is the line \(x_1=0\), with period \(e_2\). Restriction to the correct affine support exposes it.

### A safe version without an exact hull

If a certified affine **superset** \(A'\supseteq S\) is available, the same calculation on \(A'\) gives a sound subgroup of \(T(S)\). It may miss periods but never merges incompatible solutions. Affine equations obtained by ElimLin provide one such superset. This usable version does not assume that the exact hull has already been found.

### Coherent witnesses

For the normalized uniform witness state, a reversible affine change of coordinates gives

\[
U_A|\psi_S\rangle=
|0\rangle^{\otimes(n-\dim V)}\otimes
|+\rangle^{\otimes\dim T(S)}\otimes|\psi_{S_{\mathrm{red}}}\rangle.
\tag{3.3}
\]

The transformation is implementable by affine reversible gates. It does not prepare the residual state for free. It may cross an earlier bipartition, so it does not preserve an arbitrary fixed-cut Schmidt spectrum. Equation (3.3) identifies removable witness coordinates, rather than inferring decision hardness from entanglement alone.

## 4. Supplying the affine support must be charged

The conditional input in Theorem 3.1 is substantial. Even with one satisfying assignment supplied, deciding whether a specified \(v\) preserves the entire solution set is coNP-complete.

For hardness, encode a Boolean circuit \(F\) with output bit \(o\) using quadratic gate equations, and append

\[
t(1+o)=0.
\tag{4.1}
\]

The \(t=0\) slice contains the graph of the circuit on every input, so a satisfying assignment is easy to construct. The translation \(e_t\) preserves the full solution set exactly when \(F\) is a tautology. Membership in coNP follows from a point in the symmetric difference as countercertificate. Also, the exact affine hull is contained in \(t=0\) exactly when \(F\) has no satisfying input. Thus an exact-hull oracle would already solve a hard semantic problem.

### A polynomially checkable interface

There is nevertheless a concrete certificate format under which full symmetry extraction is effective. Supply:

- Affine equations \(\ell_j(x)=0\) defining a nonempty affine space \(A\).
- Affinely spanning satisfying points \(a_0,\ldots,a_d\) in \(A\), with \(d=\dim A\).
- Explicit Boolean-ring identities
  \[
  \ell_j=\sum_i h_{ji}q_i.
  \tag{4.2}
  \]

Represent each \(h_{ji}\) by an explicit sparse multilinear polynomial, and charge all written monomials and products. Since the \(q_i\) are quadratic, multiplication and Boolean reduction are polynomial in this explicit certificate length and the original input size. No succinct circuit-identity oracle is used.

The verifier checks the claimed spanning condition: the point differences have rank \(d\), the points satisfy the affine equations, and those equations have linear rank \(n-d\). Checking only that the points lie in \(A\) would not suffice. The identities imply \(S\subseteq A\); the spanning solutions imply \(A\subseteq\operatorname{aff}(S)\). Thus they certify exactness. Without spanning points, the same identities certify a safe outer hull. Once the certificate has been checked, (3.1) gives a polynomial-time and completely checkable merge.

This certificate language is complete with no polynomial size guarantee: in the finite Boolean function ring, every function vanishing on \(S\) lies in the ideal generated by the \(q_i\). For example, a telescoping expression using

\[
1+\prod_i(1+q_i)=\sum_i q_i\prod_{j<i}(1+q_j)
\]

gives explicit multipliers, but their expanded size can be exponential.

If every nonempty quadratic system had a certificate of the above kind with a uniform polynomial size bound, UNSAT would belong to NP: construct (4.1), guess its exact-hull certificate, and check that the hull implies \(t=0\). Consequently that universal bound would imply \(\mathrm{NP}=\mathrm{coNP}\). This is a cost boundary, not a proof that the certificate language is impossible or that P differs from NP. Cook–Reckhow proof complexity provides the general framework behind this distinction.

## 5. A stronger constructive merge: quadratic fiber rectification

Global periods are not the only cheap transformations. Let \(Q=(q_1,\ldots,q_m):\mathbb F_2^n\to\mathbb F_2^m\), let \(b\) be a target, and define the common polar radical

\[
R=\bigcap_i\operatorname{rad} B_i,
\qquad \ell(v)=Q(v)+Q(0)\quad(v\in R),
\qquad L=\ell(R).
\]

Both \(R\) and \(L\) are efficiently computable linear spaces, and \(\ell\) is linear. The defining identity is

\[
Q(w+v)=Q(w)+\ell(v)\qquad(v\in R).
\tag{5.1}
\]

Choose complements \(\mathbb F_2^n=W\oplus R\) and \(R=R_0\oplus R_1\), where \(R_0=\ker\ell\). Let \(\pi\) be a quotient map with kernel \(L\). Then

\[
\boxed{
\#Q^{-1}(b)=2^{\dim R-\dim L}
\#\{w\in W:\pi Q(w)=\pi b\}.
}
\tag{5.2}
\]

**Proof and witness recovery.** Fix \(w\). A completion exists exactly when \(b+Q(w)\in L\). If it exists, solve the linear system \(\ell(v)=b+Q(w)\); its solutions form a coset of \(R_0\), with \(2^{\dim R-\dim L}\) elements. Every step uses linear algebra and evaluation of quadratic polynomials. The residual system remains quadratic.

### An explicit nonlinear coordinate transformation

Choose a linear projection \(P:\mathbb F_2^m\to L\) that is the identity on \(L\), and let \(J:L\to R_1\) be the inverse of \(\ell|_{R_1}\). On coordinates \((w,u,r)\in W\oplus R_0\oplus R_1\), use

\[
\Phi_b(w,u,r)=w+u+r+JP\bigl(Q(w)+b\bigr).
\tag{5.3}
\]

This is a bijection: it is a triangular shear, and applying its coordinate shift twice cancels it. Its coordinates have degree at most two. Equation (5.1) gives

\[
Q(\Phi_b(w,u,r))+b
=(I+P)\bigl(Q(w)+b\bigr)+\ell(r).
\]

The two summands lie in complementary output spaces. Therefore the transformed equations are exactly

\[
\pi Q(w)=\pi b,\qquad r=0,
\]

with \(u\) free. This is a verified nonlinear branch merge, obtained without a semantic equivalence oracle. It removes output shifts as well as actual periods. On coherent witness states it factors out \(|+\rangle\) and \(|0\rangle\) registers by a reversible circuit with quadratic, potentially non-Clifford, gates.

### Why the nonlinear step adds something

Consider

\[
q_i(x,y,z)=z_i+x_iy_i,\qquad i=1,\ldots,m.
\tag{5.4}
\]

There are no affine consequences: the solution graph contains zero, the \(x_i\)- and \(y_i\)-unit vectors, and \(e_{x_i}+e_{y_i}+e_{z_i}\), which together span the whole \(3m\)-dimensional space. The independent quadratic parts have dimension \(m\). The full translation stabilizer of the solution set is zero: polar invariance forces the \(x,y\) components of a period to vanish, and the remaining derivative forces its \(z\) components to vanish.

Nevertheless \(R=\operatorname{span}\{e_{z_i}\}\), \(\ell(R)=\mathbb F_2^m\), and the shear \(z_i\mapsto z_i+x_iy_i\) removes all equations. There are exactly \(2^{2m}\) solutions, and every \((x,y)\) has a unique easy completion. This shows that an exact translation analysis can still miss a cheap nonlinear normalization.

The example is an easily invertible graph encoding. Its role is to test proposed invariants and demonstrate the reach of the algorithm, not to supply a hard SAT family. The source of computational work can move into residual constraints after auxiliary gates are removed; this remains explicit in the algorithm.

### A decision-specific orbit quotient with nonuniform fibers

There is a further elementary normalization which the common radical can miss. For a pair of bits, the affine involutions

\[
S(x,y)=(y,x),\qquad T(x,y)=(x+y+1,y)
\]

both preserve \(xy\). The first swaps \(01,10\), the second swaps \(00,10\), and both fix \(11\). Their orbits are precisely the two fibers of \(xy\). On \(k\) pairs the product action has the complete orbit label

\[
\rho(x,y)=x\odot y\in\mathbb F_2^k.
\]

Every label \(s\) has an explicit representative \((\mathbf1,s)\). At most one generator per pair maps any input to that representative. Thus the globally coupled system

\[
A(x\odot y)=b
\quad\Longleftrightarrow\quad
As=b\text{ on orbit labels}
\tag{5.5}
\]

has a polynomial-time decision and witness algorithm: solve the affine system, then lift by \(x=\mathbf1,y=s\). If every column of \(A\) is nonzero, the original common polar radical is zero. For \(b=0\), the solution set also has full affine hull, so there are no nonzero affine consequences. This is therefore a different reduction from both ElimLin and the common-radical quotient.

The fiber sizes are \(3^{k-|s|}\), so the exact count is

\[
\#\{(x,y):A(x\odot y)=b\}
=\sum_{As=b}3^{k-|s|}.
\tag{5.6}
\]

Existence discards these weights entirely, while counting retains a weighted code enumerator. No polynomial-time algorithm for (5.6) for general \(A,b\) is asserted here. The map \(\rho\) is a many-to-one normalizer, not a reversible shear with a constant number of free bits.

If an invertible affine scrambling and the claimed form (5.5) are supplied, their correctness is verified by equality of explicit quadratic coefficients. Finding such a decomposition for arbitrary input is a separate unsolved recognition task in this project. `orbit_quotient.py` implements the decision/witness route for a supplied structure; [NONLINEAR_MERGING.md](NONLINEAR_MERGING.md) gives the orbit and verification proofs. This example is a useful concrete distinction between decision and partition-function compression, while remaining a tractable structured class rather than a hard SAT breakthrough.

## 6. A complete parameterized fallback and an implemented composite algorithm

### Affine saturation

Row-reduce the quadratic coefficient vectors, carrying the whole equations. Any combination with zero quadratic part is affine. Solve and substitute all such affine equations; repeat until no new affine consequence is found or a contradiction appears. This is the established **ElimLin** algorithm, not a new preprocessing method.

It is useful to formulate its fixed point without coordinates. Start with \(A_0=\mathbb F_2^n\), let \(U_j\) be the span of the restricted equations on \(A_j\), take \(L_j=U_j\cap\operatorname{Aff}(A_j)\), and set

\[
A_{j+1}=\{x\in A_j:\ell(x)=0\text{ for all }\ell\in L_j\}.
\]

Every strict nonempty step lowers dimension. Affine bijections commute with restriction, span, affine-function intersection, and taking zero sets. Thus they transport the entire sequence, including its terminal nonlinear dimension. Trying different affine coordinates alone cannot make this saturated algorithm derive additional affine information. Courtois–Sepehrdad–Sušil–Vaudenay established the corresponding invariance; [the Fourier note](QUADRATIC_FOURIER.md) also provides the direct proof used here.

### Scalar quadratic sums

For a quadratic polynomial \(q\) on \(\nu\) bits with polar rank \(r\),

\[
\beta(q)=2^{-\nu}\sum_x(-1)^{q(x)}
\in\{0,\pm2^{-r/2}\}.
\tag{6.1}
\]

Symplectic Gaussian elimination computes the sign and magnitude exactly in polynomial time. The rank is even. A radical direction on which the affine part is nonzero makes the sum zero; otherwise each symplectic pair contributes the elementary sum \(\sum_{s,t}(-1)^{st+as+bt}=2(-1)^{ab}\). All calculations use exact integers.

If \(p_1,\ldots,p_d\) are the remaining equations, character orthogonality gives

\[
\#\{x:p(x)=0\}
=2^{-d}\sum_{\lambda\in\mathbb F_2^d}
\sum_{x\in\mathbb F_2^\nu}(-1)^{\lambda\cdot p(x)}.
\tag{6.2}
\]

This is an exact \(2^d\operatorname{poly}(n,m)\) counting algorithm. Pinning variables and repeating gives a witness with the same exponential parameter, since affine restriction cannot increase the quadratic-span dimension. This classical Fourier mechanism is a useful global alternative to repeated variable-wise branching, not a general polynomial-time result.

### Composite implementation

The extension implemented in `quadratic_radical_solver.py` alternates:

1. ElimLin, with an affine inverse map on solutions.
2. The common-radical/output-image quotient (5.2), recording its free-bit multiplicity and quadratic witness lift.
3. A repeat while variables are removed; then exact Fourier evaluation on the residual core.

Let \(d_*\) be the dimension of the terminal independent quadratic equation space. The algorithm returns an exact count and, if requested, a verified witness in

\[
2^{d_*}\operatorname{poly}(n,m)
\tag{6.3}
\]

time. At most \(n\) nontrivial dimension-reducing stages occur. Residual equations stay quadratic and their span dimension never increases. The product of free-bit multiplicities has at most \(n+1\) bits. Composed inverse transformations are kept as a polynomial-length list of maps, or equivalently a polynomial-size circuit; their expanded polynomial degree is not asserted to stay two.

The base `quadratic_fourier_solver.py` separately implements ElimLin plus Fourier evaluation, allowing independent comparison of the added quotient. The programs are reference implementations, not optimized general-purpose MQ solvers. Input conventions, tests, exact outputs, and limitations are documented in [README.md](README.md).

This algorithm computes more information than decision requires. A decision algorithm can stop as soon as it has verified a witness. We do not use the cost of exact counting as a lower bound on decision, nor claim that \(d_*\) is small on arbitrary satisfiable or unsatisfiable systems.

## 7. Two precise places where attractive certificates become hard

### Universal high rank

For a quadratic map with \(m\) outputs, if every nonzero equation combination has polar rank at least \(2m\), Fourier inversion and (6.1) imply

\[
\left|2^m\Pr[Q(x)=b]-1\right|
\le(2^m-1)2^{-m}<1.
\]

Every target fiber is therefore nonempty. Conversely, an empty fiber implies a nonzero combination of polar rank at most \(2m-2\). This standard high-rank argument provides a sufficient condition, not a cheap way to find its minimum rank.

The precise sufficient condition is coNP-complete to test, even for easy surjective maps. Given a full-column-rank binary code generator \(G\), use

\[
Q_G(x,y)=G^{\mathsf T}(x\odot y).
\]

Every target has an efficiently found witness: set \(x=\mathbf1\) and solve \(G^{\mathsf T}y=b\). Yet

\[
\operatorname{rank}B_{\lambda\cdot Q_G}
=2\operatorname{wt}(G\lambda).
\tag{7.1}
\]

An explicit polynomial padding of the code makes the threshold exactly \(2m\), where \(m\) is the resulting output dimension. The padding and its size bounds are proved in the Fourier note. Vardy's minimum-distance theorem then gives coNP-completeness. This is a stringent control: a sufficient certificate can be hard to establish while its desired conclusion has an elementary constructive proof.

### A known isotropic block still leaves an outer search

For a common totally isotropic subspace \(U\), choose \(x=w+u\) with \(u\in U\). Then

\[
Q(w+u)=a(w)+D(w)u,
\]

where \(D(w)\) is an affine matrix. For a fixed \(w\), linear algebra gives either zero completions or exactly \(2^{\dim U-\operatorname{rank}D(w)}\). This generalizes (5.2), but \(D\) now varies with the outer variables.

Given an affine square matrix pencil \(M(w)\), the quadratic equations \(M(w)V=I\) have a huge known isotropic block consisting of the entries of \(V\). They are solvable exactly when some Boolean \(w\) makes \(M(w)\) invertible. Boolean matrix completion is NP-complete; Harvey–Karger–Yekhanin prove hardness even with two occurrences per variable over \(\mathbb F_2\).

Generic symbolic rank is insufficient. The matrix

\[
M(z)=\begin{pmatrix}z&z\\1&z\end{pmatrix}
\]

has nonzero formal determinant \(z^2+z\), and is invertible over an extension field, but is singular at both Boolean values. An extension-field witness cannot replace a Boolean witness. The Fourier note supplies both the exact counterexample and a self-contained SAT-to-Boolean-matrix-completion bridge.

## 8. What a semantic merge is being asked to preserve

The independent audit establishes the following distinctions for polynomial-size quadratic systems.

| Required preservation | General decision complexity |
|---|---|
| Equality of the full solution sets on the same variables | coNP-complete |
| Equality of boundary relations after existentially hiding internal variables | \(\Pi_2^P\)-complete |
| Equality of only the two final satisfiability bits | coDP-complete |
| Soundness of a supplied arbitrary witness-transport circuit | coNP-complete |

These are completeness results, without any assumption that the named classes are distinct. For projected equality, the upper bound has the form \(\forall\) boundary/old-witness \(\exists\) matching-witness. The lower bound comes from a quadratic encoding of \(\forall x\exists y\,C(x,y)\), compared with the universal boundary relation. If there is no free boundary, that quantifier analysis must not be applied: the complement of equality is the XOR of two SAT predicates, which is DP-complete.

The concrete transformations (2.1), (3.1) with a checked support certificate, and (5.3) avoid a general equivalence test by supplying algebraic reasons for their soundness. A short proposed map without such a reason is not an efficiently verified merge. Polynomial-size proofs for every true projected equivalence would imply \(\mathrm{PH}=\mathrm{NP}\); assuming them is an additional major theorem.

## 9. Audit, controls, and what remains to prove

The independent audit rechecked the following earlier dependencies: the deterministic approximate-log-counting implication under \(P=NP\), the Round 5 designated Gibbs-spin gap reduction, and the derivative-fiber rank-budget upper bound. No fatal error was found under their recorded promises and model restrictions. In particular, deterministic approximation was justified through an explicit polynomial-hierarchy predicate; it was not obtained by dropping random coins from a randomized counting algorithm. The audit does not certify every historical file or establish global novelty.

New proofs were cross-checked, including the exact-support translation formula, certificate-size consequence, resource inequality, and the code-padding threshold. Exact finite tests compare algebraic outputs with direct truth-table enumeration. They check signs, counts, affine lifts, and missing-witness errors; they do not establish asymptotic lower bounds. See the saved JSON results and [independent audit](INDEPENDENT_AUDIT.md).

Two cheap families delimit the present methods. Graph constraints (5.4) defeat a translation-only approach but are solved by the quadratic shear. The globally coupled family \(A(x\odot y)=b\) can have a zero common polar radical and a large residual equation dimension, yet its orbit quotient gives a linear decision problem. Its count retains the nonuniform weights in (5.6). Homogeneous versions already have the zero witness. These examples prevent us from treating a large current parameter as intrinsic decision complexity.

### A concrete next mathematical target

The completed step is an effective normalization when the derivative block \(D(w)\) is constant. The next useful lift is a **specified class of varying derivative matrices** for which one can construct, with polynomial total cost, a small family of domains and certified right inverses. Each domain must come with an explicit, checkable description, a residual system of controlled representation size, and a witness lift. The cost must include discovery, domain count, certificate length, and the final nonemptiness test. A large isotropic block or symbolic full rank alone is already ruled out as a sufficient universal condition.

A complementary positive target is a polynomially constructible orbit normalizer extending translations and triangular shears. Affine generator identities are cheap to check on quadratic equations, but locating generators and proving a global short normal form must be included in the theorem. Products of easy factors, affine scramblings, and quadratic graph encodings should remain easy controls; an actual coupled circuit/SAT family is needed before drawing conclusions about the original decision problem.

The alternatives are now sharply separated. A universal polynomial construction and readout would give a SAT algorithm. A lower bound for one normalization language would establish the limitation of that language. To infer P versus NP from such a bound would still require a justified connection to all polynomial-time Boolean algorithms. Neither universal connection has been established in this round.

## 10. Primary sources and attribution

1. B. M. Greve, H. Raddum, G. Fløystad and Ø. Ytrehus, *Eliminating Variables in Boolean Equation Systems*, arXiv:1710.08540; IACR ePrint 2017/1027. [arXiv](https://arxiv.org/abs/1710.08540), [ePrint](https://eprint.iacr.org/2017/1027.pdf). The exact elimination theorem and coefficient constraints were retrieved from indexed primary-paper text; direct PDF access was blocked. Theorem numbering is version-dependent.
2. N. T. Courtois, P. Sepehrdad, P. Sušil and S. Vaudenay, *ElimLin Algorithm Revisited*, FSE 2012. [Primary preproceedings](https://www.iacr.org/workshops/fse2012/FSEpreproceedings/PDF/43.pdf), [DOI](https://doi.org/10.1007/978-3-642-34047-5_18). Affine-coordinate invariance and canonical affine consequences are established prior work.
3. C. Carlet, *Boolean Functions for Cryptography and Coding Theory*. [Author-hosted text](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf). Background on linear structures, quadratic Walsh spectra, and Reed–Muller distance. The semantic affine-support formulation and the exact cost analysis here are project derivations using this classical setting.
4. E. Boros, Y. Crama and E. Rodríguez-Heck, *Compact quadratizations for pseudo-Boolean functions*, Journal of Combinatorial Optimization 39 (2020), 687–707. [Author preprint](https://orbi.uliege.be/bitstream/2268/229971/1/article_quadrat_bounds%20ORBI.pdf). Theorem 3 uses a product over auxiliary assignments to obtain degree-based auxiliary-variable lower bounds. That mechanism predates this round.
5. A. Vardy, *The Intractability of Computing the Minimum Distance of a Code*, IEEE Transactions on Information Theory 43(6) (1997), 1757–1766. [DOI](https://doi.org/10.1109/18.641542). This external NP-completeness theorem supports the reduction in Section 7. The original paper's abstract and theorem text were retrieved through a transcription; publisher access required an additional check. The full proof was not independently re-proved here.
6. N. J. A. Harvey, D. R. Karger and S. Yekhanin, *The Complexity of Matrix Completion*. [Author-hosted paper](https://www.math.uwaterloo.ca/~harvey/Publications/MatrixHardness/MatrixHardness.pdf), especially Corollary 10. Do not misattribute this occurrence-restricted theorem to a different matrix-rank paper.
7. S. A. Cook and R. A. Reckhow, *The Relative Efficiency of Propositional Proof Systems*, Journal of Symbolic Logic 44(1) (1979), 36–50. [Author-hosted paper](https://www.cs.utoronto.ca/~sacook/homepage/cook_reckhow.pdf), Proposition 1.4. General context for the distinction between existence, certificate size, and efficient proof search.
8. L. Stockmeyer, *On Approximation Algorithms for #P*, SIAM Journal on Computing 14(4) (1985), 849–861. [DOI](https://doi.org/10.1137/0214060). The Round 4 implication is also checked by a self-contained covering argument in the audit, avoiding reliance on a recalled randomized statement.

Additional primary quadratic-Fourier references and the exact reading scope are listed in `QUADRATIC_FOURIER.md`. This bibliography is an attribution and dependency record, not an exhaustive novelty search.
