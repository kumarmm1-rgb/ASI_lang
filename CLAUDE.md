# Project ANANTA — standing instructions for every session

This repository is the persistent memory of a long-running research project on
P versus NP, started by the repository owner on 2026-12-30. The owner's full
mission statement is summarized in `README.md`. These instructions exist so
that a new session continues the work instead of restarting it.

## Start of session

1. Read `memory/session_log.md` (latest entry) and `memory/active_directions.md`.
2. Read `docs/11_self_evaluation.md` once per session. It lists what is weak.
3. Continue from `docs/10_plan_30_days.md` unless the owner directs otherwise.

## End of session

1. Append a dated entry to `memory/session_log.md`: done, found, changed, next.
2. Update the affected memory files (`hypotheses`, `verified_facts`,
   `failed_approaches`, `counterexamples`, `experiments`, `literature`).
3. Commit and push to the working branch, then merge into `main` (below).

## GitHub workflow (standing authorization from the owner, 2026-12-30)

The owner has asked Claude to manage **all** GitHub operations itself —
commit, push, pull, and merge into `main` — without asking each time.

* Work on the session's working branch; commit in coherent steps.
* When a block of work is consistent (docs, memory and code agree; scripts
  run), open a pull request into `main` and merge it with the GitHub API.
  Merged so far: #1 (session 1), #2 (review fixes), #3 (second review, E8), #4 (E7–E9, checker deletions), #5 (2026 frontier notes).
* Never force-push `main`, never rewrite published history, never merge work
  whose checks or verification scripts fail.
* After merging, fast-forward the working branch to `main` before continuing.

## Rules that are not negotiable

* **No claimed breakthroughs.** Never state or imply that P vs NP is solved,
  nearly solved, or that a result "suggests" an answer, without a complete
  proof that has been through hostile review. The honest status is in
  `README.md`; keep it honest.
* **Separate the four kinds of statement** everywhere: machine-checked /
  proved here / published (with `V`, `P`, `R`, `?` status) / observed in a
  finite computation / conjectured. Vocabulary is defined in `memory/README.md`.
* **Finite evidence never proves an infinite statement.** The n = 4 winner in
  experiment E4 was provably wrong asymptotically (L-005). Remember it.
* **No invented citations.** A reference enters `docs/09_bibliography.md` as
  `R` and is upgraded only after a lookup. Say "recalled" when it is.
* **Historical sources**: split source / interpretation / hypothesis / status.
  No primary source has been consulted yet; do not write as if one had.
* **Every candidate argument** answers the five-point checklist in
  `docs/04_barriers.md` §4.5 in `memory/proof_attempts.md` before it is called
  more than a hypothesis.
* **Never repeat a failed approach** (`memory/failed_approaches.md`) without
  naming the new idea.
* **Identifiers are permanent**: H-, L-, CL-, F-, X-, E, RQ-, PA-. Never reuse.

## Verification practice

* A new lemma needs: a prose proof in `docs/lemmas.md`, a numeric check script
  under `experiments/`, and an adversarial review by a fresh agent that is
  given the statement and code but not the author's reasoning.
* Lower bounds obtained by SAT need a clausal proof replayed by
  `experiments/lib/rupcheck.cpp`.
* Formal proofs go in `formal/` (Coq 8.18, standard library only; Lean is not
  installable in this environment — see `memory/open_dependencies.md` D-1).

## Reproducing

See `README.md` → "Reproducing the results". Python needs
`python-sat numpy scipy networkx`; system needs `g++`, `cadical`, `coq`.
