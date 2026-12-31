# Verified intermediate lemmas

Every statement here has a complete proof in this file. None of them is new
mathematics of any significance: L-001 to L-004 are textbook-level or folklore,
L-005 is elementary and very likely folklore too, and L-006 and L-007 only
assemble standard facts. **None of them bears
directly on whether P = NP.** They are the checked foundation that the
experiments and later sessions build on.

| ID | Statement (short) | Proof | Independent check |
|---|---|---|---|
| L-001 | Ranking and unranking of satisfying assignments are polynomial-time equivalent to #SAT | below | Reductions tested on 1080 random formulas (E5) |
| L-002 | Counting bound on the number of functions with circuits of size ≤ s | below | Compared with exact counts at n = 4 (E2) |
| L-003 | Normalization: a chain can be rewritten with operations fixing (0,0) ↦ 0 | below | **Machine-checked in Coq** (`formal/Ananta.v`) |
| L-004 | Soundness of the symmetry breaking used in the SAT encoding | below | Three encodings agree on all 222 classes (E2) |
| L-005 | MOD 3 has dense ANF under every negation, yet linear circuits; so no large threshold property of ANF sparsity σ is useful beyond linear size (large n) | below | Formula checked for every shift, n ≤ 10 (E4b) |
| L-007 | For constraint languages with constants: unranking ≡ counting always; ranking ≡ counting whenever deciding is easy. XOR systems: ranking in P; 2-SAT, Horn: ranking #P-hard | below | `rank_dichotomy.py`: 1620 CNFs + 600 XOR systems |
| L-006 | Each of nine standard invariants attains its maximum on a function of complexity n − 1; one-sided thresholds on them certify nothing | below | Witnesses checked for even n ≤ 12 (`witnesses.py`) |

Notation. A function is f : {0,1}ⁿ → {0,1}. |x| is Hamming weight. ⊕ is XOR.

---

## Circuit model used throughout

A **chain** on n inputs is a sequence of gates g_n, …, g_{n+r−1}. Nodes
0,…,n−1 are the inputs x_0,…,x_{n−1}. Gate g_i has two argument nodes j, k < i
and an arbitrary operation op_i : {0,1}² → {0,1}; its value is
op_i(node_j, node_k). The chain **computes** the function of its last gate.
Its **size** is r. A chain is **strict** if j ≠ k for every gate.

f is **trivial** if it is constant, x_j or ¬x_j. For non-trivial f,
**C(f)** is the least size of a chain computing f; for trivial f, C(f) = 0 by
convention. This is the "combinational complexity" over the full binary basis
B₂ used by Knuth (TAOCP 4A §7.1.2).

f is **normal** if f(0,…,0) = 0. An operation is **normal** if op(0,0) = 0. An
operation is **degenerate** if it does not depend on both arguments.

Since ¬f is computed by complementing the last operation of a chain for f,
C(¬f) = C(f) for non-trivial f.

---

## L-003 (normalization) — machine-checked

**Statement.** Let K be a chain on n inputs. For each node v let z_v be the
value of v on the all-zero input. Let K′ have the same wiring as K and
operations

  op′_i(a, b) = op_i(a ⊕ z_j, b ⊕ z_k) ⊕ z_i   (j, k the arguments of gate i).

Then every op′_i is normal, and on every input each node v of K′ takes the
value (value of v in K) ⊕ z_v. In particular if K computes a normal f, so does
K′, with the same size and wiring.

**Proof.** Normality: op′_i(0,0) = op_i(z_j, z_k) ⊕ z_i = z_i ⊕ z_i = 0.
Values: by induction along the chain. Inputs have z_v = 0 and are unchanged.
If the claim holds for nodes j, k then gate i of K′ evaluates to
op_i((v_j ⊕ z_j) ⊕ z_j, (v_k ⊕ z_k) ⊕ z_k) ⊕ z_i = op_i(v_j, v_k) ⊕ z_i = v_i ⊕ z_i. ∎

