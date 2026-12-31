# 9. Foundational papers and books

**Verification status codes**

| Code | Meaning |
|---|---|
| `V` | Bibliographic details confirmed against an online record during a research session (date in `memory/literature.md`) |
| `P` | Partly confirmed; the note says which field is still open |
| `R` | Recalled from memory; not yet re-checked. Treat details (pages, year) as provisional |
| `C` | Corrected during verification — the note says what changed |
| `?` | Could not be confirmed; do not cite as established until resolved |

Verification of sections A–K was done on 2026-12-30 by an independent librarian
agent using web search. It could not open publisher pages directly (network
policy), so every `V` rests on search-result records and snippets, not on a page
that was opened. No entry was found to be wrong.

No entry in this file has been read in full during this project. "Verified" means
only that the work exists with these bibliographic details, **not** that every
claim attributed to it elsewhere in the repository has been checked against the
text. Claim-level checks are logged in `memory/verified_facts.md`.

## A. Foundations of computability and complexity

| ID | Reference | St. |
|---|---|---|
| Turing36 | A. M. Turing, "On computable numbers, with an application to the Entscheidungsproblem", *Proc. London Math. Soc.* (2) 42 (1936–37), 230–265 | V |
| HS65 | J. Hartmanis, R. E. Stearns, "On the computational complexity of algorithms", *Trans. Amer. Math. Soc.* 117 (1965), 285–306 | V |
| Cobham65 | A. Cobham, "The intrinsic computational difficulty of functions", *Proc. 1964 Int. Congress for Logic, Methodology and Philosophy of Science*, North-Holland, 1965, 24–30 | V |
| Edmonds65 | J. Edmonds, "Paths, trees, and flowers", *Canad. J. Math.* 17 (1965), 449–467 | V |
| Cook71 | S. A. Cook, "The complexity of theorem-proving procedures", *Proc. 3rd ACM STOC* (1971), 151–158 | V |
| Levin73 | L. A. Levin, "Universal sequential search problems" (Russian), *Problemy Peredachi Informatsii* 9(3) (1973), 115–116 | V |
| Karp72 | R. M. Karp, "Reducibility among combinatorial problems", in *Complexity of Computer Computations* (R. E. Miller, J. W. Thatcher, eds.), Plenum, 1972, 85–103 | V |
| Ladner75 | R. E. Ladner, "On the structure of polynomial time reducibility", *J. ACM* 22(1) (1975), 155–171 | V |
| Schaefer78 | T. J. Schaefer, "The complexity of satisfiability problems", *Proc. 10th ACM STOC* (1978), 216–226 | V |
| Trakhtenbrot84 | B. A. Trakhtenbrot, "A survey of Russian approaches to perebor (brute-force searches) algorithms", *Annals of the History of Computing* 6(4) (1984), 384–400 | V |
| Sipser92 | M. Sipser, "The history and status of the P versus NP question", *Proc. 24th ACM STOC* (1992), 603–618. Contains an English translation of Gödel's 1956 letter to von Neumann | V |
| Toda91 | S. Toda, "PP is as hard as the polynomial-time hierarchy", *SIAM J. Comput.* 20(5) (1991), 865–877 | V |
| Valiant79a | L. G. Valiant, "The complexity of computing the permanent", *Theoret. Comput. Sci.* 8 (1979), 189–201 | V |
| AKS04 | M. Agrawal, N. Kayal, N. Saxena, "PRIMES is in P", *Annals of Math.* 160(2) (2004), 781–793 | V |

## B. Circuit complexity

