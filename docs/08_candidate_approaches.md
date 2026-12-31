# 8. Three candidate approaches to investigate first

Selection criteria: (1) not known to be blocked by all three barriers;
(2) admits small, checkable intermediate results; (3) the project's actual
tools (SAT solving, proof checking, Coq, exhaustive computation) apply.

Honest prior: the probability that any of these resolves P vs NP in the
foreseeable life of this project is, in our judgment, very small. They are
chosen because they are where true, verifiable statements can be produced
while learning what a real attack would need.

---

## CA-1. Meta-complexity at exact small scale (approach A4)

**Thesis to test.** The complexity of *recognizing* hard functions (MCSP and
its relatives) is the right object: natural proofs says a fast recognizer of
hardness breaks cryptography, and magnification says weak lower bounds for
such recognizers would be decisive.

**What we can actually do.** Every E2 instance is an MCSP instance solved
exactly with a certificate. This gives ground truth nobody has to trust:

* exact C(f) tables (n = 4 certified; n = 3 computed, not certified);
* the proof complexity of the statements "C(f) > r" (RQ-08, RQ-20);
* systematic elimination of candidate invariants by L-005-type lemmas (RQ-04);
* search for measures tight on small n (RQ-03), each immediately audited
  against §4.5.

**Barrier position.** Anything found by E4-style mining is constructive by
construction. It can only matter if it is *not large* — so the search should be
steered toward properties of specific functions, not typical ones. L-005 is
the template for discarding large candidates quickly.

**Kill criterion.** If after the invariants in RQ-04 are classified no
candidate survives that is useful beyond linear at n ≤ 6 and not obviously
large, stop mining invariants and keep only the certified-data service.

**First results.** E2, E4, L-002–L-005.

---

## CA-2. Algorithms imply lower bounds (approach A3)

**Thesis to test.** Lower bounds will come from *algorithms*: a
circuit-analysis algorithm (satisfiability, or derandomization) that beats
exhaustive search by a superpolynomial factor for a class Λ yields a
non-uniform lower bound against Λ [Williams10, Williams14, MW18].

**Why first.** It is the only programme that has produced new class
separations since the barriers were identified, and it is explicitly built to
avoid relativization and natural proofs.

**What we can do.** Literature-first: write out the connection theorem with
every hypothesis (RQ-07, RQ-22); then experiments on the algorithmic side,
which are ordinary algorithm design and testable — e.g. implement and measure
known faster-than-brute-force SAT algorithms for small classes, and look for
the next class.

**Barrier position.** Believed clear of relativization and natural proofs;
status with respect to algebrization to be established in RQ-22 rather than
asserted.

**Kill criterion.** None for the programme; per target class, abandon when a
known barrier or a known hardness-of-improvement result covers it. (SETH
[IP01] can no longer serve here: it is reported refuted, `notes/frontier_2026.md`.)

**First results.** None yet. This is the main gap of session 1.

**Update (end of session 1).** The reported October 2026 subexponential
counting algorithms and the lower bounds derived from them (Wu–Wang; Williams's
superlinear note) are this programme succeeding. CA-2 is now the highest-value
direction; its first task is to study Williams's self-contained not-SETH proof
(RQ-25).

---

## CA-3. Proof complexity ladder (approach A5)

**Thesis to test.** NP ≠ coNP — and hence P ≠ NP — is approached by lower
bounds for successively stronger proof systems [CR79]. Unlike circuit
complexity, no natural-proofs-style barrier theorem is known for Frege lower
bounds, and the objects (proofs) are directly machine-checkable.

**What we can do.** Exact and certified small cases: minimum refutation sizes
(RQ-09), width and size scaling on standard hard families (E3, RQ-10), and
experiments contrasting systems (resolution versus algebraic reasoning on
parity, already visible in E3). The repository now has an independent RUP
checker and Coq-verified resolution soundness as infrastructure.

**Barrier position.** Resolution lower bounds are known and say nothing about
stronger systems; the open frontier (Frege, extended Frege) has resisted all
methods. Our experiments are at the resolution level and cannot by themselves
say anything about Frege.

**Kill criterion.** If the small-scale work only re-derives known resolution
phenomena for two consecutive sessions, redirect effort to studying the
literature on bounded-depth Frege and on proof-complexity generators.

**First results.** E3; `refutes_sound` in Coq; the checker `rupcheck`.

---

## Deliberately not first

* **Geometric complexity theory (A6).** Serious and possibly the deepest
  programme, but its prerequisites (representation theory of GL_n, plethysm and
  Kronecker coefficients) need a dedicated study phase and tools (Sage) not
  present. Scheduled for assessment in week 4 of the plan.
* **Direct SAT algorithms (B1).** Kept as a falsification service only. Every
  algorithmic idea must first be run on the pigeonhole and Tseitin families.
* **Statistical physics (A10).** Kept for intuition and as a source of test
  cases (the XOR-SAT test, RQ-15).
