# Active research directions

Updated at the end of session 1 (2026-12-30).

| Direction (mission §7) | Candidate approach | State | Next concrete step |
|---|---|---|---|
| A. Circuit complexity | CA-1 | Certified exact tables at n = 4 (circuits, formulas, monotone); n = 5 monotone survey and certified bounds for symmetric functions; invariants eliminated (L-005, L-006) | RQ-23 (read the 2026 preprints — blocked on network); RQ-01 at n = 5 (close the 8–10 gaps with longer runs) |
| B. Information structure | CA-1 | E4 survey of ten invariants; all fail or are killed (F-001, F-002) | RQ-04: L-005-type lemmas for the Fourier invariants (CL-001) |
| C. Geometric / algebraic | — | Not started | Go/no-go memo in week 4 |
| D. Proof complexity | CA-3 | E3; RUP checker (fuzzed, deletion-aware); Coq resolution soundness; E6 proof sizes | RQ-09 (minimum resolution refutations of PHP) |
| E. Automated discovery | CA-1 | One full loop done: mine → test → refute with proof (E4 → L-005) | Add proof-size logging; formula search for H-006 |
| F. Efficient algorithms | falsification service; RQ-25 | H-004 reduced to #SAT (L-001); ranking dichotomy for tractable languages (L-007); H-005 disproved. Reported 2026: 2^{o(n)} algorithms for (#)3-SAT, galactic and unrefereed; not polynomial, so P = NP is not advanced | RQ-25 (verify the not-SETH scheme); RQ-12′ |
| G. New mathematics | — | Nothing proposed. No new definition has earned its place | — |

## What to do first next session

1. Read `session_log.md`, then this file.
2. RQ-23 is answered in part (`docs/notes/frontier_2026.md`): the frontier
   has moved a great deal (claimed ETH/SETH refutations, a claimed superlinear
   lower bound). The docs are updated.
3. **RQ-25 first**: read Williams's self-contained not-SETH proof line by
   line, then implement its counting scheme on small k-CNFs and compare with
   brute-force counts. This is CA-2 and now the highest-value task.
4. Then RQ-27 (barrier audit of the superlinear proofs).
