# 5. Unconventional and historical directions

## Sourcing standard for this branch

**No primary manuscript or critical edition was consulted in this session.**
Everything in the "source" column below is as reported in secondary
literature (chiefly [Plofker09], [Knuth4A §7.2.1.7], [Singh85], [Shah13],
[DattaSingh], [Katz07]) and recalled from memory. Dates of early Indian
authors are uncertain by centuries in some cases; where a date is given it is
the conventional one. Sūtra numbers are deliberately omitted because they were
not checked. Each item is split four ways, as the mission requires:

1. **Source** — what the text is reported to state.
2. **Interpretation** — our modern reading (not the author's claim).
3. **Hypothesis** — a precise mathematical statement it suggests.
4. **Status** — proved / disproved / open, with a pointer.

**Standing caution.** None of these traditions formulated computational
complexity, and nothing below should be read as "ancient text X anticipated
P vs NP". What they do contain is early, sophisticated work on *enumeration,
indexing and counting of combinatorial objects* and on *algorithms with
explicit step counts*, which is the right neighbourhood for generating
questions.

---

## 5.1 Piṅgala's Chandaḥśāstra (prosody; conventionally c. 3rd–2nd century BCE)

**Source.** A treatise on Sanskrit metre. Syllables are light (laghu, L) or
heavy (guru, G), so a metre of n syllables is a binary word. The final chapter
is reported to give procedures (pratyayas) including:

* *prastāra* — a systematic listing of all 2ⁿ patterns;
* *naṣṭa* — recover the pattern in a given row without writing the table;
* *uddiṣṭa* — recover the row number of a given pattern;
* *saṅkhyā* — the total count, computed by a halving-and-squaring rule;
* *lagakriyā* / *meru-prastāra* — counts of patterns with k light syllables
  (binomial coefficients; the triangular arrangement is explained in
  Halāyudha's 10th-century commentary).

**Interpretation.** prastāra is an enumeration in a fixed order; naṣṭa and
uddiṣṭa are *unranking* and *ranking* bijections between {1,…,2ⁿ} and binary
words; the saṅkhyā rule is exponentiation by repeated squaring, using O(log n)
multiplications. `experiments/E5_rank_unrank/rank_unrank.py` implements all
four as described in the secondary literature and checks them against each
other for n ≤ 10.

**Hypothesis H-004.** *The same direct addressing is possible when the words
must satisfy constraints*: there is a polynomial-time algorithm that, given a
CNF φ and an index k, outputs the k-th satisfying assignment.

**Status: reduced to a known open problem, which implies P = NP and is not
known to follow from it.** By L-001, H-004 is equivalent to #SAT ∈ FP. That implies P = NP and
the collapse of the polynomial hierarchy, and is not known to follow from
P = NP. Ranking is #P-hard even for constraint classes where finding a
solution is easy.

**What this teaches.** Piṅgala's procedures work because the unconstrained
space is a *product*: the number of completions of any prefix is known in
closed form (2^{remaining}). Ranking and unranking reduce exactly to knowing
"how many solutions extend this prefix". Constraints destroy the closed form;
recovering it *is* the counting problem. Efficient indexing is a property of
spaces with computable prefix counts. Lemma L-007 sharpens this: among
constraint languages that contain both constants and whose solutions can be
*found* in polynomial time, the solution list can be *indexed* in polynomial
time exactly when the constraints are XOR equations (the "only if" direction
assumes FP ≠ #P and a recalled counting dichotomy) — i.e. when the solution set is again a structured space, an
affine subspace, as Piṅgala's {L, G}ⁿ is.

## 5.2 Mātrā-metres: Virahāṅka, Gopāla, Hemacandra (c. 7th–12th century)

**Source.** Counting metres of total duration n, where L lasts 1 and G lasts 2,
gives the recurrence now called Fibonacci's, stated in Indian prosody
centuries before Fibonacci [Singh85].

**Interpretation.** Counting words avoiding a local pattern by a linear
recurrence — the transfer-matrix method in embryo.

**Hypothesis.** Counting satisfying assignments is polynomial whenever
constraints are "local along a line".

**Status: true and standard** — this is dynamic programming over bounded
pathwidth/treewidth; #SAT is polynomial for formulas of bounded treewidth
*(standard, not re-proved here)*. It does not extend to general formulas,
whose constraint graphs are expanders in the worst case. No new content, but
it locates exactly where the ancient method stops: at unbounded width.

## 5.3 Later Indian combinatorics: Śārṅgadeva, Nārāyaṇa Paṇḍita (13th–14th century)

**Source.** Śārṅgadeva's *Saṅgītaratnākara* treats ranking and unranking of
*permutations* of notes; Nārāyaṇa's *Gaṇitakaumudī* (1356) gives general
methods for generating permutations and combinations and for magic squares
[Knuth4A §7.2.1.7; Kusuba93].

**Interpretation.** A factorial number system for permutations; systematic
generation algorithms.

**Hypothesis.** Constraint problems over permutations (e.g. Hamiltonian cycle)
admit ranking by a mixed-radix scheme.

**Status: probably the same obstruction as 5.1, not shown.** *Unranking*
Hamiltonian cycles in lexicographic order would let one count them by binary
search (as in L-001(b)), and counting Hamiltonian cycles is #P-hard
*(standard, recalled)*. For *ranking* no reduction is given here: RANK needs a
known cycle, and the trick of L-001(c) or L-007(3) has not been carried over.
Not pursued.

## 5.4 Kuṭṭaka and cakravāla (Āryabhaṭa 499 CE; Brahmagupta; Jayadeva; Bhāskara II)

**Source.** *Kuṭṭaka* ("pulverizer") solves ax + by = c in integers by repeated
division; *cakravāla* is a cyclic method for x² − Ny² = 1.

**Interpretation.** Kuṭṭaka is the extended Euclidean algorithm: polynomial
time in the bit length. Cakravāla always terminates (proved in the 19th–20th
century) but the *solutions themselves* can be exponentially long in the bit
length of N.

**Hypothesis.** Integer constraint problems are tractable by "pulverizing"
reductions.

**Status: sharply bounded by known theory.** Linear Diophantine equations and
systems are in P; integer *programming* (inequalities) is NP-complete; general
Diophantine equations are undecidable (Matiyasevich 1970, *recalled*).
Cakravāla is a useful warning example: an elegant, always-terminating
procedure whose output size alone forbids polynomial time. Lesson recorded as
a test: *check output length before claiming polynomial time*.

## 5.5 Śulbasūtras (ritual geometry; conventionally c. 800–200 BCE)

**Source.** Constructions with cord and peg; a statement of the Pythagorean
relation; the approximation √2 ≈ 1 + 1/3 + 1/(3·4) − 1/(3·4·34) [SenBag83].

**Interpretation.** Constructive geometry with an explicit, finite, checkable
procedure; a rational approximation correct to about five decimal places.

**Hypothesis.** None relevant to complexity was found. Geometric construction
with ruler and compass corresponds to a restricted algebraic model (quadratic
extensions), not to NP search.

**Status: assessed as not relevant**, recorded so the assessment is not
repeated. A possible indirect link — *approximation* versus exact solution —
is covered by modern hardness of approximation [ALMSS98].

## 5.6 Jaina mathematics (c. 4th century BCE onward)

**Source.** Jaina texts classify numbers as enumerable, innumerable and
infinite (*saṃkhyāta, asaṃkhyāta, ananta*), with several kinds of each, and
treat permutations and combinations (*vikalpa*) [DattaSingh; Plofker09].

**Interpretation.** A graded hierarchy of magnitudes defined by thought
experiments about counting processes that are finite but beyond practical
completion.

**Hypothesis.** "Finite but not feasibly enumerable" can be made a
mathematical category distinct from both finite and infinite.

**Status: this is, in modern form, the feasible/infeasible distinction itself**
(polynomial versus exponential), and more strictly the programme of bounded
arithmetic and feasible mathematics, where exponentiation is not provably
total [Krajicek19, Razborov95]. The resemblance is conceptual; no technical
transfer was found. Possible use: bounded arithmetic is a live approach to
*why* P vs NP is hard (A9), and this is a motivating reading for it. The
project's name, Ananta, is taken from this classification.

## 5.7 Pāṇini's Aṣṭādhyāyī and Indian logic (Nyāya, Navya-Nyāya)

**Source.** Pāṇini's grammar (c. 5th–4th century BCE) is a system of about
4000 rules with metarules, ordering and conflict-resolution conventions.
Nyāya developed a theory of inference with a five-membered schema;
Navya-Nyāya (from c. 13th century) developed a technical language for
qualifiers and relations [Matilal98, Ganeri01].

**Interpretation.** Pāṇini's rule format has been compared to Backus–Naur form
[Ingerman67] and to rewriting systems generally. Nyāya inference requires an
*example* supporting the general rule, i.e. it is not purely formal deduction.

**Hypothesis.** (a) Pāṇinian rule-ordering ("more specific rule wins") yields a
proof system or constraint language with better complexity than unordered
rules. (b) Example-backed inference suggests proof systems where each lemma
must carry a witness.

**Status: open, speculative, low prior.** (a) Unrestricted rewriting is
Turing-complete, so no complexity gain comes for free; ordered rules resemble
prioritized/default logics, whose reasoning problems are typically *harder*
(recalled, unverified). (b) is close in spirit to interactive proofs and PCPs,
where a claim is checked by sampling evidence; no concrete new system is
proposed. Kept as RQ-19 with an explicit kill criterion.

## 5.8 Kerala school (Mādhava, c. 1340–1425; Jyeṣṭhadeva's Yuktibhāṣā, c. 1530)

**Source.** Infinite series for π, sine and cosine with correction terms;
the *Yuktibhāṣā* gives rationales (proofs) in Malayalam [Sarma08].

**Interpretation.** Rapidly converging approximations with explicit error
terms; an early culture of written justification.

**Status: not relevant to discrete lower bounds.** Recorded as assessed.

## 5.9 Other traditions (brief, all recalled)

| Tradition | Item | Modern reading | Relevance assessed |
|---|---|---|---|
| Babylonian | Tabulated procedures with explicit steps [Knuth72] | Algorithms as fixed instruction lists | Historical only |
| Greek | Euclid's algorithm; method of exhaustion; Eratosthenes' sieve | Polynomial algorithm; limits; sieving | Euclid = kuṭṭaka; nothing further |
| Chinese | *Nine Chapters*: fangcheng (elimination) [ShenCrossleyLun99]; Sunzi: remainder theorem | Gaussian elimination; CRT | Elimination is exactly what defeats resolution on parity (E3). CRT underlies arithmetization-style arguments |
| Arabic | al-Khwārizmī (algorithm, algebra); al-Khalīl (counting letter arrangements); al-Kindī (frequency analysis) | Systematic procedures; combinatorial counting; statistical attack on a search problem | Frequency analysis is an early example of structure defeating brute force |
| European medieval | Llull's *Ars Magna*; later Leibniz's calculus ratiocinator | Mechanical combination of concepts; universal decision procedure as a goal | The Entscheidungsproblem lineage → Turing36 |

## 5.10 Modern unconventional directions

| Direction | Precise form | Assessment |
|---|---|---|
| Statistical physics | Clustering/condensation/freezing thresholds for random CSPs; survey propagation [MPZ02, ACO08] | Real mathematics, average-case. Must pass the XOR-SAT test: similar geometry, polynomial algorithm |
| Quantum computing | Is NP ⊆ BQP? | Oracle evidence against [BBBV97]. Independent of P vs NP itself |
| Neural / learned solvers | Learn heuristics for SAT | Heuristics; no worst-case content. Useful as conjecture generators only |
| Evolutionary search | Evolve circuits or proofs | Same; useful for *finding small circuits* (upper bounds) in E2-type work |
| Automated discovery | Machine search for invariants + formal verification | This project's Direction E; E4 + L-005 is a first complete loop (find invariant → test → kill with proof) |
| Descriptive complexity | P and NP as logics (Fagin's theorem; fixed-point logics) *(recalled)* | Legitimate reformulation; inherits all barriers in logical dress |
| Topology / geometry of solution spaces | Homology of solution complexes, tropical geometry | No results reaching general circuits; speculative |

## 5.11 Verdict on the branch after session 1

Two proved results came out of it (L-001 and L-007, via §5.1), and one precise
open question (RQ-12′). Everything else was assessed as either already absorbed
into standard theory or not relevant, and is logged so it is not re-examined
without a new idea. The branch's value so far is as a generator of *framings*
— index versus search, product structure versus constraint — not of
techniques. Primary-source work (reading Piṅgala and Halāyudha in a critical
edition) remains undone and is listed as an open dependency.