| ID | Reference | St. |
|---|---|---|
| Shannon49 | C. E. Shannon, "The synthesis of two-terminal switching circuits", *Bell System Tech. J.* 28(1) (1949), 59–98 | V |
| Lupanov58 | O. B. Lupanov, "A method of circuit synthesis" (Russian), *Izv. VUZ Radiofizika* 1 (1958), 120–140 | V |
| FSS84 | M. Furst, J. B. Saxe, M. Sipser, "Parity, circuits, and the polynomial-time hierarchy", *Math. Systems Theory* 17 (1984), 13–27 | V |
| Ajtai83 | M. Ajtai, "Σ¹₁-formulae on finite structures", *Ann. Pure Appl. Logic* 24 (1983), 1–48 | V |
| Hastad86 | J. Håstad, "Almost optimal lower bounds for small depth circuits", *Proc. 18th ACM STOC* (1986), 6–20 | V |
| Razborov85 | A. A. Razborov, "Lower bounds on the monotone complexity of some Boolean functions" (Russian), *Dokl. Akad. Nauk SSSR* 281(4) (1985), 798–801 | V |
| AB87 | N. Alon, R. B. Boppana, "The monotone circuit complexity of Boolean functions", *Combinatorica* 7(1) (1987), 1–22 | V |
| Razborov87 | A. A. Razborov, "Lower bounds on the size of bounded depth circuits over a complete basis with logical addition" (Russian), *Mat. Zametki* 41(4) (1987), 598–607 | V |
| Smolensky87 | R. Smolensky, "Algebraic methods in the theory of lower bounds for Boolean circuit complexity", *Proc. 19th ACM STOC* (1987), 77–82 | V |
| KW90 | M. Karchmer, A. Wigderson, "Monotone circuits for connectivity require super-logarithmic depth", *SIAM J. Discrete Math.* 3(2) (1990), 255–265 | V |
| FGHK16 | M. G. Find, A. Golovnev, E. A. Hirsch, A. S. Kulikov, "A better-than-3n lower bound for the circuit complexity of an explicit function", *Proc. 57th IEEE FOCS* (2016), 89–98 | V |
| LY22 | J. Li, T. Yang, "3.1n − o(n) circuit lower bounds for explicit functions", *Proc. 54th ACM STOC* (2022), 1180–1193 | V |
| Williams14 | R. Williams, "Nonuniform ACC circuit lower bounds", *J. ACM* 61(1) (2014), Article 2 (conference version: CCC 2011) | V |
| MW18 | C. Murray, R. Williams, "Circuit lower bounds for nondeterministic quasi-polytime: an easy witness lemma for NP and NQP", *Proc. 50th ACM STOC* (2018), 890–901 | V |
| KKY09 | A. Kojevnikov, A. S. Kulikov, G. Yaroslavtsev, "Finding efficient circuits using SAT-solvers", *SAT 2009*, LNCS 5584, 32–44 | V |
| Knuth4A | D. E. Knuth, *The Art of Computer Programming, Vol. 4A: Combinatorial Algorithms, Part 1*, Addison-Wesley, 2011. §7.1.2 "Boolean evaluation" (optimal Boolean chains for all functions of ≤ 5 variables); §7.2.1.7 "History and further references" (combinatorial generation in India and elsewhere) | P — book, publisher, year and §7.1.2 confirmed; printed title of §7.2.1.7 not confirmed |

## C. Barriers

| ID | Reference | St. |
|---|---|---|
| BGS75 | T. Baker, J. Gill, R. Solovay, "Relativizations of the P =? NP question", *SIAM J. Comput.* 4(4) (1975), 431–442 | V |
| RR97 | A. A. Razborov, S. Rudich, "Natural proofs", *J. Comput. System Sci.* 55(1) (1997), 24–35 (conference version: STOC 1994) | V |
| AW09 | S. Aaronson, A. Wigderson, "Algebrization: a new barrier in complexity theory", *ACM Trans. Comput. Theory* 1(1) (2009), Article 2 (conference version: STOC 2008) | V |
| IKK09 | R. Impagliazzo, V. Kabanets, A. Kolokolova, "An axiomatic approach to algebrization", *Proc. 41st ACM STOC* (2009), 695–704 | V |
| Razborov95 | A. A. Razborov, "Unprovability of lower bounds on circuit size in certain fragments of bounded arithmetic", *Izvestiya: Mathematics* 59(1) (1995), 205–227 | V |
| CIKK16 | M. Carmosino, R. Impagliazzo, V. Kabanets, A. Kolokolova, "Learning algorithms from natural proofs", *Proc. 31st CCC* (2016), 10:1–10:24 | V |
| OS18 | I. C. Oliveira, R. Santhanam, "Hardness magnification for natural problems", *Proc. 59th IEEE FOCS* (2018), 65–76 | P — end page not seen |
| CHOPRS20 | L. Chen, S. Hirahara, I. C. Oliveira, J. Pich, N. Rajgopal, R. Santhanam, "Beyond natural proofs: hardness magnification and locality", *Proc. 11th ITCS* (2020), 70:1–70:48 | V |

