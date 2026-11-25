# Round 5: permanent geometry, critical-scheme audit, and an unconditional gradient-slice input

**Author of this branch:** target5. **Field:** C. **Status:** the statements marked proved below have full reconstructed arguments; no novelty is claimed. The original general VP versus VNP question remains open. The main external inputs are attributed explicitly. This file audits the dimension branch of Xie (2026) and reconstructs Guo (2026), Sections 2–5. It does **not** certify the separate OpenAI/Lean-dependent stronger slice in Guo, Section 6.

## 1. Notation and branch conclusions

For a nonzero homogeneous form p of degree d in N essential variables, write

\[
\rho(p)=\min\sum_{e=1}^d\dim U_e,
\qquad
\mu(p)=\rho(p)-N-1,
\]

with the same coherent graded spaces and all-lift convention as SHARED_OBJECTS.txt. Let

\[
\kappa(p)=\operatorname{codim}_{\mathbb A^N}\operatorname{Crit}(p),
\qquad
\operatorname{Crit}(p)=V(\partial_1p,\ldots,\partial_Np).
\]

Principal conclusions:

1. The key dimension proof in Ying Xie, arXiv:2609.27320v1, reconstructs correctly over C. It proves
   \[
   \dim V_h(a,b)=\max(a,b)(h-1)
   \]
   for proper subpermanent size h. In particular
   \[
   \kappa(\operatorname{per}_n)=2n,
   \qquad \operatorname{str}(\operatorname{per}_n)=n.
   \]
   This is an existing theorem with an independently reconstructed proof in this branch, not a new claim inferred from its abstract.
2. The root's disjoint-band ideal argument is sound. Its permanent consequence is
   \[
   \mu(\operatorname{per}_n)\ge n\lfloor\log_2(n-1)\rfloor.
   \]
   It concerns homogeneous coherent internal-state cost. By itself it is not an asymptotic ordinary-circuit lower-bound improvement.
3. The GGIL2022 low-degree-subvariety method cannot by itself strengthen every permanent band beyond n: the permanent hypersurface already contains codimension-n linear spaces.
4. A hoped-for large local critical-scheme multiplicity at every top-dimensional permanent critical component is false. On a concrete nonempty open subset of the two-zero-row component, the gradient ideal is precisely the reduced row ideal. A complete proof is given in Section 5.
5. Guo, arXiv:2609.29568v2, Sections 3–5, gives a fully reconstructible affine gradient slice of the permanent with
   \[
   D=(1/4-o(1))n^2,
   \qquad \log_2 e=(1-o(1))\log_2\log_2n.
   \]
   Its origin-only property is proved in Sections 7–9 below. This is a substantially better geometric input for the root/cost5 forward–reverse quadratic-state bridge than the native codimension 2n. The branch does not assume affine monotonicity of rho.

## 2. Primary sources and scope of audit

### Xie2026

Ying Xie, **Dimensions of permanental varieties in arbitrary size**, arXiv:2609.27320v1 [math.AC], 23 September 2026.

Primary full text: https://arxiv.org/html/2609.27320v1

Audited: Lemmas 2.1–2.3; Theorem 1.1, square and rectangular proofs in Section 3; Corollary 1.2; Corollary 6.2. No flaw was found in these arguments. The radical complete-intersection branch, Sections 4–5, was read but is not needed or promoted to an independent certified dependency here.

### BCMV2024

Ada Boralevi, Enrico Carlini, Mateusz Michałek, Emanuele Ventura, **On the codimension of permanental varieties**, arXiv:2402.17839v2.

Primary full text: https://arxiv.org/html/2402.17839v2

Role: confirms the prior dimension problem, its maximal-permanent complete-intersection conjecture, low-size results, torus geometry, and the distinction between codimension in the ambient affine matrix space and in the permanent hypersurface. It is not needed once the Xie dimension proof is reconstructed below.

### Guo2026

Jizhou Guo, **An n^2 log log n Lower Bound for Permanent Circuits with Valid Division**, arXiv:2609.29568v2 [cs.CC], 8 October 2026.

Primary full text: https://arxiv.org/html/2609.29568v2

Audited: the deletion recurrence; shared coefficient-space incidence ring; finite-module reduction; root-of-unity block construction; projective-avoidance slice; asymptotic parameter choice. These furnish a self-contained geometric slice reconstruction after standard projective dimension/Noetherian-ring facts. Its ordinary valid-division lower bound is an existing result, not this round's result. Guo's Section 6 depends on a separate manuscript and named formal declarations; it is not used here.

