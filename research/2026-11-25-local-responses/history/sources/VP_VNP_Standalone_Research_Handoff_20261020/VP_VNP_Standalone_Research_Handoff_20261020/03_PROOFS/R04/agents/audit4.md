# Round 4 independent adversarial audit

Status: independently derived statements and scoped counterexamples; no VP/VNP separation, no novelty claim. Field is C unless explicitly stated. MC counts nonscalar products with free affine operations; HMC restricts intermediates to homogeneous polynomials. Primary source locations are listed at the end.

## 1. Exact homogeneous degree versus essential dimension

Let p be nonzero homogeneous of degree d>=2, and let E be its number of essential linear variables, equivalently the dimension of the span of its first partial derivatives over C. Suppose a homogeneous circuit has m products. Classify products into b products of operand degrees (1,1), c products with exactly one operand of degree 1, and h products with both operand degrees at least 2. Unused/zero products may be omitted; hence b+c+h<=m.

Every dependence on input variables enters through the at most 2b+c linear operands used by these products. Since d>=2 the output adds no new degree-one term, so

    E <= 2b+c.

After the first (1,1) gate the maximal degree is 2. Additional (1,1) gates cannot increase this maximum. A gate counted by c increases the maximum by at most 1, and a gate counted by h multiplies it by at most 2. Moving each increment before each doubling only increases this upper bound. Thus

    d <= (c+2) 2^h,       c+2h <= 2m-E.

The integer optimization is exact:

    max_{c,h>=0,c+2h<=w} (c+2)2^h
       = 2^{w/2+1}                 if w is even,
       = 3*2^{(w-1)/2}             if w is odd.

For even w the maximizers are c=0 (and c=2 when w>=2); for odd w the unique optimum has c=1. Indeed for fixed parity, increasing c by 2 changes the factor (c+2)2^{-c/2} to (c+4)2^{-(c+2)/2}, which never increases it and is strictly smaller once c>0. The opposite parity leaves one unused unit and gives a weaker value.

Consequently, for E>=2 and m>=ceil(E/2),

    E even: d <= 2^{m-E/2+1};
    E odd:  d <= 3*2^{m-(E+1)/2}.

For E=1 the sharp bound is d<=2^m. All these bounds are attained: write q=sum_{i=1}^b x_{2i-1}x_{2i}; use q^{2^{m-b}} for E=2b, and (q*y)^{2^{m-b-1}} for E=2b+1. Their essential dimensions follow from linear independence of the first partials of q and q*y, preserved on taking positive powers in a domain.

### Equality structure

For E even and k=m-E/2>=1, equality degree 2^{k+1} forces every high/high gate to double the current maximum, and all linear increments to precede all doublings. There are only two possibilities:

- c=0: the first doubling creates a product Q1*Q2 of quadrics; all remaining doublings square its unique maximal register.
- c=2: the two increments produce L1*L2*Q, again a product of quadrics; remaining doublings square this unique maximum.

Hence every equality output is reducible. The case k=0 is excluded: nondegenerate quadrics can be irreducible. For E odd the corresponding core is L*Q followed by repeated squaring.

At the absolute degree maximum d=2^m the statement is stronger and immediate: gate m must use two operands of degree 2^{m-1}; only gate m-1 can have that degree. Repeating backwards yields

    p = const * (L*M)^{2^{m-1}}.

All other gates, types, output combinations, and free fan-out are covered by this argument: there is a unique register at each saturated maximum. For per_n with n=2^a>=4, essential dimension n^2 and irreducibility therefore imply

    HMC(per_n) >= n^2/2+a.

This is a homogeneous-model bound. The generic homogenization overhead does NOT transfer its additive improvement to MC.

The absolute max-degree statement, unlike the E/d tradeoff, also holds for GENERAL MC and for the projected degree-2^m component. The degree of each arbitrary affine operand is at most the largest prior degree. To reach 2^m, both leading operands must be proportional to the leading form of the unique register m-1 of degree 2^{m-1}; their product squares that leading form. Recursing proves the leading form is const*(LM)^{2^{m-1}}. Lower-degree terms and affine constants do not change it. Hence the binary K_s certificate below can give an MC bound directly in this special saturation regime; no generic homogenization division is necessary.

## 2. Independent audit of the binary cubic covariant

Write TV_r(f,g)=sum_{j=0}^r (-1)^j binom(r,j) f_{x^{r-j}y^j} g_{x^j y^{r-j}}. Let p have binary degree 2s and define

    C1=p*TV_{2s}(p,p),
    C2=TV_2(p,TV_{2s-2}(p,p)),
    K_s=(2s-1)C2-s(s+1)^2 C1.