## D. Non-relativizing techniques, PCP, derandomization, cryptography

| ID | Reference | St. |
|---|---|---|
| LFKN92 | C. Lund, L. Fortnow, H. Karloff, N. Nisan, "Algebraic methods for interactive proof systems", *J. ACM* 39(4) (1992), 859–868 | V |
| Shamir92 | A. Shamir, "IP = PSPACE", *J. ACM* 39(4) (1992), 869–877 | V |
| ALMSS98 | S. Arora, C. Lund, R. Motwani, M. Sudan, M. Szegedy, "Proof verification and the hardness of approximation problems", *J. ACM* 45(3) (1998), 501–555 | V |
| NW94 | N. Nisan, A. Wigderson, "Hardness vs randomness", *J. Comput. System Sci.* 49(2) (1994), 149–167 | V |
| IW97 | R. Impagliazzo, A. Wigderson, "P = BPP if E requires exponential circuits: derandomizing the XOR lemma", *Proc. 29th ACM STOC* (1997), 220–229 | V |
| GGM86 | O. Goldreich, S. Goldwasser, S. Micali, "How to construct random functions", *J. ACM* 33(4) (1986), 792–807 | V |
| HILL99 | J. Håstad, R. Impagliazzo, L. A. Levin, M. Luby, "A pseudorandom generator from any one-way function", *SIAM J. Comput.* 28(4) (1999), 1364–1396 | V |
| Impagliazzo95 | R. Impagliazzo, "A personal view of average-case complexity", *Proc. 10th Structure in Complexity Theory Conf.* (1995), 134–147 | P — end page from one citing source only |
| IP01 | R. Impagliazzo, R. Paturi, "On the complexity of k-SAT", *J. Comput. System Sci.* 62(2) (2001), 367–375 | V |

## E. Quantum computation

| ID | Reference | St. |
|---|---|---|
| BV97 | E. Bernstein, U. Vazirani, "Quantum complexity theory", *SIAM J. Comput.* 26(5) (1997), 1411–1473 | V |
| BBBV97 | C. H. Bennett, E. Bernstein, G. Brassard, U. Vazirani, "Strengths and weaknesses of quantum computing", *SIAM J. Comput.* 26(5) (1997), 1510–1523 | V |
| Shor97 | P. W. Shor, "Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer", *SIAM J. Comput.* 26(5) (1997), 1484–1509 | P — end page and issue number not seen |
| Grover96 | L. K. Grover, "A fast quantum mechanical algorithm for database search", *Proc. 28th ACM STOC* (1996), 212–219 | V |

## F. Proof complexity

| ID | Reference | St. |
|---|---|---|
| CR79 | S. A. Cook, R. A. Reckhow, "The relative efficiency of propositional proof systems", *J. Symbolic Logic* 44(1) (1979), 36–50 | V |
| Tseitin68 | G. S. Tseitin, "On the complexity of derivation in propositional calculus" (Russian), *Zapiski Nauchnykh Seminarov LOMI* 8 (1968), 234–259 | V |
| Haken85 | A. Haken, "The intractability of resolution", *Theoret. Comput. Sci.* 39 (1985), 297–308 | V |
| Urquhart87 | A. Urquhart, "Hard examples for resolution", *J. ACM* 34(1) (1987), 209–219 | V |
| CS88 | V. Chvátal, E. Szemerédi, "Many hard examples for resolution", *J. ACM* 35(4) (1988), 759–768 | V |
| BSW01 | E. Ben-Sasson, A. Wigderson, "Short proofs are narrow — resolution made simple", *J. ACM* 48(2) (2001), 149–169 | V |
| AM20 | A. Atserias, M. Müller, "Automating resolution is NP-hard", *J. ACM* 67(5) (2020), Article 31 (conference version: FOCS 2019) | V |
| Krajicek19 | J. Krajíček, *Proof Complexity*, Encyclopedia of Mathematics and its Applications 170, Cambridge Univ. Press, 2019 | V |

## G. Algebraic and geometric complexity

