# Project ANANTA

A long-running, version-controlled research notebook on the P versus NP
problem. *Ananta* (Sanskrit: "endless") is one of the grades of magnitude in
the Jaina classification of numbers.

## Honest status

**P versus NP is not solved here, and nothing in this repository moves the
question in either direction.** Both hypotheses are open (H-001, H-002).

What the repository does contain after session 1 (2026-12-30):

* a roadmap written from first principles, with every citation carrying a
  verification status;
* five reproducible experiments with logs;
* seven lemmas with complete proofs — all elementary, none claimed as new;
* a small Coq development (no axioms) and an independent proof checker;
* a persistent research memory, including a self-evaluation that lists the
  weaknesses plainly.

Read `docs/11_self_evaluation.md` before trusting anything else.

**The field moved in late 2026.** Unrefereed preprints (several produced by AI
systems) report refutations of ETH and SETH and the first superlinear circuit
lower bound for a problem in P. None of these resolves P vs NP. What the project
has read, and what it has not checked, is in `docs/notes/frontier_2026.md`.

## Results of session 1 in one screen

| What | Kind | Where |
|---|---|---|
| Exact minimum circuit size of all 65,536 Boolean functions of 4 variables (10, 60, 456, 2474, 10624, 24184, 25008, 2720 functions of size 0…7), reproducing the published table; all 879 lower-bound refutations independently proof-checked | Certified computation | E2, `memory/verified_facts.md` CC-01 |
| Ranking / unranking of satisfying assignments is equivalent to #SAT | Proved (textbook level) | L-001, E5 |
| For Boolean constraint languages with both constants and polynomial-time satisfiability, ranking solutions is in polynomial time iff the constraints are XOR equations (2-SAT, Horn: #P-hard) | Proved; the "only if" direction assumes FP ≠ #P and a recalled counting dichotomy | L-007 |
| Chain normalization lemma used by the SAT encoding | Machine-checked (Coq) | L-003, `formal/Ananta.v` |
| Resolution soundness; soundness of a resolution-refutation checker *defined in the Coq file* (not the C++ RUP checker); exhaustive-search SAT correctness | Machine-checked (Coq) | `formal/Ananta.v` |
| At n = 4, nine standard invariants certify nothing beyond the trivial bound; ANF sparsity (minimised over negations) is the only predictive one | Observed | E4 |
| The nine fail for every even n, not just n = 4: each attains its maximum on a function of complexity n − 1 | Proved (assembles standard facts) | L-006 |
| …and the tenth provably cannot be a "large, useful" property: MOD 3 has dense ANF under every negation and linear-size circuits | Proved (elementary, likely folklore) | L-005, E4b |
| CDCL solver effort grows exponentially on pigeonhole and Tseitin formulas (least-squares fits over 6–7 sizes: 2^(2.95·n), 2^(0.25·|V|); no error estimates), while Gaussian elimination decides the Tseitin ones in microseconds | Observed (illustrates published theorems) | E3 |
| Monotone functions: AND/OR circuits are never beaten by general circuits at 4 variables; at 5 variables no such case was found (6,006 of 7,579 functions settled, the rest undecided within time limits) | Certified (n = 4); solver answers (n = 5) | E7 |
| Formula size equals circuit size for all but 368 four-variable functions, which need one extra gate | Certified | E8 |
| On 5 variables, [|x| ≡ 0 mod 3] needs 8–10 gates; [|x| ≡ 1 mod 3] and "exactly 2 of 5" need 8–9 | Lower bounds certified, upper bounds by explicit circuits | E9 |
| Random 3-SAT threshold near α ≈ 4.27 with a solver hardness peak | Observed (reproduces known behaviour) | E1 |

## Map

```
docs/
  01_foundations.md                  P vs NP from first principles
  02_timeline.md                     history, 1936–2026
  03_approaches.md                   taxonomy of approaches (both directions)
  04_barriers.md                     relativization, natural proofs, algebrization; checklist
  05_unconventional_and_historical.md  Indian and other traditions; modern unconventional ideas
  06_research_questions.md           24 precise questions, prioritised
  07_experiments.md                  the five experiments: design, results, limits
  08_candidate_approaches.md         three approaches to pursue first, with kill criteria
  09_bibliography.md                 ~110 references with verification status
  10_plan_30_days.md                 day-by-day plan
  11_self_evaluation.md              weaknesses of the plan and of this session
  lemmas.md                          L-001 … L-007 with full proofs
  notes/frontier_2026.md             reading notes on the late-2026 literature
memory/                              persistent research memory (start at memory/README.md)
experiments/                         code, logs, results (E1–E5), shared lib, RUP checker
formal/Ananta.v                      Coq 8.18 development
CLAUDE.md                            standing instructions so each session continues the last
```

## Reproducing the results

```bash
pip install -r requirements.txt     # python-sat numpy scipy networkx
# also needed: g++, cadical, coq (Ubuntu packages)
```

Then follow the command list at the end of `docs/07_experiments.md`. The
circuit table takes about 20 seconds and its certification about 3 minutes on
4 cores.

## Ground rules

No claim without a proof; finite computations are never presented as proofs
of infinite statements; no invented citations; every candidate argument is
checked against the known barriers before it is called anything but a
hypothesis. The full rules are in `CLAUDE.md`.
