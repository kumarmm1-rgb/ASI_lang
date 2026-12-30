# Known counterexamples

**X-001.** Object: M_n(x) = [|x| ≡ 0 mod 3]. Kills: H-003 for all large
thresholds — σ(M_n) ≥ (2^(n+1) − 8)/3 while C(M_n) ≤ 7n − 11. Proof: L-005.
Check: `experiments/E4_invariants/mod3_sparsity.py`.

**X-002.** Object: Tseitin parity formulas on connected 3-regular graphs with
odd total charge. Kills: "an instance family on which the best SAT solvers
take exponential time is evidence of computational hardness" — decided by
Gaussian elimination in microseconds. Published basis: [Urquhart87, V].
Observed: E3 (median conflicts ≈ 2^(0.25·|V|), CDCL over budget at 70 vertices).

**X-003.** Object: pigeonhole formulas PHP(n+1 → n). Kills: H-005 and any
claim that a resolution-based procedure is polynomial. Published basis:
[Haken85, V]. Observed: E3.

**X-004.** Object: the function x₀x₁ ⊕ x₂x₃ (bent, maximal nonlinearity 6 at
n = 4) and the 4-input AND (maximal GF(2) degree), both with C = 3, the
minimum possible for a function of four essential variables. Kills: "high
nonlinearity / high degree certifies above-trivial circuit size" at n = 4.
Observed: E4 (no threshold on either invariant certifies C ≥ 4).

**X-005.** Object: ∏_{i=1}^{n/2} (x_{2i−1} ⊕ x_{2i}). Under an input negation
that flips exactly one variable in b of the pairs, its ANF has exactly
2^(n/2−b)·3^b monomials, so σ = 2^(n/2) while C = n − 1. A simpler, weaker
witness than X-001 for the same point. Status: **observed** for all shifts,
even n ≤ 12 (`experiments/E4_invariants/pairs_sparsity.py`); the general
statement is immediate from multiplying out disjoint factors but is not
written up as a lemma (CL-002).
