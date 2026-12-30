# Session log (audit trail)

## Session 1 — 2026-12-30

**Environment.** Linux container, 4 cores, Python 3.13, PySAT (CaDiCaL 1.5.3,
MiniSat 2.2), system CaDiCaL 1.7.3, g++, Coq 8.18. Lean 4 not installable
(toolchain host blocked). Web search available to agents; publisher pages not
directly reachable.

**Done.**
* Roadmap documents `docs/01`–`docs/11` and `docs/lemmas.md`.
* Research memory structure (`memory/`), this log, `CLAUDE.md`.
* Experiments E1–E5 and E4b, with code, logs and results under `experiments/`.
* Coq development `formal/Ananta.v` (compiles; five theorems axiom-free).
* Independent RUP proof checker `experiments/lib/rupcheck.cpp`.
* Agent passes: Librarian (bibliography verification), Skeptic (adversarial
  review of lemmas, encoder, checker, Coq file). Outcomes recorded below.

**Found.**
* CC-01: certified exact B₂-circuit complexity of all 65,536 four-variable
  functions; matches the published table.
* E4: at n = 4 no classical invariant certifies above the trivial bound; only
  negation-minimised ANF sparsity σ predicts C (ρ = 0.715).
* L-005: σ nonetheless cannot be a large useful property — MOD 3 is a witness.
* L-001: ranking/unranking satisfying assignments ≡ #SAT.
* E3: CDCL conflicts ≈ 2^(2.95·holes) on pigeonhole, ≈ 2^(0.25·|V|) on Tseitin
  over random cubic graphs, against microseconds for Gaussian elimination.
* Librarian: no bibliography entry wrong; 2026 preprints may have moved the
  explicit lower-bound frontier (unexamined).

**Not done / weak.** See `docs/11_self_evaluation.md`. In short: nothing new
to an expert; no paper read in full; CA-2 not started; no primary historical
source.

**Next.** `memory/active_directions.md` → RQ-23 first.
