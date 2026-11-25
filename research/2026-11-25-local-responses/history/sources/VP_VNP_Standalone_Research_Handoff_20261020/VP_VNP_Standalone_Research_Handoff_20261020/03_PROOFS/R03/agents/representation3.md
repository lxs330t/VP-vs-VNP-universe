# Round 3: projected quartic dominance, the exact dimension, and a stronger global certificate

Owner: `representation3`. Work over C; nonscalar multiplication cost; all affine operations free. All claims concern full all-topology centered circuits, not one fixed original topology. No novelty claim and no VP versus VNP separation is asserted.

## Claim ledger

1. **Proved with exact finite determinant:** the projected cost-three ternary quartic class is Zariski dense. Thus it has no nonzero coefficient equation of any degree, and no nonzero universal annihilator at any output-copy count.
2. **Proved for every N >= 3:** the Zariski closure of the projected cost-three quartic class has dimension exactly 5N.
3. **Proved:** every projected cost-three quartic has a critical linear subspace of codimension at most three. In four variables its discriminant vanishes. This output-only condition is strictly stronger than the entire previous prefix ideal-power flag.
4. **Exact target certificate:** an explicit four-variable linear restriction of per_4 is smooth, certified by a full-rank integer Macaulay matrix modulo a prime. The same quartic-discriminant certificate detects it. This gives only MC(per_4) >= 4, weaker than the Hessian bound 8.
5. **Projection warning:** the simple Jacobian witness is itself a smooth ternary quartic. Independent audit proves exact homogeneous cost-three quartics factor as two quadrics; thus degree projection destroys genuine fixed-budget equations here. The exact-class classification is owned by `audit3` and not reproved as a premise of claims 1--4.

## 1. Universal quartic formula

Write a same-budget centered three-product circuit as

h1 = L1 M1 = q1,
h2 = (L2+b21 h1)(M2+e21 h1),
h3 = (L3+b31 h1+b32 h2)(M3+e31 h1+e32 h2).

Set q2=L2M2, A21=e21 L2+b21 M2, A32=e32 L3+b32 M3. Direct homogeneous extraction yields

p=[k2 h2+k3 h3]_4
 = k3 q1 A21 A32 + a q1^2 + b q1q2 + c q2^2,

a=k2 b21e21+k3 b31e31,
b=k3(b31e32+b32e31),
c=k3 b32e32.

This formula includes every projected cost-at-most-three quartic, arbitrary constants, reuse, and cancellation. There are no genericity assumptions in it. Code verifies the entire coefficient/derivative array against direct truncated-register multiplication.

## 2. A 15-parameter family with determinant 256

Restrict to

h1=L1M1,
h2=(L2+b h1)(M2+h1),
h3=(L3+h2)(h1+h2),
output=h2+h3.

Its quartic is

p=b q1^2 + q1(L2+b M2)L3 + q1q2 + q2^2.

Use three physical variables x,y,z and the base point

L1=x, M1=y, L2=z, M2=x+y+z, L3=x+2y+3z, b=1.

Vary the following 15 parameters, in order:

L1_x,L1_y,L1_z;
M1_x,M1_z (keep M1_y=1);
L2_x,L2_y,L2_z;
M2_x,M2_y,M2_z;
L3_x,L3_y,L3_z;
b.

Order the degree-four monomials lexicographically with x>y>z:

x4,x3y,x3z,x2y2,x2yz,x2z2,xy3,xy2z,xyz2,xz3,y4,y3z,y2z2,yz3,z4.

The 15 by 15 coefficient Jacobian has determinant **256**. The complete matrix is in `results/representation3_jacobian_N3.json`; it is computed using exact forward-mode dual-number arithmetic and Fraction Gaussian elimination, without symbolic-algebra packages or floating point.

Since the image has a point of full differential rank over a characteristic-zero field, its closure is the full 15-dimensional affine coefficient space Sym^4 C^3. Therefore every polynomial coefficient equation vanishing on this projected class is zero.

For every D, the span of p^{tensor D} over a Zariski-dense set is Sym^D(Sym^4 C^3). Consequently the universal Gram has zero kernel and every universal annihilator is zero on the symmetric output sector. This is stronger than checking saturation at a single small D.

