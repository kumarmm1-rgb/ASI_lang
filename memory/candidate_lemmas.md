# Candidate lemmas (not yet proved)

**CL-001 — RESOLVED as L-006 (and L-005).** For each of: Fourier sparsity, spectral norm, max sensitivity,
decision-tree depth — there is an explicit function family with linear-size
circuits whose invariant value is at least that of a typical random function.
(L-005 analogues; RQ-04.) Expected easy for sensitivity and decision-tree
depth (parity has both maximal and C = n − 1); Fourier measures need a
different witness since parity is Fourier-1-sparse.

**CL-002 — observed, not written as a lemma (see X-005).** ∏_{i ≤ n/2}(x_{2i−1} ⊕ x_{2i}) has exactly 2^a·3^b ± 1 ANF
monomials under a negation pattern, hence σ ≥ 2^(n/2) − 1 with C = n − 1.
(X-005; simple; write up and check.)

**CL-003 — RESOLVED as L-007 (for Γ with constants).** For a constraint language Γ closed under fixing variables to
constants, lexicographic ranking of solutions of Γ-formulas is
polynomial-time Turing equivalent to #CSP(Γ). (RQ-12; direction ⇐ is L-001(a)
verbatim; direction ⇒ needs a replacement for the ψ construction, or use
binary search via unranking as in L-001(b), which stays inside Γ.)
Note: (b) appears to give "#CSP(Γ) ≤ UNRANK(Γ)" with no change of language —
check carefully; if right, only RANK needs new work.

**CL-004 — RESOLVED as L-006(a).** In any minimum chain for a function with n essential variables,
every input is read by some gate and C(f) ≥ n − 1. (Standard; needed whenever
the "trivial bound" is quoted, as in E4. Not yet written as a lemma.)
