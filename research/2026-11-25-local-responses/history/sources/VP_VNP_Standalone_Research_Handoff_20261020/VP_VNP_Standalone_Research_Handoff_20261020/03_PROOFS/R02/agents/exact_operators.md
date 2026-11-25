# Exact representation/operator report — Round 2

## Status and contribution

This branch gives (i) an independent proof audit of the scalable locality barrier, (ii) a new exact calibration exposing the genuine global interaction order hidden inside a representation projector, and (iii) a complete ternary-cubic all-two-multiplication certificate, including a rational restriction of the actual permanent. None improves an asymptotic general-circuit lower bound.

All computations use exact integer arithmetic, rational arithmetic, or modular ranks with explicit characteristic-zero upper bounds. Floating-point eigenvectors are not used.

## 1. Scalable locality barrier — agreement with the structural and audit branches

Let W=Sym^d(V), H_D=Sym^D(W), and let ell(d) denote the addition-chain length of d. A rank-r Waring form sum_{j=1}^r c_j l_j^d has multiplication cost at most r ell(d), with arbitrary free affine operations.

Define r-copy locality by compression from W^tensor D: B is a sum of operators supported on at most r of the D complete output copies, with arbitrary local matrices and identities elsewhere. This is locality in output copies, not bosons, physical variables, gate labels, or graph edges.

For coherent vectors w^D,q^D, every such operator has a kernel

    <w^D,B q^D> = <w,q>^(D-r) b_r(w,q),

where b_r has degree r in q and conjugate degree r in w; terms of support k<r are absorbed by multiplying their kernels by <w,q>^(r-k).

If B q^D=0 for all cost-m outputs, and m>=r ell(d), then for each fixed w, b_r(w,q)=0 on all rank-r Waring forms q, initially off the proper hyperplane <w,q>=0 and then everywhere by polynomiality. There are no degree-r holomorphic equations on that Waring family: expand

    Phi((sum_j t_j l_j^d)^r)

and take the coefficient t_1 ... t_r. Polarization and the fact that pure powers span W show that Phi is zero. Thus b_r=0, hence B=0 on H_D.

A stronger expectation formulation also holds without positivity: if <q^D,Bq^D>=0 on the same complex Waring family, the local expectation factors ||q||^(2(D-r)) times a (r,r)-bihomogeneous form. Substitute its holomorphic Waring parameterization and complexify the parameters and their conjugates independently. Its associated r-copy matrix must vanish because the degree-r coefficient vectors span H_r. Then all diagonal coherent matrix elements of B vanish, so polarization yields B=0 on H_D.

Consequently, increasing D alone does not rescue a bounded-copy-local annihilator. A balanced oscillator word of length L is supported on at most L colors: every used vertex of the balanced directed transfer graph has positive indegree and outdegree. An arbitrary nonbalanced word can touch 2L colors; it is the final occupation balance that gives the sharper bound.

A global isotypic projector P_lambda is not assumed local and therefore may evade the statement. Its full interaction order has to be recorded separately. No novelty claim is made for this barrier; it is an elementary deduction specialized to our proposed ansatz.

## 2. Exact global-projector locality calibration

Take H_3=Sym^3(Sym^4 C^2), dimension35. Its five multiplicity-free sectors are

    (12,0), (10,2), (9,3), (8,4), (6,6).

The Round1 certificate P_(9,3), rank7, annihilates all binary quartic quadratic squares.

Claim: P_(9,3) is not the compression of any sum of operators supported on at most two complete output copies.

Proof strategy. If such a representation existed, average it over U(2) and S_3. Locality is preserved and the result is still P_(9,3). On a chosen pair, only the symmetric pair space matters. Sym^2(Sym^4 C^2) has three multiplicity-free sectors, so its invariant endomorphisms are spanned by I,C_ab,C_ab^2, where C_ab is the U(2) quadratic Casimir on that pair. Therefore every compressed two-copy-local invariant operator is in the span of

    I, sum_(a<b) C_ab, sum_(a<b) C_ab^2.

Their scalar eigenvalue rows in the five global sectors are:

| Sector | I | Sum C_ab | Sum C_ab^2 |
|---|---:|---:|---:|
| (12,0) | 1 | 216 | 15552 |
| (10,2) | 1 | 172 | 10448 |
| (9,3) | 1 | 156 | 8592 |
| (8,4) | 1 | 144 | 7872 |
| (6,6) | 1 | 132 | 5808 |