### GGIL2022

Fulvio Gesmundo, Purnata Ghosal, Christian Ikenmeyer, Vladimir Lysikov, **Degree-Restricted Strength Decompositions and Algebraic Branching Programs**, FSTTCS 2022, LIPIcs 250, 20:1–20:15, DOI 10.4230/LIPIcs.FSTTCS.2022.20.

Primary PDF: https://drops.dagstuhl.de/storage/00lipics/lipics-vol250-fsttcs2022/LIPIcs.FSTTCS.2022.20/LIPIcs.FSTTCS.2022.20.pdf

Audited: Proposition 6; Theorem 12; Theorem 14. Its strength-to-ABP transfer is specific to ABP layers. It is not an unmodified transfer for general shared circuits.

## 3. Reconstructed Xie dimension proof

### 3.1 Highest-part dimension lemma

Let f_1,...,f_s be polynomials in variables y_1,...,y_a,z_1,...,z_b. Give y weight 1 and z weight 0. Let q_i be the nonzero highest y-degree part of f_i, omitting zero f_i. Then

\[
\dim V(f_1,\ldots,f_s)\le\dim V(q_1,\ldots,q_s).
\tag{X1}
\]

To prove this, let Z be an irreducible component of the left-hand variety, with dimension r. In A^{a+b+1}, close the image

\[
\{(ty,z,t):(y,z)\in Z,\ t\ne0\}.
\]

Its closure Z' is irreducible of dimension r+1. Its t=0 fiber is nonempty: for any fixed point (y,z) of Z, the scaling curve has limit (0,z,0). The function t is nonzero and noninvertible on the affine domain of Z'. The principal ideal theorem gives a component of the zero fiber of dimension at least r; the dimension formula over a field justifies this numerical statement. If a_i is the y-degree of f_i, then t^{a_i}f_i(y/t,z) vanishes on Z' and restricts to q_i at t=0. Hence the zero fiber lies inside V(q_1,...,q_s), proving (X1).

Zero-weight variables cause no problem: their values remain fixed on the scaling curve. The same argument is applicable after specializing them, which is the second use below.

### 3.2 Normalized pivot and cubic border identity

On a nonzero-entry chart, permute rows/columns and scale the pivot row so that

\[
X=\begin{pmatrix}Y&u\\v^{\mathsf T}&1\end{pmatrix}.
\]

The original chart is G_m times this normalized chart. For row/column sets A,B of the same size set p_{A,B}=per Y[A,B], including p_{empty,empty}=1. If P_{A,B} is the permanent after adjoining the pivot row and column, direct expansion gives

\[
P_{A,B}=p_{A,B}+\sum_{i\in A,j\in B}u_i v_j
p_{A\setminus\{i\},B\setminus\{j\}}.
\tag{X2}
\]

For |A|=h-1, |B|=h, let R_{A,B} use the pivot row but omit its column. Then

\[
\sum_{j\in B}v_jP_{A,B\setminus\{j\}}-R_{A,B}
=2\sum_{i\in A,\{j,\ell\}\subset B}u_i v_jv_\ell p_{A\setminus\{i\},B\setminus\{j,\ell\}}.
\tag{X3}
\]

Indeed, the first terms from (X2) sum to R. In every remaining term the two distinct selected columns occur in both orders, so their equal positive contributions add to 2. There is a transposed identity with two u's and one v. This is exactly where characteristic 2 is excluded and where determinant signs would instead cancel.

### 3.3 Border support model

For k>=2, impose in A^{2k}

\[
u_i v_jv_\ell=0\ (j\ne\ell),\qquad u_i u_{i'}v_j=0\ (i\ne i').
\tag{X4}
\]

If u=0 or v=0, one has a k-dimensional coordinate space. If both are nonzero, each has support size at most 1, so the resulting coordinate pieces have dimension at most 2. Thus the zero locus has dimension k.

### 3.4 Simultaneous induction for square matrices

Let V_h(n,n) be the zero locus of all h-by-h permanents, with 1<=h<n. We prove

\[
\dim V_h(n,n)=n(h-1).
\tag{X5}
\]

The h=1 case is immediate. In the pivot chart put

\[
m=n-1,\quad r=h-2,\quad k=n-h+1=m-r\ge2.
\]

The normalized ambient dimension is m^2+2m. Give Y weight 1 and u,v weight 0. The leading parts of the bordered h-permanents are all (h-1)-permanents of Y. The cubic expressions from (X3) are themselves Y-homogeneous of degree h-2. By (X1), the normalized chart is bounded in dimension by the locus W defined by

