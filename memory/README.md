# Research memory

This directory is the project's persistent state. A new session must read
`session_log.md` (latest entry) and `active_directions.md` before doing
anything else, and must append to `session_log.md` before ending.

| File | Section | Rule for writing to it |
|---|---|---|
| `verified_facts.md` | Verified mathematical facts | Only statements with a complete proof in the repo, or a machine-checked certificate, or a published theorem whose source is marked `V`. State which |
| `hypotheses.md` | Unverified hypotheses (H-nnn) | Template below. Never delete; change status |
| `active_directions.md` | Active research directions | What is being worked on now and what is next |
| `failed_approaches.md` | Failed approaches (F-nnn) | The precise reason for failure and what new idea would be needed to revisit |
| `counterexamples.md` | Known counterexamples (X-nnn) | A concrete object and the claim it kills |
| `experiments.md` | Computational experiments (E-n) | Command, seed, environment, result, what it does NOT show |
| `historical_insights.md` | Historical insights | Four-way split: source / interpretation / hypothesis / status |
| `literature.md` | Relevant literature | Verification log for `docs/09_bibliography.md`; reading notes |
| `candidate_lemmas.md` | Candidate lemmas (CL-nnn) | Statements believed provable and worth proving, not yet proved |
| `open_dependencies.md` | Open dependencies | Tools, sources, checks that are missing |
| `proof_attempts.md` | Proof attempts (PA-nnn) | Any attempt at a non-trivial theorem, with the barrier checklist of `docs/04_barriers.md` §4.5 |
| `session_log.md` | Audit trail | One dated entry per session: done, found, changed, next |

## Identifier scheme

`H-` hypothesis · `L-` proved lemma (in `docs/lemmas.md`) · `CL-` candidate
lemma · `F-` failed approach · `X-` counterexample · `E` experiment · `RQ-`
research question (in `docs/06_research_questions.md`) · `PA-` proof attempt.
Identifiers are never reused.

## Hypothesis template

```
Hypothesis: H-nnn
Statement: precise mathematical claim
Motivation: why it is worth investigating
Dependencies: lemmas or hypotheses it needs
Evidence: experiments or arguments in favour (with pointers)
Counterexamples: known failures (with pointers)
Status: Unverified / Disproved / Proven / Reduced (shown equivalent to a named open problem)
Next action: one specific task
```

## Status vocabulary for claims

* **Proved here** — complete proof in the repository.
* **Machine-checked** — Coq-verified, or UNSAT with a RUP certificate replayed by `rupcheck`.
* **Published (V/P/R)** — attributed to the literature, with the bibliography's status code.
* **Observed** — outcome of a finite computation. Never upgraded to "proved" for an infinite statement.
* **Conjectured / speculative** — everything else.
