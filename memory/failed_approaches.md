# Failed approaches

Entries F-001..F-004 are this project's own. F-101.. record failures from the
literature that any future idea must be tested against; their descriptions are
**recalled from memory** unless marked otherwise.

**F-001. Predict circuit complexity from one classical invariant.**
Tried (E4): essential variables, GF(2) degree, nonlinearity, Fourier sparsity,
spectral norm, max sensitivity, total influence, balance, decision-tree depth.
Result: none certifies even C ≥ 4 at n = 4 by a threshold; rank correlations
with C between 0.10 and 0.47. Why it fails: each attains its maximum on a function
of complexity n − 1 (L-006; X-004 are the n = 4 instances). To revisit: only
with two-sided or combined conditions, or an invariant with no such witness.

**F-002. ANF sparsity as a hardness measure.** Looked good at n = 4
(ρ = 0.715); provably useless as a large property (L-005, X-001). To revisit:
only in the sparse regime of RQ-05.

**F-003. Lean 4 as the proof assistant.** The toolchain host is not reachable
under this environment's network policy. Replaced by Coq 8.18 from the Ubuntu
archive. To revisit: if the environment's allowed hosts change.

**F-005. Line-oriented DIMACS reader in `rupcheck.cpp`.** Accepted a
satisfiable CNF whose clause spanned two lines (a continuation line starting
with `0` was read as the empty clause). Found by the session-1 review; did not
affect any certificate in the repository (the encoder writes one clause per
line). Replaced by a token-stream reader that checks the header's clause
count. Lesson: a checker must parse its full input format or reject it.

**F-006. PySAT's CaDiCaL binding as a time-limited solver.** `interrupt()` is
unsupported for CaDiCaL, so the time budget in `monotone5.py` was silently not
enforced. Replaced by the CaDiCaL executable with `-t`. Results obtained before
the switch are valid (they are completed SAT/UNSAT answers), only unbounded.

**F-007. Deciding "no gap" from one UNSAT at C_mon − 1 (E7, n = 5).** The
symmetry-broken encoding is only guaranteed SAT at exactly r = C(f) (L-004);
it is not monotone in r (XOR on 2 variables: SAT at 1, UNSAT at 2, SAT at 3).
So one UNSAT at C_mon − 1 cannot exclude C ≤ C_mon − 2. Found by the second
review before any wrong conclusion was drawn. Fix: refute every r from the
trivial bound to C_mon − 1 (or use the plain encoding, which is monotone).

**F-008. A RUP checker that ignores deletions, on large proofs.** Sound but
impractical: on a 220 MB proof (1.5 million lemmas, MOD 3 at n = 5, r = 7) it
had not finished after 28 minutes. With deletion support (lazy removal from
watch lists; derived top-level literals kept) the same proof verifies in
4 minutes. Deletion support was fuzzed before use: with `--ignore-deletions`
the differential fuzzer reports 0 disagreements; with deletions every
disagreement is "checker rejects, reference (which ignores deletions)
accepts", and 0 unsound acceptances.

**F-004. Extrapolating invariant rankings from n = 4.** Methodological
failure caught in-session: the n = 4 winner is the asymptotic loser. Rule
adopted: no invariant is called promising without an attempt at an L-005-type
witness first.

**F-101. P = NP via a polynomial-size linear program for TSP.** Refuted:
symmetric extended formulations must be exponential [Yannakakis91, R]; all
extended formulations must be [FMPTW15, R]. Test for our ideas: does the
method yield a compact LP for an NP-hard polytope?

**F-102. P ≠ NP via solution-space geometry of random k-SAT (2010 claimed
proof).** Community analysis found, among other problems, that the argument
did not distinguish k-SAT from k-XORSAT, which has comparable geometry and is
in P (recalled). Test: RQ-15, the XOR-SAT test.

**F-103. P ≠ NP by extending monotone approximation methods to general
circuits (2017 claimed proof, withdrawn by its author).** The argument would
have applied to a monotone function with polynomial general circuits
[Tardos88, R] (recalled). Test: does the argument distinguish the target from
a Tardos-type function?

**F-104. Diagonalization alone.** Relativizes [BGS75, V].

**F-105. "Most functions have property Q, easy functions lack it", Q
efficiently checkable.** Natural [RR97, V]. L-005 is a concrete instance.
