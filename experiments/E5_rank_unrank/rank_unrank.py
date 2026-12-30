"""E5: Pingala's nashta / uddishta (unranking / ranking) under constraints.

Part 1 implements the four procedures attributed to Pingala's Chandahshastra
for the UNCONSTRAINED space of all 2^n binary patterns (guru = heavy, laghu =
light), as described in the secondary literature (see
docs/05_unconventional_and_historical.md for sourcing and caveats):

    prastara   list all 2^n patterns in a fixed order
    nashta     recover the pattern in row k without listing     (unranking)
    uddishta   recover the row number of a pattern              (ranking)
    sankhya    count the patterns (2^n) by squaring and doubling

Part 2 tests lemma L-001 (docs/lemmas.md): once the patterns must satisfy a
CNF constraint, unranking and ranking become equivalent to COUNTING satisfying
assignments (#SAT, #P-complete):

    (a) UNRANK from a counting oracle       (n + 1 oracle calls)
    (b) COUNT  from an UNRANK oracle        (<= n+1 oracle calls)
    (c) COUNT  from a RANK oracle           (1 oracle call, on a modified CNF)

All three reductions are checked against brute force on random formulas.
The oracles here are brute force; the point is the reductions, not speed.
"""
import itertools
import random
import sys

# ---------------------------------------------------------------- Part 1


def prastara(n):
    """Rows 1..2^n; G = guru, L = laghu.  Row 1 is all G; the first syllable alternates fastest."""
    rows = []
    for k in range(1 << n):
        rows.append("".join("L" if (k >> i) & 1 else "G" for i in range(n)))
    return rows


def nashta(n, k):
    """Row k (1-based) without building the table: halve; an odd number gives G and is incremented first."""
    out = []
    for _ in range(n):
        if k % 2 == 0:
            out.append("L")
            k //= 2
        else:
            out.append("G")
            k = (k + 1) // 2
    return "".join(out)


def uddishta(pattern):
    """Row number of a pattern: scan from the last syllable; double, and subtract one after a G."""
    k = 1
    for s in reversed(pattern):
        k *= 2
        if s == "G":
            k -= 1
    return k


def sankhya(n):
    """2^n by the halving rule: even -> halve (later square); odd -> subtract one (later double)."""
    ops = []
    while n > 0:
        if n % 2 == 0:
            ops.append("square")
            n //= 2
        else:
            ops.append("double")
            n -= 1
    result = 1
    for op in reversed(ops):
        result = result * result if op == "square" else result * 2
    return result, len(ops)


# ---------------------------------------------------------------- Part 2


def satisfies(cnf, bits):
    return all(any((bits[abs(l) - 1] == 1) == (l > 0) for l in c) for c in cnf)


def solutions(cnf, n):
    """All satisfying assignments in lexicographic order, x_1 most significant."""
    return [bits for bits in itertools.product((0, 1), repeat=n) if satisfies(cnf, bits)]


class CountOracle:
    """#SAT with some variables fixed by a prefix."""

    def __init__(self):
        self.calls = 0

    def __call__(self, cnf, n, prefix=()):
        self.calls += 1
        k = len(prefix)
        return sum(1 for rest in itertools.product((0, 1), repeat=n - k)
                   if satisfies(cnf, tuple(prefix) + rest))


def unrank_via_count(cnf, n, k, count):
    """k-th (1-based) satisfying assignment in lexicographic order, or None."""
    if k < 1 or count(cnf, n) < k:
        return None
    prefix = []
    for _ in range(n):
        zeros = count(cnf, n, prefix + [0])
        if k <= zeros:
            prefix.append(0)
        else:
            k -= zeros
            prefix.append(1)
    return tuple(prefix)


class UnrankOracle:
    def __init__(self):
        self.calls = 0

    def __call__(self, cnf, n, k):
        self.calls += 1
        sols = solutions(cnf, n)
        return sols[k - 1] if 1 <= k <= len(sols) else None


