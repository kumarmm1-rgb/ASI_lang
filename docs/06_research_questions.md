# 6. Research questions

Each question is meant to be answerable: it names an object, a quantity or a
yes/no statement, and what would count as an answer. "Value" is the project's
estimate of information gained per unit effort, **not** closeness to P vs NP —
none of these is close. Status as of session 1.

## Tier 1 — next actions

| ID | Question | What counts as an answer | Status |
|---|---|---|---|
| RQ-23 | Unrefereed 2026 preprints reportedly claim explicit general-circuit lower bounds of 3.5n − o(n), 4n − O(log n) and more. What exactly do they prove, for which function and basis, by what technique, and do they hold up? | A written reading of each paper with the main lemma chain reproduced or a located gap | **Answered in part** (`notes/frontier_2026.md`): 3.5n and 4n − O(log n) by Mishra–Santhanam (cited consistently, ECCC unreachable), > 4.5n (cited once), and a reported superlinear bound for a problem in P. Also found: claimed refutations of ETH and SETH. No proof checked |
| RQ-04 | For each standard constructive invariant (Fourier sparsity, spectral norm, degree, sensitivity, block sensitivity, decision-tree depth, nonlinearity), is there an explicit linear-size function whose value is at least that of a typical random function? | For each invariant, a lemma of the L-005 type or a reason none exists | **Answered for nine of the ten E4 invariants as one-sided thresholds** (L-006; the three Fourier ones for even n only). For σ only large thresholds are settled (L-005); high thresholds are RQ-05. Block sensitivity, two-sided and combined conditions open |
| RQ-08 | How does the size of the shortest clausal refutation of "f has a circuit of size r" grow with r and n? | Table of certified proof sizes from E2 by (n, r); comparison with known resolution lower bounds for circuit-lower-bound formulas | First data (E6): at n = 4 the proofs found grow ×8–10 per gate for r ≥ 3 and barely depend on the function. Comparison with the literature not done; n = 5 not done |
| RQ-17 | What is the smallest monotone function whose circuit complexity over {AND, OR, NOT} is strictly below its complexity over {AND, OR}? | The function, both exact values, certified | **None at n = 4** (certified, against B₂). **None found at n = 5**: no gap for 6,006 of 7,579 functions (solver), and for all with C_mon ≤ 7 (reviewer's exhaustive search); 1,573 functions with C_mon ≥ 8 undecided (E7) |
| RQ-12 | For which Boolean constraint languages Γ is lexicographic ranking of solutions in FP? Is ranking for Γ equivalent to #CSP(Γ ∪ {constants})? | A dichotomy statement with proof, or a counterexample language | **Answered for every Γ with CSP(Γ) ∈ P** (L-007; for Γ containing both constants; "only if" assumes FP ≠ #P and a recalled counting dichotomy): ranking is in FP iff Γ is affine. Open (RQ-12′) for Γ with NP-complete CSP |

## Tier 2 — circuit complexity and natural properties

| ID | Question | What counts as an answer | Status |
|---|---|---|---|
| RQ-01 | What are the exact values C(MOD3_n), C(MAJ_n), C(TH2_n) for n = 5, 6? | Certified values or certified bounds with a stated gap | n = 5: 8 ≤ C ≤ 10 for [|x| ≡ 0 mod 3]; 8 ≤ C ≤ 9 for [|x| ≡ 1 mod 3] and EXACT2 (E9; lower bounds certified, upper bounds by explicit circuits). MAJ₅ = TH3₅ and TH2₅ are monotone with C_mon ≥ 8 and undecided in E7. n = 6 open |
| RQ-02 | Can a human-readable gate-elimination argument be extracted from the certified refutations for the twelve hardest 4-variable NPN classes (C = 7, per HSTD17 as reported)? | A written proof for at least one class | Open |
| RQ-03 | Is there an NPN-invariant measure μ, computable in poly(2ⁿ) time and given by a fixed formula (not a table), with μ(f) ≤ C(f) for all 4- and 5-variable f and equality for more than half? | Such a μ, or evidence from systematic search that small formulas fail | Open. The joint 10-invariant vector is tight on 85% at n = 4 but is effectively a lookup table (182 fibres vs 222 classes) |
| RQ-05 | What is max_f σ(f) as a function of n, and can any threshold above (2^{n+1} − 8)/3 certify a superlinear bound? | Exact values for n ≤ 5; a theorem or counterexample for the general question | Small data (`E4/sigma_max.py`): max σ = 2, 4, 10 for n = 2, 3, 4. At n = 4 the unique maximising NPN class has C = 6, not the maximum 7. General question open |
| RQ-06 | What is the largest lower bound provable by gate elimination with a given family of measures? | Statement and proof of a limit theorem, checked against the literature on limits of gate elimination | Open; literature not yet read |
| RQ-18 | What is the distribution of L(f) − C(f) (formula size minus circuit size) over 4-variable functions? | Exact table | **Answered (E8)**: L = C for 65,168 functions; L = C + 1 for 368 (4 NPN classes, all C = 6, including "exactly 2 of 4"). Certified |
| RQ-24 | What is the exact minimum size of a depth-2 and depth-3 unbounded-fan-in circuit for parity on n ≤ 6 variables, and how does it compare with the switching-lemma bound? | Certified values | Open |

## Tier 3 — algorithms-to-lower-bounds and meta-complexity

| ID | Question | What counts as an answer | Status |
|---|---|---|---|
| RQ-07 | What is the weakest circuit class for which no satisfiability or derandomization algorithm beating 2ⁿ/n^{ω(1)} is known, and what lower bound would such an algorithm give? | A precise statement with citations to the connection theorems | Open; literature |
| RQ-11 | Which single concrete lower bound, of the weakest form known, would imply NP ⊄ P/poly by hardness magnification, and exactly which step of known techniques fails on it? | The statement, the magnification theorem used, and the locality-barrier instance | Open; literature |
| RQ-22 | Which steps of the proof of NEXP ⊄ ACC⁰ fail to relativize and to algebrize, and why is the argument not natural? | A step-by-step audit | Open; literature |
| RQ-13 | Is there an oracle relative to which P = NP but #SAT ∉ FP? | Citation or construction | Open; likely known |

## Tier 4 — proof complexity

| ID | Question | What counts as an answer | Status |
|---|---|---|---|
| RQ-09 | What is the exact minimum resolution refutation size of PHP(n+1→n) for n ≤ 5, and what is the ratio to CDCL conflict counts? | Certified minima | Open |
| RQ-10 | E3 observed median conflicts ≈ 2^{0.25·|V|} on Tseitin formulas over random cubic graphs. Is this the constant predicted by width/treewidth bounds for such graphs? | Theoretical constant from the literature and comparison | Open |
| RQ-19 | Define resolution with a Pāṇini-style priority order on clauses. Is it polynomially simulated by resolution? | Proof of simulation (then close the question) or a separating family | Open; speculative. Kill criterion: p-equivalence with resolution or regular resolution |
| RQ-20 | Do refutations of "C(f) ≤ r" for different f share reusable lemmas? | Measured overlap of learned clauses across NPN classes | Open |

## Tier 5 — average case, physics, formalization

| ID | Question | What counts as an answer | Status |
|---|---|---|---|
| RQ-14 | In E1, where do the P(sat) curves for different n cross, and how does median CDCL conflict count at the threshold scale with n? | Fit with uncertainty; comparison with finite-size-scaling literature | Crossings computed (`E1/analyze.py`): 4.307 → 4.263 for n = 50 → 250, ±≈0.04 each. Finite-size-scaling comparison with the literature not done |
| RQ-15 | Which solution-space features of random 3-SAT near threshold are *absent* in random 3-XORSAT? | A table from the literature. Any hardness argument using only shared features is dead | Open; literature |
| RQ-16 | Which existing formal libraries define P, NP and prove Cook–Levin, so that project lemmas can be stated against them? | A survey and one imported definition compiling locally | Open. Lean is unavailable in this environment; Coq 8.18 works |
| RQ-21 | At n = 4 and 5, what is the shortest-description property that is useful for s = C_max? | Result of a bounded search over property formulas | Open |

## Added at the end of session 1 (after reading the 2026 literature)

| ID | Question | What counts as an answer | Status |
|---|---|---|---|
| RQ-25 | Is Williams's self-contained proof that #k-SAT is solvable in 2^{n/2+εn} time correct, and can its core (the lifts of Theorem 3 and the interpolation) be implemented and checked on small instances? | A step-by-step verification note; an implementation that reproduces exact counts on small k-CNFs; any gap found | Open; highest priority |
| RQ-26 | Which of the project's documents rely on ETH or SETH, and what replaces them? | Audit list with replacements | Partly done (docs 01, 03, 08 updated) |
| RQ-27 | Do the reported superlinear lower-bound proofs relativize or algebrize, and are they natural? Where exactly do they sit relative to the three barriers? | A barrier audit per proof, in the style of `04_barriers.md` §4.5 | Open |
| RQ-28 | What do the reported proofs' Lean formalizations actually cover, and is any part re-checkable here? | Inventory of formalized statements (requires access to those repositories) | Blocked: repositories outside this session's GitHub scope |

## Selection made this session

RQ-03/RQ-04 were attacked first, because the exact data from E2 made them
immediately testable and because they sit directly on the natural-proofs
barrier. Result: experiment E4 and lemma L-005 (one invariant eliminated with
proof). See `07_experiments.md`.