For p=(xy)^s, direct factorial calculation gives

    c_s=TV_{2s}(p,p)=(-1)^s (2s)! (s!)^2,
    TV_{2s-2}(p,p)=t_s x^2y^2,
    t_s/c_s=-(s+1)/(4(2s-1)),
    TV_2((xy)^s,x^2y^2)=-4s(s+1)(xy)^s.

Thus K_s=0. GL2 covariance extends this vanishing to all quadratic powers q^s, since nondegenerate binary quadrics form a dense orbit up to scale. The operator has output order 2s and coefficient degree 3, so its GL2 type is (4s,2s), including the determinant character.

For s>=2 and p=x^{2s}+y^{2s}, writing F=(2s)!,

    TV_{2s}(p,p)=2F^2,
    TV_{2s-2}(p,p)=(F^2/2)x^2y^2,
    C2=2s(2s-1)F^2 p,
    K_s=6s^2(s-2)F^2 p.

It is nonzero for s>=3. At s=2 K_s is identically zero. At s=1 the second Fermat formula is invalid because TV_0(p,p)=p^2 retains diagonal terms; this does not affect the s>=3 claim. Absolute max-degree circuits with m>=3 have s=2^{m-1}>=4 and are safely in range.

In particular MC(x^{2^m}+y^{2^m})>=m+1 for m>=3, by the preceding general-MC maximum-degree argument. This is logarithmic in the degree and does not constitute a superpolynomial lower bound.

The source multiplicity of this type is floor(s/3)+1, while the target Sym^{3s}(Sym^2 C^2) has multiplicity 1. C1 is nonzero on the power locus, establishing actual pullback rank 1 in this block. Kernel dimension is therefore floor(s/3), not merely an occurrence argument.

### One extra gate destroys this low-degree certificate family

The primary theorem RSWY26 Theorem 1.4 states that the pullback from coefficients of an a-th power of a binary b-form is injective in coefficient degrees D<=b (a,b>=2). Arbitrary binary b-forms cost at most b-1 homogeneous products, by factorization over C. Their a-th powers cost at most b-1+ell(a).

For d=2^m and b=4, a=2^{m-2}, this costs m+1. Therefore all universal binary coefficient equations in D<=4 disappear at budget m+1. In particular the cubic K_s cannot remain a universal certificate one gate beyond the exact power-chain budget. This is a precise capacity statement for this low-degree sector, not for all growing D.

For higher-dimensional V the same assertion excludes two-row kernel representations in D<=b: the natural polynomial functor kernel, evaluated on C^2, detects every Schur component of length<=2. One must use this naturality argument, not assume that arbitrary restriction is injective on every vector in a high-dimensional representation. Types with more than two rows are unaffected.

## 3. Gaussian powers invalidate a k-uniform polynomial transfer for hook subspace rank

Definition: for f of degree d, let S_{d-k,1^k}(f) be the minimum R in

    f = sum_{t=1}^R A_t * product_{i=1}^k L_{ti},  deg A_t=d-k,

where each L is linear. This section audits target4's proposed obstruction to transferring this measure to arbitrary HMC with k-independent polynomial loss.

Let q_N=sum_{i=1}^N x_i^2, let d=2a, a>=1, and 1<=k<=2a-1. Put c=ceil(k/2) and h_N(j)=binom(N+j-1,j). The middle catalecticant of q_N^a is full rank h_N(a). To see this without a generic-rank assertion, for multi-indices |alpha|=|beta|=a,

    M_{alpha,beta}=partial^{alpha+beta} q_N^a
                      = a!*2^a E[G^{alpha+beta}],

where G is a standard real N-dimensional Gaussian. For alpha+beta=2gamma the left side is (2gamma)! a!/gamma!, while the Gaussian moment is (2gamma)!/(2^a gamma!). Odd coordinates vanish on both sides. M is thus a strictly positive definite real Gram matrix of distinct homogeneous monomials G^alpha. Positivity implies invertibility over C as well.

For one term A*product_{i=1}^k L_i, every order-a derivative lies in the sum, over subsets J of the differentiated linear factors, of

    (product_{i notin J}L_i) * Der_{a-|J|}(A).

Only max(0,k-a)<=j=|J|<=min(k,a) contribute. For each J,

    dim Der_{a-j}(A)
       <= min(h_N(a-j),h_N(a-k+j))
       = h_N(a-max(j,k-j))
       <= h_N(a-c).

