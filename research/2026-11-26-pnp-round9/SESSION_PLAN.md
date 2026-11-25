# Round 9: six-hour research window

User request: Continue independent research toward P versus NP while the user sleeps, requesting six hours of thinking.

Request received: 2026-11-25 17:00:42 UTC (2026-11-26 01:00:42 Asia/Shanghai).
Requested window end: 2026-11-25 23:00:42 UTC (2026-11-26 07:00:42 Asia/Shanghai).

## Execution truthfulness

The current interactive session is doing substantive research now. Scheduled continuations are intended to preserve progress across the requested window. A schedule does not certify six hours of uninterrupted model reasoning. Record actual run timestamps and completed work; never claim a duration that has not occurred. Do not idle or burn resources merely to simulate thinking.

## Repository and continuity

Repository: https://github.com/lxs330t/VP-vs-VNP-universe
Verified starting main: 37e0f8f70706d7f2c00c1733a0bb5150abfb2b6b.
Read AGENTS.md, NEXT_ROUND_P_VS_NP.md, research/2026-11-25-pnp-round8/CLAIMS.md, and this round's latest files. Preserve all previous mathematical snapshots. Publishing research to this repository is already authorized. Read the current remote head before each write, preserve concurrent changes, never force push. Use new checkpoint files or a branch if another run is still active.

Research notes, proofs, code, and commits are in English. User-facing reports are in Chinese. Use proof-universe, lift-proof-structure, and physical-insight methods where they help. Parallelize independent proof, counterexample, literature, and implementation work. Do not mistake peer-model agreement for a proof.

## Mathematical target

Input affine Boolean clauses:
F(z) = AND_j [ell_{j1}(z) OR ell_{j2}(z)],
equivalently nonzero(c_j + B_j z), with B_j having two rows over F_2.

This arises from the NP-complete explicit-wiring problem:
exists s_j in F_2^2 minus {00}, sum_j A_j s_j = b,
after Gaussian elimination of A s = b.

For L_j = rowspan(B_j), define rho(J)=dim(sum_{j in J} L_j) and
delta*=max_J (|J|-rho(J)).
Rado's theorem yields a constructive YES algorithm when delta*=0.
For a maximum-deficiency core C and W=sum_{j in C}L_j, quotient rank-Hall implies every satisfying W-assignment of the core extends to all outside constraints.

## Work queue

1. Audit and implement the exact polynomial core construction, canonical minimal maximum-deficiency core, and constructive witness extension. Charge all algorithmic costs and handle degenerate affine clauses.
2. Resolve the first meaningful lift: delta*<=1. Seek a complete structural theorem, deterministic algorithm, or rigorously demonstrated obstruction. Then examine bounded deficiency and effective growth.
3. Search primary literature on 2-Sub-SAT, affine subspace covers, matroidal autarkies, Tarsi-type lemmas, characteristic-two polynomial algorithms, and polynomial identity testing. Do not claim global novelty from failed search. A possible November 2026 AI-authored preprint with an exact-topic title has been reported by search; its existence and proofs still require independent verification.
4. Stress every claim with exact small counterexamples and already-easy high-correlation controls. Finite experiments do not prove asymptotics. Preserve counterexamples and the first failed implication.
5. Maintain the P-versus-NP bridge: fixed support and general wiring remain NP-complete. Restricted representation lower bounds do not imply universal algorithm lower bounds. Proving a general deterministic polynomial algorithm would settle P=NP; randomization or a parameterized result alone does not.
6. At the final checkpoint, independently audit the strongest results, publish the English notes/code/claim ledger with actual verification evidence, and deliver a self-contained Chinese report explaining proved results, failed guesses, relevant prior work, remaining gap, and actual execution duration.

## Initial delegated work

- deficiency_one.md: structural/algorithmic analysis of deficiency one.
- core_preprocessing.md, rank_core.py, verify_rank_core.py: polynomial core algorithm and witnesses.
- literature_audit.md: primary-source and adversarial audit.
- Root: independent algebraic/geometric lift, integration, checkpoints, final verification.

The exact contents of later files supersede this work queue where they establish a result or refute a proposed step. Always continue from the latest verified state rather than repeating completed work.
