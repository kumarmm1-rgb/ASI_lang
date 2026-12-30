# Computational experiments — registry

Design, results and limits: `docs/07_experiments.md`. This file is the
registry: what was run, how, and where the outputs are.

| ID | Title | Command (from the experiment's directory) | Seed | Wall time | Outputs | Status |
|---|---|---|---|---|---|---|
| E1 | Random 3-SAT threshold and hardness peak | `python3 phase_transition.py --out results.json` | 20261230 | > 1 h | `run.log`, `results.json` | Complete (70 points) |
| E2 | Exact circuit complexity, n = 3, 4 | `python3 run_exact.py 4 --out results_n4_ordered.json` (+ `--no-order`, `--plain`) | none (deterministic up to solver) | 20 s / 63 s / 144 s | `results_n4_*.json`, `run_n4_*.log` | Complete |
| E2c | Certification of E2 lower bounds | `python3 certify.py results_n4_ordered.json`; `… results_n4_plain.json --plain` | — | 2 min 45 s; plain ~45 min | stdout; `certify_plain.log` | Ordered: 222/222 verified. Plain: 222/222 verified |
| E2b | Counting bound table | `python3 counting_bound.py` | — | < 1 s | `counting_bound.log` | Complete |
| E6 | Refutation sizes by gate budget (RQ-08) | `python3 proof_sizes.py results_n4_ordered.json` (in E2 dir) | — | 40 s | `proof_sizes.log`, `proof_sizes.json` | Complete |
| E7 | Monotone vs general complexity (RQ-17) | `python3 monotone.py results_n4_ordered.json`; `python3 monotone5.py --budget 120 --procs 2` (in E2 dir) | — | 7 s; n = 5 hours | `monotone_n4.log`, `monotone_n5.log`, `results_monotone_n*.json` | n = 4 complete (no gap, certified); n = 5 complete within time limits: no gap found, 6,006/7,579 shown, rest undecided |
| E8 | Formula vs circuit size, n = 4 (RQ-18) | `python3 formula_size.py results_n4_ordered.json` (E2 dir) | — | 20 s | `formula_n4.log`, `results_formula_n4.json` | Complete, certified |
| E9 | Symmetric 5-variable functions (RQ-01) | `python3 symmetric5.py --budget 900`; `python3 symmetric5_upper.py --budget 600` (E2 dir) | — | ~1 h; upper bounds ~1 h | `symmetric_n5*.log`, `results_symmetric_n5*.json` | Lower bounds C ≥ 8 certified; see `docs/07` for upper bounds |
| E3 | Resolution-hard families vs polynomial methods | `python3 proof_hardness.py --out results.json` | 20261230 | ~10 min | `run.log`, `results.json` | Complete |
| E4 | Invariants vs exact complexity | `python3 invariants.py ../E2_exact_circuits/results_n4_ordered.json` | — | 17 s | `run.log`, `results.json` | Complete |
| E4b | MOD 3 and paired-XOR sparsity checks | `python3 mod3_sparsity.py 14`; `python3 pairs_sparsity.py` | — | < 1 min | `mod3_run.log`, `pairs_run.log` | Complete |
| E4c | Maximum of σ for n ≤ 4 (RQ-05) | `python3 sigma_max.py` (E4 dir) | — | seconds | `sigma_max.log` | Complete |
| E5b | Ranking within constraint languages (L-007) | `python3 rank_dichotomy.py` (E5 dir) | 20261230, 7 | 10 s | `dichotomy_run.log` | Complete |
| E5 | Ranking / unranking reductions | `python3 rank_unrank.py` | 20261230 | 3 s | `run.log` | Complete |

## Budget notes

Nothing in session 1 exceeded one CPU-hour except E1's n = 250 rows, which were
not worth their cost: the n ≤ 200 rows already show the effect. Do not extend
E1 to larger n without a question that needs it (RQ-14 needs more *samples*
and a fit, not larger n).

## Queued experiments (not run)

| ID | For | Sketch | Expected cost |
|---|---|---|---|
| E8 | RQ-09 | Exact minimum resolution refutation size for PHP, n ≤ 5 (SAT encoding of proofs) | hours, uncertain |
| E9 | RQ-01 | Exact synthesis for MOD3, MAJ, TH2 at n = 5, 6 with time limits | hours |