Both degrees are nonnegative in the guarded range. This covers k>a and a=k without exception. Summing the dimensions gives the sharper intermediate bound

    rank Cat_a(A product L_i)
      <= sum_j binom(k,j) h_N(a-max(j,k-j))
      <= 2^k h_N(a-c).

Subadditivity of catalecticant rank yields

    S_{2a-k,1^k}(q_N^a)
      >= h_N(a)/(2^k h_N(a-c))
      >= (N/a)^c / 2^k.

The last inequality follows by expanding the ratio as product_{i=0}^{c-1}(N+a-1-i)/(a-i), with each numerator>=N and denominator<=a. All ranges N>=1,a>=1,1<=k<=2a-1 are valid; at a=1,k=1 this recovers the rank-N quadratic lower bound N/2.

The full Fischer spectrum also passes an independent audit. With the Fischer inner product and C_a f=f(partial)q_N^a, one has

    <u,C_a v>_F=a!2^a E[conjugate(u(G))*v(G)].

Thus C_a=E^dagger E for E f=sqrt(a!2^a)f evaluated in real Gaussian L2. The selected symmetry is O(N), not U(N). Under the Fischer decomposition into q^j H_{a-2j},

    C_a = lambda_{a,j} I,
    lambda_{a,j}=2^a a! (N/2+a-j)_j/j! >0.

Indeed, for l=a-2j and harmonic h_l, the exponential identity h_l(partial)e^{u q}=(2u)^l h_l e^{u q} gives h_l(partial)q^a=2^l a!/(2j)! q^{2j}h_l. Applying Delta^j contributes 4^j(2j)!/j! (N/2+l+j)_j, proving the formula. Zero harmonic sectors at N=1 cause no exception.

But q_N costs ceil(N/2) products over C, pairing squares as (x+iy)(x-iy), and exponentiation costs ell(a). Hence

    HMC(q_N^a)<=ceil(N/2)+ell(a).

Take even n, N=n^2, a=n/2, k=ceil(log_2 n). Every one of N,d=2a,k,m is polynomially bounded in n, while the displayed S lower bound is n^{Omega(log n)}. Therefore there is no single polynomial P(m,N,d,k) bounding this S for all homogeneous circuits. Bounds whose exponent depends on k, such as m^{O(k)}, are not excluded. This is not a no-go theorem for FRO or all rank methods.

More sharply, if S_{d-k,1^k}(f)<=C(d,k)(HMC(f)+1)^{b(k)} for all N, with finite C(d,k) independent of N, fix a=k and let N grow. The lower bound grows as N^{ceil(k/2)}, while HMC=O(N), so necessarily b(k)>=ceil(k/2). If the prefactor is allowed to contain N^r, only b(k)+r>=ceil(k/2) follows; the scope of the prefactor matters.

## 4. Explicit cut and ordinary Hankel counterexamples

### 4.1 Coefficient rank is exponentially large for cheap product formulas

For p_r(x,y)=product_{i=1}^r(x_i+y_i), HMC<=r-1. In the coefficient matrix across the variable split x|y, index rows and columns by squarefree subsets S,T of [r]. Then

    [x_S y_T]p_r = 1 if T=[r] minus S, and 0 otherwise.

This is a permutation matrix of size 2^r, and all other rows/columns vanish. Thus the exact coefficient rank is 2^r. No universal bound polynomial in circuit cost, variable count, and degree can hold for this raw cut measure.

### 4.2 Reuse creates large cut rank

For q=sum_{i=1}^r x_i y_i and p=q^a, HMC<=r+ell(a). Expansion gives

    p=sum_{|alpha|=a} (a!/alpha!) x^alpha y^alpha.

The x|y coefficient matrix is diagonal with nonzero entries over C. Its exact rank is binom(r+a-1,a). Repeated squaring therefore does not keep cut coefficient rank linear or polynomial in the number of gates.

### 4.3 The ordinary commutative coefficient Hankel matrix is not circuit size

For f=product_{i=1}^r x_i, consider H(alpha,beta)=[x^{alpha+beta}]f. Restricted to squarefree alpha,beta it is again the complementary-subset permutation matrix, rank 2^r; all nonzero rows/columns lie in this restriction. Yet HMC(f)<=r-1. The derivative/apolar space also has dimension 2^r, since its distinct squarefree derivatives are distinct monomials.

This does not contradict the non-associative Hankel theorem: its rows index tree contexts and columns index tree monomials, retaining parentheses/order information. It is a different object.