**Formal counterpart.** `normalize_correct`, `normalize_normal` and
`normalize_inputs` in `formal/Ananta.v`; Coq reports all three "Closed under
the global context" (no axioms). The Coq chain model allows j = k and
arbitrary indices (out-of-range reads return 0), which is more general than
needed.

---

## L-004 (soundness of the symmetry breaking in E2)

**Claim A.** Let f be non-trivial and let K be a minimum-size chain for f.
Then (1) K is strict and no operation of K is degenerate; (2) every gate
except the last is an argument of some later gate.

*Proof.* (2) An unread non-last gate can be deleted, giving a smaller chain for f.

(1) Suppose gate g computes u(a) for an earlier node a and a unary map
u ∈ {0, 1, id, ¬}. This covers a degenerate operation and also j = k.

*Case g is the last gate.* Then f = u(a). If a is an input, f is trivial,
contradiction. If a is a gate, delete every gate after a and replace op_a by
u∘op_a: a chain of smaller size computing f (if u is constant, f is trivial,
again a contradiction).

*Case g is not last.* Delete g; in every later gate h that reads g, replace
that argument by a and compose op_h with u on that argument. All remaining
nodes compute the same functions as before, and the chain is one gate smaller.
(The new h may read a twice; chains are allowed to.) Contradiction. ∎

**Claim B (what the SAT search relies on).** Let n ≥ 2, f normal and
non-trivial, r = C(f). There is a chain of size exactly r computing f that is
simultaneously: strict; normal; non-degenerate; "used" (every non-last gate is
read later); and **ordered**: whenever gate i+1 does not read gate i, the
argument pairs satisfy (k_i, j_i) ≤ (k_{i+1}, j_{i+1}) lexicographically, where
j < k are the arguments.

*Proof.* Take a minimum chain K. Normalize it (L-003): K′ has the same size
and computes f, so it is also minimum, and by Claim A it is strict,
non-degenerate and used; by L-003 it is normal.

By "used", every gate has a directed path to the last gate, so the last gate
comes last in every topological order of the gates. Among all topological
orders of K′, pick one whose sequence of pairs ((k_n, j_n), (k_{n+1}, j_{n+1}), …)
is lexicographically least. Suppose it violated the ordering condition at
position i: gate i+1 does not read gate i and (k_{i+1}, j_{i+1}) < (k_i, j_i).
Swapping the two gates is again a topological order. Relabel nodes i ↔ i+1.
Neither swapped gate's own pair changes (both pairs refer to nodes below i).
Positions before i are untouched, and position i of the relabelled sequence now
holds the smaller pair, so the relabelled sequence is lexicographically smaller.
(A later gate reading both i and i+1 has its pair re-sorted after relabelling,
with its operation's arguments transposed. That preserves normality and
non-degeneracy, and only affects positions after i, which do not matter for
the comparison.) That is a lexicographically smaller
sequence, contradiction. Reordering does not affect strictness, normality,
non-degeneracy or usedness. ∎

**Corollary (correctness of E2).** For normal non-trivial f on n ≥ 2 inputs:

* *Symmetry-broken encoding.* The instance at size r is satisfiable for
  r = C(f) (Claim B) and unsatisfiable for every r < C(f) (any model decodes
  to a genuine chain of size r for f). Hence C(f) = min{r : satisfiable},
  **provided every r below the minimum is refuted**, which E2 does. Nothing is
  claimed about r > C(f).
* *Plain encoding* (strict wiring, all eight normal operations, no other
  constraints). Satisfiable at r iff C(f) ≤ r. (⇐: take the chain from
  Claim B and insert r − C(f) dummy gates "constant 0 of nodes 0,1" before the
  first gate, shifting indices.) So a single refutation at r = C(f) − 1
  certifies the lower bound using only L-003 and the remark that a gate reading
  one node twice can read any second node and ignore it.

---

## L-002 (counting bound)

**Statement.** For n ≥ 2 and s ≥ 0, the number of functions f on n variables
with C(f) ≤ s is at most

  B(n, s) = 2·(1 + n + Σ_{r=1}^{s} Π_{i=0}^{r−1} 5·C(n+i, 2)).

