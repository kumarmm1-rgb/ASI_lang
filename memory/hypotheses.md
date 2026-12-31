# Hypotheses

```
Hypothesis: H-001
Statement: P ≠ NP.
Motivation: Mission target (Outcome B).
Dependencies: none established.
Evidence: None that this project counts. (Expert consensus and the failure of
  all known algorithms are recorded as sociology, not evidence.)
Counterexamples: none.
Status: Unverified
Note (2026-12-30): the reported refutations of ETH and SETH do not affect
  this hypothesis; P ≠ NP is consistent with ETH failing.
Next action: none directly; pursued through CA-1, CA-2, CA-3.
```

```
Hypothesis: H-002
Statement: P = NP.
Motivation: Mission target (Outcome A). Kept open by rule.
Dependencies: none established.
Evidence: None.
Counterexamples: none. (Oracle separations and lower bounds for restricted
  models do not refute it.)
Status: Unverified
Note (2026-12-30): reported 2^{o(n)} algorithms for 3-SAT (unrefereed,
  galactic constants) are not polynomial and are not evidence for P = NP.
Next action: any proposed algorithm goes through the falsification service
  (pigeonhole, Tseitin, random 3-SAT at threshold) before further work.
```

```
Hypothesis: H-003
Statement: Some threshold property {f : σ(f) ≥ θ_n} of negation-minimised ANF
  sparsity σ certifies superlinear circuit size, i.e. min{C(f) : σ(f) ≥ θ_n} = ω(n).
Motivation: σ was the only one of ten invariants predictive of C(f) at n = 4 (E4).
Dependencies: none.
Evidence: E4: Spearman 0.715 with C at n = 4; certifies C ≥ 5 on 12.7% of functions.
Counterexamples: X-001 (MOD 3). L-005: false for every θ_n ≤ (2^(n+1) − 8)/3,
  hence for every threshold whose property has density above exp(−Ω(2^n)).
Status: Disproved for all large thresholds (L-005). Open only for
  θ_n > (2^(n+1) − 8)/3, where the property is doubly-exponentially sparse.
Further evidence against even the residual range: at n = 4 the maximum σ = 10
  is attained by one NPN class with C = 6 < 7 = max C (`E4/sigma_max.py`).
Next action: RQ-05 at n = 5 (needs a faster σ computation over NPN classes);
  low priority.
```

```
Hypothesis: H-004
Statement: There is a polynomial-time algorithm that, given a CNF φ and k,
  outputs the k-th satisfying assignment of φ in lexicographic order.
Motivation: Constrained analogue of Piṅgala's naṣṭa (docs/05 §5.1).
Dependencies: L-001.
Evidence: none.
Counterexamples: none (it is not refuted).
Status: Reduced — equivalent to #SAT ∈ FP (L-001); implies P = NP and PH = P;
  not known to follow from P = NP.
Refinement (L-007): for Boolean constraint languages with constants,
  unranking is in FP iff counting is; if also CSP(Γ) ∈ P, the same holds for
  ranking. With FP ≠ #P and the (recalled) counting dichotomy, ranking is then
  in FP exactly for affine (XOR) languages.
Next action: RQ-12′ — languages with NP-complete decision.
```

```
Hypothesis: H-005
Statement: CDCL SAT solving runs in polynomial time on pigeonhole formulas.
Motivation: Falsification-service baseline for Direction F.
Dependencies: none.
Evidence: none.
Counterexamples: Published: resolution refutations of PHP are exponential
  [Haken85, V], and CDCL without extensions produces resolution refutations
  (standard; not re-proved here). Observed: E3, conflicts ≈ 2^(2.95·holes)
  for 5 ≤ holes ≤ 10.
Status: Disproved (by the published theorem; the experiment only illustrates)
Next action: none.
```

```
Hypothesis: H-006
Statement: A single fixed-formula NPN-invariant measure μ, computable in
  poly(2^n) time, satisfies μ(f) ≤ C(f) for all f and μ(f) = C(f) for more
  than half of all 4- and 5-variable functions.
Motivation: RQ-03; would be a compact "explanation" of small-n complexity.
Dependencies: exact tables (E2 for n = 4; n = 5 not computed).
Evidence: joint vector of ten invariants is tight on 85% at n = 4, but that is
  a lookup over 182 fibres, not a formula.
Counterexamples: none yet; each single invariant tested is tight on < 6%, and
  L-006 shows no single one-sided threshold can help for any n.
Status: Unverified (low prior)
Next action: bounded symbolic search over small formulas in the ten invariants.
```
