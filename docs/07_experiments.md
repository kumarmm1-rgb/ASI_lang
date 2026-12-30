# 7. Computational experiments — designs and results

The five planned experiments (E1–E5) and four follow-ups (E6–E9) were run in session 1 (2026-12-30). Each entry states what the
experiment **does not** show. Raw logs are next to the code. Seeds are fixed
in the scripts (20261230).

Environment: 4 cores, Python 3.13, PySAT 1.9 (CaDiCaL 1.5.3, MiniSat 2.2),
CaDiCaL 1.7.3 binary, g++, Coq 8.18.

---

## E1 — Satisfiability threshold and hardness peak of random 3-SAT

**Question.** Where does uniform random 3-SAT change from almost surely
satisfiable to almost surely unsatisfiable, and where is a CDCL solver slowest?

**Method.** `experiments/E1_phase_transition/phase_transition.py`: n ∈ {50,
100, 150, 200, 250}, clause density α = m/n from 3.0 to 6.0, 200 formulas per
point, MiniSat.

**Result** (excerpt; full table in `run.log`):

| n | P(sat) at α = 4.0 | at 4.27 | at 4.5 | median conflicts at 4.27 |
|---|---|---|---|---|
| 50 | 0.770 | 0.550 | 0.405 | 41 |
| 100 | 0.970 | 0.535 | 0.230 | 348.5 |
| 150 | 0.980 | 0.540 | 0.120 | 2,122 |
| 200 | 0.990 | 0.505 | 0.035 | 18,413 |
| 250 | 1.000 | 0.480 | 0.040 | 218,544 |

The transition sharpens with n and the curves cross near α ≈ 4.27,
consistent with the cavity-method prediction ≈ 4.267 [MMZ06]. Median conflicts
peak in the window α ∈ [4.27, 4.40] (at 4.40 for n = 250, at 4.30 for
n = 200), slightly on the unsatisfiable side, and at α = 4.27 grow by roughly a
factor of 6 to 12 per 50 added variables over this range. (An attempt to stop
the n = 250 run early killed only its shell wrapper; the run completed, and
`results.json` holds all 70 points.)

**Follow-up (RQ-14, `analyze.py`).** Interpolated density at which
P(sat) = ½: 4.307 (n = 50), 4.303 (100), 4.283 (150), 4.271 (200), 4.263
(250). The drift downward toward ≈ 4.27 is
consistent with the predicted threshold, but the uncertainty is comparable to
the drift: inverting the curve at 0.5 ± 2·√(0.25/200) gives asymmetric ranges
of a few hundredths (e.g. n = 50: −0.05/+0.09; n = 200: −0.03/+0.01). That
inversion is a heuristic that ignores noise in neighbouring points. The trend
is suggestive, not established.

**Does not show.** Anything about worst-case complexity. It is one solver on
one distribution at small n. With
200 samples, a proportion near 0.5 has a standard error of about 0.035.

---

## E2 — Exact circuit complexity of every 4-variable function, with certificates

**Question.** What is the minimum number of two-input gates (any of the 16
binary operations) needed for each of the 65,536 functions of four variables?

**Method.** `experiments/E2_exact_circuits/`. One representative per NPN class
(222 classes). For each, SAT instances "there is a chain with exactly r gates"
for r = 1, 2, … until satisfiable (`encode.py`, `run_exact.py`).
* Upper bounds: every model is decoded to a circuit and re-simulated by code
  that does not use the encoding.
* Lower bounds: every unsatisfiable instance is refuted by CaDiCaL with a
  clausal proof, replayed by our own checker `lib/rupcheck.cpp` (`certify.py`).
* Three encodings — symmetry-broken with gate ordering, symmetry-broken
  without ordering, and plain — were run independently.

**Result.**

| C(f) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| functions | 10 | 60 | 456 | 2,474 | 10,624 | 24,184 | 25,008 | 2,720 |
| NPN classes | 2 | 2 | 5 | 20 | 34 | 75 | 72 | 12 |

