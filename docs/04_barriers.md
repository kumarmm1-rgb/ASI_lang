# 4. Proof barriers

A barrier is a theorem of the form "no proof of type T can resolve P vs NP".
It does not say the problem is unsolvable; it says which tools are
insufficient alone. Each section states (i) the theorem, (ii) what it rules
out, (iii) how to test a proposed argument against it.

## 4.1 Relativization [BGS75]

**Theorem.** There are oracles A, B with Pᴬ = NPᴬ and Pᴮ ≠ NPᴮ.
(A can be any PSPACE-complete language; B is built by diagonalization.)

**Rules out.** Any argument that remains valid when every machine is given
access to an arbitrary oracle. Simulation and diagonalization arguments have
this property: they treat machines as black boxes.

**Test.** Replace "Turing machine" by "oracle Turing machine with oracle O"
everywhere in the proof. If every step still holds for all O, the proof is
wrong or proves nothing about P vs NP.

**Known ways through.** Arithmetization (IP = PSPACE [Shamir92, LFKN92], the
PCP theorem [ALMSS98]) does not relativize, because it uses the *local
checkability* of computation, which an opaque oracle destroys.

## 4.2 Natural proofs [RR97]

**Definition.** A property 𝒞 of Boolean functions is *natural* against a
circuit class Λ if it is
 * **constructive**: given the truth table (length N = 2ⁿ), membership is
   decidable in time poly(N);
 * **large**: at least a 2^{−O(n)} fraction of all functions have it;
 * **useful**: every function with the property lies outside Λ (for infinitely
   many n).

**Theorem.** If a natural property against P/poly exists, then there are no
pseudorandom function families computable in P/poly with subexponential
security. Under standard cryptographic assumptions such families exist, so no
such property exists.

**Rules out.** Lower-bound proofs that work by exhibiting a feature "most
functions have and easy functions lack", where the feature is efficiently
recognizable. Nearly all classical circuit lower bounds are of this form.

**Test.** Identify the property the proof uses. Is it computable from the
truth table in time 2^{O(n)}? Does a random function have it with
non-negligible probability? If both, the proof cannot reach P/poly (unless it
also breaks cryptography).

**Known ways through.** Violate largeness (use a property specific to the
target function, as diagonalization does) or constructivity. Williams's method
[Williams14] is not natural in this sense.

**This project's own contact with the barrier.** Experiment E4 tests ten
constructive, NPN-invariant measures against exact circuit complexity at
n = 4. Lemma L-005 then proves, unconditionally, that no threshold property of the
one measure that looked predictive (negation-minimized ANF sparsity) can be
both large and useful beyond linear size, for all sufficiently large n. That is a toy instance of the phenomenon, proved
directly rather than via pseudorandom functions.

## 4.3 Algebrization [AW09; IKK09]

**Setting.** Give the simulating machine access not just to an oracle A but to
a low-degree extension Ã of A over a finite field. A statement *algebrizes* if
it holds in this setting.

**Theorem.** There exist A, Ã with NPᴬ ⊆ P^Ã, and A, Ã with NPᴬ ⊄ P^Ã. So
resolving P vs NP requires non-algebrizing techniques. IP = PSPACE and the
other arithmetization results do algebrize.

**Rules out.** Proofs whose only non-relativizing ingredient is arithmetization.

**Test.** Does the proof use anything about computation beyond (a) black-box
simulation and (b) the fact that Boolean formulas extend to low-degree
polynomials? If not, it algebrizes.

## 4.4 Further limitations to track

| Limitation | Statement (informal) | Source | Status here |
|---|---|---|---|
| Monotone ≠ general | Some monotone functions have polynomial general circuits but exponential monotone ones; monotone lower bounds do not transfer | Tardos88 | R |
| Locality barrier | Known lower-bound techniques extend to circuits with small-fan-in oracle gates, but the magnification theorems' target problems *have* such circuits | CHOPRS20 | V (existence), claim R |
| Occurrence obstructions fail | The simplest GCT obstructions cannot separate permanent from determinant | BIP19 | V (existence), claim R |
| Bounded arithmetic | Certain weak theories cannot prove circuit lower bounds (under cryptographic assumptions) | Razborov95 | V (existence), claim R |
| Submodular measures | Formal complexity measures that are submodular cannot prove more than linear formula bounds | Razborov92 | R |
| Extended formulations | No polynomial LP captures TSP | Yannakakis91, FMPTW15 | R |
| Resolution lower bounds | CDCL-type SAT solvers cannot be polynomial on pigeonhole, Tseitin, random k-CNF | Haken85, Urquhart87, CS88 | V (existence); behaviour observed in E3 |
| Proof-search hardness | Finding short resolution proofs is NP-hard | AM20 | V (existence), claim R |

"V (existence), claim R" means the paper's bibliographic record was verified
but the description of its content is from memory.

## 4.5 Barrier checklist for any candidate argument

Before any argument is recorded as more than a hypothesis it must answer, in
writing, in `memory/proof_attempts.md`:

1. **Relativization.** Which step fails relative to a PSPACE-complete oracle
   (for a P ≠ NP argument) or relative to the BGS oracle B (for P = NP)?
2. **Natural proofs.** What property of functions is used? Is it constructive?
   Is it large? If both, which cryptographic object does the argument break,
   and why is that acceptable?
3. **Algebrization.** What is used beyond simulation and low-degree extension?
4. **Sanity families.** Does the same argument "prove" hardness of 2-SAT,
   XOR-SAT, perfect matching, or a Tardos-type function? Does a claimed
   algorithm run in polynomial time on pigeonhole and Tseitin instances (E3)?
5. **Model check.** Does it survive the switch between uniform and non-uniform
   computation, and between worst case and average case, wherever it silently
   uses one for the other?

An argument that cannot name the step that breaks each barrier is treated as
not having bypassed it.