def count_via_unrank(cnf, n, unrank):
    """Largest k for which the k-th solution exists, by binary search on k in [0, 2^n]."""
    lo, hi = 0, 1 << n          # invariant: solution #lo exists (or lo = 0); #(hi+1) does not
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if unrank(cnf, n, mid) is not None:
            lo = mid
        else:
            hi = mid - 1
    return lo


class RankOracle:
    """Rank (1-based, lexicographic) of a GIVEN satisfying assignment."""

    def __init__(self):
        self.calls = 0

    def __call__(self, cnf, n, bits):
        self.calls += 1
        assert satisfies(cnf, bits)
        return solutions(cnf, n).index(tuple(bits)) + 1


def count_via_rank(cnf, n, rank):
    """#SAT(phi) = rank_psi(1,1,...,1) - 1, where psi has a fresh most-significant variable y.

    psi = AND_{C in phi} (C or y)  AND  AND_i (not y or x_i).
    y = 0: psi reduces to phi.   y = 1: psi forces x = 1^n.
    Variables are renumbered so that y is variable 1 (most significant).
    """
    shift = lambda l: l + 1 if l > 0 else l - 1
    psi = [[shift(l) for l in c] + [1] for c in cnf]
    psi += [[-1, i + 2] for i in range(n)]
    return rank(psi, n + 1, (1,) * (n + 1)) - 1


def random_cnf(n, m, rng):
    cnf = []
    for _ in range(m):
        k = rng.choice((1, 2, 3, 3, 3))
        vs = rng.sample(range(1, n + 1), min(k, n))
        cnf.append([v if rng.random() < 0.5 else -v for v in vs])
    return cnf


def main():
    rng = random.Random(20261230)
    # Part 1
    for n in range(1, 11):
        rows = prastara(n)
        assert len(rows) == sankhya(n)[0] == 2 ** n
        for k, row in enumerate(rows, start=1):
            assert nashta(n, k) == row
            assert uddishta(row) == k
    for n in range(0, 200):
        value, steps = sankhya(n)
        assert value == 2 ** n and steps <= 2 * max(n.bit_length(), 1)
    print("Part 1: prastara / nashta / uddishta mutually consistent for n = 1..10;")
    print("        sankhya(n) = 2^n with <= 2*log2(n)+2 operations for n < 200.")
    print("        Example n = 3:", " ".join(prastara(3)))

    # Part 2
    trials = 0
    max_unrank_calls = max_count_calls = 0
    for n in range(1, 10):
        for _ in range(120):
            m = rng.randrange(0, 4 * n + 1)
            cnf = random_cnf(n, m, rng)
            sols = solutions(cnf, n)
            # (a)
            for k in {0, 1, len(sols), len(sols) + 1, rng.randrange(1, len(sols) + 2)}:
                oracle = CountOracle()
                got = unrank_via_count(cnf, n, k, oracle)
                want = sols[k - 1] if 1 <= k <= len(sols) else None
                assert got == want, (cnf, n, k)
                assert oracle.calls <= n + 1
                max_count_calls = max(max_count_calls, oracle.calls)
            # (b)
            oracle = UnrankOracle()
            assert count_via_unrank(cnf, n, oracle) == len(sols)
            assert oracle.calls <= n + 1
            max_unrank_calls = max(max_unrank_calls, oracle.calls)
            # (c)
            oracle = RankOracle()
            assert count_via_rank(cnf, n, oracle) == len(sols)
            assert oracle.calls == 1
            trials += 1
    print("Part 2: reductions (a), (b), (c) of L-001 agree with brute force on %d random CNFs (n <= 9)." % trials)
    print("        max oracle calls: unrank-from-count %d, count-from-unrank %d, count-from-rank 1."
          % (max_count_calls, max_unrank_calls))


if __name__ == "__main__":
    main()
    sys.exit(0)