| ID | Reference | St. |
|---|---|---|
| Strassen69 | V. Strassen, "Gaussian elimination is not optimal", *Numer. Math.* 13 (1969), 354–356 | V |
| Valiant79b | L. G. Valiant, "Completeness classes in algebra", *Proc. 11th ACM STOC* (1979), 249–261 | V |
| MS01 | K. D. Mulmuley, M. Sohoni, "Geometric complexity theory I: an approach to the P vs. NP and related problems", *SIAM J. Comput.* 31(2) (2001), 496–526 | V |
| BIP19 | P. Bürgisser, C. Ikenmeyer, G. Panova, "No occurrence obstructions in geometric complexity theory", *J. Amer. Math. Soc.* 32(1) (2019), 163–193 (conference version: FOCS 2016) | V |

## H. Meta-complexity

| ID | Reference | St. |
|---|---|---|
| KC00 | V. Kabanets, J.-Y. Cai, "Circuit minimization problem", *Proc. 32nd ACM STOC* (2000), 73–79 | V |
| Hirahara18 | S. Hirahara, "Non-black-box worst-case to average-case reductions within NP", *Proc. 59th IEEE FOCS* (2018), 247–258 | V |
| LP20 | Y. Liu, R. Pass, "On one-way functions and Kolmogorov complexity", *Proc. 61st IEEE FOCS* (2020), 1243–1254 | P — end page not seen |
| Hirahara22 | S. Hirahara, "NP-hardness of learning programs and partial MCSP", *Proc. 63rd IEEE FOCS* (2022), 968–979 | P — end page not seen |

## I. Statistical physics of random constraint satisfaction

| ID | Reference | St. |
|---|---|---|
| CKT91 | P. Cheeseman, B. Kanefsky, W. M. Taylor, "Where the really hard problems are", *Proc. IJCAI-91*, 331–337 | P — end page conflicts between sources (337 vs 339) |
| MSL92 | D. Mitchell, B. Selman, H. Levesque, "Hard and easy distributions of SAT problems", *Proc. AAAI-92*, 459–465 | V |
| MPZ02 | M. Mézard, G. Parisi, R. Zecchina, "Analytic and algorithmic solution of random satisfiability problems", *Science* 297 (2002), 812–815 | V |
| MMZ06 | S. Mertens, M. Mézard, R. Zecchina, "Threshold values of random K-SAT from the cavity method", *Random Structures & Algorithms* 28(3) (2006), 340–373 | V |
| ACO08 | D. Achlioptas, A. Coja-Oghlan, "Algorithmic barriers from phase transitions", *Proc. 49th IEEE FOCS* (2008), 793–802 | V |
| DSS22 | J. Ding, A. Sly, N. Sun, "Proof of the satisfiability conjecture for large k", *Annals of Math.* 196(1) (2022), 1–388 (conference version: STOC 2015) | V |

## J. Surveys and textbooks

| ID | Reference | St. |
|---|---|---|
| CookClay | S. Cook, "The P versus NP problem", official problem description, Clay Mathematics Institute, 2000 | P — year 2000 not shown on any record seen |
| Fortnow09 | L. Fortnow, "The status of the P versus NP problem", *Commun. ACM* 52(9) (2009), 78–86 | V |
| Aaronson16 | S. Aaronson, "P =? NP", in *Open Problems in Mathematics* (J. F. Nash Jr., M. Th. Rassias, eds.), Springer, 2016, 1–122 | V |
| GJ79 | M. R. Garey, D. S. Johnson, *Computers and Intractability: A Guide to the Theory of NP-Completeness*, W. H. Freeman, 1979 | V |
| Papadimitriou94 | C. H. Papadimitriou, *Computational Complexity*, Addison-Wesley, 1994 | V |
| Goldreich08 | O. Goldreich, *Computational Complexity: A Conceptual Perspective*, Cambridge Univ. Press, 2008 | V |
| AB09 | S. Arora, B. Barak, *Computational Complexity: A Modern Approach*, Cambridge Univ. Press, 2009 | V |
| Sipser13 | M. Sipser, *Introduction to the Theory of Computation*, 3rd ed., Cengage, 2013 | V |
| Jukna12 | S. Jukna, *Boolean Function Complexity: Advances and Frontiers*, Springer, 2012 | V |
| Wigderson19 | A. Wigderson, *Mathematics and Computation: A Theory Revolutionizing Technology and Science*, Princeton Univ. Press, 2019 | V |