## 3. Exact dimension 5N for all N >= 3

### Upper bound

The universal quartic formula is contained in the factor family

Phi(u,v,r,s,t;e,f,a,b,c)
 =uv(er+fs)t+a(uv)^2+buvrs+c(rs)^2.

There are 5N+5 parameters. The following five independent multiplicative gauges preserve Phi:

A: u->alpha u, v->alpha^{-1}v;
B: r->beta r, s->beta^{-1}s, e->beta^{-1}e, f->beta f;
C: e->gamma e, f->gamma f, t->gamma^{-1}t;
D: u->delta u, a->delta^{-2}a, b->delta^{-1}b, t->delta^{-1}t;
E: r->epsilon r, e->epsilon^{-1}e, b->epsilon^{-1}b, c->epsilon^{-2}c.

They commute and have generically five-dimensional free orbits. Thus every generic fiber has dimension at least five, giving dim image <=5N. Degenerate parameter subsets cannot increase the dimension of the image closure of the irreducible full parameter space.

### Lower bound

Embed the preceding ternary base point in N variables. Varying the coefficient of a new variable w in each of L1,M1,L2,M2,L3 gives w times five ternary cubics. On the rows x3,x2y,x2z,xy2,xyz their coefficient matrix is

[0,1,0,0,0]
[1,5,2,1,1]
[0,6,2,0,0]
[5,2,3,2,1]
[6,8,8,4,2].

Its determinant is -8. Distinct added variables give disjoint first-order monomial sectors. Together with the ternary 15 by 15 block, the full map therefore has a 5N by 5N minor, up to the row/column ordering sign, equal to

256*(-8)^{N-3} != 0.

Hence dim closure projected MC3 quartics =5N for every N>=3. In particular the quaternary class has dimension 20, of codimension 15 in the 35-dimensional quartic coefficient space. The N=4 exact minor is -2048, saved in the corresponding JSON file.

## 4. A critical linear subspace, and the degree-108 coefficient certificate

Write

p=q1 Q+cq2^2,
Q=k3 A21A32+a q1+b q2.

On the linear subspace

L1=L2=A32=0,

we have q1=q2=Q=0, so

dp=Q dq1+q1 dQ+2c q2 dq2=0.

Thus Crit(p) contains a linear subspace of codimension at most three. This holds even when some defining forms vanish or become dependent; those cases only enlarge the subspace.

For N=4 the subspace contains a nonzero vector, and every projected MC3 quartic is projectively singular. Define the explicit output coefficient polynomial

F(p)=Res(partial_1 p,partial_2 p,partial_3 p,partial_4 p).

This resultant has coefficient degree 4*3^3=108 and vanishes on the full projected class. Its nonzero scalar multiple is the classical quartic discriminant. For Fermat4=sum_i x_i^4, the displayed resultant equals 4^108 under the normalization Res(x1^3,...,x4^3)=1.

As a representation certificate, F is a particular covector in the determinant-character multiplicity space of weight (108,108,108,108) inside Sym^108(Sym^4 C^4)^*. Its scalar span transforms by det^{108} under variable changes (up to the dual convention). This weight need not have multiplicity one: the actual discriminant direction, not mere occurrence of the weight, is the certificate. Riesz duality gives a positive rank-one global operator A_F with

<p^{tensor108}, A_F p^{tensor108}>=|F(p)|^2.

This is a valid global FRO finite certificate; it does not contradict the fixed-copy-locality barrier.

In the full rank-two gate-coefficient model, F(Psi) vanishes on the product of symmetric rank-at-most-two varieties. Their defining determinantal ideal J is prime (local_elimination3 proves this), so F(Psi) belongs to J. This establishes existence of a decomposition by the local 3 by 3 minors. **This branch does not compute explicit multipliers H_(i,alpha); abstract membership is not presented as an explicit polynomial-identity certificate.**

## 5. Strictly stronger than the entire prefix ideal flag

At (m,d)=(3,4), the previous prefix exponents are r1=0 and r2=r3=1. Hence all flags ask only p in (q1,q2), with q1,q2 split quadrics; the third prefix is automatically satisfied.

Fermat4 satisfies these flags through

