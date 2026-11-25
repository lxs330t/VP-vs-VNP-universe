# Addendum: certified nonlinear normalization beyond translation periods

This is an explicit positive control and an independent check of the radical/output quotient. It does not establish a general SAT algorithm. All vector spaces and polynomial equations in this note are over \(\mathbb F_2\).

## 1. Common-radical quotient as a triangular coordinate shear

Let \(Q:V\to E\) have Boolean coordinate polynomials of degree at most two. Its polar map is

\[
B(v,w)=Q(v+w)+Q(v)+Q(w)+Q(0).
\]

Let

\[
R=\{r\in V:B(r,v)=0\ \forall v\in V\},
\qquad
\ell(r)=Q(r)+Q(0).
\]

The map \(\ell:R\to E\) is linear, and

\[
Q(w+r)=Q(w)+\ell(r).
\tag{A1}
\]

Both assertions follow immediately from the definition of the radical and the polar identity. Define \(U=\ell(R)\), \(R_0=\ker\ell\), choose a complement \(R_1\) to \(R_0\) in \(R\), and let \(L:U\to R_1\) be the inverse of \(\ell|_{R_1}\). Choose \(W\) with \(V=W\oplus R\) and a linear projection \(P:E\to U\); let \(\pi=I+P\) be the complementary projection.

Write the original variable uniquely as

\[
x=w+r_0+L(u),
\qquad w\in W,\ r_0\in R_0,\ u\in U.
\]

The triangular polynomial coordinate change

\[
(w,r_0,u)\longmapsto(w,r_0,a),
\qquad a=u+PQ(w),
\tag{A2}
\]

is a degree-at-most-two bijection, with inverse given by the same addition. In these coordinates,

\[
Q(x)=\pi Q(w)+a.
\tag{A3}
\]

Because the summands lie in complementary output spaces,

\[
Q(x)=0
\iff
\pi Q(w)=0\quad\text{and}\quad a=0.
\tag{A4}
\]

Thus all radical variables can be removed without branching. A solution of the reduced quadratic system lifts to

\[
x=w+r_0+L(PQ(w)),\qquad r_0\in R_0,
\]

and the exact counting factor is

\[
|Q^{-1}(0)|=2^{\dim R_0}\,|\{w\in W:\pi Q(w)=0\}|.
\tag{A5}
\]

All spaces, projections and right inverses are obtained by Gaussian elimination from explicit quadratic coefficients. Formulae (A1)–(A3) provide the verification certificate. Its checking cost is polynomial: one verifies the polar-radical linear equations, the chosen bases and right inverse, and the resulting coefficient identities. This does not require knowing the exact affine hull of the solution set.

The usual translation-period quotient only uses \(R_0\). The additional directions \(R_1\) are not solution-set translations; they change the output, and the nonlinear shear compensates for that change. This explains precisely why the new operation can exceed the pure translation method.

### Example