* All three encodings agree on all 222 classes (wall time 20 s, 63 s, 144 s).
* 879 unsatisfiable instances (every r < C for every class, symmetry-broken
  encoding) were refuted and **all 879 proofs passed the independent checker**
  (2,976,577 proof lemmas replayed; 2 min 45 s). Re-run after the checker's
  reader was hardened, with identical counts and a check that the 222 class
  orbits cover all 65,536 functions: `certify_ordered.log`.
* The table equals the one attributed to Knuth (TAOCP 4A §7.1.2), per the
  librarian's lookup of a secondary source [HSTD17]. We had recalled the
  function counts from memory before the run; the class counts were not
  recalled and match as well.
* Mean complexity 5.20; 79.2% of functions need ≥ 5 gates, 42.3% need ≥ 6,
  4.15% need the maximum 7.
* Same method for n = 3: 8, 30, 114, 80, 24 (maximum 4).
* The counting bound L-002 proves only "some function needs ≥ 3 gates" at
  n = 4 (`counting_bound.py`).

Plain-encoding certification (one refutation at r = C − 1 per class, needing
fewer side lemmas): **222 of 222 classes verified** — 218 refutations, 6,782,174 proof lemmas replayed by the independent checker (`certify_plain.log`). The two runs share the clause generator (the plain encoding is a subset of the
symmetry-broken one), the solver and the checker, so they are a consistency
check, not independent confirmations. Independent confirmation came from the
session-1 adversarial review, whose SAT-free exhaustive search reproduced the
table function by function.

**Does not show.** Anything asymptotic. The result is a reproduction of a
known table; its value is that the pipeline is validated and the data is
certified. Trust base: `encode.py`, `rupcheck.cpp`, and lemmas L-003 (Coq) and
L-004 (prose).

---

## E3 — Hard for a proof system is not hard to compute

**Question.** How does CDCL effort scale on two families with known
exponential resolution lower bounds, and how does that compare with a
different polynomial-time method on the *same instances*?

**Method.** `experiments/E3_proof_hardness/proof_hardness.py`. Pigeonhole
PHP(n+1 → n); Tseitin parity formulas on random connected 3-regular graphs
with odd total charge (7 graphs per size). MiniSat conflicts; Gaussian
elimination over GF(2) for Tseitin.

**Result.**

| holes | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|
| conflicts | 201 | 2,498 | 11,530 | 39,063 | 510,308 | 10,712,415 | > 2·10⁷ (budget) |

Fit for 5–10 holes: conflicts ≈ 2^(2.95·holes). Deciding the instance
otherwise: compare two integers.

| Tseitin vertices | 18 | 30 | 42 | 54 | 66 | 70 |
|---|---|---|---|---|---|---|
| median conflicts | 294 | 1,877 | 12,976 | 105,369 | 621,428 | > 5·10⁶ (budget) |
| Gaussian elimination | 10 µs | 30 µs | 40 µs | 50 µs | 80 µs | 60 µs |

Fit for ≥ 18 vertices: median conflicts ≈ 2^(0.25·vertices).

**Reading.** Exponential growth is what the theorems [Haken85, Urquhart87]
require of any resolution-based method. The same instances are trivial for an
algorithm outside that proof system. This is the concrete content of the rule
"slow algorithms are not evidence for P ≠ NP".

**Does not show.** That the fits are the true asymptotic rates (six or seven
points each; a single solver; seven graphs per size).

---

## E4 — Which cheap invariants predict exact circuit complexity?

**Question.** Using E2 as ground truth: which polynomial-time-in-2ⁿ,
NPN-invariant measures of a truth table predict C(f), and can any threshold on
them *certify* a lower bound?

**Method.** `experiments/E4_invariants/invariants.py`. Ten invariants over all
65,536 functions. For each: Spearman rank correlation with C; the sound lower
bound "minimum C over functions sharing this invariant value"; and the densest
threshold property {μ ≥ θ} or {μ ≤ θ} all of whose members have C ≥ s.