q1=x1^2+i x2^2,
q2=x3^2+i x4^2,
Fermat4=q1(x1^2-i x2^2)+q2(x3^2-i x4^2).

Both q1 and q2 split into linear factors over C. Yet Fermat4 is smooth and violates the projected-MC3 discriminant constraint. Therefore the discriminant condition, derived from shared quartic generation, is genuinely stronger than all these ideal flags.

This is a finite structural advance. The resulting cost lower bound is 4. It does not grow beyond polynomial budget for permanent.

## 6. Explicit actual permanent test

Set the entries of a four by four matrix to the following linear forms in x,y,z,w:

[z-w, -z, -x+z+w, -x+y-z-w]
[x+y+z+w, x+w, -x-y+z-w, x-y+w]
[x+y-z+w, y+z-w, -x+y, y-z-w]
[-x-y-z+w, -y+z+w, -y-z+w, -z+w].

Let p be its permanent. The four cubic partials generate every homogeneous polynomial of degree nine. This is certified by the Macaulay multiplication map

oplus_(i=1)^4 Sym^6 C^4 -> Sym^9 C^4,
(G_i) -> sum_i G_i partial_i p.

The integer matrix has 220 rows and 336 columns. An explicitly recorded 220 by 220 minor has determinant congruent to **796 modulo 1009**. Therefore it is a nonzero integer minor, and the map has full rank over Q and C. A common nonzero zero of the partials would force every degree-nine monomial to vanish there, impossible. Thus p is smooth, and F(p) !=0.

There is also a fully specified output coefficient polynomial with an exactly recorded nonzero target value: select the 220 columns listed in the JSON and define F_220(p) to be that 220 by 220 determinant of the degree-nine gradient Macaulay matrix. Every entry is linear in the output coefficients, so F_220 has degree 220. If p has a nonzero critical vector, evaluation of degree-nine monomials at that vector is a nonzero left kernel vector of the full Macaulay matrix, and hence F_220(p)=0. At the displayed per_4 slice, F_220(p)=796 modulo 1009. This is an explicit coefficient polynomial rule, not only an abstract discriminant or ideal-existence assertion. It need not itself be a single GL4 representation direction; the degree-108 discriminant gives the cleaner determinant-character placement.

This verifies the *same* degree-108 certificate on a genuine per_4 linear restriction. A three-product circuit for per_4 would specialize freely to one for p, contradiction. The lower bound MC(per_4)>=4 is weaker than the standard Hessian bound 8 and is only a finite full-chain calibration.

`representation3_permanent_slice.py` uses exact integer polynomial multiplication and modular elimination. The prime, all matrix entry coefficients, full quartic, selected columns, pivot rows, and nonzero modular determinant are recorded in its JSON result. The target-side agent independently verified a different smooth restriction.

## 7. Explicit smooth projected witness and the projection boundary

The ternary Jacobian base point itself gives

p=xy(x+y+2z)(x+2y+3z)+x2y2+xyz(x+y+z)+z2(x+y+z)^2.

The three cubic partials generate every degree-seven ternary polynomial: the 36 by 45 Macaulay map has a 36 by 36 minor equal to **303 modulo 1009**, so p is smooth. The exact data are in `representation3_smooth_projected_witness.json`.

The circuit computing h2+h3 is not homogeneous and generally has terms through degree eight. Its quartic component is the displayed smooth p. Independent audit's exact homogeneous MC3 factorization result therefore gives a concrete fixed-degree projection gap, beyond the earlier univariate degree-seven example. Do not use a projected membership to assert an exact same-budget homogeneous implementation.

For the asymptotic VP goal the projected supermodel remains sound: homogeneous extraction costs only polynomial overhead for polynomially bounded d. But a finite search in this larger model can lose every coefficient equation even while the true homogeneous class has many equations.

## 8. What remains open

The degree-108 discriminant is not an asymptotic permanent certificate. Its critical-codimension mechanism has only polynomial capacity and the known per_4 bound already dominates this finite result. The central VP-scale problem remains proving a budget-growing missing **actual routing/multiplicity direction** and verifying permanent in that same direction. Local rank-two quotient dimensions and gauge weights determine a source, not the shared image.
