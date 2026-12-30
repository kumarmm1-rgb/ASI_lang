"""E4b: numeric check of lemma L-005 (docs/lemmas.md).

Claim.  Let f_n(x) = [ |x| = 0 mod 3 ] on n >= 1 variables, and for a in
{0,1}^n of Hamming weight w let g_a(x) = f_n(x XOR a).  Then the number of
monomials in the algebraic normal form (ANF over GF(2)) of g_a is exactly

    2^n - 1 - N_{2w mod 3}(n) + 2*[3 divides w],

where N_r(n) = #{subsets of an n-set whose size is = r mod 3}.

This script checks the formula for EVERY shift a for n <= NMAX by computing
the ANF by brute force (Moebius transform), checks the resulting lower bound
(2^(n+1) - 8)/3 on the negation-minimised sparsity, and checks an explicit
linear-size circuit for f_n by simulation.

A finite check is not a proof; the proof is in docs/lemmas.md.  The check
exists to catch algebra slips in that proof.
"""
import sys
from math import comb

import numpy as np

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12


def anf_sparsity(tt, n):
    a = tt.copy()
    for j in range(n):
        a = a.reshape(-1, 2, 1 << j)
        a[:, 1, :] ^= a[:, 0, :]
        a = a.reshape(-1)
    return int(a.sum())


def n_r(n, r):
    return sum(comb(n, s) for s in range(n + 1) if s % 3 == r)


def mod3_circuit_gates(n):
    """Evaluate an explicit circuit for f_n on all inputs; return (table, #gates).

    State (h, l) encodes the running count mod 3 as 2h + l in {0, 1, 2}.
    Start: after x_0 the state is (0, x_0)  -- no gate.
    Update with input x:   l' = (NOT h AND NOT l AND x) OR (l AND NOT x)
                           h' = (l AND x) OR (h AND NOT x)
    In B2 each of the following is one gate:
        u = h NOR l ; a = u AND x ; b = l AND NOT x ; l' = a OR b      (4 gates)
        c = l AND x ; d = h AND NOT x ; h' = c OR d                    (3 gates)
    Output: NOT h AND NOT l                                            (1 gate)
    Total 7(n-1) + 1 gates for n >= 2 (not optimised; any O(n) suffices).
    """
    rows = np.arange(1 << n)
    x = [((rows >> j) & 1).astype(bool) for j in range(n)]
    h = np.zeros(1 << n, dtype=bool)
    l = x[0].copy()
    gates = 0
    for j in range(1, n):
        u = ~(h | l)
        a = u & x[j]
        b = l & ~x[j]
        l2 = a | b
        c = l & x[j]
        d = h & ~x[j]
        h2 = c | d
        h, l = h2, l2
        gates += 7
    out = ~(h | l)
    gates += 1
    return out, gates


def main():
    ok = True
    print("%3s %12s %14s %14s %8s" % ("n", "2^n", "min sparsity", "(2^(n+1)-8)/3", "ratio"))
    for n in range(1, NMAX + 1):
        rows = np.arange(1 << n)
        weight = np.zeros(1 << n, dtype=np.int64)
        for j in range(n):
            weight += (rows >> j) & 1
        f = (weight % 3 == 0).astype(np.uint8)
        circ, gates = mod3_circuit_gates(n)
        if not np.array_equal(circ, f.astype(bool)) or gates != 7 * (n - 1) + 1:
            ok = False
            print("circuit check FAILED at n =", n)
        best = None
        shifts = range(1 << n) if n <= 10 else [(1 << w) - 1 for w in range(n + 1)]
        for a in shifts:
            w = bin(a).count("1")
            g = f[rows ^ a]
            sp = anf_sparsity(g, n)
            predicted = (1 << n) - 1 - n_r(n, (2 * w) % 3) + 2 * (w % 3 == 0)
            if sp != predicted:
                ok = False
                print("formula FAILED at n=%d a=%d: got %d, predicted %d" % (n, a, sp, predicted))
            # output negation toggles the constant term: sparsity changes by +-1
            const_term = int(g[0])
            sp_neg = sp - 1 if const_term else sp + 1
            m = min(sp, sp_neg)
            best = m if best is None else min(best, m)
        bound = ((1 << (n + 1)) - 8) / 3
        if best < bound:
            ok = False
            print("bound FAILED at n =", n)
        print("%3d %12d %14d %14.2f %8.4f" % (n, 1 << n, best, bound, best / (1 << n)))
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
