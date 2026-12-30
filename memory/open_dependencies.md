# Open dependencies

| # | Missing | Blocks | How to resolve |
|---|---|---|---|
| D-1 | Lean 4 toolchain (host not reachable) | Lean formalization; Mathlib | Environment change, or stay with Coq |
| D-2 | Full text of the 2026 lower-bound preprints | RQ-23; the project's statement of the frontier | arxiv.org, eccc.weizmann.ac.il and people.csail.mit.edu are outside this environment's allowed hosts (tried 2026-12-30). The owner can allow them, or supply the PDFs |
| D-3 | Primary source for Piṅgala (critical edition / translation with Halāyudha) | Sourcing of docs/05 §5.1 | Library or repository access |
| D-4 | 12 bibliography entries still `R`; Shah13 pages; CKT91 end page | Citation hygiene | Second librarian pass |
| D-5 | Formal link between `encode.py` and the Coq chain model | Full trust in E2 lower bounds | Extract or re-implement the encoder in Coq, or verify with a certified checker |
| D-6 | A verified RUP/DRAT checker (e.g. a formally verified one) | Replace trust in `rupcheck.cpp` | Obtain cake_lpr or similar when network allows |
| D-7 | SageMath / representation-theory tooling | GCT branch (week 4) | Install when needed |
| D-8 | Human expert review | Everything | Outside the project's control |
| D-9 | Exact n = 5 table (616,126 NPN classes) | RQ-03, H-006 at n = 5 | ~days of CPU with the current pipeline; needs a budget note first |
| D-10 | Creignou–Hermann counting dichotomy (1996) — bibliographic record and statement | Corollary of L-007 | Librarian pass |
