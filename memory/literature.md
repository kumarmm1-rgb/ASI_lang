# Literature log

## Verification pass 1 — 2026-12-30

Performed by an independent librarian agent using web search (it could not
open publisher pages; results rest on search records and snippets).

* 97 entries checked (sections A–K of `docs/09_bibliography.md`).
* By the agent's table: 88 confirmed in all stated fields, 9 partly confirmed,
  0 wrong, 0 not found. (The agent's summary line said 85/12; its own table
  shows 88/9. The table was used.)
* Open items: Shah13 page range; CKT91 end page (337 vs 339); end pages of
  LP20, Hirahara22, OS18, Shor97, Impagliazzo95; printed title of Knuth
  §7.2.1.7; year on the Clay problem description.
* Section L (12 entries added afterwards) is unverified.

## Factual claims checked in the same pass

| Claim | Result | Source reported |
|---|---|---|
| Knuth's 4-variable complexity distribution | Confirmed via a secondary source (HSTD17, Table I) | si2.epfl.ch / msoeken.github.io PDFs |
| NPN classes: 14 (n = 3), 222 (n = 4) | Confirmed | OEIS A000370 |
| Random 3-SAT threshold ≈ 4.267 (cavity method) | Confirmed | MMZ06 / arXiv cs/0309020 |
| Best explicit general-circuit lower bound is 3.1n − o(n) | Still the best *peer-reviewed* bound found. Unrefereed late-2026 work reports 3.5n, 4n − O(log n), > 4.5n and a superlinear bound for a problem in P (`docs/notes/frontier_2026.md`) | see bibliography §M |

## Reading notes

* `docs/notes/frontier_2026.md` (2026-12-30): the late-2026 lower bounds and
  the claimed refutations of ETH and SETH. Three arXiv papers and two of
  R. Williams's notes were read in part; eight further arXiv abstracts were
  read. No proof was checked. ECCC was unreachable; the OpenAI and Anthropic
  preprints sit in GitHub repositories outside this session's scope.

## Reading queue (priority order)

1. Williams, "Refuting SETH and ETH: my understanding so far" — full careful
   reading toward RQ-25 (text already downloadable from people.csail.mit.edu).
2. Williams10 / Williams14 / MW18 (CA-2).
3. CHOPRS20 and OS18 (RQ-11).
4. RR97 in full (to state the theorem with exact parameters in `docs/04`).
5. Literature on limits of gate elimination (RQ-06).
6. Shah13 and Knuth §7.2.1.7 (historical branch).