## 5. A rigorous all-lift Hankel reformulation with the correct cost conversion

Let T_d be ordered binary tree monomials of degree d in N variables, and let pi:C T_d -> Sym^d V forget parentheses and variable order. For a non-associative lift f with pi(f)=p, define H_f(c,t)=[c[t]]f, indexed by one-hole ordered tree contexts c and tree monomials t. Define

    rho(p)=min_{f homogeneous degree d, pi(f)=p} rank H_f.

For nonzero homogeneous p, the following bounds hold in our cost model:

    rho(p) <= 2 HMC(p)+1,
    HMC(p) <= rho(p)^2.

The second bound can be sharpened by retaining the dimensions of the degree pieces. Neither bound identifies HMC with the ordinary commutative Hankel rank.

### Proof of the first bound

Write an m-product homogeneous circuit as h_j=u_j*v_j with free homogeneous linear combinations defining the operands u_j,v_j and final output p. Choose an order for each product, and interpret the same syntax non-associatively. This gives a lift f. Use the at most 2m operand combinations and the final output as addition states. Each state is a linear combination of input variables and products of two earlier states. Thus there are r<=2m+1 states with a bilinear transition map mu and linear output lambda.

For a tree monomial t, its state evaluation v(t) lies in C^r. A fixed one-hole context acts linearly on this state, by composing the bilinear transitions with the fixed states at all other leaves. Consequently H_f(c,t)=lambda_c(v(t)) for some linear functional lambda_c. This factors H_f through C^r and proves its rank is at most r.

### Proof of the second bound, including the acyclic construction

For a given lift f of Hankel rank r, define the column vector v_t=(f(c[t]))_c and R=span{v_t}; dim R=r. Define mu(v_t,v_u)=v_{tu}. This is well-defined: if sum a_t v_t=0, then for every u,c,

    sum a_t f(c[tu])=0,

because replacing the hole of c by (hole*u) gives another one-hole context. The same reasoning applies to the second argument.

Since f is homogeneous of degree d, columns of degree e are supported only on contexts with d-e ordinary leaves. Therefore R is a direct sum of homogeneous pieces R_e, 1<=e<=d, and mu(R_a,R_b) subset R_{a+b}. All pieces of degree>d vanish. Choose a homogeneous basis, with r_e=dim R_e and sum r_e=r.

Let G_e be the vector-valued non-associative polynomial whose coefficient at a degree-e tree t is v_t. Unique decomposition at the root gives the recursion

    G_1=sum_i v_{x_i} x_i,
    G_e=sum_{a+b=e} mu(G_a,G_b).

Coordinates of G_1 are free linear forms. To compute each higher G_e, compute the coordinate products of G_a and G_b once, then form all coordinates of G_e by free linear combinations. Since a,b<e the construction is acyclic and homogeneous. It uses at most

    sum_{a,b>=1,a+b<=d} r_a*r_b <= r^2

nonscalar products. The output functional corresponding to the empty context (the hole itself) gives f; forgetting ordering/parentheses computes p in a commutative homogeneous circuit of the same product count.

### Consequences and the remaining quantifier

Combined with HMC<=binom(d,2)MC, for polynomial-degree families, polynomially bounded rho, HMC and MC are equivalent. Therefore superpolynomial lower bounds on the minimum lift rank rho(per_n) would suffice for VP!=VNP.

The difficulty is precisely the minimum over ALL compatible lifts. A large rank for one canonical lift does not lower-bound rho. Fixed parse-tree shapes, fixed variable orders, symmetric lifts, or source-only ranks cannot silently replace this minimization.

This reformulation can be made into an exact finite target fiber: take one coefficient variable for each ordered degree-d tree monomial; impose the linear equations pi(f)=p and all (r+1)-minors of its finite Hankel matrix. Contexts with more than d-1 ordinary leaves and columns of degree>d are zero and may be discarded. Nonemptiness is exactly rho(p)<=r. There are at most sum_{e=1}^d Catalan(e-1) N^e relevant columns, and a comparably exponential number of context rows. Thus finite definability does not supply a polynomial-size description or efficient elimination. An output separating equation would still exclude a closure, while direct emptiness of this fiber is an exact statement.

### Exponential chosen-lift counterexample

Let p=product_{i=1}^r x_i, and let f be the average of all r! left-associated words permuting these variables, with coefficient 1/r! each. Then pi(f)=p. At a split k, restrict Hankel columns to the left-associated word with sorted letters from a k-subset S, and rows to the context that appends sorted letters from an (r-k)-subset T. The corresponding entry is 1/r! exactly when T is the complement of S. Hence

    rank H_f >= binom(r,k).

