# Reading notes: the 2026 frontier (RQ-23)

Written 2026-12-30, after the owner allowed arxiv.org, eccc.weizmann.ac.il and
people.csail.mit.edu for this project's environment. **Every development below
post-dates the project's prior knowledge, and none of it is peer-reviewed as far
as the sources read show.** This file records exactly what was read, what is
only cited by others, and what the project has not checked.

Status of each source:

* **read** — the document itself was downloaded and the relevant part read;
* **abstract** — only its arXiv abstract page was read;
* **cited** — not opened; known only from citations in documents marked read or abstract;
* **out of scope** — hosted on GitHub repositories outside this session's
  permitted scope (`github.com/openai/math`, `github.com/anthropics/formal-math`),
  deliberately not opened.

ECCC (`eccc.weizmann.ac.il`) returned an empty reply to every request, so no
ECCC page was read.

---

## 1. Explicit lower bounds for general Boolean circuits

| Claim | Who | Where | Status here |
|---|---|---|---|
| 3.1n − o(n) for affine dispersers, over the full binary basis | Li, Yang | STOC 2022 [LY22, V] | Peer-reviewed. The April 2026 paper below still calls it "state-of-the-art" |
| 3.5n − o(n) | O. S. Mishra, R. Santhanam | ECCC TR26-260, October 2026 ("An Explicit 3.5n − o(n) Size Lower Bound against General Boolean Circuits") | **cited** by Li–Zhong (arXiv 2610.27127, "a recent preprint … reports an improvement to 3.5n − o(n)") and by Williams's December note |
| 4n − O(log n) for a function in P | Mishra, Santhanam | TR26-260 Revision 1, 3 November 2026, per Yianni–Allahyar (arXiv 2611.30887); Williams's note instead lists it as a STOC 2027 submission | **cited** only. The two citations disagree on where the 4n version appears |
| > 4.5n | S. McGuire, S. Schlesinger, R. Williams | "STOC 2027 submission", per Williams's December note | **cited** by one document only (written by a co-author) |
| First superlinear bound for a problem in P: Element Distinctness needs more than O(n (log n)^α) gates, for some α > 0; hence P ⊄ SIZE(O(n)) | An internal OpenAI model | Reportedly an un-announced lemma inside the OpenAI preprint "The matrix multiplication exponent is nine fourths" (November 2026) | **out of scope** (the preprint itself). Described on R. Williams's MIT "AI Findings" page (**read**), and in press reports, including one that says O. Zamir and R. Williams found the lemma |
| A language in SPACE[O(n)] and ATIME[O(n)] needs Ω(n (log n)^{1/88}) gates | R. Williams, with proofs written by AI models | "A Simpler Superlinear Circuit Lower Bound for Linear Space", manuscript, 13 December 2026 | **read** (introduction and theorem statement). The author writes: "I make no claim to understanding all the steps in the proofs of this writeup. These results should be interpreted as AI 'artifacts' or 'raw data'." |
| 17/7 · n − o(n) for a binary encoding of 3-SAT; Lean proofs of the final inequality | T. Yianni, S. Allahyar | arXiv 2611.30887, 23 November 2026 | **abstract** + related-work section **read** |
| Gate-elimination bounds made constructive ("refuters") | M. Carmosino, N. Dang, T. Jackman | arXiv 2604.23958, 27 April 2026 | **abstract** |

**What this means for the project's statements.**

* "3.1n − o(n)" is still the best *peer-reviewed* explicit bound the project
  can confirm. Unrefereed 2026 work reports 3.5n and 4n (Mishra–Santhanam) and a
  **superlinear** bound for a problem in P. If the superlinear bound holds, the
  sentence "lower bounds for general circuits have been stuck at about 3n" is
  out of date.
* A superlinear lower bound is still nowhere near the superpolynomial bound
  needed for NP ⊄ P/poly. **None of these results bears directly on P vs NP.**

## 2. The Exponential Time Hypothesis and SETH