## K. History of mathematics (for the interdisciplinary branch)

| ID | Reference | St. |
|---|---|---|
| Plofker09 | K. Plofker, *Mathematics in India*, Princeton Univ. Press, 2009 | V |
| Katz07 | V. J. Katz (ed.), *The Mathematics of Egypt, Mesopotamia, China, India, and Islam: A Sourcebook*, Princeton Univ. Press, 2007 | V |
| DattaSingh | B. Datta, A. N. Singh, *History of Hindu Mathematics: A Source Book*, 2 parts, Motilal Banarsidass, Lahore, 1935 and 1938 | V |
| SenBag83 | S. N. Sen, A. K. Bag, *The Śulbasūtras of Baudhāyana, Āpastamba, Kātyāyana and Mānava*, Indian National Science Academy, New Delhi, 1983 | V |
| Singh85 | P. Singh, "The so-called Fibonacci numbers in ancient and medieval India", *Historia Mathematica* 12(3) (1985), 229–244 | V |
| Shah13 | J. Shah, "A history of Piṅgala's combinatorics", *Gaṇita Bhāratī* 35 (2013), 1–54 | P — volume 35 and year 2013 confirmed; **page range 1–54 NOT confirmed** (a lead suggests no. 1–2, pp. 43–96; unverified) |
| Kusuba93 | T. Kusuba, *Combinatorics and Magic Squares in India: A Study of Nārāyaṇa Paṇḍita's Gaṇitakaumudī, Chapters 13–14*, PhD thesis, Brown University, 1993 | V |
| Sarma08 | K. V. Sarma (ed., transl.), *Gaṇita-Yukti-Bhāṣā of Jyeṣṭhadeva*, with explanatory notes by K. Ramasubramanian, M. D. Srinivas, M. S. Sriram, Hindustan Book Agency, 2008 | V |
| Ingerman67 | P. Z. Ingerman, "'Pāṇini-Backus form' suggested", *Commun. ACM* 10(3) (1967), 137 | V |
| Matilal98 | B. K. Matilal, *The Character of Logic in India*, SUNY Press, 1998 | V |
| Ganeri01 | J. Ganeri (ed.), *Indian Logic: A Reader*, Routledge, 2001 | V |
| ShenCrossleyLun99 | Shen Kangshen, J. N. Crossley, A. W.-C. Lun, *The Nine Chapters on the Mathematical Art: Companion and Commentary*, Oxford Univ. Press, 1999 | V |
| Knuth72 | D. E. Knuth, "Ancient Babylonian algorithms", *Commun. ACM* 15(7) (1972), 671–677 | V |
| Chabert99 | J.-L. Chabert (ed.), *A History of Algorithms: From the Pebble to the Microchip*, Springer, 1999 | V |

## L. Added after the verification pass (all still `R`)

| ID | Reference | St. |
|---|---|---|
| Blum84 | N. Blum, "A Boolean function requiring 3n network size", *Theoret. Comput. Sci.* 28 (1984), 337–345 | R |
| Tardos88 | É. Tardos, "The gap between monotone and non-monotone circuit complexity is exponential", *Combinatorica* 8(1) (1988), 141–142 | R |
| Yannakakis91 | M. Yannakakis, "Expressing combinatorial optimization problems by linear programs", *J. Comput. System Sci.* 43(3) (1991), 441–466 | R |
| FMPTW15 | S. Fiorini, S. Massar, S. Pokutta, H. R. Tiwary, R. de Wolf, "Exponential lower bounds for polytopes in combinatorial optimization", *J. ACM* 62(2) (2015), Article 17 (conference version: STOC 2012, "Linear vs. semidefinite extended formulations...") | R |
| Buss87 | S. R. Buss, "Polynomial size proofs of the propositional pigeonhole principle", *J. Symbolic Logic* 52(4) (1987), 916–927 | R |
| Valiant79c | L. G. Valiant, "The complexity of enumeration and reliability problems", *SIAM J. Comput.* 8(3) (1979), 410–421 | R |
| Krentel88 | M. W. Krentel, "The complexity of optimization problems", *J. Comput. System Sci.* 36(3) (1988), 490–509 | R |
| Williams10 | R. Williams, "Improving exhaustive search implies superpolynomial lower bounds", *Proc. 42nd ACM STOC* (2010), 231–240 | R |
| HSTD17 | W. Haaswijk, M. Soeken, E. Testa, G. De Micheli, "Classifying functions with exact synthesis", *Proc. IEEE ISMVL* (2017). Table I reproduces Knuth's 4-variable distribution; found by the librarian, title and venue as reported by it | R |
| Razborov92 | A. A. Razborov, "On submodular complexity measures", in *Boolean Function Complexity* (M. S. Paterson, ed.), LMS Lecture Note Series 169, Cambridge Univ. Press, 1992, 76–83 | R |
| Stockmeyer83 | L. Stockmeyer, "The complexity of approximate counting", *Proc. 15th ACM STOC* (1983), 118–126 | R |
| KL80 | R. M. Karp, R. J. Lipton, "Some connections between nonuniform and uniform complexity classes", *Proc. 12th ACM STOC* (1980), 302–309 | R |