At k=floor(r/2) this is exponential, although HMC(p)<=r-1 and rho(p)<=2r-1. Thus even a natural symmetrized lift can manufacture an exponential apparent lower bound for an easy polynomial.

### 5.1 Exact coherent graded-subspace interpretation

Define eta(p) to be the minimum of sum_{e=1}^d dim U_e over graded subspaces U_e subset Sym^e V satisfying

    U_1 subset V,  p in U_d,
    U_e subset span(sum_{a+b=e} U_a U_b),       2<=e<=d.

The inclusion is an inclusion in the SPAN of products, not a demand that each basis vector itself be one product. Then

    eta(p)=rho(p).

Proof of eta<=rho: in the Hankel-state construction above, let U_e be the span of the commutativized coordinate polynomials of G_e. The root recursion gives the stated span inclusion, the output belongs to U_d, and dim U_e<=r_e.

Proof of rho<=eta: choose homogeneous bases u_{e,i} of the U_e. Express each u_{e,i} as a fixed linear combination of products u_{a,j}u_{b,k} with a+b=e. Recursively interpret these expressions as ordered non-associative products. This gives one compatible lift per basis element and an acyclic graded weighted-tree automaton with sum dim U_e states. Every one-hole context acts linearly on its state vector, so the output lift of p has Hankel rank at most that sum. Both inequalities prove equality.

An optimal family can be assumed to have U_1 equal to the essential linear-variable space W of p and U_d=Cp. Indeed p lies in Sym^d U_1, so W subset U_1. Project V onto W identically on W, and project every U_e; all product inclusions and p are preserved and no dimension increases. The projected U_1 is W. Finally replacing the highest-degree U_d by Cp cannot affect any lower product inclusion.

This is a positive correction to a tempting overstatement: the coherent span incidence need not equal multiplication count at the same finite budget, but its minimum total state dimension is POLYNOMIALLY equivalent to multiplication complexity. A constant-budget counterexample to exact equality does not show this incidence is asymptotically useless. By contrast, the free-tail saturation of shared4 S3 drops the total cost of all higher-degree states, and does not contradict this equivalence.

### 5.2 Exact minimum-lift calibrations

For every nonzero homogeneous p of degree d, write D={e:R_e is nonzero} for a minimum-lift Hankel state grading. If e>1 belongs to D, choose a nonzero column v_t with t of degree e and write t=t_1 t_2. Since mu(v_t1,v_t2)=v_t is nonzero, both operand degrees belong to D. Also 1,d belong to D. Hence the increasing sequence D is an addition chain from 1 to d, with at least ell(d) positive-degree grades beyond grade 1. Since r_1>=E(p),

    rho(p)>=E(p)+ell(d).

For a pure power L^d, a shortest addition chain recursively produces one tree template for each chain degree. All columns of each grade are proportional, because all variable labels originate from the same linear form L. Its lift has at most ell(d)+1 total rank, proving

    rho(L^d)=ell(d)+1.

For a nonzero quadratic q, R_2 has dimension exactly 1 (only the empty context is possible at degree 2), and R_1 has dimension at least E(q). Any ordered lift using only essential variables has rank at most E(q)+1. Thus

    rho(q)=E(q)+1.

For a cubic p, let S_{2,1}(p) be its minimum number of terms Q_j L_j. The degree-three root recurrence writes p=sum_{j=1}^{r_2} Q_j L_j, combining the left/right linear coefficients of the same quadratic state. Hence S_{2,1}(p)<=r_2, and r_1>=E(p), r_3=1 give the lower bound. Conversely take an optimal slice decomposition on essential variables (projecting onto those variables does not increase its number of terms), and lift only with the left-associated root form sum_j (lift Q_j)*L_j. Its degree-one rank is at most E(p), degree-two rank at most S_{2,1}(p), and degree-three rank 1. Therefore

    rho(p)=E(p)+S_{2,1}(p)+1       for cubics.

In particular the irreducible ternary cubic x^2 z+y^3 has E=3 and S=2, so rho=6. Irreducibility follows from its being primitive of degree one in z over C[x,y], with gcd(x^2,y^3)=1. The reducible essential ternary cubic (x+y+z)(x^2+y^2+z^2-xy-yz-zx) has rho=5.

### 5.3 A reuse-aware measure is small on the Gaussian obstruction

