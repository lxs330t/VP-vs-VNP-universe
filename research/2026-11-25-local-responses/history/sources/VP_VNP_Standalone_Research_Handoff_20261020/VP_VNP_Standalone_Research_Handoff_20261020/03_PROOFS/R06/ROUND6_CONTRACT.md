# Round 6 common contract

Work over C, characteristic zero. No VP/VNP separation is assumed or promised.

Physical variables X=(x_ij), N=n^2, physical homogeneous degree d=n.
Freeze the first target and control maps:

  Psi_plus(T)(X) = per_n(T entrywise-times X),
  Psi_minus(T)(X) = det_n(T entrywise-times X).

The joint target polynomial has total degree 2n and belongs to VNP; the control is in VP. Parameters T are independent of circuit parameters theta.

State profile r=(N,r_2,...,r_(n-1),1). Fix u_(1,j)=x_j and recursively allow ALL bilinear combinations u_(e,i)=sum_(a+b=e,j,l) c_(e,i;a,j;b,l) u_(a,j)u_(b,l), with actual shared earlier states. Phi_r maps these transition parameters to the output coefficient vector. Internal budget is sum r_e. Redundant states are allowed, so the maps cover all actual realizations of budget <=s.

For a finite coefficient test space L contained in Sym^k(W_n^*), compare rank(Psi_plus^*|L) to max rank(Phi_r^*|L) over EVERY legal profile of budget <=s. Fixed-profile certificates do not establish a universal lower bound.

Investigate both coordinate-monomial test spaces and genuinely coherent linear-combination test spaces. Explicitly track the latter's cancellation and parameter sharing. A rank-gap may fail: an exact theorem identifying its ceiling is a valid outcome, but an equivalent reformulation alone is not a new lower bound.

Deliver full proofs, explicit hypotheses/ranges, cost consequences, primary-source provenance, and counterexamples. Use exact arithmetic for finite checks. Distinguish existing literature, reconstruction, internally derived statements, and unresolved conjectures; do not claim novelty without a priority investigation.

Each agent writes only its own files under agents/ or tests/. Root owns main report and shared contract. Do not mutate external apps or message people. Do not spawn further agents (five branches already cover this round).