| Claim | Who | Where | Status here |
|---|---|---|---|
| ETH is false: #3-SAT in 2^{n·poly(log log n)/√(log n)} time; hence 3-SAT, #k-SAT, k-Coloring, Hamiltonian Path, Vertex Cover etc. in 2^{o(n)} | OpenAI | "The Exponential Time Hypothesis Is False", 17 October 2026, revised 25 October 2026 | **out of scope** (the preprint itself). Described by Williams's notes (**read**) and by several arXiv papers (**abstract**) |
| A 2^{o(n)}-time algorithm for 3-SAT | Claude (Anthropic) | preprint, 26 October 2026; cited as "hexagon:2610.00577v1", with a Lean 4 formalization reported | **out of scope / cited** |
| SETH is false: #k-SAT in 2^{n/2+εn} time for every k and ε > 0 — with a **complete, self-contained proof** | R. Williams | "Refuting SETH and ETH: My Understanding So Far", notes on a Simons Institute talk of 29 October 2026 | **read** (statement, outline and section structure). Williams's page exempts these notes from his disclaimer ("Apart from the ETH notes, I make no claim to understanding…") |
| The proved ETH-refuting bounds beat 2^n only for astronomically large inputs: the tensor-contraction proof certifies a speed-up only when log₂(n + m) > 10⁹ at bounded density | F. Dias, Y. Lima | arXiv 2611.00517, "Limits and Constants of OpenAI's Claimed ETH Refutation" | **abstract** |
| Crossover points of Anthropic's #3-SAT recursion lowered from 2^33858 to about 2^420 clauses (at clause density one); the Sparse Max-3-SAT Hypothesis is also refuted | R. Majdoddin | arXiv 2610.41622 | **abstract** |
| Circuit lower bounds for extended gate bases *derived from* the subexponential counting algorithms (e.g. an E^NP language needing Ω(m√(log m)/log log m) gates over AND/OR with binary XOR) | M. Wu, M. Wang | arXiv 2611.02560 | **abstract** |
| Subexponential parameterized algorithms "after ETH" | Kundu, Panolan, Saurabh, Xue, Zehavi | arXiv 2612.03668 | **abstract** |

**Outline of Williams's not-SETH proof** (as read; not checked by this project):

1. *Sparsify:* by the count-preserving Sparsification Lemma, reduce to k-CNFs in
   which every variable occurs in at most f clauses.
2. *Lifts and a polynomial P(T):* substitute for each occurrence of x_i in
   clause C_j a "lift" ℓ_{i,j}(T, x). The existence of suitable lifts (his
   Theorem 3, proved in an appendix with a Hoeffding-bound argument) is the
   technical core.
3. *Evaluate P at points c = 1..s:* for each point there is a balanced
   partition of the variables into two halves, so each evaluation is a
   two-party, Orthogonal-Vectors-style computation costing about 2^{n/2}.
4. *Taylor data and Hermite interpolation:* recover the count from the values
   and truncated derivatives, with controlled bit lengths.

The result, his Theorem 2: #k-SAT on n-variable formulas of frequency at most f
in g(k, f, 1/ε) · 2^{n/2+εn} time. The ETH refutation generalizes the two-party
scheme to q parties.

**What this means for the project.**

* *P vs NP is untouched.* 2^{o(n)} can still be superpolynomial. ETH and SETH
  were stronger hypotheses than P ≠ NP; their failure does not imply P = NP.
  P ≠ NP is consistent with ETH being false.
* *Direction F ("efficient algorithms") must be re-described.* The repository
  said every known SAT algorithm is exponential in the worst case. As of
  October 2026 (if the claims hold) there are 2^{o(n)} algorithms, galactic in
  their constants. Statements relying on SETH or ETH are suspended.
* *Approach A3 / CA-2 ("algorithms ⟹ lower bounds") has, by these reports,
  just worked at a new scale.* Wu–Wang derive circuit lower bounds from the
  counting algorithms, and Williams's superlinear note uses ideas from them.
  CA-2 becomes the project's highest-value direction.
* *Proof complexity (E3) is unaffected.* Resolution lower bounds are theorems;
  CDCL still behaves exponentially on PHP and Tseitin formulas. A 2^{o(n)}
  algorithm just isn't resolution-based.
* *Barriers.* Nothing read claims to bypass relativization, natural proofs or
  algebrization for P vs NP. Superlinear lower bounds sit far below where those
  barriers bite. Not yet analysed here (RQ-27).

## 3. What the project has not done

* Read any of the OpenAI or Anthropic preprints, or the Lean formalizations
  (out of scope).
* Read ECCC TR26-260 (unreachable).
* Checked any proof. The Williams outline above is a summary of a document,
  not a verified argument.
* Read O'Donnell's exposition (cs.cmu.edu; host not allowed, not requested).

## 4. Sources opened

* arXiv abstract pages: 2604.23958, 2610.27127, 2610.41622, 2611.00517,
  2611.02560, 2611.30887, 2611.38525, 2612.03668.
* Full text: arXiv 2604.23958, 2610.27127, 2611.30887 (PDFs).
* people.csail.mit.edu/rrw/ai-findings.html, ai-findings/eth-notes.pdf,
  ai-findings/superlinear-circuits-simpler.pdf.
* Web search results (several press reports on the superlinear bound); not
  relied on except where noted.