**Result.**

| Invariant | Spearman ρ | density certifying C ≥ 4 | C ≥ 5 | C ≥ 6 |
|---|---|---|---|---|
| essential variables | 0.211 | 0 | 0 | 0 |
| GF(2) degree | 0.097 | 0 | 0 | 0 |
| nonlinearity | 0.181 | 0 | 0 | 0 |
| Fourier sparsity | 0.118 | 0 | 0 | 0 |
| Fourier L1 norm | 0.148 | 0 | 0 | 0 |
| max sensitivity | 0.250 | 0 | 0 | 0 |
| total influence | 0.467 | 0 | 0 | 0 |
| balance | 0.192 | 0 | 0 | 0 |
| decision-tree depth | 0.154 | 0 | 0 | 0 |
| **ANF sparsity, minimised over negations (σ)** | **0.715** | **0.717** | **0.127** | **0.002** |

True densities: C ≥ 4: 0.954; C ≥ 5: 0.792; C ≥ 6: 0.423; C ≥ 7: 0.042.

* Nine of ten invariants certify nothing beyond the trivial bound: each has a
  function of extreme invariant value and minimal complexity (e.g. the bent
  function x₀x₁ ⊕ x₂x₃ and the 4-input AND both have C = 3).
* All ten together separate 182 value-vectors (there are 222 NPN classes) and
  give a sound bound that is tight for 85% of functions — but that is a lookup
  table over n = 4, not an explanation.

**Follow-up E4b** (`mod3_sparsity.py`, `pairs_sparsity.py`). Does the one
winner survive as n grows, as a threshold property? **No.** Lemma L-005 proves that MOD 3 has
σ ≥ (2^{n+1} − 8)/3 — above what a random function has except with probability
exp(−Ω(2ⁿ)) — and linear circuits. The exact sparsity formula was checked for
every input negation up to n = 10 and sampled up to n = 14; a second, simpler
witness (a product of disjoint XORs, σ = 2^{n/2}, C = n − 1) was checked up to
n = 12.

**Follow-up for the other nine** (`witnesses.py`, lemma L-006). The zeros in
the table are not an accident of n = 4: for every even n, parity, AND and the
inner-product function attain the *maximum possible* value of each of the nine
invariants while having complexity exactly n − 1. Checked for even n ≤ 12.

**Does not show.** That no useful invariant exists; only that these ten, used
as one-sided thresholds, are not it (L-005, L-006). Two-sided conditions and
combinations are untouched.

---

## E5 — Ranking and unranking under constraints

**Question.** Piṅgala's naṣṭa and uddiṣṭa index the unconstrained list of
binary patterns directly. What happens to direct indexing when the patterns
must satisfy a CNF?

**Method.** `experiments/E5_rank_unrank/rank_unrank.py`. Part 1 implements
prastāra, naṣṭa, uddiṣṭa and saṅkhyā as described in secondary literature and
cross-checks them. Part 2 tests the three reductions of lemma L-001 against
brute force on random CNFs.

**Result.** Part 1: mutually consistent for n ≤ 10; the saṅkhyā rule computes
2ⁿ with at most 2·log₂n + 2 operations for n < 200. Part 2: all reductions
agree with brute force on 1,080 formulas (n ≤ 9); at most n + 1 oracle calls
for unrank-from-count and count-from-unrank, exactly one for count-from-rank.