These rows obey

    4 row_(12,0) - 15 row_(10,2) + 11 row_(9,3) = 0.

The desired projector eigenvalues (0,0,1,0,0) violate this relation. Exact rational ranks are 3 for the local span and 4 after adjoining the desired projector. Hence the projector has genuine three-copy interaction order on this D=3 space.

Artifact: code/operator_locality_quartic.py; results/operator_locality_quartic.json.

This example makes the hidden resource in a global projection explicit; it does not prove that high-order projections are unusable or inefficiently expressible.

## 3. Full-budget cubic classification for any number of variables

Model: at most two multiplication gates, arbitrary free affine operations, arbitrary complex constants, topology, reuse and cancellation. We can consider actual homogeneous cubic outputs, or the cubic homogeneous component of any output; the same classification holds.

After centering, the first gate is g_1=L_1 M_1. The second gate is

    g_2=(L_2+a g_1)(M_2+b g_1).

The cubic component is

    (g_2)_[3] = g_1(a M_2+b L_2).

All other available quantities have degree at most2, so the cubic component of every output is a product of three linear forms. Conversely any such product uses two multiplication gates. Therefore

    {degree3 components of MC<=2 outputs} = Chow_3(V).

Unlike a topology-specific identity, this covers the complete budgeted model.

## 4. Explicit ternary-cubic certificate and exact operator

Now take V=C^3 and W=Sym^3 V, dimension10. Define

    H(p)=det Hess(p),
    B(p)=p wedge H(p).

For p=L_1 L_2 L_3, let A be the matrix of the three linear forms. Since det Hess(x y z)=2xyz, the Hessian chain rule gives

    H(p)=2 det(A)^2 p.

This remains true when A is singular. Consequently B(p)=0 on the complete two-multiplication cubic model.

B is homogeneous of coefficient degree4. Its 45 coordinate equations lie in H_4^*, where dim H_4=binom(13,4)=715. The product-parameter coefficient matrix M has shape680x715. The equation matrix Bmat has shape45x715. Direct integer multiplication verifies

    M Bmat^T = 0.

Modulo the prime1000003, the ranks are680 and35. Since rank_Q M<=680 and ker_Q M has dimension35, these imply exact characteristic-zero ranks680 and35. The equations give the full degree-four annihilator of the product-cubic copy span. Its classical irreducible type is S_(7,3,2) C^3, dimension35.

Let the linearization be mathcal B(p^tensor4)=p wedge H(p). Choose Fischer norms on cubic monomials, induced tensor norms on Sym^4(W), and

    ||e_i wedge e_j||^2 = ||e_i||^2 ||e_j||^2.

The det^2 character in the covariance law has norm1. An exact45x45 rational Gram calculation gives

    mathcal B^dagger mathcal B = 72 P_(7,3,2).

For p=x^3+y^3+z^3,

    H(p)=216xyz,
    ||p||_F^2=18,
    <p^4,P_(7,3,2)p^4>/||p||_F^8 = 1/9.

Thus the complete finite chain is explicit: gate budget -> cubic product structure -> coefficient equation -> representation module -> positive projection -> target nonzero.

Classical source: Yonghui Guan, "Brill's equations as a GL(V)-module", arXiv:1508.02293, https://arxiv.org/abs/1508.02293 . The module and underlying geometry are established invariant theory, not a new claimed theorem.

Artifacts: code/operator_chow_hessian.py; results/operator_chow_hessian.json.

## 5. The actual permanent violates exactly the same certificate

Use the rational linear substitution

    X = [[x,y,z],[z,x,y],[-2y,z,x]].

Directly expanding the six permutations gives

    per(X) = x^3-2y^3+z^3.

The xyz terms cancel. For this restricted permanent, the same B certificate has an explicit coefficient of absolute value432 and

    <p^4,P_(7,3,2)p^4>/||p||_F^8 = 1/18.

Linear substitution preserves the multiplication budget. Thus the pullback of B is an explicit coefficient-degree4 equation on W_(9,3) vanishing on every two-multiplication cubic but not on per_3.

