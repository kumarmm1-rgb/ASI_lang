# 1. P versus NP from first principles

Citations in [brackets] refer to `09_bibliography.md`. Statements marked
*(standard)* are textbook results (e.g. [AB09], [Sipser13]) that this project
has not re-proved; statements marked *(proved here)* have a proof in
`lemmas.md`.

## 1.1 Machines and time

A **deterministic Turing machine** (DTM) has a finite control, a tape, and a
transition function giving exactly one next move per (state, symbol). It
**decides** a language L ⊆ {0,1}* if it halts on every input and accepts
exactly the strings in L. Its **running time** T(n) is the maximum number of
steps over inputs of length n — a *worst-case* measure.

A **nondeterministic Turing machine** (NTM) may have several legal next moves.
It accepts x if *some* sequence of choices leads to acceptance. An NTM is a
mathematical device for defining a class, not a model of a physical computer.

**Polynomial time** means T(n) ≤ nᵏ + k for some constant k. **Exponential
time** means T(n) ≤ 2^{nᵏ}. The polynomial/exponential line is used because
polynomial time is robust: it is the same for every reasonable deterministic
model (multi-tape machines, RAM machines), each simulating the others with
polynomial overhead *(standard)*.

## 1.2 The classes

* **P** = languages decided by a DTM in polynomial time.
* **NP** = languages L for which there is a polynomial-time DTM V (a
  **verifier**) and a polynomial p such that
  x ∈ L ⟺ ∃w, |w| ≤ p(|x|), V(x, w) accepts.
  Equivalently: languages accepted by an NTM in polynomial time *(standard)*.
* **coNP** = complements of NP languages.

P ⊆ NP (ignore the witness). P ⊆ NP ∩ coNP. **The question: is P = NP?**

### Finding versus verifying

For SAT, V(φ, a) simply evaluates the formula φ on the assignment a: linear
time. *Finding* a satisfying a among 2ⁿ candidates is the search problem. NP is
exactly the class of problems where a proposed solution can be checked
quickly; P is where one can be found (or its existence decided) quickly.
P = NP would say that whenever checking is easy, finding is easy.

Decision and search coincide for SAT: given a decider, fix variables one at a
time, asking each time whether the restricted formula is still satisfiable
(**self-reducibility**, n calls) *(standard)*. Addressing the solution list by
*index* is a different matter: it is equivalent to counting *(proved here,
L-001)*, which is not known to follow from P = NP.

## 1.3 Reductions and completeness

A ≤ₚ B (**polynomial-time many-one reduction**) if a polynomial-time function f
satisfies x ∈ A ⟺ f(x) ∈ B. B is **NP-hard** if every A ∈ NP reduces to it,
and **NP-complete** if also B ∈ NP.

**Cook–Levin theorem** [Cook71, Levin73]. SAT is NP-complete. *Idea:* the
computation of V on (x, w) is a tableau of polynomial size; "the tableau is a
valid accepting computation" is a conjunction of local constraints, each a
small Boolean formula; the unknown witness bits become variables.

Consequently P = NP ⟺ SAT ∈ P ⟺ any one NP-complete problem is in P
[Karp72 gave 21 of them; thousands are known, GJ79].

If P ≠ NP there are problems in NP that are neither in P nor NP-complete
[Ladner75].

## 1.4 The surrounding landscape *(standard)*

P ⊆ NP ⊆ PH ⊆ PSPACE ⊆ EXP, and P ≠ EXP by the time hierarchy theorem [HS65].
So at least one inclusion is strict; none is known to be.

* **PH** (polynomial hierarchy): alternating quantifiers. If P = NP then PH = P.
* **#P**: counting witnesses. PH ⊆ P^{#P} [Toda91].
* **BPP** (randomized polynomial time): believed equal to P; this follows from
  plausible circuit lower bounds [NW94, IW97]. BPP ⊆ P/poly.
* **BQP** (quantum polynomial time): contains factoring [Shor97]. Not believed
  to contain NP: unstructured search needs Ω(√N) quantum queries [BBBV97],
  matched by [Grover96]. This is an oracle statement, not a proof that
  NP ⊄ BQP.

## 1.5 Circuits: the non-uniform view

A **Boolean circuit** is a DAG of gates computing f : {0,1}ⁿ → {0,1}. **P/poly**
is the class of languages with polynomial-size circuit families (one circuit
per input length). P ⊆ P/poly *(standard)*.

