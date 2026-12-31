# 2. Historical timeline

Source status: entries cite `09_bibliography.md`, where each reference carries
its verification status. Entries tagged **(recalled)** rest on memory only and
have not been checked this project; dates of conference versus journal
versions differ by a few years in several places and are noted where known.

| Year | Event | Source |
|---|---|---|
| 1936 | Turing defines computability by machine; the Entscheidungsproblem is undecidable | Turing36 |
| 1949 | Shannon: almost all Boolean functions need circuits of size ~2ⁿ/n. Existence without an explicit example | Shannon49 |
| 1955 | Nash, in letters to the NSA, conjectures that breaking good ciphers requires exponential effort. Declassified 2012 | **(recalled)** |
| 1956 | Gödel's letter to von Neumann asks whether proof search can be done in linear or quadratic time — the question in essence | Sipser92 (contains a translation) |
| 1950s–60s | Soviet work on *perebor* (brute-force search) and whether it can be avoided | Trakhtenbrot84 |
| 1958 | Lupanov: every function has circuits of size (1+o(1))·2ⁿ/n, matching Shannon | Lupanov58 |
| 1965 | Hartmanis–Stearns: time complexity classes and hierarchy theorem. Cobham and Edmonds identify polynomial time as "feasible" | HS65, Cobham65, Edmonds65 |
| 1971 | Cook: SAT is NP-complete. P versus NP is stated | Cook71 |
| 1972 | Karp: 21 NP-complete problems | Karp72 |
| 1973 | Levin: independent discovery (universal search problems) | Levin73 |
| 1975 | Baker–Gill–Solovay: oracles exist making P = NP and making P ≠ NP — the **relativization barrier**. Ladner: NP-intermediate problems if P ≠ NP | BGS75, Ladner75 |
| 1978 | Schaefer's dichotomy for Boolean constraint satisfaction | Schaefer78 |
| 1979 | Valiant: #P and the permanent; algebraic classes VP, VNP. Cook–Reckhow: proof systems and NP vs coNP. Garey–Johnson's book | Valiant79a, Valiant79b, CR79, GJ79 |
| 1981–86 | Parity is not in AC⁰: Furst–Saxe–Sipser, Ajtai, Yao, Håstad (switching lemma) | FSS84, Ajtai83, Hastad86 |
| 1984 | N. Blum: 3n − o(n) lower bound for an explicit function over the full basis; stands for three decades | Blum84 **(R)** |
| 1985 | Razborov: superpolynomial *monotone* lower bound for clique. Haken: exponential resolution lower bound for the pigeonhole principle | Razborov85, Haken85 |
| 1987 | Razborov–Smolensky: MOD q is not in AC⁰[p] for distinct primes | Razborov87, Smolensky87 |
| 1988 | Tardos: exponential gap between monotone and general circuits — monotone methods cannot transfer directly | Tardos88 **(R)** |
| 1990–92 | Interactive proofs: IP = PSPACE; then the PCP theorem. First major non-relativizing techniques (arithmetization) | LFKN92, Shamir92, ALMSS98 |
| 1991 | Yannakakis: symmetric linear programs for TSP need exponential size, refuting a claimed P = NP proof by LP | Yannakakis91 **(R)** |
| 1994 | Razborov–Rudich: the **natural proofs barrier**. Shor's quantum factoring algorithm | RR97, Shor97 |
| 1997 | Impagliazzo–Wigderson: P = BPP under circuit lower bounds. BBBV: quantum search lower bound | IW97, BBBV97 |
| 2000 | Clay Mathematics Institute names P vs NP a Millennium Prize Problem | CookClay |
| 2001 | Mulmuley–Sohoni: geometric complexity theory | MS01 |
| 2002–04 | Primality is in P | AKS04 |
| 2008 | Aaronson–Wigderson: the **algebrization barrier** | AW09 |
| 2010 | Williams: faster-than-brute-force circuit-SAT algorithms imply lower bounds; NEXP ⊄ ACC⁰ follows (2011) | Williams10 **(R)**, Williams14 |
| 2010 | Deolalikar circulates a claimed proof of P ≠ NP; flaws found within weeks by the community; not accepted | **(recalled)** |
| 2012 | Fiorini et al.: *every* LP formulation of the TSP polytope is exponential (no symmetry assumption) | FMPTW15 **(R)** |
| 2016 | Find–Golovnev–Hirsch–Kulikov: (3 + 1/86)n − o(n). Bürgisser–Ikenmeyer–Panova: occurrence obstructions cannot work in GCT | FGHK16, BIP19 |
| 2017 | N. Blum posts a claimed proof of P ≠ NP and withdraws it | **(recalled)** |
| 2018 | Murray–Williams: NQP ⊄ ACC⁰. Oliveira–Santhanam: hardness magnification. Hirahara: non-black-box reductions for MCSP | MW18, OS18, Hirahara18 |
| 2019–20 | Atserias–Müller: automating resolution is NP-hard. Locality barrier for magnification. Liu–Pass: one-way functions ⟺ hardness of time-bounded Kolmogorov complexity | AM20, CHOPRS20, LP20 |
| 2022 | Li–Yang: 3.1n − o(n). Hirahara: partial MCSP is NP-hard. Ding–Sly–Sun's proof of the k-SAT threshold for large k appears in print | LY22, Hirahara22, DSS22 |
| 2026 (Oct) | OpenAI and Claude (Anthropic) preprints claim 2^{o(n)} algorithms for (#)3-SAT, refuting ETH; R. Williams posts a self-contained proof that SETH fails. Analyses find the proved bounds galactic. **Unrefereed; read only in part** | `notes/frontier_2026.md` |
| 2026 (Oct–Nov) | Mishra–Santhanam: explicit 3.5n − o(n), then 4n − O(log n), general-circuit lower bounds (ECCC TR26-260; cited, not read). McGuire–Schlesinger–Williams: > 4.5n (cited) | `notes/frontier_2026.md` |
| 2026 (Nov–Dec) | First superlinear circuit lower bound for a problem in P (Element Distinctness), reported as a lemma in an OpenAI preprint; Williams posts a simpler AI-produced proof for a linear-space problem, disclaiming full understanding. **Unrefereed** | `notes/frontier_2026.md` |

## Patterns worth remembering

1. **Every major technique was followed by a barrier explaining its limit**:
   diagonalization → relativization (1975); combinatorial circuit methods →
   natural proofs (1994); arithmetization → algebrization (2008).
2. **Lower bounds advance in restricted models** (monotone, bounded depth,
   resolution) and stalled at the general model — 3n in 1984, 3.1n in 2022 —
   until the unrefereed late-2026 claims of 4n and of superlinear bounds.
4. **In late 2026 AI systems became authors of major claimed results**
   (ETH refutation, superlinear lower bound). Experts who posted them disclaim
   full understanding of some of the proofs. Verifying such claims, ideally
   formally, is now itself a research task.
3. **Claimed proofs fail in recognizable ways**: P = NP claims usually give an
   algorithm that is correct but exponential on some family, or a compact
   formulation that provably cannot exist; P ≠ NP claims usually prove
   something that would equally "prove" a false statement about an easy
   problem (for instance 2-SAT, XOR-SAT, or a monotone function with small
   non-monotone circuits). `memory/failed_approaches.md` records these as
   tests every candidate argument of ours must pass.