Consequently, if B(n, s) < 2^{2ⁿ} then some f on n variables has C(f) > s.

**Proof.** It suffices to count normal functions and double (f ↦ ¬f is a
bijection between normal and non-normal functions preserving C). Normal
trivial functions: 0 and x_0,…,x_{n−1}, i.e. 1 + n. A normal non-trivial
function with C(f) = r is computed (Claim B) by a strict, normal,
non-degenerate chain of size exactly r. Gate number i (counting from 0) of
such a chain has C(n+i, 2) choices of argument pair and 5 choices of operation
(of the 8 normal operations, three are degenerate: 0, a, b). ∎

**Numbers** (`experiments/E2_exact_circuits/counting_bound.py`). At n = 4 the
bound is exact for s ≤ 1 (10, 70), loose at s = 2 (3070 against the true 526),
and vacuous from s = 3. It proves max C ≥ 3 for n = 4; the truth is 7. For
n = 5 it proves ≥ 5; the truth is 12 (Knuth, not reproduced here).

**Why it matters.** This is Shannon's 1949 argument: it shows hard functions
*exist* (indeed almost all functions are hard) without exhibiting one. The
whole difficulty of circuit lower bounds is to do this for an *explicit*
function, where the best peer-reviewed bound we know of is 3.1n − o(n)
(unrefereed late-2026 work reports more, including a superlinear bound for a
problem in P; `notes/frontier_2026.md`).

---

## L-001 (ranking and unranking satisfying assignments ≡ #SAT)

Order assignments to x_1,…,x_n lexicographically with x_1 most significant and
0 < 1. For a CNF φ let Sol(φ) be its satisfying assignments in that order.

* **#SAT**: (φ, n) ↦ |Sol(φ)|.
* **UNRANK**: (φ, n, k) ↦ the k-th element of Sol(φ) (k ≥ 1), or ⊥ if k > |Sol(φ)|.
* **RANK**: (φ, n, a) with a ∈ Sol(φ) ↦ the position of a in Sol(φ).

**Theorem.** The three are equivalent under polynomial-time Turing reductions:

 (a) UNRANK is computable with n + 1 calls to #SAT;
 (b) #SAT is computable with at most n + 1 calls to UNRANK;
 (c) #SAT is computable with one call to RANK;
 (d) RANK is computable with at most n calls to #SAT.

**Proof.** For a partial assignment p to x_1,…,x_i, let φ|p be φ with satisfied
clauses deleted and falsified literals removed. It is a CNF on x_{i+1},…,x_n,
and |Sol(φ|p)| is the number of elements of Sol(φ) extending p.

(a) If k > #SAT(φ) output ⊥. Otherwise build the prefix one bit at a time,
maintaining: *the answer is the k′-th solution among those extending p*. With
z = #SAT(φ|p0): if k′ ≤ z append 0; otherwise append 1 and replace k′ by k′ − z.
Correct because all solutions extending p0 precede all those extending p1.

(b) "UNRANK(φ, n, k) ≠ ⊥" holds iff k ≤ |Sol(φ)|, so it is monotone in k. Binary
search for the largest such k in {0,…,2ⁿ} uses ⌈log₂(2ⁿ + 1)⌉ = n + 1 calls.

(c) Add a fresh variable y, more significant than all x_i, and let

  ψ = ⋀_{C ∈ φ} (C ∨ y) ∧ ⋀_{i=1}^{n} (¬y ∨ x_i).

With y = 0 the first group reduces to φ and the second is satisfied; with
y = 1 the first group is satisfied and the second forces x = 1ⁿ. So
Sol(ψ) = {(0, a) : a ∈ Sol(φ)} followed by (1, 1ⁿ), and
#SAT(φ) = RANK(ψ, n+1, (1, 1ⁿ)) − 1. The query is legal: (1, 1ⁿ) satisfies ψ.

(d) rank(a) = 1 + Σ_{i : a_i = 1} #SAT(φ | a_1…a_{i−1} 0): the solutions before
a are exactly those that first differ from a at a position i where a_i = 1 and
they have 0. ∎