## M. Late-2026 literature (read in part at the end of session 1)

Status here: `A` = arXiv abstract page read; `T` = full text downloaded and the
relevant part read; `C` = cited by sources read, not opened; `O` = outside this
session's GitHub scope, not opened. Details: `notes/frontier_2026.md`.

| ID | Reference | St. |
|---|---|---|
| CDJ26 | M. Carmosino, N. Dang, T. Jackman, "Constructive separations from gate elimination", arXiv 2604.23958 (April 2026) | T |
| LZ26 | X. Li, Y. Zhong, "Short point lists for CNFs and stronger constant-depth circuit hardness", arXiv 2610.27127 (October 2026) | T |
| YA26 | T. Yianni, S. Allahyar, "A (17/7 − o(1))n circuit lower bound for binary-encoded 3-SAT", arXiv 2611.30887 (November 2026) | T |
| MS26 | O. S. Mishra, R. Santhanam, "An explicit 3.5n − o(n) size lower bound against general Boolean circuits", ECCC TR26-260 (October 2026); Revision 1 (3 November 2026) cited as "An explicit 4n − O(log n) size lower bound …" | C (ECCC unreachable) |
| MSW26 | S. McGuire, S. Schlesinger, R. Williams, "Explicit functions requiring larger than 4.5n size circuits", STOC 2027 submission | C (one source) |
| OAI26-ETH | OpenAI, "The Exponential Time Hypothesis is false", preprint, October 2026 | O |
| ANT26 | Claude (Anthropic), "A 2^{o(n)} time algorithm for 3-SAT", preprint, October 2026 | O |
| OAI26-MM | OpenAI, "The matrix multiplication exponent is nine fourths", preprint, November 2026 (reported to contain the Element Distinctness superlinear lower bound) | O |
| Wil26-ETH | R. Williams, "Refuting SETH and ETH: my understanding so far", notes, MIT (talk of 29 October 2026) | T |
| Wil26-SL | R. Williams, "A simpler superlinear circuit lower bound for linear space", manuscript, MIT, 13 December 2026 | T |
| DL26 | F. Dias, Y. Lima, "Limits and constants of OpenAI's claimed ETH refutation", arXiv 2611.00517 | A |
| Maj26 | R. Majdoddin, "Lowered crossover points of Anthropic's subexponential 3-SAT algorithm", arXiv 2610.41622 | A |
| WW26 | M. Wu, M. Wang, "Circuit lower bounds for extended gate bases from subexponential counting", arXiv 2611.02560 | A |
| Zho26 | H. Zhou, "Asymptotic spectral geometry and the complexity of tensors", arXiv 2611.38525 | A |
| KPSXZ26 | M. Kundu, F. Panolan, S. Saurabh, J. Xue, M. Zehavi, "After ETH: foundations of subexponential parameterized algorithms", arXiv 2612.03668 | A |
| OD26 | R. O'Donnell, exposition of the OpenAI ETH preprint (cs.cmu.edu) | C |

The project's frontier statement is now: "best peer-reviewed explicit bound
known to us: 3.1n − o(n) (LY22); unrefereed late-2026 work reports linear bounds
up to above 4.5n and a superlinear bound for a problem in P; none checked here."