\[
Y\in V_{h-1}(m,m),\qquad C_{A,B}=C^{\mathsf T}_{A,B}=0,
\tag{X6}
\]

where C is the sum on the right of (X3), without the factor 2.

First fix Y for which some r-by-r permanent c=p_{R,T} is nonzero. For r=0 take c=1. Also fix the 2r coordinates u_i (i in R), v_j (j in T). There remain k coordinates of each border vector. Choose i outside R and distinct j,ell outside T. In C_{R union {i},T union {j,ell}}, the top degree in these remaining border coordinates is precisely

\[
c\,u_i v_jv_\ell.
\]

All other terms use at least one fixed border coordinate and therefore have degree at most 2. The transpose gives c u_i u_{i'}v_j. A second use of (X1), now after specializing Y and the fixed border coordinates, together with (X4), bounds the remaining fiber dimension by k. Restoring the 2r free fixed coordinates gives

\[
\dim W_Y\le2r+k=2m-k.
\]

Inductively, the base V_{h-1}(m,m) has codimension mk. Consequently the part of W under consideration has codimension at least mk+k=nk in the normalized ambient space.

For h>=3, the remaining base has all r-by-r permanents zero, hence lies in V_{h-2}(m,m). It has codimension m(k+1). Even freeing every border coordinate gives this same codimension in the normalized ambient space, and

\[
m(k+1)-nk=m-k=h-2\ge0.
\]

For h=2 the nonzero empty permanent covers the entire base, so there is no remaining case. Therefore each normalized pivot chart has dimension at most m^2+2m-nk. Restoring the nonzero pivot adds 1 and yields

\[
\dim V_h(n,n)\le n^2-nk=n(h-1).
\]

Every nonzero matrix lies in such a chart; the origin cannot increase the maximum dimension. The opposite inequality follows from matrices supported on any h-1 rows. This proves (X5).

### 3.5 Rectangles, permanent critical codimension, and strength

Assume a<=b and h<b. Adjoin b-a zero rows to embed V_h(a,b) into V_h(b,b). This gives dimension at most b(h-1); matrices on h-1 chosen rows attain that value. Thus the rectangular statement follows.

For p=per_n, the partial derivative in x_{ij} is the complementary (n-1)-permanent. These exhaust all such subpermanents, and (X5) gives

\[
\dim\operatorname{Crit}(\operatorname{per}_n)=n(n-2),
\qquad \kappa(\operatorname{per}_n)=2n.
\tag{X7}
\]

If p=sum_{i=1}^s A_iB_i with homogeneous positive-degree factors, all derivatives vanish on V(A_1,B_1,...,A_s,B_s). This nonempty cone has codimension at most 2s. Hence str(p)>=ceil(kappa(p)/2). Row expansion of per_n uses exactly n products, so

\[
\operatorname{str}(\operatorname{per}_n)=n.
\tag{X8}
\]

**Audit status:** no unproved external permanental dimension assertion remains in the reconstruction of (X7)–(X8), beyond the elementary algebraic-geometry facts explicitly used in (X1). This is an independently checked proof of an existing result. It does not certify every theorem in Xie's paper.

## 4. Band consequences and the degree-restricted limitation

For t>=2 with 2t-2<d, let

\[
I_t=(U_t,U_{t+1},\ldots,U_{2t-2}),
\qquad r_t=\sum_{e=t}^{2t-2}\dim U_e.
\]

The base band is contained in I_t. For e>=2t-1, every split e=a+b has one child of degree at least t; induction gives U_e subset I_t. Thus p=sum_{i=1}^{r_t}q_i g_i with q_i chosen from the band and g_i homogeneous of positive degree. The critical-locus argument gives

\[
r_t\ge\left\lceil\frac{\kappa(p)}2\right\rceil.
\]

Disjoint bands [2^j+1,2^{j+1}], j=0,...,L-1, L=floor(log_2(d-1)), therefore give

\[
\mu(p)\ge L\left\lceil\frac{\kappa(p)}2\right\rceil.
\tag{B1}
\]

For per_n this is nL. All intermediate spaces remain common and charged. No canonical lift, set-multilinearity reduction, or independent choice of band marginals is used.

The baseline rho<=2 HMC+1 and rho=E+mu+1 transfer (B1) directly to

\[
\mathrm{HMC}(p)
\ge\left\lceil\frac{E(p)+\lceil\kappa(p)/2\rceil L}{2}\right\rceil.
\tag{B2}
\]

In particular, HMC(per_n)>=ceil((n^2+nL)/2). This remains a homogeneous-only additive refinement of the essential-variable baseline. The standard O(d^2) homogenization loses this ordinary-MC improvement. An earlier gate-type counting detour in this branch gave a weaker formula and has been removed; (B2) is the correct immediate transfer to use.

For a band B, define str_B(p) as the minimum number of products in a decomposition with one factor's degree lying in B. Then r_B>=str_B(p) is exact. A useful stronger str_B(per_n) lower bound has **not** been proved here.

GGIL Theorem 14 has the following mixed-band variant. If V(p) contains no irreducible subvariety of ambient codimension at most c and degree less than s, and all band generators have degree at most b, then

\[
\operatorname{str}_B(p)\ge
\min\{c+1,\lceil\log_b s\rceil\}.
\tag{B3}
\]

Proof: if p lies in an ideal generated by r<=c such forms, any component of its common zero locus has codimension <=r and degree <=b^r by height and Bézout. It lies in V(p), so b^r>=s. This proves (B3).

For permanent, V(per_n) contains the linear subspace where a chosen row is zero. Its codimension is n and degree is 1. Therefore no nontrivial low-degree absence hypothesis with c>=n can hold, and (B3) alone cannot improve the band lower bound beyond n. The difficulty is scheme-sensitive ideal membership p in (q_1,...,q_r), rather than just support containment V(q_1,...,q_r) subset V(p).

## 5. Exact counterexample to universal critical-scheme multiplicity amplification

Write the first two rows of an n-by-n matrix as u=(u_1,...,u_n), v=(v_1,...,v_n), and the remaining (n-2)-by-n block as Y. Row expansion gives the exact identity

\[
\operatorname{per}_n(X)=u^{\mathsf T}C(Y)v,
\quad
C_{jk}(Y)=
\begin{cases}
\operatorname{per}Y_{\widehat{j,k}},&j\ne k,\\
0,&j=k.
\end{cases}
\tag{M1}
\]

Consequently

\[
\nabla_u p=C(Y)v,
\qquad \nabla_v p=C(Y)^{\mathsf T}u,
\qquad \partial_{Y_{ab}}p\in(u_1,...,u_n,v_1,...,v_n).
\]

On the open set det C(Y) !=0, both u and v can be recovered as polynomial combinations of these derivatives after localizing at det C. Therefore the localized gradient ideal is exactly

\[
(\partial p)[1/\det C]=(u,v)[1/\det C].
\tag{M2}
\]

This open set is nonempty: at Y with every entry 1,

\[
C(Y)=(n-2)!(J_n-I_n),
\qquad
\det C=((n-2)!)^n(n-1)(-1)^{n-1}\ne0.
\tag{M3}
\]

For n=2 the empty permanent convention gives the same conclusion. Thus the two-zero-row critical component is generically reduced, its local critical-scheme multiplicity is 1, and its codimension is 2n. The transverse Hessian is

\[
(n-2)!\begin{pmatrix}0&J_n-I_n\\J_n-I_n&0\end{pmatrix},
\]

of rank 2n. The other Hessian blocks vanish at u=v=0.

This is a concrete obstruction: any candidate lower-bound argument requiring **every** largest-dimensional critical component of permanent to carry large local scheme length is false. A more selective scheme invariant might still be useful, but must explicitly avoid this reduced component rather than assume its absence.

### 5.1 All ideal-power generator counts and higher-jet calibration

The same limitation has an exact all-order form. For a homogeneous p define

\[
\sigma_k(p)=\min\{s:\ p\in J^k,\ J\text{ a proper homogeneous ideal generated by }s\text{ forms}\}.
\]

The coherent5 branch introduced sigma_2 as a candidate extracted from a common-state argument. Here the permanent side can be calculated for every k:

\[
\boxed{\sigma_k(\operatorname{per}_n)=kn\qquad(2\le k\le n).}
\tag{M4}
\]

For the lower bound, p in J^k implies every derivative of order k-1 lies in J: every product-rule term leaves at least one of the k ideal factors undifferentiated. For permanent, those derivatives exhaust all (n-k+1)-subpermanents, together with some zero derivatives. By (X5), their zero locus has codimension

\[
n[n-(n-k+1)+1]=kn.
\]

Thus the height theorem gives s>=kn. Conversely choose J generated by the entries in any k rows. Every permanent monomial contains one variable from each such row, so per_n belongs to J^k and J has kn generators. This proves (M4). The k=1 exception must not be suppressed: sigma_1(p)=1 for every nonzero p, and Xie's proper-subpermanent theorem does not apply to h=n.

Even the corresponding derivative schemes have a generically reduced linear component. Set the first k rows to zero and every entry in the other rows to 1. Fix one of the zero rows i. Differentiate once in each of the other k-1 zero rows, choosing distinct columns whose set is S, |S|=k-1. The result is exactly linear in row i:

\[
\sum_{j\notin S}u_{ij}\operatorname{per}Y_{\widehat{S\cup\{j\}}}.
\]

At the all-ones Y point it becomes (n-k)!sum_{j notin S}u_{ij}. The vectors 1_{[n] minus S} span C^n: comparing S=T union {a} and S'=T union {b}, where |T|=k-2, gives e_b-e_a, while any one complement vector has coordinate sum n-k+1 !=0. Choose n independent such vectors for each zero row. The resulting coefficients remain invertible on a nonempty Y-open subset. Therefore these selected derivatives generate the k-row ideal there. All order-(k-1) derivatives already lie in that row ideal, so the localized derivative ideal is exactly the reduced row ideal.

Thus sigma_k, even with k growing, is at most n^2 for permanent, and the most direct local higher-jet thickness invariant can equal 1 on a largest-dimensional component. Any stronger scheme method must preserve extra joint/state/generator-degree structure.

The root/coherent5 profile valuation gives the precise necessary conditions: if a subset S of grades forces every legal recursive expression of output degree n into the k-th power of the ideal generated by the selected states, then sum_{e in S}r_e>=kn. Even the collection of **all** such jet-codimension inequalities admits the formal polynomial-width profile

\[
r_1=n^2,\qquad r_e=n^2\ (2\le e\le n-1),\qquad r_n=1.
\tag{M5}
\]

Indeed, to force ideal order k>=2, S cannot consist solely of output grade n; it must contain a lower grade, whose width is already n^2>=kn for k<=n. Thus every such necessary inequality holds, while total profile width is O(n^3). This does **not** assert that the profile has an actual realization computing permanent. It proves only that these necessary scalar/profile inequalities alone cannot exclude every polynomial state budget. The actual transition tensors and simultaneous polynomial identities retain essential information.

For comparison, the determinant critical locus is the rank<=n-2 determinantal variety, of codimension 4. At a rank n-2 point its transverse quadratic form has Hessian rank 4. For the Fermat form sum_i x_i^d, the critical scheme is supported at the origin with length (d-1)^N, yet the polynomial has an explicit O(N log d) repeated-power circuit. For q_N^a, a>=2, the critical support includes the quadric q_N=0 and its generic scheme thickness grows with a, while repeated squaring makes powers cheap. Thus large length alone must be converted logarithmically and must account for reuse.

For scalar iterated matrix multiplication with fixed matrix width w, setting two adjacent matrix factors to zero makes every first derivative zero. Thus its critical codimension is at most 2w^2, independent of the number of factors. This makes it a useful control for native critical-codimension band bounds.

## 6. Matching-minor polynomial and exact deletion recurrence

Let X be a t-by-s variable matrix and

\[
M_{t,s,d}(X)=\sum_{|I|=|J|=d}\operatorname{per}(X_{I,J}),
\qquad 3\le d\le\min(t,s),\quad q=d-1.
\tag{G1}
\]

This is the weighted sum of size-d bipartite matchings. Set M_0=1 and M_l=0 for l<0. Fix a column a, write u_i=x_{ia}, and for a deleted row set S define

\[
F_{l,S}=M_l(X_{\widehat S}),
\qquad
G_{l,S}=M_l(X_{\widehat S,\widehat a}).
\]

Splitting by use of column a gives F=(I+U)G, where

\[
(UG)_{l,S}=\sum_{j\notin S}u_jG_{l-1,S\cup\{j\}}.
\]

The operator U is nilpotent on this finite degree range, and

\[
(U^rF)_{l,S}=r!\sum_{J\subset[t]\setminus S,\ |J|=r}u_J F_{l-r,S\cup J}.
\]

Since partial_{ia}M=G_{q,{i}}, inversion of I+U gives

\[
\partial_{ia}M_{t,s,d}=
\sum_{r=0}^q(-1)^r r!\sum_{J\subset[t]\setminus\{i\},\ |J|=r}
u_J M_{q-r}(X_{\widehat{\{i\}\cup J}}).
\tag{G2}
\]

The r=q term is (-1)^q q! e_q(u_1,...,u_{i-1},u_{i+1},...,u_t). Exact sparse expansion verifies this identity in the finite cases listed in the code results; the nilpotent-operator inversion proves it for all sizes.

## 7. Shared coefficient incidence and the critical-dimension bound

At row deletion size h, 1<=h<d, the shared coefficient vector is

\[
A_S=M_{d-h}(X_{\widehat S}),\quad |S|=h.
\]

If w_I is the total matching weight using exactly a (d-h)-subset I of rows, then

\[
A_S=\sum_{I\cap S=\varnothing}w_I.
\]

Therefore A belongs to the image of the disjointness matrix with rows indexed by h-subsets and columns by (d-h)-subsets. Its rank r_h obeys

\[
r_h\le\min\left\{\binom th,\binom t{d-h}\right\},
\quad
R_{t,d}=\sum_{h=1}^{d-1}\min\left\{\binom th,\binom t{d-h}\right\}.
\tag{G3}
\]

Choose coordinates z_{h,1},...,z_{h,r_h} on an abstract copy of each such image and replace the shared coefficient vectors in (G2) by these linear reconstructions. Write Q_{ia}(u^{(a)};z) for the resulting polynomial. Its highest u-degree is q, with term (-1)^q q! e_q(u^{(a)}\setminus u_i^{(a)}).

Define the incidence ring

\[
\widetilde A=\mathbb C[z,u^{(a)}_i]/(Q_{ia}).
\]

Substituting each z by its actual coefficient function and u by the corresponding matrix column gives a surjection from this incidence ring onto the coordinate ring of Crit(M). The common z is essential: choosing a separate coefficient vector for each column would multiply the parameter cost by s.

Adjoin abstract parameters y_{a,j} for 1<=j<q and map y_{a,j} to e_j(u^{(a)}). The resulting parameter ring is

\[
B=\mathbb C[z][y_{a,j}:1\le a\le s,\ 1\le j<q].
\]

We prove tilde A is finite over B. For a fixed column, the Q equations express

\[
E_i:=e_q(u\setminus u_i)=P_i(u;z),\quad\deg_uP_i\le q-1.
\]

Since every squarefree monomial of degree q is omitted by t-q indices,

\[
e_q(u)=\frac{1}{t-q}\sum_i E_i
=\frac{1}{t-q}\sum_iP_i(u;z).
\tag{G4}
\]

The factor t-q=t-d+1 is nonzero in characteristic zero. The identity

\[
e_q(u\setminus u_i)=\sum_{j=0}^q(-u_i)^{q-j}e_j(u)
\]

now gives

\[
(-1)^q u_i^q=
P_i(u;z)-\sum_{j=1}^{q-1}(-u_i)^{q-j}y_{a,j}
-\frac1{t-q}\sum_lP_l(u;z).
\tag{G5}
\]

The right side has total u-degree at most q-1 with coefficients in B. Multiplying (G5) by any monomial reduces total u-degree, so the monomials

\[
\prod_{i,a}(u_i^{(a)})^{\nu_{ia}},\qquad0\le\nu_{ia}<q,
\]

span tilde A over B. Thus

\[
\dim\operatorname{Crit}(M_{t,s,d})
\le\dim\widetilde A
\le\dim B
\le R_{t,d}+s(d-2).
\tag{G6}
\]

This finite-module argument is exact, retains common coefficients, and does not assume independence of actual coefficient functions. Replacing them by abstract coordinates only enlarges the incidence variety and therefore gives the correct direction of the dimension bound.

## 8. Root-of-unity affine permanent specialization

Let b>=1 and partition r=bt rows into blocks R_1,...,R_b of size t. Fix a primitive d-th root of unity zeta and put theta=(-1)^{d+1}2^d. Construct an r-by-(r-d) constant matrix U from:

* t-d copies of 1_{R_h} for each h;
* for each h=2,...,b and j=0,...,d-1, the column 1_{R_1 union ... union R_{h-1}}+2 zeta^j 1_{R_h}.

The column count is b(t-d)+(b-1)d=bt-d=r-d. For an r-by-s variable matrix X form

\[
\mathcal B(X)=\begin{pmatrix}X&U\\\mathbf1&0\end{pmatrix},
\tag{G7}
\]

where the bottom all-ones block has s-d rows. The order is n=r+s-d=bt+s-d.

Work in the square-zero algebra C[z_1,...,z_r]/(z_i^2), put y_h=sum_{i in R_h}z_i and Y_h=y_1+...+y_h. The product of U's column forms equals

\[
\left(\prod_hy_h^{t-d}\right)
\prod_{h=2}^b\left(Y_{h-1}^d+\theta y_h^d\right),
\tag{G8}
\]

because product_{j=0}^{d-1}(Y+2zeta^j y)=Y^d+theta y^d.

We claim (G8) equals

\[
\sum_{h=1}^b\lambda_h y_h^{t-d}\prod_{g\ne h}y_g^t,
\quad
\lambda_1=\theta^{b-1},\quad
\lambda_h=\theta^{b-h}(1+\theta)^{h-2}\ (h\ge2).
\tag{G9}
\]

Induction explanation: after processing the first h-1 blocks, each surviving term has every old block filled to exponent t except one deficient by d. In multiplying by Y_{h-1}^d, the only nonzero monomial fills this one deficient block; every term putting a positive additional exponent in a full block vanishes. It creates a new deficient h-th block with coefficient equal to the sum of the old lambda's. The theta y_h^d term instead fills the new block and preserves an old deficiency, multiplying old coefficients by theta. Thus the new last coefficient is (1+theta)^{h-2}, and the displayed recurrence follows. All lambda's are nonzero in characteristic zero.

For any omitted d-subset I of rows, the permanent of the complementary (r-d)-square submatrix of U is the coefficient of z_{I^c} in this product. Since y_h^j=j!sum_{|J|=j,J subset R_h}z_J, that permanent is zero unless all omitted rows lie in one block R_h; then it equals lambda_h(t-d)!(t!)^{b-1}.

Expand per B(X) along the bottom s-d all-one rows. Every matching uses exactly d X entries in the top r rows, giving

\[
\operatorname{per}\mathcal B(X)
=(s-d)!\sum_{|I|=|J|=d}
\operatorname{per}U_{I^c}\operatorname{per}X_{I,J}.
\]

Hence

\[
\operatorname{per}\mathcal B(X)
=c\sum_{h=1}^b\lambda_h M_{t,s,d}(X_{R_h,[s]}),
\quad c=(s-d)!(t-d)!(t!)^{b-1}\ne0.
\tag{G10}
\]

The right side is a homogeneous degree-d polynomial P in m=bts variables, despite being an affine restriction of the homogeneous degree-n permanent. Its summands involve disjoint variable blocks. Therefore its critical locus is the product of the block critical loci and

\[
\dim\operatorname{Crit}(P)
\le\Delta:=b[R_{t,d}+s(d-2)].
\tag{G11}
\]

## 9. Projective avoidance and the exact origin-only gradient slice

Suppose D=m-Delta>0. The homogeneous critical cone has projectivization of dimension at most Delta-1. A general projective (D-1)-plane in P^{m-1} avoids it because (D-1)+(Delta-1)<=m-2. Choose an injective linear map W:C^D->C^m representing such a plane. Then grad P(Wx)!=0 for x!=0.

Its coordinates are homogeneous of common degree e=d-1, so they define a projective morphism

\[
\varphi:\mathbb P^{D-1}\longrightarrow\mathbb P^{m-1}.
\]

The image is closed by properness and has dimension at most D-1. A general projective linear space of codimension D avoids this image. Choose a surjective linear Q:C^m->C^D with this projective kernel. Then

\[
H(x):=Q\nabla P(Wx)
\quad\text{has degree }e=d-1,
\qquad H^{-1}(0)=\{0\}.
\tag{G12}
\]

At x=0 the equality H(0)=0 holds because e>=2. For x!=0, both avoidances prove nonvanishing. The case D=m is included: first Crit(P) is just the origin, W can be an isomorphism, and Q has trivial kernel.

Write the affine map in (G7) as B+TX, where T is the linear placement map. By the chain rule,

\[
\nabla P(X)=T^{\mathsf T}\nabla\operatorname{per}_n(B+TX),
\]

and hence

\[
\boxed{
H(x)=Q T^{\mathsf T}\nabla\operatorname{per}_n(B+TWx),
\quad
D=b[s(t-d+2)-R_{t,d}],\quad e=d-1.
}
\tag{G13}
\]

This is the exact input needed by the root/cost5 gradient-graph state argument. It concerns the gradient of the original permanent after an affine restriction. No claim rho(P)<=rho(per_n) is needed or made.

For completeness, the finite-map degree used in subsequent Bézout arguments is e^D. Indeed, for homogeneous H_1,...,H_D of common degree e with only the origin over zero, they form a homogeneous system of parameters and a regular sequence in C[x_1,...,x_D]. The quotient Hilbert series is (1-t^e)^D/(1-t)^D and length is e^D. Lifting a homogeneous basis of this quotient gives a finite free module over C[H_1,...,H_D] by degree induction and Hilbert-series comparison. Thus H is finite flat of degree e^D; in characteristic zero a general fiber has e^D distinct points. Only existence of W,Q is required for a nonuniform lower bound.

## 10. Asymptotic slice parameters and conditional state consequences

Let ell=log_2 n and lambda=log_2 ell. For all sufficiently large n choose

\[
t=\lfloor\ell-4\lambda\rfloor,
\quad d=\lfloor t/\lambda\rfloor,
\quad b=\lfloor n/(2t)\rfloor,
\quad s=n-bt+d.
\tag{G14}
\]

These satisfy 3<=d<=min(t,s), n=bt+s-d, and bt in [n/2-t,n/2]. Therefore

\[
m=bts=(1/4+o(1))n^2.
\]

Since R_{t,d}<=2^t-1<=n/ell^4 and s>=n/2,

\[
\frac{\Delta}{m}
=\frac{R_{t,d}}{ts}+\frac{d-2}{t}
\le\frac{2}{t\ell^4}+\frac1\lambda=o(1).
\]

Thus

\[
\boxed{D=(1/4-o(1))n^2.}
\tag{G15}
\]

Moreover t/ell->1, d~ell/lambda, and

\[
\boxed{
\log_2e=\log_2(d-1)
=\lambda-\log_2\lambda+o(1)
=(1-o(1))\log_2\log_2 n.
}
\tag{G16}
\]

If the root/cost5 state-graph theorem proves e^D<=2^{2mu+D}, these independently reconstructed slice parameters imply

\[
\mu(\operatorname{per}_n)
\ge\tfrac D2(\log_2e-1)
\ge(1/8-o(1))n^2\log_2\log_2n.
\tag{C1, conditional on state graph lemma}
\]

If it instead proves the stronger multi-homogeneous inequality

\[
e^D\le2^\mu\binom{\mu+D}{D},
\tag{C2, not proved in this branch}
\]

then binom(mu+D,D)<= [exp(1)(1+mu/D)]^D shows

\[
\frac\mu D+\log_2(1+\mu/D)
\ge\log_2e-\log_2(\exp(1)).
\]

Since the right side tends to infinity, this implies mu/D >=log_2e-O(log log e) and therefore

\[
\mu(\operatorname{per}_n)
\ge(1/4-o(1))n^2\log_2\log_2n.
\tag{C3, conditional on C2}
\]

These consequences are written conditionally because the forward–reverse state equations and multi-homogeneous Bézout accounting belong to the root/cost5 proof. Their geometric input (G13)–(G16) is fully reconstructed here. The distinction between a homogeneous state lower bound and Guo's existing ordinary valid-division bound must remain explicit.

The same block family has a built-in ceiling. Positivity D>0 implies R_{t,d}<s(t-d+2)<=tn<=n^2. With h=floor(d/2), R_{t,d}>=binom(t,h)>=binom(d,h)>=2^d/(d+1). Thus d=O(log n). Also m<= (n+d)^2/4=(1/4+o(1))n^2. Therefore these particular critical-dimension block bounds have log e<=log log n+O(1). Obtaining an n^2 log n state lower bound by this route requires a different geometric slice or a sharper critical-locus mechanism, not only optimizing b,t,s.

## 11. Exact verification files and limitations

Run `python vp_round5/code/target5.py`.

The script writes `vp_round5/results/target5.json`. All checks use integer/rational arithmetic or exact cyclotomic integer arithmetic. Passing instances:

* 66 cubic-border/pivot identities for interior sizes up to 4;
* all 87,376 border-support pairs for k=2,...,8;
* transverse Hessian rank 2n for n=2,...,7;
* 447 exact root-of-unity complementary-minor identities, including d=2,3,4,5 and b up to 3;
* 68 matching-polynomial derivative/deletion recurrences;
* 77 rational disjointness-matrix rank calculations;
* 45 higher-jet complement-incidence rank calculations for all 2<=k<=n<=10;
* exact positive slice dimensions for an asymptotic parameter table; displayed logarithmic ratios are descriptive floating-point summaries only.

The all-size proofs are the algebraic arguments in this report. Finite checks do not establish arbitrary-size dimension, radicality, rank minimization, or a VP versus VNP separation. There is currently no proved permanent-specific band-strength lower bound asymptotically stronger than n in this branch, and no proof from this branch that mu exceeds every polynomial.
