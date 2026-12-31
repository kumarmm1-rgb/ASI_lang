# 3. Taxonomy of approaches

"Promise" below is this project's judgment, not a fact. The column "status vs
barriers" summarizes `04_barriers.md`.

## Toward P ≠ NP

| # | Approach | Core idea | Best results | Status vs barriers | Promise |
|---|---|---|---|---|---|
| A1 | Diagonalization | Simulate and flip all small machines | Time/space hierarchies [HS65] | Blocked by relativization [BGS75] unless combined with non-relativizing ingredients | Low alone; essential as an ingredient |
| A2 | Combinatorial circuit lower bounds | Restrictions, approximations, gate elimination | AC⁰ [Hastad86], AC⁰[p] [Razborov87, Smolensky87], monotone [Razborov85], 3.1n general [LY22] | Mostly natural [RR97]; gate elimination seems limited to small linear bounds | Low for P/poly |
| A3 | Algorithms ⟹ lower bounds | A slightly-faster-than-brute-force SAT algorithm for a circuit class yields lower bounds against it | NEXP ⊄ ACC⁰ [Williams14], NQP ⊄ ACC⁰ [MW18] | Designed to evade relativization and natural proofs; reaches only weak classes so far | **High**. Reported 2026: circuit lower bounds derived from the new subexponential counting algorithms (Wu–Wang, arXiv 2611.02560) — the programme working at a new scale |
| A4 | Meta-complexity | Study the complexity of computing complexity (MCSP, Kolmogorov) | Hirahara18, LP20, Hirahara22; magnification OS18 | Magnification faces the locality barrier [CHOPRS20] | **High** (active, structurally new) |
| A5 | Proof complexity | Lower bounds for ever stronger proof systems; NP ≠ coNP in the limit [CR79] | Resolution, bounded-depth Frege, cutting planes, polynomial calculus | No barrier theorem of the same kind; Frege lower bounds stuck for decades | **Medium-high**; rich in checkable small cases |
| A6 | Geometric complexity theory | Separate orbit closures (permanent vs determinant) by representation-theoretic obstructions [MS01] | No occurrence obstructions [BIP19] removed the simplest route | Believed to avoid natural proofs; targets VP ≠ VNP first; very long horizon | Medium, long-term |
| A7 | Algebraic circuit lower bounds | Partial derivatives, shifted partials, rank methods | Constant-depth algebraic circuit lower bounds **(recalled: Limaye–Srinivasan–Tavenas 2021; not in bibliography yet)** | "Algebraic natural proofs" barrier is conditional and less settled | Medium |
| A8 | Hardness vs randomness | Derandomization ⟺ lower bounds [NW94, IW97] | Equivalences, not unconditional bounds | Tool rather than route | Supporting |
| A9 | Logic / independence | Show P ≠ NP unprovable in weak theories, or find the right axioms | Razborov95 | Explains difficulty; does not resolve | Supporting |
| A10 | Statistical physics | Solution-space geometry (clustering, condensation) of random CSPs | Thresholds [MPZ02, DSS22]; algorithmic barriers for classes of algorithms [ACO08] | Average-case, specific algorithm classes; XOR-SAT has similar geometry yet is in P | Low for worst case; good for intuition and tests |

## Toward P = NP

| # | Approach | Core idea | Why it has failed so far |
|---|---|---|---|
| B1 | Direct algorithms for SAT | Smarter search (DPLL, CDCL, local search); since Oct 2026 also algebraic counting (reported) | CDCL is bounded by resolution, which has exponential lower bounds [Haken85]. The October 2026 preprints (reported, unrefereed) give 2^{o(n)} algorithms, galactic in their constants; still not polynomial, so no step toward P = NP (`notes/frontier_2026.md`) |
| B2 | Compact LP/SDP formulations | Express an NP-hard polytope with polynomially many constraints | Provably impossible for TSP and others [Yannakakis91, FMPTW15] |
| B3 | Algebraic methods | Gröbner bases / Nullstellensatz / sum-of-squares hierarchies | Degree lower bounds on the same hard families (parity, pigeonhole, random CSPs) **(recalled)** |
| B4 | Structural tractability | Bounded treewidth, Schaefer classes, backdoors | Fixed-parameter results; the parameter is unbounded in the worst case |
| B5 | Unconventional models | Analog, quantum, DNA, "physical" solvers | Either exponential resources hidden in precision/energy/time, or (quantum) only quadratic speedup for unstructured search [BBBV97] |
| B6 | Non-constructive / galactic | Algorithm exists but is unknown or astronomically slow | Logically possible; no evidence. Levin's universal search is optimal up to a constant *if* a polynomial algorithm exists [Levin73] |

## Equivalent and neighbouring formulations worth tracking

* P = NP ⟺ SAT ∈ P ⟺ every NP search problem is in FP (self-reducibility).
* NP ⊄ P/poly (stronger than P ≠ NP).
* NP ≠ coNP ⟺ no polynomially bounded proof system [CR79] (stronger than P ≠ NP).
* Existence of one-way functions (stronger than P ≠ NP); equivalent to mild
  average-case hardness of time-bounded Kolmogorov complexity [LP20].
* VP ≠ VNP: the algebraic analogue [Valiant79b]; neither implies nor is implied
  by P ≠ NP unconditionally, though non-uniform Boolean separations and GRH
  connect them **(recalled)**.
* #SAT ∈ FP ⟺ ranking/unranking of solutions in FP *(L-001)* — strictly a
  stronger demand than P = NP as far as is known.

## How this project uses the taxonomy

Three approaches are selected for first investigation in
`08_candidate_approaches.md`: A3, A4, A5. B1 is kept alive as a *falsification
service*: every algorithmic idea is run against the hard families in E3 before
any time is spent on it.
