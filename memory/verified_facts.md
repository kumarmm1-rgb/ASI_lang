# Verified mathematical facts

Three kinds of entry, never mixed: **machine-checked**, **proved here**
(prose proof in the repo), **certified computation** (finite statement with an
independently checked certificate). Published theorems the project merely
cites are *not* listed here; they live in the bibliography with their status.

## Machine-checked (Coq 8.18, `formal/Ananta.v`, no axioms)

| ID | Statement |
|---|---|
| VF-01 | `resolution_sound`: an assignment satisfying two clauses satisfies their resolvent on any pivot |
| VF-02 | `refutes_sound`: if replaying a list of resolution steps on a CNF yields the empty clause, the CNF is unsatisfiable |
| VF-03 | `sat_bf_correct`: for a CNF whose variables are below n, exhaustive search over the 2^n assignments returns true iff the CNF is satisfiable; `all_assignments_length`: that list has exactly 2^n elements |
| VF-04 | `normalize_correct`, `normalize_normal`, `normalize_inputs`: lemma L-003 (chain normalization) |

Scope: these are statements about the definitions in that file. They say
nothing about running time.

## Proved here (prose; `docs/lemmas.md`)

| ID | Statement | Numeric check |
|---|---|---|
| L-001 | RANK, UNRANK and #SAT for CNF are polynomial-time Turing equivalent | E5: (a), (b), (c) on 1080 formulas |
| L-002 | #{f on n vars : C(f) ≤ s} ≤ B(n, s) | exact at n = 4, s ≤ 1; consistent for s ≥ 2 |
| L-003 | Normalization of chains | also machine-checked (VF-04) |
| L-004 | A minimum chain for a normal non-trivial f can be taken strict, normal, non-degenerate, used and ordered; correctness conditions of both SAT encodings | three encodings agree on all 222 classes |
| L-005 | σ(MOD3_n) ≥ (2^(n+1) − 8)/3; C(MOD3_n) ≤ 7n − 11; hence no large σ-threshold property is useful beyond linear | E4b: all shifts n ≤ 10, sampled n ≤ 14 |
| L-006 | For even n, each of the nine other E4 invariants attains its maximum on PAR, AND or IP, all of complexity n − 1; one-sided thresholds certify nothing. Includes: n essential variables ⟹ C ≥ n − 1 | `witnesses.py`: even n ≤ 12; exhaustive at n = 4 |
| L-007 | Constraint languages with constants: UNRANK ≡ #CSP; RANK ≤ #CSP; and #CSP ≤ RANK when CSP ∈ P. XOR systems: rank/unrank in FP (unconditional) | `rank_dichotomy.py` |

L-001 to L-005 have been through one adversarial agent review (session 1),
which found no mathematical error and three proof gaps, all repaired (L-001
Corollary 4, L-004 Claim B swap step, L-005(iii) first step; L-005(v) now says
"for large n"). L-006 and L-007 went through a second adversarial review
(session 1), which found the proofs correct and sharpened wording and
hypotheses. None has been checked by a proof assistant or a human expert.

## Certified computations

| ID | Statement | Certificate |
|---|---|---|
| CC-01 | The numbers of Boolean functions of 4 variables with B₂-circuit complexity 0,…,7 are 10, 60, 456, 2474, 10624, 24184, 25008, 2720; the numbers of NPN classes are 2, 2, 5, 20, 34, 75, 72, 12 | Upper bounds: 222 explicit circuits, re-simulated. Lower bounds: 879 UNSAT instances (symmetry-broken encoding, every r < C) with RUP proofs replayed by `rupcheck` (2,976,577 lemmas); and again with the plain encoding, 218 UNSAT instances at r = C − 1 (6,782,174 lemmas). Relies on L-003, L-004 and the correctness of `encode.py` and `rupcheck.cpp` |
| CC-03 | Exact B₂ formula size (gates, fan-out 1) of all 4-variable functions: 10, 60, 456, 2474, 10624, 24184, 24640, 3088 functions of size 0…7; L = C except for 368 functions (4 NPN classes, C = 6, L = 7) | Witness formulas re-simulated with fan-out re-checked; lower bounds above C RUP-certified (144,740 lemmas); L ≥ C from CC-01. Relies on the formula soundness note in `docs/07` E8 (prose, unreviewed) |
| CC-04 | Every non-constant monotone 4-variable function has equal AND/OR and B₂ circuit complexity | Monotone witnesses re-simulated; monotone lower bounds RUP-certified; B₂ values from CC-01. Reproduced independently by the session-1 reviewer |
| CC-05 | For 5 variables: 8 ≤ C([|x| ≡ 0 mod 3]) ≤ 10; 8 ≤ C([|x| ≡ 1 mod 3]) ≤ 9; 8 ≤ C([|x| = 2]) ≤ 9 | Upper bounds: explicit circuits, re-simulated twice. Lower bounds: every r = 4..7 refuted (symmetry-broken encoding), proofs replayed by `rupcheck` (5.1 million lemmas in total); r < 4 by L-006(a); relies on L-004 Claim B |
| CC-02 | Same table for 3 variables: 8, 30, 114, 80, 24 | Three encodings agree; not separately RUP-certified |

**Independent reproduction of CC-01.** The session-1 adversarial reviewer
wrote a SAT-free exhaustive chain search in C++ (all chains of up to 6 gates
over the 5 normal non-degenerate operations, no ordering symmetry breaking)
and obtained the same complexity for every one of the 65,536 functions; the
1360 normal functions not reachable in 6 gates are exactly those with C = 7,
and the ordered encoding is satisfiable at r = 7 for each. This removes the
dependence on `encode.py` and `rupcheck.cpp`, though not on the reviewer's code
(kept outside the repository, in that session's scratch space).

CC-01 agrees with the table attributed to Knuth (TAOCP 4A §7.1.2) as
reproduced in [HSTD17] according to the librarian's search; the book itself
was not consulted.
