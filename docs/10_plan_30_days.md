# 10. Thirty-day initial research plan

One "day" is one working session. Each week ends with a hostile review: a
fresh reviewer is given the week's claims and code without the reasoning that
produced them, and asked to break them. Nothing moves to
`memory/verified_facts.md` without surviving that.

Deliverables are stated so that failure is visible: each is a file, a
certified number, a proved lemma, or a written "this does not work because…".

## Week 1 — Foundations and frontier check (days 1–7)

| Day | Task | Deliverable |
|---|---|---|
| 1 | Roadmap, memory structure, tooling, first experiments | **Done** (this session): docs 01–11, E1–E5, L-001–L-005, Coq file |
| 2 | RQ-23: obtain and read the 2026 lower-bound preprints | A reading note per paper: statement, function, basis, technique, checked/unchecked |
| 3 | RQ-08: break E2 refutation sizes down by (n, r); add proof-size logging | Table + plot data; one paragraph of interpretation |
| 4 | RQ-17: add restricted bases ({AND,OR}, {AND,OR,NOT}) to the E2 encoder | Certified smallest monotone function where negation helps, or proof none exists at n ≤ 5 |
| 5 | RQ-04: L-005-type lemmas for Fourier sparsity and spectral norm | Two lemmas with proofs and numeric checks, or documented failure |
| 6 | RQ-14: fit the E1 data; RQ-10: look up the Tseitin constant | Fits with uncertainty; comparison note |
| 7 | **Hostile review #1** of everything from days 1–6 | Review report; corrections applied |

## Week 2 — The algorithmic method (days 8–14)

| Day | Task | Deliverable |
|---|---|---|
| 8–9 | **RQ-25 (re-prioritised after reading the 2026 literature):** line-by-line study of Williams's not-SETH proof; implement the two-party counting scheme on small k-CNFs against brute force | Verification note + experiment E10 |
| 9b | RQ-07, RQ-22: write out the "SAT algorithm ⟹ lower bound" theorem with all hypotheses; audit against each barrier | `docs/notes/williams_method.md` with the step that breaks each barrier named |
| 10–11 | Implement one known faster-than-brute-force satisfiability algorithm for a small circuit class; measure | Code + measured savings versus exhaustive search |
| 12 | Identify the next open class and what improvement is needed | One precise hypothesis (H-0xx) with a kill criterion |
| 13 | RQ-11: magnification — one theorem stated exactly, with its locality-barrier instance | Note |
| 14 | **Hostile review #2** | Report |

## Week 3 — Proof complexity (days 15–21)

| Day | Task | Deliverable |
|---|---|---|
| 15 | RQ-09: exact minimum resolution refutations for PHP, n ≤ 5 | Certified minima |
| 16 | Add a second proof system to the toolkit (polynomial calculus / Nullstellensatz degree computation over GF(2) and GF(3)) | Degree tables for PHP and Tseitin at small n |
| 17 | Contrast: which small families separate resolution, PC over GF(2), PC over GF(3)? | Table reproducing known separations at small scale |
| 18–19 | Study bounded-depth Frege lower bounds and proof-complexity generators from the literature | Reading notes; list of the exact open statements |
| 20 | RQ-19: define priority resolution; attempt simulation by resolution | Proof (close the question) or candidate separating family |
| 21 | **Hostile review #3** | Report |

## Week 4 — Consolidation, formalization, and the long-horizon options (days 22–30)

| Day | Task | Deliverable |
|---|---|---|
| 22–23 | RQ-16: survey formalized complexity theory; port L-001 statement and the reductions to Coq | Compiling file or documented obstacle |
| 24 | RQ-12: ranking dichotomy for Boolean constraint languages | Conjecture with evidence, or proof for the Schaefer classes |
| 25–26 | Geometric complexity theory: prerequisites, what is computable at small degree, what BIP19 rules out | Go/no-go memo for a GCT branch |
| 27 | RQ-01: push certified exact synthesis to selected 5- and 6-variable functions | Certified values or bounds with gaps |
| 28 | Primary-source day for the historical branch: obtain a critical edition or translation of Piṅgala with Halāyudha's commentary; check §5.1 against it | Corrections to `05_…md`; sūtra references added only if seen |
| 29 | Full hostile review of the whole repository | Report; every `R` claim either verified or explicitly left `R` |
| 30 | Re-plan: which of CA-1/2/3 earned continuation by its kill criterion | Updated plan and candidate list |

## Standing rules for the plan

* A day whose deliverable fails is logged in `memory/failed_approaches.md` with
  the reason, not silently replaced.
* Computation is budgeted: nothing over one CPU-hour without a written
  expected-value note in `memory/experiments.md`.
* Any statement of the form "this suggests P ≠ NP" or "this suggests P = NP"
  is banned from results files unless accompanied by a proof.

## Explicit non-goal for the 30 days

Producing a proof of P ≠ NP or P = NP. The goal is a verified base, a correct
picture of the 2026 frontier, and at least one question on which the project
knows something that is not in the textbooks.
