"""Checks for lemma L-007 (docs/lemmas.md) and for L-001(d).

L-001(d) = L-007(2): rank(a) = 1 + sum over positions i with a_i = 1 of
    #SAT(phi with x_1..x_{i-1} fixed to a and x_i = 0).
L-007(3): #SAT(phi) = rank(lexicographically largest solution), and that
    solution is found by self-reduction with a decision oracle (n calls).
    Tested on 2-CNF and Horn formulas (decision in P) and on general CNF.
L-007(1), one direction: unranking using only prefix-restricted counts, i.e.
    staying inside "the same constraints plus constants".
L-007 affine case: for GF(2) linear systems the prefix counts are computed by
    Gaussian elimination, so rank and unrank are polynomial.

Oracles are brute force; only the reductions are being tested.
"""
import itertools
import random


def satisfies(cnf, bits):
    return all(any((bits[abs(l) - 1] == 1) == (l > 0) for l in c) for c in cnf)


def solutions(cnf, n, prefix=()):
    k = len(prefix)
    return [tuple(prefix) + rest for rest in itertools.product((0, 1), repeat=n - k)
            if satisfies(cnf, tuple(prefix) + rest)]


def count(cnf, n, prefix=()):
    return len(solutions(cnf, n, prefix))


def rank_via_count(cnf, n, a):
    r = 1
    for i in range(n):
        if a[i] == 1:
            r += count(cnf, n, tuple(a[:i]) + (0,))
    return r


def lex_max_solution(cnf, n, decide):
    """Self-reduction with a decision oracle for 'satisfiable with this prefix'."""
    if not decide(cnf, n, ()):
        return None
    prefix = ()
    for _ in range(n):
        prefix = prefix + (1,) if decide(cnf, n, prefix + (1,)) else prefix + (0,)
    return prefix


def random_kcnf(n, m, rng, kind):
    cnf = []
    for _ in range(m):
        if kind == "2cnf":
            vs = rng.sample(range(1, n + 1), min(2, n))
            cnf.append([v if rng.random() < 0.5 else -v for v in vs])
        elif kind == "horn":
            vs = rng.sample(range(1, n + 1), min(rng.choice((1, 2, 3)), n))
            pos = rng.randrange(len(vs) + 1)      # at most one positive literal
            cnf.append([v if i == pos else -v for i, v in enumerate(vs)])
        else:
            vs = rng.sample(range(1, n + 1), min(rng.choice((1, 2, 3)), n))
            cnf.append([v if rng.random() < 0.5 else -v for v in vs])
    return cnf


def main():
    rng = random.Random(20261230)
    decide = lambda cnf, n, prefix: count(cnf, n, prefix) > 0
    tested = {"2cnf": 0, "horn": 0, "cnf": 0}
    for kind in tested:
        for n in range(1, 10):
            for _ in range(60):
                cnf = random_kcnf(n, rng.randrange(0, 3 * n + 1), rng, kind)
                sols = solutions(cnf, n)
                # (1) rank from counting, for every solution
                for idx, a in enumerate(sols, start=1):
                    assert rank_via_count(cnf, n, a) == idx
                # (2) count = rank of the lexicographically largest solution
                top = lex_max_solution(cnf, n, decide)
                if sols:
                    assert top == sols[-1]
                    assert rank_via_count(cnf, n, top) == len(sols)
                else:
                    assert top is None
                # (3) unrank by prefix counts only
                for k in range(1, len(sols) + 1):
                    prefix, kk = (), k
                    for _ in range(n):
                        z = count(cnf, n, prefix + (0,))
                        if kk <= z:
                            prefix += (0,)
                        else:
                            kk -= z
                            prefix += (1,)
                    assert prefix == sols[k - 1]
                tested[kind] += 1
    print("L-007 (1), (2), (3) agree with brute force on", tested)


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------- affine case
def xor_count(rows, n, prefix=()):
    """#solutions of a GF(2) system (list of (vars, rhs)) with x_1..x_k fixed: 0 or 2^(n - rank)."""
    eqs = list(rows) + [([i + 1], b) for i, b in enumerate(prefix)]
    pivots = {}
    for vs, rhs in eqs:
        r = rhs << n
        for v in vs:
            r ^= 1 << (v - 1)
        while r & ((1 << n) - 1):
            p = (r & ((1 << n) - 1)).bit_length() - 1
            if p in pivots:
                r ^= pivots[p]
            else:
                pivots[p] = r
                break
        if r == 1 << n:
            return 0
    return 1 << (n - len(pivots))


def xor_solutions(rows, n):
    return [b for b in itertools.product((0, 1), repeat=n)
            if all(sum(b[v - 1] for v in vs) % 2 == rhs for vs, rhs in rows)]


def affine_check():
    rng = random.Random(7)
    trials = 0
    for n in range(1, 11):
        for _ in range(60):
            rows = [(rng.sample(range(1, n + 1), rng.randrange(1, n + 1)), rng.randrange(2))
                    for _ in range(rng.randrange(0, n + 1))]
            sols = xor_solutions(rows, n)
            assert xor_count(rows, n) == len(sols)
            for k in range(1, len(sols) + 1):
                prefix, kk = (), k
                for _ in range(n):
                    z = xor_count(rows, n, prefix + (0,))
                    if kk <= z:
                        prefix += (0,)
                    else:
                        kk -= z
                        prefix += (1,)
                assert prefix == sols[k - 1]
                r = 1 + sum(xor_count(rows, n, sols[k - 1][:i] + (0,)) for i in range(n) if sols[k - 1][i])
                assert r == k
            trials += 1
    print("Affine (XOR) systems: polynomial-time rank/unrank via Gaussian-elimination counts "
          "agrees with brute force on %d systems (n <= 10)." % trials)


affine_check()