So **NP ⊄ P/poly ⟹ P ≠ NP**: it suffices to show that some NP function needs
superpolynomial circuits. This replaces "all algorithms" by "all finite
objects of a given size", which is why circuit complexity is the main attack
route. If NP ⊆ P/poly then PH collapses to its second level [KL80].

**State of knowledge.** Almost every function needs circuits of size about
2ⁿ/n [Shannon49]. The counting bound proved here (L-002) gives the weaker
"some function needs more than (½ + o(1))·2ⁿ/n gates" (ratio to 2ⁿ/n: 0.80 at
n = 12, 0.67 at n = 24, per the session-1 review). For an *explicit*
function (one in NP), the best peer-reviewed lower bound over the full binary
basis known to this project is 3.1n − o(n) [LY22]. Unrefereed late-2026
work reports 3.5n and 4n − O(log n) (Mishra–Santhanam) and, more strikingly,
the first **superlinear** bound for a problem in P (Element Distinctness, from
an OpenAI model), with a simpler AI-produced proof for a linear-space problem
posted by R. Williams. None of this is verified here; see
`notes/frontier_2026.md`. Even if all of it holds, the gap between
"barely superlinear" and "superpolynomial" remains enormous. The gap
between "linear" and "superpolynomial" is the problem.

## 1.6 Proof complexity: the other non-uniform view

A **propositional proof system** is a polynomial-time verifier for proofs of
unsatisfiability (equivalently, of tautologies). **NP = coNP iff some proof
system has polynomial-size proofs of every tautology** [CR79]. Since
P = NP ⟹ NP = coNP, proving superpolynomial lower bounds for *every* proof
system would prove P ≠ NP. Lower bounds are known for weak systems
(resolution [Haken85, Urquhart87, CS88, BSW01]); none for Frege systems.

## 1.7 Why "all known algorithms are slow" proves nothing

A lower bound quantifies over **every** algorithm, including ones nobody has
imagined. History contains many cases where a problem looked exponentially
hard and was not:

| Problem | Looked hard because | Polynomial method |
|---|---|---|
| Maximum matching | exponentially many matchings | augmenting paths, blossoms [Edmonds65] |
| Linear programming | simplex is exponential in the worst case | ellipsoid, interior point *(standard)* |
| Primality | no structure exploited by trial division | [AKS04] |
| Matrix multiplication | n³ "obviously" needed | [Strassen69] |
| Tseitin parity formulas | exponential for all resolution-based solvers [Urquhart87] | Gaussian elimination |

The last row is reproduced in this repository (experiment E3): a CDCL solver's
effort grows exponentially on a family that linear algebra decides instantly.
A proof system or an algorithm family being stuck is a fact about that system,
not about the problem.

Conversely, **fast behaviour on instances proves nothing about P = NP**: SAT
solvers dispatch industrial instances with millions of variables, and random
3-SAT away from the threshold is easy (E1), yet worst-case behaviour is what
the definition of P refers to.

## 1.8 What each answer would mean

* **P = NP** (with a practical algorithm): optimal proofs, designs and
  schedules become computable; all public-key cryptography based on one-way
  functions is broken; PH = P. A galactic algorithm would settle the
  mathematics without these consequences.
* **P ≠ NP**: confirms the working assumption of cryptography's necessary
  condition, but by itself does not give one-way functions
  [Impagliazzo95 describes the intermediate "worlds"].

## 1.8a The October 2026 refutations of ETH and SETH (reported, unverified here)

Preprints from OpenAI and from Claude (Anthropic) claim 2^{o(n)}-time
algorithms for 3-SAT and #3-SAT, refuting the Exponential Time Hypothesis;
R. Williams has posted a self-contained proof that the Strong ETH fails
(#k-SAT in 2^{n/2+εn}). The proved bounds are "galactic": independent analyses
find they beat brute force only for inputs far beyond any physical size.
**This does not resolve P vs NP**: ETH and SETH were stronger assumptions than
P ≠ NP, a 2^{o(n)} algorithm may still be superpolynomial, and P ≠ NP is
consistent with ETH failing. Details and sourcing: `notes/frontier_2026.md`.

## 1.9 Position of this project

Both hypotheses are kept open (H-001, H-002 in `memory/hypotheses.md`). The
prevailing expert belief is P ≠ NP; belief is not evidence the project counts.
What the project can honestly say today: **no result in this repository moves
either hypothesis.**