For \(q_i(x,y,z)=z_i+x_i y_i\), the common polar radical is the span of the \(z_i\), and \(\ell\) maps it bijectively onto the output. Hence \(R_0=0\), even though the system has \(2^{2n}\) solutions. The transformation \(z_i'=z_i+x_i y_i\) makes all equations linear. The solution set has full affine hull and no nonzero translation period. ElimLin alone finds no affine consequence.

This example is a functional extension: \(z\) merely records the products \(x_i y_i\). Removing that extension is useful but does not compress an unknown hard residual problem.

## 2. An orbit quotient with zero common radical

For one pair \((x,y)\), define the product label \(s=xy\). Two affine involutions are

\[
S(x,y)=(y,x),\qquad
T(x,y)=(x+y+1,y).
\]

They preserve the product exactly:

\[
\pi(S(x,y))=xy,\qquad
\pi(T(x,y))=(x+y+1)y=xy+y^2+y=xy.
\tag{A6}
\]

On the three points \(00,01,10\), \(S\) swaps \(01,10\) and \(T\) swaps \(00,10\); both fix \(11\). Their orbits are therefore precisely the two product fibers. The group on the zero fiber is \(S_3\).

For \(n\) pairs, the product group has quotient map

\[
\pi(x,y)=(x_1y_1,\ldots,x_ny_n)\in\mathbb F_2^n.
\tag{A7}
\]

A canonical representative is \((\mathbf1,s)\). Each zero-product pair can be normalized to \(10\) using at most one of the two involutions; \(11\) already has canonical form. Thus a normalizing word of length at most \(n\) can be constructed from the input point, and the lifting section \(s\mapsto(\mathbf1,s)\) is explicit. The quotient fibers have sizes

\[
|\pi^{-1}(s)|=3^{n-|s|}.
\tag{A8}
\]

This normalizer is many-to-one. It is not a bijective triangular shear with a constant number of free Boolean coordinates, since the fiber sizes are nonuniform and include odd values.

### Globally coupled quadratic systems

Let \(A\in\mathbb F_2^{m\times n}\), \(b\in\mathbb F_2^m\), and consider

\[
Q(x,y)=A(x\odot y)+b=0.
\tag{A9}
\]

The affine generators preserve every product and hence every equation. The orbit quotient is the affine system

\[
As=b.
\tag{A10}
\]

Feasibility and a witness are obtained by Gaussian elimination followed by \(x=\mathbf1,y=s\). If every column of \(A\) is nonzero, the common polar radical of (A9) is zero: vanishing against each standard basis direction forces both input components at every coordinate to vanish. Thus the radical-output reduction from Section 1 is unavailable, while the affine-orbit quotient solves the decision problem.

For the homogeneous control \(b=0\), the zero vector and every single-coordinate basis vector in \(\mathbb F_2^{2n}\) are solutions. Hence the solution set has full affine hull, no nonzero affine equation is a semantic consequence, and ElimLin cannot produce a nontrivial affine constraint. If \(A\) has rank \(m\), its quadratic coordinate parts span an \(m\)-dimensional space. Choosing \(m\) proportional to \(n\) also defeats a strategy that must explicitly enumerate all \(2^m\) output Fourier combinations.

The homogeneous instance has an obvious satisfying assignment, so it is only a control against restrictive proposed invariants. The inhomogeneous case is a legitimate linear feasibility problem after quotienting, but is still a tractable structured class. We do not claim that recognizing this structure in arbitrary quadratic systems is easy.

The exact count is

\[
|Q^{-1}(0)|=\sum_{s:As=b}3^{n-|s|}.
\tag{A11}
\]

Thus Boolean existence passes to an affine quotient, whereas counting retains a weighted code enumerator. This note makes no polynomial-time counting claim for general \(A,b\). In the uncoupled case \(A=I\), every target is feasible and the count is explicitly \(3^{n-|b|}\).

### Supplied affine scrambling and certificate cost

Suppose a quadratic system is supplied together with an invertible affine input map putting it into (A9), and with the matrix \(A\) and vector \(b\). All identities can be checked by expanding degree-two Boolean polynomials, so the certificate has polynomial size and polynomial verification time. Conjugating \(S,T\) by the affine scrambling preserves affinity. One need not solve a general semantic-equivalence problem.

This claim only concerns checking a supplied structured decomposition. Computing such a decomposition for an arbitrary quadratic system is not established here. More broadly, supplying a polynomial-size witness-transport circuit does not by itself guarantee polynomial verification: checking its correctness on every solution of an arbitrary input is a universal semantic condition, with the coNP obstruction analyzed by the audit branch. The present quotient avoids that problem by giving explicit low-degree invariant identities and a canonical section.

## 3. The next bounded research question

The two classes give distinct mechanisms:

1. A common-radical direction changes output linearly, so a certified quadratic shear removes it.
2. Independent affine actions on small local fibers yield a nonlinear orbit quotient with nonuniform fiber sizes; linear relations between quotient labels are still easy to solve.

A concrete next step is to recognize a supplied or effectively computable family of affine generators whose orbits admit polynomial-time canonical representatives and whose quotient constraints remain affine or have bounded residual quadratic dimension. The necessary certificate should include generator identities, orbit completeness (not merely invariance), a constructive section, and the exact residual equations. None of these may be assumed free. The examples above provide test cases for such a theorem, not evidence that a universal family exists.

## 4. Reusable decision implementation and reproducible tests

`orbit_quotient.py` implements the supplied-form decision problem (A9). Its public entry point is

```python
solve_orbit_system(rows, n_pairs, target=0,
                   input_polynomials=None,
                   affine_offset=0, affine_basis=None)
```

`rows` are bit-mask rows of \(A\), and bit \(j\) of `target` is \(b_j\). It returns feasibility, a syndrome solution of \(As=b\), the canonical witness \((\mathbf1,s)\), and its lifted original-coordinate witness. The optional supplied affine certificate maps original coordinates to the canonical \((x,y)\) order. If quadratic input polynomials are also supplied, the code verifies every row-ordered coefficient identity using the encoding from `quadratic_fourier_solver.py`, and rejects a mismatch. It verifies affine invertibility and computes the inverse witness map by Gaussian elimination. It neither enumerates Fourier terms nor invokes the base exact-counting solver.

This API does not search for an orbit decomposition, does not accept an unverified arbitrary nonlinear witness map, and does not compute the weighted count (A11).

`test_orbit_quotient.py` saves its results to `orbit_quotient_results.json`. Executed with seed 20261125, all checks passed:

- 7 named boundary cases, including zero variables, no constraints, duplicate inconsistent rows and zero-row contradictions;
- 80 exact small orbit/fiber/weighted-count consistency instances, also testing the decision solver and its witnesses;
- 80 supplied invertible affine scramblings with coefficient-identity checks and witness lifts;
- 80 deliberately corrupted identities correctly rejected;
- 4 further invalid matrix, target, affine-map and equation-list inputs correctly rejected.

The exhaustive enumeration belongs to the tests only. The implemented decision procedure and supplied-certificate verification use polynomial-time linear algebra and degree-two coefficient operations.
