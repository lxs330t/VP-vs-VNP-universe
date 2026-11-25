# P vs NP Round 3 — synchronization and cancellation

Read [full mathematical report](SWAP_PURITY_AND_CANCELLATION.md). The principal results are an exact weighted graph specialization of the rank-two reader, constructive boundary elimination, a simultaneous swap-purity certificate, a mixed-cut signed mass tradeoff, and its transfer to the historical graph tensor.

Status: P vs NP and unrestricted VP vs VNP remain open. The exact graph/mask predicate used as a control is in P. The full representation lower bound is not a Boolean circuit lower bound. No global novelty claim and no new Lean verification.

Reproduce the finite tests: `python -m pip install numpy`; then `python verify_swap_purity.py` from this directory. Equivalent Python checks were executed in the current research session; the general results follow from the analytic proofs.