**Corollaries.**
1. UNRANK ∈ FP ⟺ RANK ∈ FP ⟺ #SAT ∈ FP.
2. Any of these implies P = NP (φ is satisfiable iff #SAT(φ) > 0), and in fact
   P = PP, hence by Toda's theorem [Toda91] the polynomial hierarchy collapses to P.
3. The converse is not known: P = NP is not known to imply #SAT ∈ FP.
4. Ranking and unranking are #P-hard even for formula classes whose
   satisfiability is in P, because #SAT is #P-complete already for monotone
   2-CNF [Valiant79c, recalled — not re-read]. For UNRANK use (b), which keeps
   the formula. For RANK, (c) does not apply (ψ is not monotone 2-CNF);
   instead note that 1ⁿ satisfies every monotone CNF and is lexicographically
   last, so #SAT(φ) = RANK(φ, 1ⁿ). (Session-1 review caught the gap.)

**Reading.** Finding *one* solution and *addressing the solution list by index*
are different tasks. The second is at least as hard as counting. See
`05_unconventional_and_historical.md` for why this is the precise modern form
of a question suggested by Piṅgala's naṣṭa and uddiṣṭa procedures.

**Check.** `experiments/E5_rank_unrank/rank_unrank.py` runs (a), (b), (c)
against brute force on 1080 random CNFs with n ≤ 9; all agree, with oracle-call
counts within the stated bounds. (d) is not tested there.

---

## L-005 (ANF sparsity cannot be a large useful property)

For f on n variables, sp(f) is the number of monomials in its algebraic normal
form over GF(2), and

  σ(f) = min over a ∈ {0,1}ⁿ, b ∈ {0,1} of sp( f(x ⊕ a) ⊕ b ).

σ is invariant under permuting inputs, negating inputs and negating the output,
and is computable in time polynomial in 2ⁿ. In experiment E4 it was the *only*
one of ten invariants with real predictive power for C(f) at n = 4.

Let M_n(x) = 1 iff |x| ≡ 0 (mod 3), and N_r(d) = #{subsets of a d-set of size ≡ r mod 3}.

**(i) Exact formula.** For a of Hamming weight w,

  sp( M_n(x ⊕ a) ) = 2ⁿ − 1 − N_{2w mod 3}(n) + 2·[3 | w].

**(ii) Bound.** σ(M_n) ≥ (2^{n+1} − 8)/3 for all n ≥ 1.

**(iii) Upper bound on complexity.** C(M_n) ≤ 7n − 11 for n ≥ 2 (in
particular C(M_n) = O(n)).

**(iv) Rarity.** For uniformly random f and t ≥ 2^{n−1},
Pr[σ(f) ≥ t] ≤ exp(−2(t − 2^{n−1})² / 2ⁿ).

**(v) Corollary.** Let P_θ = {f : σ(f) ≥ θ}. If the density of P_θ exceeds

  ε_n = exp(−2(2ⁿ/6 − 8/3)² / 2ⁿ) = 2^{−Ω(2ⁿ)}   (n ≥ 4),

then M_n ∈ P_θ, so membership in P_θ certifies no circuit lower bound above
7n − 11. In particular no threshold property of σ can be both *large* in the
sense of Razborov–Rudich (density ≥ 2^{−cn} for a constant c) and *useful*
beyond linear size, for all n ≥ n₀(c). The statement is weak or vacuous for
small n: ε₄ = 1, ε₅ ≈ 0.64, ε₆ ≈ 0.14.
This is unconditional: no cryptographic assumption is used.

**Proof of (i).** Let S = supp(a), |S| = w, g(x) = M_n(x ⊕ a). The ANF
coefficient of the monomial x^T is c_T = ⊕_{U ⊆ T} g(1_U) (Möbius inversion).
Write T = T₁ ⊔ T₂ with T₁ = T ∩ S, |T₁| = k, |T₂| = j, and U = A ⊔ B
correspondingly. Then |1_U ⊕ a| = |B| + (w − |A|), so g(1_U) = 1 iff
|B| − |A| + w ≡ 0 (mod 3). Substituting A′ = T₁ ∖ A (a bijection, |A| = k − |A′|),
the condition becomes |A′| + |B| ≡ k − w. Hence

  c_T ≡ N_{(k−w) mod 3}(k + j)  (mod 2).

*Parity claim: for d ≥ 1, N_r(d) is even iff r ≡ 2d (mod 3).* Induction on d
using N_r(d+1) = N_r(d) + N_{r−1}(d). For d = 1: (N₀, N₁, N₂) = (1, 1, 0), and
the even residue is 2 = 2·1. If at d exactly the residue e = 2d is even, then
N_r(d+1) is even iff N_r(d) and N_{r−1}(d) have equal parity iff neither r nor
r − 1 equals e iff r = e + 2 = 2(d+1) (mod 3).

So for T ≠ ∅: c_T = 0 iff k − w ≡ 2(k + j) iff j − k ≡ w (mod 3). The number of
*all* T (including ∅) with j − k ≡ w is, by the same substitution,
#{(A′, B) : |A′| + |B| ≡ 2w} = N_{2w mod 3}(n); the empty set is among them iff
3 | w. Separately c_∅ = g(0) = [3 | w]. Therefore the number of nonzero
coefficients is

  (2ⁿ − 1) − (N_{2w}(n) − [3|w]) + [3|w] = 2ⁿ − 1 − N_{2w mod 3}(n) + 2[3|w]. ∎

**Proof of (ii).** The three numbers N_r(n) sum to 2ⁿ and pairwise differ by at
most 1 (immediate from the recurrence by induction), so N_r(n) ≤ (2ⁿ + 2)/3.
By (i), sp(M_n(x ⊕ a)) ≥ 2ⁿ − 1 − (2ⁿ + 2)/3. Negating the output toggles only
the constant term, changing sp by ±1. So σ(M_n) ≥ 2ⁿ − 2 − (2ⁿ + 2)/3 = (2^{n+1} − 8)/3. ∎

**Proof of (iii).** Keep the running count of ones modulo 3 as two bits (h, l)
encoding 2h + l ∈ {0,1,2}. After x_0 the state is (0, x_0): h is the constant 0,
which is not a node, so the first update is special. Absorbing x_1 from state
(0, l): l′ = l ⊕ x_1 and h′ = l ∧ x_1, 2 gates. Absorbing each later input x
from a general state: l′ = ((h NOR l) ∧ x) ∨ (l ∧ ¬x) costs 4 gates and
h′ = (l ∧ x) ∨ (h ∧ ¬x) costs 3 gates, each gate a single binary operation.
One final gate h NOR l outputs [count ≡ 0]. Total 2 + 7(n − 2) + 1 = 7n − 11.
Correctness of the general update: from state 0 an input 1 moves to 1; from 1
to 2; from 2 to 0; input 0 keeps the state; one checks the two formulas on the
six reachable (state, x) pairs. The first update is the same table restricted
to h = 0. ∎ (Session-1 review caught that an earlier version used h = 0 as if it
were a node and that the check script hard-coded the gate count. Linear upper
bounds for all symmetric functions are classical; the constant is not optimised.) (No attempt was made to optimize the constant;
linear upper bounds for all symmetric functions are classical.)

**Proof of (iv).** σ(f) ≤ sp(f). The map f ↦ ANF(f) is a bijection on
{0,1}^{2ⁿ}, so for uniform f the coefficients are independent fair bits and
sp(f) ~ Binomial(2ⁿ, ½). Apply Hoeffding's inequality. ∎

**Proof of (v).** Let t = (2^{n+1} − 8)/3; t ≥ 2^{n−1} iff n ≥ 4. If θ > t then
density(P_θ) ≤ Pr[σ(f) ≥ t] ≤ ε_n by (iv) since t − 2^{n−1} = 2ⁿ/6 − 8/3.
Contrapositive: density(P_θ) > ε_n forces θ ≤ t ≤ σ(M_n), i.e. M_n ∈ P_θ; then
use (iii). The complementary family {f : σ(f) ≤ θ} contains the constant 0 for
every θ ≥ 0 and certifies nothing. ∎

**Check.** `experiments/E4_invariants/mod3_sparsity.py` verifies (i) for
*every* a for n ≤ 10 and for one a of each weight for n ≤ 14, verifies (ii),
and builds the circuit of (iii) as an explicit gate list, counts its gates and
simulates it on all inputs for n ≤ 14.

**What L-005 does not show.** (1) It says nothing about thresholds
θ > (2^{n+1} − 8)/3, which define extremely sparse properties; those are not
ruled out as useful (only as large). (2) It concerns one invariant. (3) It is a
statement about *threshold* properties of σ, not about arbitrary properties
definable from the ANF.

**Lesson recorded.** The single best predictor at n = 4 cannot be turned into
a large, useful *threshold* property for large n. That is all L-005 shows;
other uses of σ are untouched. Small-n rankings of invariants must never be
extrapolated.

---

## L-006 (the nine other invariants: maxima are attained by functions of complexity n − 1)

Let n ≥ 2 be even and

  PAR_n = x_1 ⊕ … ⊕ x_n,  AND_n = x_1 ∧ … ∧ x_n,  IP_n = x_1x_2 ⊕ x_3x_4 ⊕ … ⊕ x_{n−1}x_n.

Write W_f(a) = Σ_x (−1)^{f(x) ⊕ a·x} for the Walsh transform. The invariants
are those of experiment E4: number of essential variables; GF(2) degree;
nonlinearity (2^{n−1} − max_a |W_f(a)|/2); Fourier sparsity (#{a : W_f(a) ≠ 0});
Fourier L1 norm (Σ_a |W_f(a)|/2ⁿ); maximum sensitivity; total influence
(average sensitivity); balance (min(|f|, 2ⁿ − |f|)); decision-tree depth.

**(a) Trivial lower bound.** If f depends on all n variables then C(f) ≥ n − 1.
More generally, a non-trivial f with m essential variables has C(f) ≥ m − 1
(same proof, counting only the inputs that are read).

**(b)** C(PAR_n) = C(AND_n) = C(IP_n) = n − 1.

**(c)** PAR_n attains the largest possible value of: essential variables (n),
maximum sensitivity (n), total influence (n), balance (2^{n−1}),
decision-tree depth (n). AND_n attains the largest possible GF(2) degree (n).
IP_n attains the largest possible nonlinearity (2^{n−1} − 2^{n/2−1}), Fourier
sparsity (2ⁿ) and Fourier L1 norm (2^{n/2}).

**(d)** The constant 0 attains the smallest possible value of all nine.

**Corollary.** For each of the nine invariants μ and every θ: if
{f : μ(f) ≥ θ} is non-empty it contains a function of complexity n − 1, and if
{f : μ(f) ≤ θ} is non-empty it contains a function of complexity 0. So no
one-sided threshold on any of them certifies more than the bound (a) that
holds for every function with n essential variables. For odd n: the five
parity invariants, degree and Fourier sparsity (AND_n has W(a) = ±2 for all
a ≠ 0, so sparsity 2ⁿ, for every n) behave the same way. Nonlinearity and the
Fourier L1 norm are covered here only for even n; for odd n the maximum
nonlinearity is not known in general (it is attained by IP_{n−1} ⊕ x_n for
n ≤ 7, per the second review), and at n = 3 the maximum L1 norm is 2.5 < 2^{3/2}.

**Proof of (a).** Take a minimum chain with r gates. Form the undirected
multigraph on the n inputs and r gates with one edge from each gate to each
of its two arguments: 2r edges. Each input is read by some gate (otherwise the
output cannot depend on it), and by L-004 Claim A every gate has a path to the
last gate; so the graph is connected. A connected graph on n + r vertices has
at least n + r − 1 edges: 2r ≥ n + r − 1. ∎

**Proof of (b).** All three depend on every variable, so C ≥ n − 1 by (a).
Upper bounds: n − 1 XOR gates; n − 1 AND gates; n/2 AND gates plus n/2 − 1 XOR
gates. ∎

**Proof of (c).** *Parity.* Flipping any coordinate flips PAR_n, so the
sensitivity is n at every input; n is the largest possible value of maximum
sensitivity and of average sensitivity. Exactly half of all inputs have odd
weight. A decision tree path that queries fewer than n variables ends in a
subcube on which PAR_n is not constant, so the depth is n. *AND.* Its ANF is
the single monomial x_1⋯x_n. *Inner product.* For one pair,
Σ_{x,y} (−1)^{xy ⊕ ax ⊕ by} equals 2, 2, 2, −2 for (a,b) = 00, 10, 01, 11.
The Walsh transform of a sum of functions on disjoint variables is the
product, so |W_{IP_n}(a)| = 2^{n/2} for every a. Hence the Fourier sparsity is
2ⁿ (the maximum), the L1 norm is 2ⁿ·2^{n/2}/2ⁿ = 2^{n/2}, and the nonlinearity
is 2^{n−1} − 2^{n/2−1}. These are maximal: by Parseval Σ_a W_f(a)² = 2^{2n} for
every f, so max_a |W_f(a)| ≥ 2^{n/2} (bounding nonlinearity) and, by
Cauchy–Schwarz, Σ_a |W_f(a)| ≤ (2ⁿ · 2^{2n})^{1/2} = 2^{3n/2} (bounding the L1
norm by 2^{n/2}). ∎

**Proof of (d).** The constant 0 has no essential variable, degree 0 (by the
convention deg 0 = 0 used in E4), W(a) = 2ⁿ·[a = 0] (nonlinearity 0, sparsity
1, L1 norm 1 — each minimal, since some coefficient is always nonzero and
Σ|W| ≥ (ΣW²)^{1/2} = 2ⁿ), sensitivity 0, balance 0, depth 0. ∎

**Check.** `experiments/E4_invariants/witnesses.py` computes all the invariant
values of the three witnesses for even n ≤ 12, simulates the (n − 1)-gate
circuits, and for n = 4 confirms the maxima by enumeration of all 65,536
functions. Decision-tree depth of parity is checked by recursion for n ≤ 6.

**Together with L-005.** All ten invariants of E4 are now accounted for: nine
are dead as one-sided thresholds for every θ (this lemma), and the tenth (σ)
is dead for every threshold defining a property of density above
exp(−Ω(2ⁿ)) (L-005). This matches what E4 observed at n = 4 and explains it.

**What L-006 does not show.** Two-sided conditions (θ₁ ≤ μ ≤ θ₂) and
combinations of invariants are not covered. These facts are standard; the
lemma is bookkeeping, recorded so the invariants are not tried again.

**Review status.** Reviewed in the second adversarial pass (session 1): proofs
correct; maxima and minima re-verified exhaustively at n = 3, 4 (all nine
invariants) and the witnesses for n ≤ 12. Wording and the odd-n remarks were
corrected after it.

---

## L-007 (ranking and unranking inside a constraint language) — answers RQ-12 in part

**Setting.** Γ is a finite set of relations over {0,1} that **contains the
unary relations {0} and {1}** ("with constants"). A Γ-formula is a conjunction
of relations from Γ applied to variables x_1,…,x_n. CSP(Γ) is deciding
satisfiability, #CSP(Γ) counting solutions, and RANK(Γ), UNRANK(Γ) are as in
L-001 (lexicographic order, x_1 most significant). Restricting a prefix
x_1…x_i = p is expressed *inside* Γ by adding the unary constraints x_j = p_j.

**Theorem.** Under polynomial-time Turing reductions:

 (1) UNRANK(Γ) ≡ #CSP(Γ);
 (2) RANK(Γ) ≤ #CSP(Γ);
 (3) if CSP(Γ) ∈ P then #CSP(Γ) ≤ RANK(Γ), so all three are equivalent.

**Proof.** The proofs of L-001(a), (b), (d) used CNF structure only through
"restrict a prefix", and here a restriction is again a Γ-formula: (a) gives
UNRANK ≤ #CSP, (b) gives #CSP ≤ UNRANK (binary search queries the same
formula), and (d) gives (2). For (3): if φ is unsatisfiable (one decision
call) the count is 0. Otherwise build the lexicographically largest solution
a* by self-reduction — set x_i = 1 if φ with the current prefix and x_i = 1 is
satisfiable, else x_i = 0 — using n decision calls on Γ-formulas. Every
solution precedes or equals a*, so #CSP(φ) = RANK(φ, a*). ∎

(L-001(c) is not used: its formula ψ leaves Γ. That is why (3) needs a
decision procedure.)

**Which hypotheses are needed where.** (1) needs only that restrictions stay
in the language (constants); (2) likewise; only (3), and hence the "only if"
for RANK below, uses CSP(Γ) ∈ P. So *UNRANK(Γ) ∈ FP ⟺ #CSP(Γ) ∈ FP* holds
for every Γ with constants, without any assumption on CSP(Γ).

**Corollary (conditional).** Assume the counting dichotomy for Boolean
constraint languages — #CSP(Γ) ∈ FP if every relation of Γ is affine (the
solution set of a GF(2) linear system), and #P-complete otherwise
(Creignou–Hermann 1996; **recalled, not in the bibliography, not verified**).
Assume also FP ≠ #P. Then, for Γ with constants and CSP(Γ) ∈ P:

* **RANK(Γ) and UNRANK(Γ) are in FP iff every relation in Γ is affine.**
* For XOR-SAT, ranking and unranking are polynomial: a prefix count is 0 or
  2^{n − rank}, computed by Gaussian elimination. This direction is
  unconditional.
* For the finite languages Γ_OR = {x ∨ y, {0}, {1}} (bijunctive) and
  Γ_NAND = {¬x ∨ ¬y, {0}, {1}} (Horn), where a solution can be *found* in
  polynomial time, ranking and unranking are #P-hard. This needs only
  Valiant's theorem that #monotone-2-SAT is #P-complete [Valiant79c, R]: for
  Γ_OR directly; for Γ_NAND by complementing every variable, which maps
  solutions bijectively. ("2-SAT" and "Horn-SAT" are infinite families of
  relations; hardness is stated for these finite sublanguages.)

**Status of RQ-12 after L-007.** Settled (conditionally) for every Γ whose
decision problem is in P. With constants, Schaefer's theorem [Schaefer78, V]
says the remaining Γ have NP-complete CSP(Γ) (recalled). For those, (1) and (2)
still hold, but whether #CSP(Γ) ≤ RANK(Γ) is open here: the given solution
in a RANK query could in principle make ranking easier than counting. Kept as
RQ-12′.

**Check.** `experiments/E5_rank_unrank/rank_dichotomy.py`: (1) in the unranking
direction, (2) and (3) against brute force on 540 random formulas each of
2-CNF, Horn-CNF and general CNF (n ≤ 9); and polynomial rank/unrank for 600
random GF(2) systems (n ≤ 10) using elimination counts.

**Reading.** The Piṅgala question (§5.1 of `05_…md`) now has a sharp answer,
in the worst case over a constraint language and for lexicographic order only:
for languages with constants whose satisfiability is in P, direct indexing of
the solution list is possible exactly when the constraints are *linear over
GF(2)* (the "only if" assuming FP ≠ #P and the recalled dichotomy). In that
case the solution set is an affine subspace, whose prefix counts are powers of
two, much as for the unconstrained {L, G}ⁿ. Being able to find solutions
quickly (2-SAT, Horn) is not enough.

**Review status.** Reviewed in the second adversarial pass (session 1): proofs
correct as written; reductions re-tested on 1080 random formulas over finite
languages, with every oracle query checked to be a Γ-formula. Hypotheses and
the 2-SAT/Horn statement were sharpened after it. RQ-12′ remains open.