For q_N=sum x_i^2, h>=0, and d=2^{h+1}, the preceding lower bound and an explicit coherent family give

    rho(q_N^{2^h})=N+h+1.

Use U_1=V, U_2=Cq_N, U_4=Cq_N^2, ..., U_d=Cq_N^{2^h}, and zero spaces at other degrees. This has total dimension N+h+1. The lower bound E=N and ell(d)=h+1 matches it. Thus the exact coherent-state quantity charges repeated squaring only one state per doubling, while the independent catalecticant/singleton ranks in Section 3 can be superpolynomial. This precisely identifies which reuse information the latter measures lost.

### 5.4 All-N Fermat quartic calibration

For p=sum_{i=1}^N x_i^4,

    rho(p)=2N+1.

More generally every homogeneous quartic satisfies rho(p)>=E(p)+kappa(p)+1, and hence every smooth homogeneous quartic in N variables has rho>=2N+1. To prove this, project onto its essential variable space W and normalize U_1=W,U_4=Cp. Write r=dim U_2,t=dim U_3 and choose bases q_i,c_j. The coherent inclusion implies

    c_j in V U_2,
    p=P(q_1,...,q_r)+sum_{j=1}^t L_j c_j,

with P quadratic and L_j linear. On the common zero locus of the r quadrics q_i and t linears L_j, all c_j vanish and every first derivative of p vanishes. Krull's height bound therefore gives codim Crit(p)<=r+t, calculated on W; this codimension is unchanged on restoring extraneous variables. Total state dimension is E+r+t+1>=E+kappa+1. Smoothness (the affine critical locus is {0}) has E=kappa=N. The Fermat upper bound uses U_2=span{x_i^2},U_3=0.

This is not the HMC value: HMC(Fermat quartic)=N+ceil(N/2), whereas rho charges N linear states and N quadratic states plus output. Its exact equality with coherent span incidence and polynomial equivalence with HMC are the meaningful asymptotic statements, not a same-budget gate identification.

Likewise the cubic formula gives rho(sum x_i^3)=N+ceil(N/2)+1. For a decomposition into R linear-times-quadratic terms, the common zeros of all 2R factors lie in Crit(p), so the smooth Fermat cubic requires R>=ceil(N/2). Pairing x^3+y^3=(x+y)(x^2-xy+y^2), plus one cube if N is odd, attains this slice rank.

## 6. Coverage, closures, source parameters, and proof-system audit

- Homogenization: for each original product retain positive-degree component pairs u_a*v_b with a,b>=1 and a+b<=d; there are exactly binom(d,2) such pairs. Constant/linear contributions are free. All earlier components must be retained, not only the final output component.
- All-type coverage: the legal operand-degree types are finite, but the universal kernel is the intersection over types. A kernel for one type or one parse-tree family is insufficient. A universal architecture can be used only with its explicit cost overhead.
- Shared parameters: the fixed subfamily (u,v)=(a,a^k) has zero individual marginal ideals, but joint ideal (v-u^k), minimum total equation degree k. This is a valid counterexample to reconstructing joint structure from marginals. It is NOT a universal constraint if later edge coefficients are free: (a,b*a^k) is dense in C^2.
- Shared4 independent audit: S1's flat tensor-product kernel and weighted coefficient bound are correct; S2's first graph-Gram collision is exactly at R=k with nullity one; S3's common quadratic algebra contains all even-degree forms when tail cost is omitted. S4's paired-row tail projection contains per_s exactly, without a missing 2^s factor. The surviving even permutation positions are fixed and the odd positions form one permutation of [s].
- Border versus exact: any output polynomial F vanishing on a circuit image vanishes on its Zariski closure. A target in the closure may still fail exact membership. Exact target-fiber refutations and output separating equations are different proof tasks.
- IPS: proving a target parameter fiber is empty can produce an algebraic refutation, but finding a short refutation is not guaranteed by Nullstellensatz. Conversely, proving that every IPS refutation is large is itself an algebraic circuit lower-bound problem. Do not treat existence of certificates as efficient constructibility.
- No spectral-weight requirement: symbolic nonzero separation suffices in exact arithmetic. Gaussian/Fischer metrics may organize or find a witness, but inverse-polynomial normalized weight is not logically needed for VP/VNP.

## 7. Primary literature scope ledger

