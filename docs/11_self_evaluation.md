# 12. Self-evaluation: weaknesses of this plan and of session 1

Written against our own work, as required. Ordered by seriousness.

## 1. The mission's stated goal is very unlikely to be reached this way

P versus NP has resisted fifty years of work by the strongest researchers in
the field. Nothing in this repository changes the odds. The plan produces
verified small facts; there is no argued path from those facts to a
superpolynomial lower bound or a polynomial algorithm, and we do not pretend
there is one. A reader should treat the project as a rigorous study programme
with an honest lottery ticket attached, not as a credible route to a proof.

## 2. Everything proved so far is elementary

L-001 to L-004 are textbook or folklore. L-005 is a short self-contained
argument, almost certainly known in substance (that MOD 3 has dense GF(2)
representations is the folklore behind Razborov–Smolensky). **No novelty is
claimed**, and no literature search for prior statements of L-005 was done.

## 3. Small n cannot speak about asymptotics — and our best experiment is at n = 4

E2 and E4 live at n = 4, where "large" and "useful" have no asymptotic
meaning. L-005 exists precisely because the n = 4 ranking was misleading. The
danger of over-reading small cases remains for every future E4-style result.
Scaling exact synthesis to n = 5 for all 616,126 NPN classes is possible in
principle; n = 6 is not.

## 4. The literature was not read

The bibliography was verified at the level of *existence and bibliographic
detail*, by web search snippets, not by opening the papers. Descriptions of
what the papers prove are from memory. In particular:

* the 2026 preprints were examined only at the end of session 1, once the
  owner allowed the hosts. The frontier had moved far more than expected:
  besides 3.5n–4.5n linear bounds, there are reported refutations of ETH and
  SETH and a reported superlinear lower bound. For most of session 1 the
  repository described a field that no longer existed in that form. The
  documents are now corrected (`notes/frontier_2026.md`), but only abstracts
  and a few full texts were read and no proof was checked;
* the descriptions of the Deolalikar and N. Blum episodes are recalled;
* the claim that Williams's method escapes algebrization was deliberately not
  asserted, because we could not support it.

## 5. The historical branch used no primary sources

Section 5 rests on secondary literature recalled from memory. Dates are
conventional, procedures are "as reported", and sūtra numbers were omitted
because unchecked. The one result it produced (L-001) is a modern lemma
*suggested by* a reading of Piṅgala; it is not a claim about what Piṅgala knew.
There is a real risk of anachronism in every "interpretation" paragraph.

## 6. Verification has trusted parts

* The certified lower bounds trust (a) the correctness of `encode.py` as a
  translation of "f has a circuit of size r", and (b) `rupcheck.cpp`. Both are
  short and were tested, but neither is formally verified. Three encodings
  agreeing, and agreement with Knuth's published table, is strong evidence, not
  proof.
* The Coq development proves correctness statements about *its own
  definitions* of CNF, resolution and chains. It is not linked to the Python
  encoder or to the C++ checker.
* The plain-encoding certification (which needs fewer side lemmas) also
  passed for all 222 classes, so the lower bounds do not rest on the
  symmetry-breaking lemma L-004 alone.
* Lean was unavailable (network policy); Coq was used instead.

## 7. Selection bias in the experiments

All five experiments reproduce known phenomena. That is the right first step
(it validates the tools), but it means the experiments could not have
surprised us much. Future experiments should be chosen so that at least one
outcome would contradict our expectation.

## 8. The three candidate approaches are unevenly started

CA-1 has results; CA-3 has infrastructure; CA-2 — which we ourselves rate the
most promising — has nothing. Effort followed tool availability, not promise.

## 9. Multi-agent verification was thin

One independent librarian pass (bibliography) and one adversarial review of
L-001–L-005, the E2 pipeline, the proof checker and the Coq file were run;
the review found one soundness hole (fixed) and a dozen over-claims and gaps
(fixed). L-006, L-007 and E6–E7 were added after it and are unreviewed. Reviewers were language-model agents sharing the
author's blind spots; they are a weaker check than a human expert or a proof
assistant. The mission's "independent verification of every critical step" is
not met for anything except the Coq-checked lemmas and the RUP-checked
refutations.

## 10. Risks specific to an AI research agent

* **Confabulated citations.** Mitigated by the `V/P/R/?` status system and the
  librarian pass; not eliminated (12 later additions are still `R`).
* **Fluent wrong proofs.** Mitigated by numeric checks for every lemma and
  Coq where feasible; not eliminated for L-001, L-002, L-004, L-005, whose
  proofs are prose.
* **Drift toward impressive-sounding claims.** Mitigated by the rules in
  `CLAUDE.md` and by this file.
* **Loss of context between sessions.** Mitigated by `memory/`; untested until
  session 2 actually starts from it.

## What would change this assessment

A result that an expert would not already know, stated precisely, with a
checked proof. The project has none yet.