**Reading.** Indexing the solution list is equivalent to counting solutions
(#SAT), a demand not known to follow even from P = NP.

**Does not show.** Anything about whether #SAT is hard. The proof of the
equivalence is L-001; the experiment only guards against slips in it.
Reduction (d) of L-001 is not exercised by the script.

---

## E6 — Size of the refutations of "f has a circuit with r gates" (follow-up, RQ-08)

**Question.** How large are the clausal proofs that certify the E2 lower
bounds, as a function of the gate budget r and of the function?

**Method.** `experiments/E2_exact_circuits/proof_sizes.py`: for every class
and every r < C(f), count the lemmas in the proof CaDiCaL emits for the
symmetry-broken instance.

**Result** (n = 4; all 879 refutations):

| r | variables | clauses | median lemmas | max lemmas |
|---|---|---|---|---|
| 1 | 24 | 196 | 20–22 | 22 |
| 2 | 52 | 635 | 50–51 | 57 |
| 3 | 85 | 1,481 | 168.5–179 | 245 |
| 4 | 124 | 2,914 | 1,698–1,728 | 2,337 |
| 5 | 170 | 5,147 | 12,951–13,337 | 19,488 |
| 6 | 224 | 8,432 | 121,448 | 152,036 |

Two observations:

1. From r = 3 on, the median proof found grows by a factor of about 7.5 to
   10.3 per additional gate, while the instance itself grows only
   polynomially.
2. At fixed r the median proof size is nearly the same whether the function's
   true complexity is r + 1 or r + 5 (the ranges in the table are the spread
   of medians across those groups). Refuting the symmetry-broken instance
   "exactly r gates" costs about the same for every function that needs more.

**Reading.** Observation 2 is expected: at fixed r the instances for different
functions differ only in the 15 unit clauses fixing the output column, so
similar proof sizes are unsurprising and are *not* evidence for any general
theme. (An earlier version of this paragraph over-reached here; corrected after
the second review.) If the growth rate in observation 1 persisted it would make
brute-force certification impractical well before interesting sizes; six data
points of one solver's proofs cannot show that it does.

**Does not show.** Lower bounds on proof size: these are sizes of proofs one
solver happened to find, hence *upper* bounds on the shortest RUP refutation.
Six data points do not establish a growth law.

---

## E7 — Does non-monotonicity help monotone functions? (follow-up, RQ-17)

**Question.** For a monotone f, compare C_mon(f), the minimum number of
fan-in-2 AND/OR gates on uncomplemented inputs, with C(f) over the full basis.
What is the smallest monotone function for which C(f) < C_mon(f)?

**Method.** `experiments/E2_exact_circuits/monotone.py` (n = 4) and
`monotone5.py` (n = 5). The E2 encoder gained a `basis` option that forbids
every operation outside a given list (the list must be closed under swapping
arguments, which the encoder now asserts). L-004 carries over to the monotone
basis: its deletion arguments only compose operations with the identity, and
its reordering argument transposes the arguments of some later gates, which
is harmless because AND and OR are symmetric. So a minimum AND/OR chain can be
taken used and ordered; AND and OR are normal and non-degenerate, and a
strictness violation such as AND(a, a) = a is a removable gate. L-003 is the
identity on AND/OR chains.

**Result, n = 4.** All 166 non-constant monotone functions have
**C_mon = C**: no gap at all. Every monotone lower bound was certified
(RUP proofs replayed by `rupcheck`); the C values come from E2 (certified).
Distribution of C_mon: 0:4, 1:12, 2:32, 3:52, 4:16, 5:44, 6:4, 7:2. The two
functions needing 7 gates are the thresholds "at least 2 of 4" and "at least 3
of 4" (one NPN class).

**Result, n = 5** (`monotone5.py`, 208 permutation classes = 7,579 non-constant
monotone functions; `results_monotone_n5.json`, `monotone_n5.log`).

| | classes | functions |
|---|---|---|
| gap found (B₂ strictly smaller) | **0** | **0** |
| no gap shown | 158 | 6,006 |
| gap undecided (a B₂ query timed out; C_mon = 8 or 9) | 43 | 1,490 |
| C_mon undecided (monotone search refuted r ≤ 8, so C_mon ≥ 9) | 7 | 83 |

C_mon over all 7,579 functions: 0:5, 1:20, 2:80, 3:260, 4:542, 5:820, 6:1860,
7:1664, 8: ≥ 755 (exact for 1,835 functions), 9: ≥ 410, ≥ 9 unresolved: 83.
For C_mon ≤ 7 this distribution, and the total 2,328 with C_mon ≥ 8, agree
exactly with the second reviewer's independent exhaustive search.

**Status of RQ-17 at n = 5.** No monotone 5-variable function is known to
benefit from non-monotone gates. Shown here for 6,006 of 7,579 functions
(solver answers, not RUP-certified), and by the reviewer's exhaustive search
for all functions with C_mon ≤ 7. Open for the 1,573 functions with C_mon ≥ 8
where a query timed out.

Method details: Per class, C_mon is computed exactly
(120-second limit per query); then the symmetry-broken full-basis encoding is queried at *every* r from the
trivial bound (essential variables − 1) up to C_mon − 1, with a 120-second limit
per query. A *gap* would be certified by a re-simulated circuit. "No gap" is
reported only when every one of those queries returns UNSAT (solver answers,
not RUP-certified), and "unknown" when one times out. (A first version queried
only r = C_mon − 1, which is not sound because that encoding is not monotone in
r; see F-007. The run was corrected and resumed before results were used.)

*Independent evidence from the second review* (reviewer's own exhaustive C++
chain enumeration, outside the repository): every monotone 5-variable
function with C_mon ≤ 7 has C = C_mon over B₂, i.e. **no gap for C_mon ≤ 7**,
and every function with C_mon ≥ 8 has C ≥ 7. The C_mon distribution over all
7,579 functions is 0:5, 1:20, 2:80, 3:260, 4:542, 5:820, 6:1860, 7:1664, ≥ 8:
2328.

Comparing with the full basis B₂ (which includes XOR) is stronger than RQ-17's
De Morgan basis {AND, OR, NOT} in one direction only: "no gap over B₂" implies
no gap over De Morgan circuits, but a B₂ gap would not by itself answer RQ-17.

**Does not show.** Anything about asymptotic gaps, which are known to be
exponential for some explicit monotone functions [Tardos88, R]. The question
is only where the first gap appears.

---

## E8 — Formula size versus circuit size at n = 4 (follow-up, RQ-18)

**Question.** A *formula* is a chain in which every gate is read by at most one
later gate (inputs may be read many times). Let L(f) be the minimum number of
binary gates in a formula for f over the full basis B₂ (leaf count L(f) + 1).
How does L compare with C over all 4-variable functions?

**Method.** `experiments/E2_exact_circuits/formula_size.py`; the encoder gained
a `formula` option adding "at most one reader" clauses per gate. Search starts
at r = C(f) (a formula is a circuit, so L ≥ C, and C is certified by E2).
Every UNSAT answer at r ≥ C is RUP-certified (144,740 lemmas replayed);
every witness is re-simulated and its fan-out re-checked.

*Why the symmetry breaking stays sound for formulas.* Take a minimum formula.
L-003 normalization keeps the wiring, so fan-out is unchanged. The deletion
arguments of L-004 Claim A replace reads of a deleted gate g (computing u(a))
by reads of a. Since a was read only by g, a's fan-out does not grow, and the
result is a smaller formula. So a minimum formula is strict, non-degenerate and
used. Reordering gates (Claim B) does not change who reads whom.

**Result.**

| L(f) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| functions | 10 | 60 | 456 | 2,474 | 10,624 | 24,184 | 24,640 | 3,088 |

* L(f) = C(f) for 65,168 of the 65,536 functions. The other **368 functions
  (4 NPN classes, all with C = 6) have L = 7**: one extra gate. No function
  needs more than 7.
* One of the four classes is the symmetric function "exactly two of four
  inputs are 1" (truth table 0x1668), with C = 6 and L = 7.

**Reading.** At n = 4, fan-out buys at most one gate. The asymptotic gap between
formulas and circuits is not established for explicit functions either: the
best explicit formula lower bounds are near-cubic (recalled, not in the
bibliography), and circuits are only known to need about 3n. So n = 4 says
nothing about it.

**Does not show.** Anything asymptotic; no comparison with Knuth's published
formula-length table was made (not consulted).

---

## E9 — Certified lower bounds for symmetric 5-variable functions (follow-up, RQ-01)

**Question.** Exact B₂ circuit complexity of MOD3₅ = [|x| ≡ 0 mod 3],
[|x| ≡ 1 mod 3] and EXACT2₅ = [|x| = 2] on five variables.

**Method.** `experiments/E2_exact_circuits/symmetric5.py`: symmetry-broken
encoding at r = 4, 5, … (r < 4 is excluded by L-006(a)), CaDiCaL with a
15-minute limit per query, and every UNSAT proof replayed by `rupcheck`. By
L-004 Claim B, refuting every r < s proves C(f) ≥ s. Upper bounds:
`symmetric5_upper.py`, plain encoding, satisfiable at r iff C(f) ≤ r.
Parity is included as a sanity check (C = 4).

**Result.**

| function | certified lower bound | lemmas replayed | upper bound |
|---|---|---|---|
| PARITY₅ (sanity) | 4 = exact | — | 4 |
| [|x| ≡ 0 mod 3] | **C ≥ 8** | 1,657,642 | **≤ 10** (explicit circuit) |
| [|x| ≡ 1 mod 3] | **C ≥ 8** | 1,908,780 | **≤ 9** |
| [|x| = 2] | **C ≥ 8** | 1,572,162 | **≤ 9** |

So C([|x| ≡ 0 mod 3]) ∈ {8, 9, 10}, and C([|x| ≡ 1 mod 3]),
C([|x| = 2]) ∈ {8, 9}. Lower-bound queries at r = 8 timed out after 15 minutes;
upper-bound queries (plain encoding, downward from 14, 5-minute limit) found
circuits down to the sizes shown and then timed out at the next size. The
upper-bound circuits are stored in `results_symmetric_n5_upper.json` and were
re-simulated by a second, independent evaluator. The refutation at r = 7 took 4–7 minutes of solving per
function, and its proofs (≈ 1.5 million lemmas, ≈ 220 MB) made the checker's
deletion support necessary (F-008).

**Does not show.** Anything asymptotic. These bounds are tiny compared with
the 2ⁿ/n regime and say nothing about explicit lower bounds for growing n.

---

## Formal verification (not one of the five, run alongside)

`formal/Ananta.v` compiles under Coq 8.18 and `Print Assumptions` reports
"Closed under the global context" for: resolution soundness; soundness of a
resolution-refutation checker; correctness of exhaustive-search SAT; and the
chain-normalization lemma L-003 that the E2 encoding depends on.

## Reproducing

```bash
pip install -r requirements.txt            # python-sat numpy scipy networkx
# system: g++, cadical, coq
cd experiments/E2_exact_circuits
python3 run_exact.py 4 --out results_n4_ordered.json     # ~20 s on 4 cores
python3 certify.py results_n4_ordered.json               # ~3 min
python3 counting_bound.py
python3 proof_sizes.py results_n4_ordered.json           # ~40 s
python3 formula_size.py results_n4_ordered.json          # ~20 s
python3 monotone.py results_n4_ordered.json              # ~10 s
cd ../E4_invariants && python3 invariants.py ../E2_exact_circuits/results_n4_ordered.json
python3 mod3_sparsity.py 14 && python3 pairs_sparsity.py && python3 witnesses.py 12
cd ../E5_rank_unrank && python3 rank_unrank.py
cd ../E3_proof_hardness && python3 proof_hardness.py     # ~10 min
cd ../E1_phase_transition && python3 phase_transition.py # hours if n = 250 is left in; n <= 200 takes ~15 min
cd ../../formal && coqc Ananta.v
```