It proves MC(per_3)>=3. This is weaker than the known Hessian lower bound5 and provides no asymptotic advance. Its purpose is to close both sides with the same certificate, on an actual permanent rather than only a separate target form.

## 6. Exact Foulkes saturation triage

For q=product_(a=1)^d ell_a in three variables, construct its exact coefficient map at D output copies. Canonical source row symmetrization gives the usual Foulkes--Howe product map, up to invertible diagonal normalization. Ranks modulo1000003 give:

| d | D | Parameter coefficient matrix | Exact Q-rank | Consequence |
|---:|---:|---:|---:|---|
| 3 | 3 | 220x220 | 220 | No degree3 equations for ternary product cubics |
| 3 | 4 | 680x715 | 680 | Exactly35 degree4 equations |
| 4 | 3 | 715x680 | 680 | Three-copy span of ternary quartic products is already full |

Every quartic product uses three multiplications. Therefore the full ternary-quartic MC>=3 model already has no degree3 annihilator. This rules out a plausible next finite case before any expensive search for balanced words.

Artifacts: code/operator_chow_foulkes.py; results/operator_chow_foulkes.json.

## 7. Relevant recent primary literature and methodological connection

The primary source

https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex

states and proves that the canonical map Sym^b(Sym^a V)->Sym^a(Sym^b V) is surjective for b>=a(a-1), uniformly in dimV. Its proof uses Fischer-adjoint oscillator transfers D=sum Y_i partial_U_i and E=D^dagger, with

    ||Dh||^2-||Eh||^2=(p-q)||h||^2

on U/Y bidegree(p,q). Positive weight gives injectivity, and a sequence of such shifts propagates vanishing identities. This is an exact instance of the proposed function/representation/operator mechanism in plethysm.

In our notation its adjoint implies that the Chow_d D-copy span is full when d>=D(D-1). For m>=d-1 this is an additional degree barrier. It is asymptotically weaker than the cheap-Waring budget barrier in that regime, so it should be included as a methodological precedent, not promoted as an improved VP/VNP obstruction.

Web references seen by this branch: turn242view0 / turn247view0 for the primary preprint; turn245academia24 for Guan. The root must open these primary URLs itself if citing them under root-source rules.

## 8. What remains open

The finite certificates above are classical geometric modules at fixed budget. They do not identify a sequence of kernels excluding permanent at arbitrary polynomial budgets. The locality theorem also shows that bounded-word searches without global projectors cannot serve that goal once m dominates their locality times ell(d).

The next mathematically meaningful positive target is a growing interaction-order coefficient relation derived from coherent source-flow images, not just their available irreducible types. It must survive shared parameters and the union of all legal topologies, and the same relation must have a controlled nonzero permanent evaluation.

## 9. Intrinsic equation degree equals minimum annihilator locality

This abstracts the locality observation and the finite calibrations. Let X be a complex algebraic cone in W, and let

    a(X)=min{r>=1 : I_r(X) !=0}.

If X has no equations, put a(X)=infinity. For D>=a(X), the minimum interaction order of a nonzero operator B on H_D satisfying B q^D=0 for every q in X is exactly a(X).

Lower bound: if B is r-copy-local, its coherent kernel factors as above. For generic w, the factor <w,q> does not vanish identically on any irreducible component of X. Thus b_r(w,q) is a degree-r equation on X. If r<a(X), it is zero. Polynomiality extends this to every w, so B=0.

Upper bound: choose a nonzero v in H_a representing an equation of degree a. The positive operator |v><v| annihilates q^a for every q in X. Sum its copies over all a-subsets of D output registers, then compress to H_D. Each local term annihilates q^D on X. The resulting positive operator is nonzero because the equation is nonzero on some q in W and its diagonal coherent expectation is proportional to ||q||^(2(D-a)) |Phi_v(q)|^2.

This is an exact equivalence, not a lower bound on the complexity of describing an operator. Efficient global formulas can have large interaction order.

For ternary product cubics, the exact ranks above show a(X)=4: there are no cubic equations, hence no lower-degree equations by multiplication, and the35 quartic equations exist. Therefore every nonzero annihilator on H_D, D>=4, has interaction order at least4; the lifted Brill witness attains4. This proves that the rank35 projector on H_4 is genuinely four-copy, without needing to enumerate its enormous local-operator space.