1. Efremenko–Garg–Oliveira–Wigderson, *Barriers for Rank Methods in Arithmetic Complexity*, arXiv:1710.09502, Theorems 4.2 and 4.4. A linear map sending every d-th affine power to matrix rank<=r sends every degree<=d polynomial to rank<=(d+1)binom(N+floor(d/2),N)r. Tensor analogue is 2^d n^{floor(d/2)}r. This limits normalized linear-flattening ratios for those simple generators. It does not by itself rule out nonlinear FRO actual-image projectors or all circuit-interface ranks.
   https://arxiv.org/pdf/1710.09502

2. Forbes–Shpilka–Volk, *Succinct Hitting Sets and Barriers to Proving Algebraic Circuit Lower Bounds*, arXiv:1701.05328, Definitions 1.1, 1.3 and Theorem 1.4. For specified circuit classes C and coefficient distinguishers D, the coefficients of C form a hitting set for D exactly when there is no nonzero D-distinguisher vanishing on all C. This is a conditional framework, not an unconditional ban on algebraic equations.
   https://arxiv.org/pdf/1701.05328

3. Raz, *Elusive Functions and Lower Bounds for Arithmetic Circuits*, Theory of Computing 6 (2010), Proposition 2.8. A universal normal homogeneous circuit graph has O(s*d^4) nodes for size-s circuits and degree d; the theorem counts standard circuit size, not our free-addition count. Its conversion overhead must be retained.
   https://www.theoryofcomputing.org/articles/v006a007/v006a007.pdf

4. Fijalkow–Lagarde–Ohlmann–Serre, *Lower Bounds for Arithmetic Circuits via the Hankel Matrix*, STACS 2020, Theorems 1 and 5; definitions in Section 2.1. Exact Hankel characterization applies to non-associative homogeneous polynomials and counts normalized addition states. Associative lower bounds require all compatible lifts or restrictions on parse trees. Search indexing wrongly suggested arXiv:1909.05981; that identifier is an unrelated quantum-Hamiltonian paper and is NOT a citation for this result.
   https://drops.dagstuhl.de/storage/00lipics/lipics-vol154-stacs2020/LIPIcs.STACS.2020.24/LIPIcs.STACS.2020.24.pdf

5. Grochow–Pitassi, *Circuit Complexity, Proof Complexity, and Polynomial Identity Testing: The Ideal Proof System*, arXiv:1404.3820, Theorem 3.1, Lemma 3.2. General superpolynomial Hilbert-like IPS lower bounds for a tautology family imply VP!=VNP, via a VNP certificate family. This explains why simply replacing circuit-image elimination by proof complexity does not eliminate the lower-bound burden.
   https://arxiv.org/pdf/1404.3820

6. Grochow–Mulmuley–Qiao, *Boundaries of VP and VNP*, arXiv:1605.02815. Stable, Newton, and p-definable one-parameter degenerations are carefully distinguished; they are not definitions of exact circuit computation. Relevant to any proposed closure transfer, not a theorem that VP equals border VP.
   https://arxiv.org/html/1605.02815v1

7. Cui–Freedman–Sattath–Stong–Minton, *Quantum Max-flow/Min-cut*, arXiv:1508.04644, Corollary 3.7 and Theorem 3.8. Network cuts upper-bound flattening rank; equality holds for unrestricted local tensors when capacities are powers of one integer. Example 3.15 has min-cut 8 but maximum rank<=7. Circuit tensors are more constrained and often share parameters, so generic-network min-cut equality cannot be imported without checking tensor freedom.
   https://arxiv.org/pdf/1508.04644

8. Amireddy–Garg–Kayal–Saha–Thankey, *Low-Depth Arithmetic Circuit Lower Bounds: Bypassing Set-Multilinearization*, ICALP 2023, Introduction and Section 1.1. Standard set-multilinearization can cost d^{O(d)} even for homogeneous low-depth formulas; the paper develops a direct homogeneous approach. Do not infer polynomial-overhead set-multilinearization merely because the target is permanent.
   https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.12/LIPIcs.ICALP.2023.12.pdf

9. Raicu–Sam–Weyman–Yang, *Powers of binary forms and derived Hermite reciprocity*, arXiv:2602.15175v1, Theorems 1.1 and 1.4. The ideal of a-th powers of binary b-forms starts in degree b+1; the Foulkes–Howe pullback has maximal rank, injective up to b and surjective thereafter. Theorem assumptions a,b>=2 are retained in Section 2.
   https://arxiv.org/html/2602.15175v1

