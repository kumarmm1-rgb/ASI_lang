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

### Session 1, continued (same day)

**Model change.** The owner switched the session's model partway through.

**Owner instruction.** Claude manages all GitHub operations itself (commit,
push, pull, merge). Recorded in `CLAUDE.md`. PR #1 merged into `main`.

**Added after the first commit.** L-006 (nine invariants maximised by trivial
functions), L-007 (ranking within constraint languages), E6 (refutation sizes),
E7 (monotone vs general circuits: no gap at n = 4; n = 5 running), E1 crossing
analysis, σ maximum for n ≤ 4.

**Skeptic review outcome** (L-001–L-005, E2 pipeline, checker, Coq):
* No mathematical error in L-001–L-005; no bug in the E2 encoding. Full n = 4
  table reproduced by an independent SAT-free search.
* One real soundness hole: the checker's CNF reader (F-005). Fixed; the
  reviewer's differential fuzzer, with its header corrected, now reports 0
  disagreements and 0 unsound acceptances over 23,726 runs. The fuzzer is kept
  as `experiments/lib/tests/fuzz_rupcheck.py`.
* Proof gaps repaired: L-001 Corollary 4 (ranking via 1ⁿ for monotone CNF),
  L-004 Claim B (relabelling in the swap), L-005(iii) (first step; bound now
  7n − 11, and the check script counts real gates), L-005(v) (large n only).
* Coq: `refutes` now checks that the pivot occurs; `normalize_normal`'s
  assumptions are printed; a non-vacuity example was added.
* About a dozen over-claims corrected in README, docs 01, 04, 05, 06, 07, 08,
  11 and `encode.py` (listed in the review; each now states its hypotheses).
* E1: the n = 250 run had completed; my note that it was stopped was wrong
  (the kill hit the shell wrapper). Docs corrected.

**Blocked.** RQ-23 (2026 preprints): arxiv.org, eccc.weizmann.ac.il and
people.csail.mit.edu are not reachable from this environment (D-2).

**Second review outcome** (L-006, L-007, `basis=`, E6, E7, small scripts):
* No reported number contradicted. Proofs of L-006 and L-007 correct.
* Real flaw: the n = 5 gap test (F-007). Fixed before use; run resumed.
* `basis=` unsound for bases not closed under argument swap; only the
  symmetric AND/OR basis is used. The encoder now asserts closure.
* Wording: L-006 heading ("trivial" misused), odd-n remarks, L-007 hypotheses
  (unranking needs no decision assumption; hardness stated for finite
  sublanguages), E6 "reading" over-reach removed, E1 uncertainty stated
  correctly, RQ-17 vs E7 basis mismatch noted, stale `analysis.log` regenerated.
* Reviewer evidence: no gap for any monotone 5-variable function with
  C_mon ≤ 7 (exhaustive search, reviewer's code).

**Later the same day.**
* E7 at n = 5 finished: no monotone 5-variable function found where
  non-monotone gates help (6,006/7,579 settled, 1,573 undecided).
* E9: certified C ≥ 8 for [|x| ≡ 0 mod 3], [|x| ≡ 1 mod 3], [|x| = 2] on five
  variables; explicit circuits of size 10, 9, 9.
* `rupcheck` gained sound deletion support (F-008); without it the n = 5
  proofs were impractical to check.
* Merged into `main`: #1, #2, #3; #4 for these results.

**Next session.** Start from `memory/active_directions.md`. Highest value:
RQ-23 (needs the owner to allow arxiv.org / eccc.weizmann.ac.il, or PDFs);
then CA-2 (Williams's method), which is still unstarted.

### Session 1, final part — reading the 2026 literature

* Owner allowed arxiv.org, eccc.weizmann.ac.il and people.csail.mit.edu. A
  personal environment "ASI_lang" was created with those hosts and a setup
  script (Python packages, Coq, CaDiCaL). The script is unproven until a fresh
  session starts on that environment.
* RQ-23 answered in part (`docs/notes/frontier_2026.md`). Found far more than
  expected: reported refutations of ETH and SETH (October 2026; OpenAI,
  Claude/Anthropic; a self-contained not-SETH proof by R. Williams), linear
  lower bounds of 3.5n–4.5n, and a reported superlinear bound for Element
  Distinctness. All unrefereed; several AI-produced. None resolves P vs NP.
* Docs 01, 02, 03, 06, 08, 09, 11, lemmas and README updated. New RQ-25..28.
* ECCC unreachable (empty reply). OpenAI/Anthropic preprints out of GitHub
  scope (D-11).

**Next session.** RQ-25: verify and implement Williams's not-SETH counting
scheme on small instances.