10. Deepanshu Kush, *An Unconditional Barrier for Proving Multilinear Algebraic Branching Program Lower Bounds*, ECCC TR26-043 / arXiv:2604.00746, Corollaries 1.2 and 1.3. Over any infinite field there are polynomial-size multilinear ABPs whose coefficient matrices have full rank for every equipartition. Thus minimizing over all variable bipartitions does not rescue that particular rank criterion for superpolynomial multilinear-ABP lower bounds. This is method-specific and says neither mVBP=mVP nor that all rank methods fail.
    https://eccc.weizmann.ac.il/report/2026/043/download

11. Chatterjee–Kumar–Ramya–Saptharishi–Tengse, *On the Existence of Algebraic Natural Proofs*, arXiv:2004.14147v4 (3 February 2025), journal version published 7 August 2026. Theorems 1.6 and 1.8 give efficient equations for bounded-coefficient VP and VNP. Under sufficiently exponential permanent hardness, Theorem 1.10 rules out efficient equations for unrestricted VNP. Remark 1.11 explicitly leaves the analogous VP-equation barrier open. These results do not prohibit the present VP-separation program, and existence of an equation alone does not establish permanent nonvanishing.
    https://arxiv.org/pdf/2004.14147
    https://link.springer.com/article/10.1007/s00037-026-00289-8

## 8. Computation record

`code/audit4_rank_counterexamples.py` independently checks exact coefficient/Hankel ranks, diagonal reuse ranks, chosen-lift minors, and the integer degree optimization using rational elimination. It passes and writes `results/audit4_rank_counterexamples.json`. General conclusions above are established by the proofs, not extrapolated from finite tests.

`code/audit4_tree_hankel.py` builds the full finite nonzero tree/context Hankel matrix using exact rational arithmetic. It checks shortest-chain pure powers, a nondegenerate quadratic, a reducible essential ternary cubic, and an irreducible ternary cubic, including their graded ranks. Its output is `results/audit4_tree_hankel.json`.

## 9. Final manuscript and state-architecture audit

The complete `main.tex` was read after assembly. The coherent-state theorem, addition-chain/essential-variable bound, cubic and quartic examples, all-type quantifiers, Gaussian/Fischer factors, Wick/Laguerre identities, two metric projector examples, and beta naturality passed mathematical review. Two typography/notation corrections were communicated: use `\quad` rather than literal `quad` in the Gaussian equation, and sum G_e over its tree-monomial basis rather than all vectors in the space T_e.

### Exact finite-profile state parametrization

Fix nonnegative integers r_e, 1<=e<=d, let S_e=C^{r_e}, and put R=sum r_e. Let

    A: V_coordinates -> S_1,
    B_{e;a,b}: S_a tensor S_b -> S_e,       a+b=e,
    k: S_d -> C.

Use the recursion

    u_1(x)=A x,
    u_e(x)=sum_{a+b=e} B_{e;a,b}(u_a(x) tensor u_b(x)),
    p(x)=k u_d(x).

This is an exact universal parameter map for labelled coherent generating lists of dimensions AT MOST r_e. Every parameter specialization gives U_e=span{coordinates of u_e} satisfying the coherent span inclusions, with dim U_e<=r_e. Conversely every coherent tuple with dim U_e<=r_e has a parameter realization, by choosing bases, zero-padding them, and using the coefficients in its product-span expressions. On the stratum where every generating list is independent, the dimensions are exactly r_e; arbitrary A,B need not lie in that full-rank stratum.

The recursion is acyclic because a,b<e. Compute every coordinate product of u_a and u_b once, then use free linear combinations for all output coordinates. The total product count is at most sum_{a+b<=d}r_a r_b<=R^2. The underlying ordered recursion also gives a non-associative lift of Hankel rank at most R, by the same linear one-hole-context factorization.

### Internal basis-change symmetry

For each e choose g_e in GL(S_e). The transformation

    A -> g_1 A,
    B_{e;a,b} -> g_e B_{e;a,b}(g_a^{-1} tensor g_b^{-1}),
    k -> k g_d^{-1}

gives u'_e=g_e u_e inductively and preserves the physical output p. It is therefore a genuine internal gauge symmetry. It provides a sound organization for invariant searches and removes the arbitrary choice of coordinates within each state space.

This gauge action is NOT asserted to classify all equal physical parameterizations. For example, when a=b, antisymmetric components of B_{e;a,a} vanish on u_a tensor u_a in commutative computation. Additional multiplication syzygies can also alter B without changing the commutativized states. Rank-deficient lists introduce further redundancies. Consequently a gauge-invariant statistic is not automatically a complete invariant of output polynomials or coherent tuples, and generic orbit dimension is not automatically the actual image rank. No lower bound follows solely from this symmetry.
